# Writing standard

How every Loadbearing page is written. The writer follows it, and the two
reviewers check against it.

## The one rule

**Answer first, then earn it.** State the decision in the first screen. Spend
the rest of the page giving the reader what they need to trust it, change it
when their situation differs, and notice when it is going wrong.

## The reader and the path

The reader is an experienced engineer who has built and run real systems and
now wants to learn system design properly, from the foundation to the end.
They know how to program, what a client, a server, a request and a database
are, and how to deploy something. They have not studied system design: do not
assume replication, consistency models, queues, any product or any acronym
until the path has taught it.

Loadbearing is one ordered path (see [topic-map.md](topic-map.md)). A page may
assume every page before it on the path and nothing after it. A term taught
earlier is used freely, with a link the first time. A term from a later page
is explained in a sentence where it is used.

## Page formats

Each stage of the path has a format. The format fixes the headings, so a
reader always knows where things are.

| Format | Stage | Purpose | Words |
|---|---|---|---|
| **Foundation** | 1 | Teaches an idea and a way of working: what design is, a method, how to write and draw | 1,700 to 2,600 |
| **Building block** | 2 | Explains how one part works, from first principles | 1,900 to 2,800 |
| **Decision** | 3 and 4 | Settles one design question or strategy | 1,700 to 2,300 |
| **Case study** | 5 | The reader designs a system, then compares with a worked answer | 2,400 to 4,200 |

Word counts are of the prose a reader reads above "Sources": they exclude the
source ledger, code blocks, diagram source, image alt text and link addresses.
Reading time is counted at 200 words a minute. The `minutes` field is the word
count divided by 200, rounded; it is not chosen by the writer.

### What every page has, whatever its format

- **A first section you can stop at**, of at most 100 words: the answer, the
  idea or the brief.
- **Check yourself**: three questions with hidden answers, which test use of
  the page and not recall.
- **`learned`** in the front matter: exactly three things the reader can now
  do, each starting with a verb and at most 22 words. The site shows them at
  the end of the page as "What you can do now". Each must be testable by one
  of the self-check questions or by doing it on paper. This is how a reader
  knows what they learned.
- **What comes next** is not written on the page. The site adds the next step
  on the path from `content/topic-map.json`, and names any step in between
  that is not written yet. "Read or watch next" is for outside sources only.
- **Sources**: the ledger, as below.
- Exactly three `<details>` blocks in "Check yourself" (the answers). Only a
  case study hides text anywhere else.

### Anatomy of a foundation page

| # | Section | Job | Budget |
|---|---|---|---|
| 1 | **The short version** | The idea in a few sentences | At most 100 words |
| 2 | **Why this matters** | What goes wrong without it, with a real case if one is sourced | 150 to 350 words |
| 3 | **The idea** | The concept, built up from what the reader already does as an engineer. One picture | 300 to 600 words |
| 4 | **How to do it** | The method as steps a reader can follow tomorrow, with the artefact it produces | 400 to 700 words |
| 5 | **A worked example** | One small system carried through the steps, with real numbers | 300 to 600 words |
| 6 | **Where it goes wrong** | The usual mistakes, and how to notice each | 150 to 350 words |
| 7 | **Check yourself** | Three questions | Under 200 words |
| 8 | **Read or watch next** | Three to five outside picks | Under 150 words |
| 9 | **Sources** | The ledger | No limit |

The new foundation pages (steps 1, 6, 7 and 8) share one running example,
introduced on page one: **a parcel tracker**, the service that lets a
courier's customers see where their parcel is. The reader sees the same
system framed, designed, written down and drawn. Steps 2 to 5 were written
earlier and use their sources' examples.

### Anatomy of a building block page

| # | Section | Job | Budget |
|---|---|---|---|
| 1 | **The short version** | What the part is and the one property to remember | At most 100 words |
| 2 | **Before you read** | Up to three earlier steps, each with the one fact needed | Under 60 words |
| 3 | **In plain words** | What it is and the problem it exists to solve. One small picture | 150 to 300 words |
| 4 | **How it works** | The mechanism from first principles, step by step, with pictures. Why it behaves as it does | 600 to 1,000 words |
| 5 | **What it costs** | What you give up by using it | 150 to 250 words |
| 6 | **Rough numbers** | Orders of magnitude, each sourced and dated, and what they imply | 150 to 250 words |
| 7 | **How it fails** | Failure modes and how each shows itself. A real incident if one is sourced | 250 to 450 words |
| 8 | **Going deeper** | The subtleties and the open arguments | 200 to 400 words |
| 9 | **Check yourself** | Three questions | Under 200 words |
| 10 | **Read or watch next** | Three to five outside picks | Under 150 words |
| 11 | **Sources** | The ledger | No limit |

