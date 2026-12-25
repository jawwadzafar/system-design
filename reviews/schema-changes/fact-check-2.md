# Fact check 2: schema-changes

**Verdict: FAIL**

Round 1's fixes are all applied as worded. The failure is in text added
after round 1. Two new statements are `not supported`, and one new piece of
our own reasoning does not hold:

- The page says twice that what we read does not say whether writes continue
  while MySQL 8.4 makes a column required. The manual's summary table, which
  the ledger lists as read, says they do (B1).
- The page credits GitLab and Strong Migrations with saying that Rails may
  name every column in its queries. Neither says so. The source that says it
  is the PostHog handbook, and it says it of Django (B2).
- "The queue forms either way" is wrong for the incident it is attached to.
  At the lock level the PostgreSQL 19 manual gives, a long plain read does
  not block the statement at all (B3).

Each is cleared by a replacement no longer than the text it replaces. Four
wording fixes and two ledger fixes follow.

Checked 2026-12-25 by a fresh checker. Scope: what
`changes-after-round-1.diff` changed, the ledger, and the "Our own reasoning"
list. The diff covers this page and one picture file,
`two-questions-one-rule.svg`, and nothing else. Sources were downloaded again
with one plain request each under the tool's default client name. The
research notes were used only to find passages.

| Verdict | Count |
|---|---|
| supported | 37 |
| supported with a wording fix | 4 |
| not supported | 2 |
| could not verify | 0 |
| own inference, holds and is labelled | 8 |
| own inference, does not hold | 1 |
| Total | 52 |

## Fixes, most important first

Line breaks in the page are ignored when matching. Every replacement is no
longer than what it replaces.

| # | Claim | Replace | With |
|---|---|---|---|
| B1a | 22 | `For the last MySQL cell, what we read does not say whether writes continue.` | `For the last MySQL cell, the manual's table says writes continue.` |
| B1b | 22 | In "Left out": `Whether writes continue while MySQL 8.4 rebuilds a table in place to require a value. A GitLab estimate` | `A GitLab estimate` |
| B2 | 41, 42 | `because Rails, by GitLab and Strong Migrations, may name every column in its queries and cache the list at start-up.` | `because Rails, by GitLab and Strong Migrations, caches a table's columns; GitLab: from start-up, used or not.` |
| B3a | 35 | `Our reading: the queue forms either way; the level decides whether plain reads pile up or only writes.` | `Our reading: at that level a long read would not block it; a long write would, and writes queue.` |
| B3b | 35 | In the reasoning list: `that the queue forms at either lock level and the level decides what piles up.` | `that at the weaker level a long write, not a read, starts the queue.` |
| W1 | 21 | `works inside the engine, usually allowing reads and writes.` | `avoids a table copy, usually allowing reads and writes.` |
| W2 | 43 | `left the tables disagreeing, and the main query stopped using indexes.` | `slowed the main query after two tables, "due to missing indexes".` |
| W3 | 45 | `Autumn now uses the six steps:` | `Autumn pledges the six steps:` |
| L1 | ledger | GitLab batched row: `; spreading a large copy over time` | `; why batches are throttled` |
| L2 | ledger | GitLab downtime row: `dropping and renaming columns, constraints, the opening of type changes, data migrations` | `dropping, renaming, constraints, type changes (opening), large tables, data migrations` |
| L3 | ledger | MySQL Operations row: `The MySQL column of the table; the instant and in-place methods` | `The MySQL column of the table; which changes run in place` |

If W1 is taken, the ledger needs one more row, because the definition of the
in-place method is on a manual page the ledger does not list: MySQL 8.4
Reference Manual, ALTER TABLE Statement
(`https://dev.mysql.com/doc/refman/8.4/en/alter-table.html`), partial read by
the fact checker in round 2: the three definitions under the ALGORITHM clause
only; used for what "in place" means. The definition of "instant" is on the
Performance and Concurrency page, already listed as read in full; add `what
"instant" means` to that row's uses if there is room.

