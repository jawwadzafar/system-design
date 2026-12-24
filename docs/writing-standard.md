# Writing standard

How every Loadbearing page is written. The writer follows it, and the two
reviewers check against it.

## The one rule

**Answer first, then earn it.** State the decision in the first screen. Spend
the rest of the page giving the reader what they need to trust it, change it
when their situation differs, and notice when it is going wrong.

## Page types

| Type | Purpose | Length |
|---|---|---|
| **Decision** | Settles one design question | About 10 minutes: 1,700 to 2,300 words |
| **Drill** | The reader designs something, then compares with a worked answer | 15 to 25 minutes |
| **Reference** | Numbers and definitions other pages link to | As short as possible |

Word counts are of the prose a reader reads above "Sources": they exclude the
source ledger, code blocks, diagram source, image alt text and link addresses. Reading time is counted at 200 words a
minute, because the material is technical and read on a phone. The `minutes`
field is the word count divided by 200, rounded; it is not chosen by the writer.
The exemplar came out at about 2,290 words and 11 minutes. The budgets below
were adjusted to what it needed, and no further.

## Anatomy of a decision page

The headings below are fixed and appear in this order. Readers learn where
things are, and can jump.

| # | Section | Job | Budget |
|---|---|---|---|
| 0 | **Title** | The decision as a question a reader would ask | Under 60 characters |
| 1 | **The short answer** | The verdict, and the condition that flips it | At most 100 words |
| 2 | **Before you read** | Up to three prerequisite links, each with the one fact needed | Under 60 words |
| 3 | **In plain words** | What the thing is and why it exists, from everyday terms to the real name. One small diagram | 150 to 300 words |
| 4 | **When to choose what** | Whether, which kind, and the decision in one picture | 400 to 650 words |
| 5 | **What it costs** | The trade-offs you take on by choosing | 150 to 250 words |
| 6 | **Rough numbers** | Orders of magnitude and the arithmetic that drives the decision | 150 to 250 words |
| 7 | **How it fails** | Failure modes, how to spot each, the usual defence. A real incident if one exists | 300 to 450 words |
| 8 | **Going deeper** | What seniors argue about. May assume more | 250 to 400 words |
| 9 | **Check yourself** | Three questions with answers hidden until opened | Under 200 words |
| 10 | **Read or watch next** | Three to five picks, each with time cost and what you get | Under 150 words |
| 11 | **Sources** | The ledger: every source and how it was accessed | No limit |

Sections 1 to 7 are the page for the reader with basics. Section 8 is for
seniors. A page may leave out section 6 only if the decision has no meaningful
numbers, and must say so.

### Anatomy of a drill

A drill has these fixed headings, in this order. It is 2,400 to 4,200 words.

| # | Section | Job |
|---|---|---|
| 1 | **The brief** | What to design, with the numbers given. At most 100 words |
| 2 | **Before you start** | The decision pages the drill leans on, as links |
| 3 | **Your turn** | The questions to answer on paper before reading on, and how long to spend |
| 4 | **A worked answer** | One reasonable design, step by step: requirements, estimates, the design, each choice linked to its decision page |
| 5 | **Where designs go wrong** | Common mistakes in this exercise, and how the design fails in production |
| 6 | **Going deeper** | What changes at ten times the scale; what seniors would push on |
| 7 | **Check yourself** | Three questions with hidden answers |
| 8 | **Read or watch next** | As on a decision page |
| 9 | **Sources** | The ledger |

A worked answer is one good design, not the only one, and says so.

### Links to other pages

Link to another Loadbearing page with a relative file link, `other-slug.md`
(or `../drills/slug.md`), and only if that file exists. Mention an unwritten
page in words, without a link. `python3 scripts/check-content.py` enforces
this, the anatomy and the budgets; run it before handing a page over.

### Front matter

Every page starts with this block. It is plain YAML so any site generator can
read it.

```yaml
---
title: "Should you add a cache?"
slug: add-a-cache
type: decision            # decision | drill | reference
area: scaling             # an area id from content/topic-map.json
summary: "One sentence for search results and link previews."
minutes: 10
status: draft             # draft | in-review | published
fact_check: pending       # pending | pass | fail, with date
comprehension: pending    # pending | pass | fail, with date
last_reviewed: 2026-12-24
---
```