A building block page explains; it does not decide. Where a choice appears, it
names the later decision page in words and moves on.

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

"Before you read" names earlier steps on the path. Section 8 may go further
than the path has reached. A page may leave out section 6 only if the decision has no meaningful
numbers, and must say so.

### Anatomy of a case study

A case study (also called a drill) has these fixed headings, in this order.

| # | Section | Job |
|---|---|---|
| 1 | **The brief** | What to design, with the numbers given. At most 100 words |
| 2 | **Before you start** | The earlier steps the case leans on, as links |
| 3 | **Your turn** | The questions to answer on paper before reading on, and how long to spend |
| 4 | **A worked answer** | One reasonable design, step by step: requirements, estimates, the design, each choice linked to its decision page |
| 5 | **Where designs go wrong** | Common mistakes in this exercise, and how the design fails in production |
| 6 | **Going deeper** | What changes at ten times the scale; what seniors would push on |
| 7 | **Check yourself** | Three questions with hidden answers |
| 8 | **Read or watch next** | As on a decision page |
| 9 | **Sources** | The ledger |

A worked answer is one good design, not the only one, and says so.

**The reader attempts first.** Each step of "A worked answer" is a `###`
heading, one line saying what to decide before opening it, then a `<details>`
block holding that step. Headings, prompts and summary lines name the
question, never the answer, and nothing else visible before the blocks (a
mistakes list, say) may give it away. Every number a prompt needs is visible. The answer
compares at least two other real designs and says why they lose here, and every
derived number can be recomputed from inputs on the page.

### Links to other pages

Pages live in `content/foundations`, `content/blocks`, `content/decisions`
and `content/cases`, by format. Link to a page in the same folder as
`other-slug.md` and to one in another folder as `../blocks/slug.md`, and only
if that file exists. Mention an unwritten
page in words, without a link. `python3 scripts/check-content.py` enforces
this, the anatomy and the budgets; run it before handing a page over.

### Front matter

Every page starts with this block. It is plain YAML so any site generator can
read it.

```yaml
---
title: "Should you add a cache?"
slug: add-a-cache
type: decision            # foundation | building-block | decision | case-study
stage: decisions          # the stage id from content/topic-map.json
learned:                  # exactly three, each starts with a verb
  - "Say when a cache is worth adding, and what to try first."
  - "Write cache-aside with an expiry on every entry."
  - "Work out the load on the database if the cache empties."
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

## Book 0

Book 0, "Start here", follows these rules **instead of** everything above,
except "Sources and honesty", "Numbers" and the leak rules. The outline is
`content/books.json`; see [books.md](books.md). Rules as of 2026-12-27.

**The reader** built an app, often with AI. It works and they cannot explain
it. They know no technical terms. They want to be taught, not talked down to.

**Model for voice and structure:** the first chapter of ByteByteGo's system
design course, "Scale from zero to millions of users": plain, direct, built
around a diagram that grows. Use our own words and our own drawings. Never copy
its text or figures.

- The pages of a part are one walk through one setup. Part A is a single server:
  page 1 shows all of it with the numbered request flow, later pages each open
  up one component.
- Start with the topic and a picture. At most 60 words before the picture. No
  story opening, no scene, no "imagine". A small example app (a bakery's order
  app) is an example only.
- Use the real engineering term from its first mention, with one short plain
  line beside it. Never use a term that has not been explained on this page or
  an earlier one.
- Show small real examples: an address, a record, a request, a reply, a table,
  a query. Code lines at most 48 characters.
- Numbered steps that follow one request.
- Headings are named after components. Short, direct sentences.
- The last section before "Try it" starts "The limit": the problem this leaves,
  which the next page solves. Page 6 lists the limits of one server.
- 300 to 600 words above "Sources". `minutes` is words / 150, rounded.
- One picture per page, `content/assets/start/picture-<page number>.svg`, drawn
  by `scripts/start-pictures.py`; edit the script, not the SVG. Blue outlines
  mark what the page is about; numbered circles match the order of the steps.
- "Try it on your app" is optional and brief: at most 90 words. "Go deeper"
  links one step as "Book 1, step N: title". Then "Sources".
- Sources appear only at the bottom, with the same three-column ledger; at
  least two read in full or in part.
- No report voice, no company outage stories, no `learned` outcomes, no "Check
  yourself", no hidden blocks. The "Can I skip this book?" questions live in
  `content/books.json`.

**Done** means: `python3 scripts/check-content.py` is clean, a fact check
passes, and a read by `.claude/agents/start-reader.md` passes. No staff review.