## The points the writer asked about

### New sourced sentences

1. **GitLab and the required rule.** Supported. The downtime guide says
   adding the constraint "requires that any application changes are deployed
   first", and so belongs after the deploy. "Once deployed code always
   supplies it" is a fair gloss of "application changes".
2. **MySQL: instant and in place.** Instant is supported: the Performance
   page says such operations "only modify metadata in the data dictionary".
   In place needs W1. No page I read says the method works inside the engine.
   The manual's definition, on the ALTER TABLE page, is that such operations
   "avoid copying table data but may rebuild the table in place", and that
   "Typically, concurrent DML is supported". "Usually allowing reads and
   writes" matches the second half.
3. **Throttle, and the backfill in the schema's transaction.** Supported.
   The README's example sleeps inside the batch loop with the comment
   "throttle", and says a backfill in the transaction that alters the table
   "keeps the table locked for the duration of the backfill".
4. **A long run of updates strains the database.** Supported. GitLab's
   downtime guide says its column helpers on large tables put "a lot of
   pressure on the database" by updating many rows in sequence, and that
   background migrations spread the load. The batched-migrations page adds
   that these jobs are "update heavy" and that throttling exists because of
   past incidents. The sentence is in the section on large tables, which the
   ledger's list of sections omits (L2). The phrase the ledger attaches to
   the batched page is in fact from the downtime guide (L1).
5. **MySQL 8.4 and the lock level; Pulumi and the product.** Both supported.
   The manual: if the lock clause asks for less than the operation permits,
   "the statement fails with an error". Pulumi's post names no database
   product anywhere; it speaks of "ALGORITHM and LOCK constraints" and of
   doing the change "in place" only.
6. **Rails and the column list.** Not supported as attributed; see B2.
   GitLab says ActiveRecord caches the table's schema "when it boots even if
   the columns are not referenced". Strong Migrations says Active Record
   caches columns "at runtime" and that a drop can cause exceptions "until
   your app reboots". So both say cache; only GitLab says start-up; neither
   says Rails names every column in its queries. The PostHog handbook says
   that of Django, and the research note records it that way ("for Rails"
   and "for Django" separately). The page's attribution is wider than the
   sources.
7. **Autumn's tables "disagreeing".** Wording fix W2. The post does not say
   the change left the tables disagreeing. The mismatch between parent and
   child tables existed before the change and was the reason for it. What
   the post says of the failure is that after the first two tables the main
   query slowed "due to missing indexes". The page's phrase is a plausible
   reading of a half-finished alignment, but it is ours, it is unlabelled,
   and it suggests the change created the mismatch.

### New reasoning said to be ours

| Reasoning | Holds | Labelled |
|---|---|---|
| A column made required breaks only code that leaves the value empty, and then falls under question 2 | Yes | In place ("our reading") and in the list |
| No background form was read for a change of type, so the six steps apply again | Yes. The PostgreSQL 19 ALTER TABLE page offers none for a type change in the parts read | In the list, twice |
| After step 5 the code of step 4 still works and nothing older does unless the old column is copied back | Yes. Step 4's code reads the new column. Older code reads the old one, which is stale for rows written since | "By our reasoning" in place, and in the list |
| In GoCardless's incident the queue forms at either lock level | **No.** See below | Labelled, but wrong |

The PostgreSQL 19 manual gives ADD FOREIGN KEY a SHARE ROW EXCLUSIVE lock on
both tables. The Explicit Locking page lists what that mode conflicts with,
and the mode a plain SELECT takes is not on the list; its tip says only the
strongest lock blocks a plain SELECT. The page's own account of the incident
has "a long read" in the way. At the version 19 level that read does not
conflict, so the statement does not wait and no queue forms. A queue forms
at that level only behind something that does conflict, such as a long
transaction that has written to the table, and then only writes wait. The
second half of the page's sentence (the level decides what piles up) is
right; the first half is not. B3a and B3b.