## The short answer

The most important hundred words on the page. It must contain:

1. **The verdict**, as advice: "Not yet", "Yes, when", "Prefer X unless".
2. **The default**, the option to pick when in doubt.
3. **The flip condition**, what would change the verdict.

It never says "it depends" without saying on what. It uses no term the floor
reader does not know.

## Layered depth

A reader who stops at the end of any section has something true and complete.
Three checks:

- **No forward references in the top half.** Sections 1 to 7 do not depend on
  section 8.
- **Behaviour first, name second.** Describe what happens, then give its name
  in bold. "Many requests miss at once and all go to the database. This is a
  **cache stampede**."
- **One new term per sentence, explained where it appears.** If explaining it
  takes more than a sentence, link to Zero to Prod and state the one fact needed.

## Voice

- **Second person, present tense, plain words.** "You add a cache. Now you have
  two copies of the data."
- **Direct.** Give advice the way a senior colleague would: "Do not cache what
  you can make fast." Say when the industry disagrees, and why.
- **Calm.** No hype, no fear. Failure is described as mechanism, not drama.
- **Short sentences for mechanism, longer for reasoning.**
- **Concrete.** "About 1 ms" beats "fast". "The database gets ten times the
  load" beats "increased pressure".
- **Sentence-case headings.** Fixed section headings as listed; sub-headings
  inside a section state a claim, not a label ("A cache hides a slow database
  until it does not").
- Words to avoid: simply, just, obviously, easy, of course, basically, leverage,
  robust, seamless, blazing. No rhetorical questions in body text. No emoji.
- Spell out every acronym at first use on each page: "TTL (time to live)".

## Numbers

Numbers are where trust is won or lost.

- Every number is one of: **sourced** (with a link in the ledger, the year, and
  the conditions it was measured under), **derived** (arithmetic shown on the
  page from stated inputs), or **illustrative** (a made-up input to show the
  arithmetic, labelled "say" or "suppose").
- No sourced number without its conditions. "Under 1 ms on the same network"
  is a claim; "1 ms" is not.
- Prefer orders of magnitude to false precision.
- If no trustworthy number exists, say so. Do not fill the gap.

## Incidents and examples

- Real incidents only when the organisation itself published the account, or
  an official public inquiry or audit body did (an inquiry board, a government
  auditor). Name whose account it is in the sentence. Link it, give the year,
  and describe the mechanism in our own words. Press reports and third-party
  analyses are not enough.
- A hypothetical is introduced with "Suppose" or "Imagine" and never dressed
  as real.
- Products are named as examples of a choice, never as recommendations.

## Sources and honesty

- Ideas are written in our own words and credited to where they come from.
- No copied text beyond a short quotation in quote marks with attribution: at
  most two per page, under 25 words each.
- No copied figures. Diagrams are original and drawn for this page.
- No chapter-by-chapter summary of a book. A page synthesises across sources.
- The source ledger records, for each source, the access level defined in
  [sources.md](sources.md). A source the writer knows only from memory may
  inform the page but may not be the sole support for a factual claim.
- "Read or watch next" recommends only sources that someone on the project
  accessed at least in part, and says what the reader will get from it.

## Check yourself

Three questions. Each has a short answer inside a collapsed block.

1. A **recall** question: can you restate the short answer?
2. A **what would you do** question: apply the decision to a new situation.
3. A **what went wrong** question: diagnose a failure from its symptoms.

## Format rules (phone first)

- Plain Markdown with YAML front matter. No site-specific components in page
  source, so the content survives a change of site generator.
- Paragraphs of at most four sentences.
- Tables have at most three columns and short cells. Wider comparisons become
  a list of short blocks, one per option.
- Code and pseudocode lines stay under 48 characters so they do not scroll
  sideways.
- Every image has alt text that says what the picture shows, not what it is.
- Diagrams follow [visual-standard.md](visual-standard.md).

## Done means

A page is done when:

1. it follows this anatomy and the budgets;
2. the fact check passes ([workflow.md](workflow.md));
3. the comprehension review passes;
4. the leak scan is clean;
5. `python3 scripts/check-content.py` reports no error for it.