### Do the short answer, table, picture, alt text, caption and self-checks agree?

They give the same instruction. Two loose ends, neither a contradiction:

- **A column made required.** Question 1's text, the table ("Scans every
  row"), the background recipe and self-check 2 agree: once code supplies
  the value it is a question 2 change, done with a check added as not valid,
  validated, then set. The picture's first box lists a rename, a drop and a
  changed meaning, and leaves required out, which fits.
- **A change of type.** The table, the background section, the caption and
  self-check 1 agree on PostgreSQL: no background form, so the six steps.
  The short answer and the summary stop at "a form that works in the
  background" and do not mention the fall-back; they are unchanged text and
  not wrong, only shorter. The picture and its alt text file "copy rows in
  batches: the six steps" under "Do it in the background", while the caption
  and self-check 1 treat the six steps as what you do "failing that". The
  reader ends in the same place.
- The picture's background box does not show the MySQL route (a shadow-table
  tool), which the body gives for a type change on MySQL 8.4. An omission in
  a small picture, not a conflict.

The picture is our own design. I read the SVG as text; it has two question
boxes, three outcome boxes and one rule. No source text I read has a
two-question sort of schema changes. Figures inside the sources were not
seen, as in round 1. The list of our own reasoning names the picture.

### The two stated limits

- **Whether writes continue during the MySQL change.** The page states this
  limit plainly, in two places, and the limit is false. Table 17.17 of the
  Operations page, row "Making a column NOT NULL", reads: Instant No, In
  Place Yes*, Rebuilds Table Yes*, Permits Concurrent DML Yes, Only Modifies
  Metadata No. The usage note's example runs it with the lock clause that
  permits reads and writes. The ledger says the summary tables were read, so
  "what we read does not say" cannot stand. B1a and B1b. The cell itself,
  "In place, but rebuilds the table", is correct.
- **Whether the six steps were checked for MySQL.** The page does not state
  this limit anywhere. It says only that the six steps follow Strong
  Migrations' list, and the ledger says the list is given there for a type
  change or a rename. The README gives that list in a section that speaks of
  PostgreSQL, MySQL and MariaDB together, so the page claims nothing beyond
  its source. If the writer meant to state a limit, it is missing; none is
  needed for what the page says.

### What was cut

- The PostgreSQL 11 note and ledger row: gone, with no reference left. "When
  the foreign-key lock level changed" under "Left out" is a different matter
  and stands.
- Stripe's comparison of reads: gone from the body and from the ledger row.
  The reading list still says the post has "the checks most guides skip",
  which describes the post and needs no body sentence.
- Bahrainwala's sentence and reading pick: gone. The ledger row now lists
  the 5 second timeout (still in "Rough numbers") and the six-step route for
  a type change (still in the reasoning list). The transcript supports both:
  a migration user with a lock timeout "of five seconds", and for a type
  change a new column, writes to both, a backfill.
- The "last edit" detail: now in the GoCardless ledger row, confirmed on the
  page as served.
- No ledger row lists a use that is gone. One lists a use under the wrong
  page (L1).

**The author without an introduction.** Marco Slot is now a bare name in
"GitLab and Marco Slot explain it". The attribution is not unclear: one
ledger row carries his name, employer, title and year. A reader of the body
alone does not learn who he is. Jumana Bahrainwala is likewise named only
with "talk" and a year, and the ledger row identifies her. Neither needs a
fix to pass. Swapping `Marco Slot` for `Citus Data` would name the publisher
at the same length, if the writer prefers.

### Close wording

No new run of words follows a source closely without quotation marks. The
nearest are "takes months in some organisations, years in others" (round 1's
own wording for F10, restructured from the article) and "the table stays
locked until the backfill ends" (the README's point in other words). Both
are paraphrase. F16 and F17 removed the two runs found in round 1. The two
marked quotations are unchanged and exact. W2 introduces a three-word marked
quotation, which is exact.

## Round 1's fixes, one by one

| Fix | Applied as worded |
|---|---|
| F1 `on new, empty tables` | Yes |
| F2 `Bahrainwala's talk advised 5 seconds in 2018` | Yes, now with her first name |
| F3 `A new index is first delete-only` | Yes. The paper defines both intermediate states for indexes |
| F4 `By our reading, the statement then fails instead of copying.` | Yes, and added to the list |
| F5 `a schema statement takes a table-wide lock, weak or strong.` | Yes |
| F6 the index row | Yes, code marks kept |
| F7 `point readers to` | Yes |
| F8 `arguably hardest` | Yes; the ledger row follows |
| F9 `such tools often take longer than` | Yes |
| F10 `takes months in some organisations, years in others.` | Yes |
| F11 `say as much:` | Yes |
| F12 `warn that code still using the old name breaks.` | Yes |
| F13 `prints example timings, for a table and machine it does not describe.` | Yes |
| F14 `**Lock timeouts cited run from` | Yes |
| F15 `after any step up to 4 the previous code still works,` | Yes |
| F16 `named the pattern parallel change, or expand and contract.` | Yes |
| F17 `since a column nobody reads is nearly free.` | Yes |
| Optional sentence on the lock queue | Yes, with the ledger row as given |
| Ledger note: name the copy of the F1 paper that was read | Yes; the link to the PDF resolves |
| Ledger note: the opening explanation of the lock added to the list | Yes |

## Claims

Only changed or added text. "Where" names the section.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A schema statement takes a table-wide lock, weak or strong | In plain words | supported | Round 1, F5 | none |
| 2 | Sadalage and Fowler "say as much" | In plain words | supported | Round 1, F11 | none |
| 3 | A rename or a column made required is "destructive" | Question 1 | supported | Evolutionary Database Design names making a column non-nullable as a destructive change | none |
| 4 | Required breaks only code that leaves the value empty | Question 1 | own inference | Holds; labelled in place and in the list | none |
| 5 | GitLab adds the rule once deployed code always supplies it | Question 1 | supported | Downtime guide, Changing column constraints | none |
| 6 | Then question 2 applies | Question 1 | own inference | Holds; in the list | none |
| 7 | GitLab and Strong Migrations: code still using the old name breaks | Question 1 | supported | Round 1, F12 | none |
| 8 | MySQL's manual names a method per change | Question 2 | supported | Operations page, tables with Instant and In Place columns | none |
| 9 | Instant edits the description only | Question 2 | supported | Performance page: "only modify metadata" | none |
| 21 | In place works inside the engine, usually allowing reads and writes | Question 2 | supported with a wording fix | ALTER TABLE page, ALGORITHM definitions. "Inside the engine" is not the manual's account | W1 |
| 10 | Table: PostgreSQL add a column, without the version 11 note | Table | supported | ALTER TABLE Notes | none |
| 11 | Table: add an ordinary index, both cells | Table | supported | Round 1, F6 | none |
| 22 | What we read does not say whether writes continue for the MySQL required cell | Table note; Left out | not supported | Operations page, Table 17.17: Permits Concurrent DML is Yes for that row | B1a, B1b |
| 12 | Sato named the pattern parallel change, or expand and contract | Expand | supported | Round 1, F16 | none |
| 13 | To throttle is to pause between batches | Expand | supported | README, Backfilling data: the example sleeps in the loop | none |
| 14 | Inside the schema's transaction the table stays locked until the backfill ends | Expand | supported | README, same section | none |
| 15 | GitLab's reason: a long run of updates strains the database | Expand | supported | Downtime guide, large tables; batched page, throttling | L1, L2 |
| 16 | After any step up to 4 the previous code still works | Expand | own inference | Holds; labelled | none |
| 17 | After step 5, step 4's code works and nothing older does unless the column is copied back | Expand | own inference | Holds; labelled | none |
| 18 | A rule such as a not-empty check, added as not valid then validated | Background | supported | ALTER TABLE, NOT VALID and VALIDATE CONSTRAINT | none |
| 19 | For a new type we read of no such form, so the six steps again | Background | own inference | Holds for the parts of the manual read; in the list | none |
| 20 | MySQL 8.4: when the database's own copy would block writes, as for a type change, use a shadow-table tool; the swap is the cut-over | Background | supported | Operations page, type-change row; gh-ost announcement | none |
| 23 | GitLab: add new tables and columns before deploying the code that uses them | One statement | supported | Style guide: both must be regular migrations, which run before the new code | none |
| 24 | While a statement waits, others queue; a lock timeout makes it give up; retry after a pause | Always | supported | Claims 31 and 32; `lock_timeout` entry | none |
| 25 | `lock_timeout` off by default; the manual advises against a server-wide setting | Always | supported | Round 1, claims 35 and 36 | none |
| 26 | Alt text, picture text and caption: the six steps named on both branches | Picture | own inference | Consistent with the body; the picture is ours and listed | none |
| 27 | Months in some organisations, years in others | Costs | supported | Round 1, F10 | none |
| 28 | Stripe calls changing every write path arguably hardest | Costs | supported | Round 1, F8 | none |
| 29 | The GoCardless quotation, without "after the incident below" | Costs | supported | Exact, in its lessons | none |
| 30 | Such tools often take longer | Costs | supported | Round 1, F9 | none |
| 46 | Example timings, for a table and machine it does not describe | Rough numbers | supported | Round 1, F13 | none |
| 47 | Lock timeouts cited; Bahrainwala's talk advised 5 seconds | Rough numbers | supported | Transcript: a migration user with a five-second lock timeout | none |
| 48 | GitLab's helper makes up to 50 tries, over at most 40 minutes | Rough numbers | supported | Style guide: "a maximum of 50 times over 40 minutes" | none |
| 31 | PostgreSQL's manual notes the queue in passing | How it fails | supported | System Information Functions, `pg_blocking_pids`: a waiter "ahead of it in the wait queue" blocks | none |
| 32 | GitLab and Marco Slot explain it | How it fails | supported | Round 1, claim 50 | none |
| 33 | GoCardless: new, empty tables; a lock on the busy tables; about 15 seconds; a few hundred milliseconds on a backup; undated; footnotes on 9.4 | How it fails | supported | Account as served | none |
| 34 | The PostgreSQL 19 manual gives a weaker lock, blocking writes to both tables, not plain reads: the fact for version 19 | How it fails | supported | ALTER TABLE, ADD FOREIGN KEY; Explicit Locking | none |
| 35 | The queue forms either way; the level decides what piles up | How it fails; list | own inference, does not hold | Explicit Locking: the weaker mode does not conflict with a plain read's lock | B3a, B3b |
| 36 | Pulumi: the change did not meet the conditions, so the database copied the table under a long lock | How it fails | supported | Post-mortem, cause paragraph | none |
| 37 | By our reading, the statement then fails instead of copying | How it fails | own inference | Holds for MySQL 8.4; labelled in place and in the list | none |
| 38 | MySQL 8.4's manual makes an unmet lock level an error | How it fails | supported | Performance page, the LOCK clause | none |
| 39 | Pulumi names no product | How it fails | supported | Whole post read; none named | none |
| 40 | No dated incident; a dropped column fails old code; PostHog on rollback; GitLab's three releases | How it fails | supported | Handbook, dropping columns; downtime guide | none |
| 41 | By GitLab and Strong Migrations, Rails may name every column in its queries | How it fails | not supported | Neither says it. The PostHog handbook says it of Django | B2 |
| 42 | By GitLab and Strong Migrations, Rails caches the list at start-up | How it fails | supported with a wording fix | GitLab: at boot. Strong Migrations: "at runtime", until a reboot | B2 |
| 43 | Autumn: the change left the tables disagreeing, and the main query stopped using indexes | How it fails | supported with a wording fix | Post: after two tables, performance fell "due to missing indexes"; the mismatch predates the change | W2 |
| 44 | Autumn: 15 March 2026, about 10%, about 75 minutes, PostgreSQL, reverting needed another ALTER TABLE, deadlocks until every application connection was closed | How it fails | supported | Post, summary and timeline | none |
| 45 | Autumn now uses the six steps | How it fails | supported with a wording fix | The post says all future changes "will be done" that way: a promise on the day, not a report of practice | W3 |
| 49 | F1: a new index is first delete-only | Going deeper | supported | Paper, definitions of the two states | none |
| 50 | pgroll is Xata's PostgreSQL tool; PostHog: a column nobody reads is nearly free; Noach weighs the limits more heavily | Going deeper | supported | Round 1, claims 67 to 69 | none |
| 51 | Self-check 1 adds "failing that, the same steps"; self-checks 2 and 3 reworded | Check yourself | own inference | Consistent with the body | none |
| 52 | Braintree's guide, "that two of our sources point readers to" | Left out | supported | Round 1, F7 | none |

## Ledger findings

- **MySQL Operations row.** The row says the summary table for column
  operations was read. That table answers the question the page calls
  unverified (B1). Its new use, "the instant and in-place methods", is only
  half true of this page: the tables say which changes are instant or in
  place, and the meanings are on other pages (L3 and the row under the fixes
  table).
- **GitLab batched-migrations row.** The new use "spreading a large copy
  over time" is the downtime guide's point. What this page gives is the
  reason for throttling (L1).
- **GitLab downtime-guide row.** The strain sentence is in "Changing the
  schema for large tables", which the research log records as read and the
  ledger's list of sections leaves out (L2).
- **Strong Migrations row.** "Rails and a removed column" is accurate and
  stays accurate after B2.
- **System Information Functions row.** Present, worded as round 1 gave it,
  and honest about who read it.
- **F1 row.** Now names the copy read. Both links answer.
- **Bahrainwala row.** Still says transcript only, not watched. The page no
  longer recommends the talk, so nothing implies it was watched.
- **GoCardless row.** Carries the last-edit detail moved from the body.
- **Style-guide row** still says "about 40 minutes" where the body now says
  "at most 40 minutes". Both fit the guide's "over 40 minutes"; align them if
  convenient.
- The reasoning list's entry on the dropped column says "apart from the
  point credited to PostHog". The defence beside it now also credits GitLab
  and Strong Migrations. The entry is about the account, not the defence, so
  it stands.
- Nothing on the page rests on `model memory` or `secondary summary`. The
  names-every-column sentence (B2) rested on a research note that merged two
  frameworks, which is why it must go.
- I read one source more fully than the log records: the three ALGORITHM
  definitions on the MySQL 8.4 ALTER TABLE page.

## Robots files and refusals

Robots files were read first for every host opened in this round: the
PostgreSQL, MySQL, GitLab docs, Fowler, GoCardless, Autumn, Pulumi and
PostHog hosts have no rule against the paths used (Pulumi's content signals
say yes to training and input). The conference site and Google's file host
have no robots file. The code host names AI clients in a block that
disallows certain folders only; the repository front page read here is not
among them. Hosts the notes record as refused were not opened, and nothing
changed in this round rests on them.

## Link findings

The two links added since round 1 resolve and point to what the ledger says:
the PostgreSQL System Information Functions page and the F1 paper's PDF on
Google's file host. The fifteen other source pages opened again in this
round all answered. The link to the talk remains in the ledger and resolves.
No link to the removed PostgreSQL 11 release notes remains.

## What I could not check

- The rendered look of the redrawn picture; I read its source text.
- Figures and charts inside the sources.
- Sources whose passages did not change in this round were not all reopened:
  Stripe, Sato, Noach's two posts, gh-ost's limits, Slot, Samokhvalov, the
  pgroll post and GitHub's report rest on round 1's reading.
- Whether any background form for a change of type exists in parts of the
  PostgreSQL 19 manual outside those read. The page says only that we read
  of none.
