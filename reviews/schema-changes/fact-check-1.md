# Fact check 1: schema-changes

**Verdict: FAIL**

One claim is `not supported`: the count in "two new, empty tables" (claim 53)
is not in GoCardless's account. Deleting one word clears it. Nothing else
blocks a pass. Thirteen wording fixes are listed; none is a factual error in
the table of changes, the lock levels or the incident figures.

Checked 2026-12-25. Every source in the ledger was downloaded again with one
plain request under the tool's default client name and read as text. The
research notes were used only to find passages.

| Verdict | Count |
|---|---|
| supported | 50 |
| supported with a wording fix | 13 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 11 |
| Total | 75 |

## Fixes, most important first

Each replacement is no longer than the text it replaces. Line breaks in the
page are ignored when matching.

| # | Claim | Replace | With |
|---|---|---|---|
| F1 | 53 | `on two new, empty tables` | `on new, empty tables` |
| F2 | 46 | `Bahrainwala's company used 5 seconds in 2018` | `Bahrainwala's talk advised 5 seconds in 2018` |
| F3 | 64 | `A new element is first delete-only` | `A new index is first delete-only` |
| F4 | 58 | `level, so the statement fails where it would have fallen back to a copy.` | `level. By our reading, the statement then fails instead of copying.` |
| F5 | 4 | `the database locks the whole table while a schema statement runs.` | `a schema statement takes a table-wide lock, weak or strong.` |
| F6 | 18 | the row `Add an index \| Plain build blocks writes; CONCURRENTLY does not \| In place, writes allowed` | `Add an ordinary index \| Blocks writes unless CONCURRENTLY \| In place, writes allowed` (keep the code marks) |
| F7 | 74 | `that two of our sources call the standard reference` | `that two of our sources point readers to` |
| F8 | 39 | `It calls changing every write path the hardest part:` | `It calls changing every write path arguably hardest:` |
| F9 | 41 | `shadow-table tools take longer than` | `such tools often take longer than` |
| F10 | 37 | `the period with both shapes can last months, or years where many applications share a database.` | `the period with both shapes takes months in some organisations, years in others.` |
| F11 | 7 | `make it a rule:` | `say as much:` |
| F12 | 10 | `warn that running code keeps using the old name.` | `warn that code still using the old name breaks.` |
| F13 | 44 | `prints example timings for one table, on a machine it does not describe.` | `prints example timings, for a table and machine it does not describe.` |
| F14 | 45 | `**Lock timeouts in use run from` | `**Lock timeouts cited run from` |
| F15 | 25 | `each step up to 4 is undone by redeploying the previous code,` | `after any step up to 4 the previous code still works,` |
| F16 | close wording | `called the pattern parallel change, also known as expand and contract.` | `named the pattern parallel change, or expand and contract.` |
| F17 | close wording | `since an unused column costs almost nothing.` | `since a column nobody reads is nearly free.` |

Optional, to raise the support for the PostgreSQL lock queue (see "The lock
queue" below): replace `For PostgreSQL our support is GitLab's guide and
Marco Slot of Citus Data.` with `PostgreSQL's manual notes it in passing;
GitLab and Marco Slot explain it.` and add the ledger row given there.

## The five points the writer asked about

### The table of changes

Every cell agrees with the manual of the version named, and each column
names product and version (PostgreSQL 19; MySQL 8.4 with InnoDB).

| Cell | What the manual says | Verdict |
|---|---|---|
| PostgreSQL 19, add a column | ALTER TABLE Notes: with a "non-volatile DEFAULT" the value is kept in the table's metadata; with none, null is used; "In neither case is a rewrite of the table required." | supported. "Constant" is narrower than the manual's "non-volatile", so the cell is true but not the whole condition. No fix needed |
| Since version 11, 2018 | Release notes, dated 2018-10-18: add a column "with a non-null default without doing a table rewrite" | supported |
| PostgreSQL 19, change a type | Notes: "will normally cause the entire table and its indexes to be rewritten", with an exception for types stored alike | supported. "Usually" carries the exception |
| PostgreSQL 19, add an index | CREATE INDEX: a standard build "locks out writes (but not reads)"; the concurrent option takes no lock that prevents inserts, updates or deletes | supported |
| PostgreSQL 19, NOT NULL | SET NOT NULL is ordinarily checked "by scanning the entire table"; the Notes add that this needs no rewrite | supported |
| MySQL 8.4, add a column | Column table: Instant "Yes*"; the usage note lists limits (compressed tables, full-text index, row size, column count) | supported |
| MySQL 8.4, change a type | Column table: Instant No, In Place No, Rebuilds Yes, Permits Concurrent DML No; "only supported with ALGORITHM=COPY" | supported |
| MySQL 8.4, add an index | Index table, secondary index: In Place Yes, Rebuilds No, Permits Concurrent DML Yes. The rows for full-text and spatial indexes say concurrent DML No | wording fix F6: the cell is the secondary-index row only |
| MySQL 8.4, NOT NULL | Column table: In Place "Yes*", Rebuilds "Yes*"; the note says "Rebuilds the table in place" | supported |

### GoCardless and the lock level

The page does this correctly. The manual's level is the stated fact:
PostgreSQL 19 says ADD FOREIGN KEY "requires only a SHARE ROW EXCLUSIVE
lock", and takes the same on the referenced table. That mode conflicts with
the mode writes take and not with the mode a plain read takes, and the
manual's tip says only ACCESS EXCLUSIVE blocks a plain SELECT. So "blocks
writes to both tables but not plain reads" is supported. GoCardless's
"AccessExclusive locks on both" is given as what GoCardless says, and the
page says the account is undated, shows "Last edited Jun 2024", and has
footnotes about 9.4. All three were confirmed on the page as served. The only
fault in this paragraph is the count of tables (F1).

### The lock queue

Worded no more strongly than its sources. GitLab's style guide says later
requests for conflicting locks "would block although they could be executed
concurrently alongside Transaction 1". Slot says PostgreSQL "uses lock queues"
and that a SELECT arriving after a queued ALTER TABLE waits for it. The page
limits the claim to requests "whose lock conflicts with the one the statement
wants", which is the careful form. The picture's shorter "Every later
request" is right for its own example, because a lock that conflicts with a
read conflicts with everything.

It is also in the manual, though not in the pages the ledger lists. The
PostgreSQL 19 page "System Information Functions", in the entry for
`pg_blocking_pids`, says one process blocks another if it holds a conflicting
lock, or if it "is waiting for a lock that would conflict" and is "ahead of
it in the wait queue (soft block)". I read that entry. It is a first-party
statement that a waiting request blocks later ones. If the writer uses it,
the ledger row is: PostgreSQL documentation, System Information Functions
(`https://www.postgresql.org/docs/current/functions-info.html`), version 19,
partial read by the fact checker in round 1: the `pg_blocking_pids` entry
only; used for a waiting lock request blocking later ones. The Explicit
Locking page itself does not state the queue; it says only that a request
waits indefinitely for conflicting locks.

### The six steps

The credit matches. The Strong Migrations README lists six steps, identical
under "changing the type of a column" and "renaming a column": create the new
column, write to both, backfill from old to new, move reads, stop writing the
old, drop the old. The page keeps the order and the count, says so, and
writes each step in its own words around its own columns, with the deploys
made explicit. The split into expand, migrate and contract is not in the
README and is labelled as ours. The three backfill rules are the README's
"three keys" and are credited.

### "Our own reasoning"

The list matches the page. The dropped column is labelled twice, in the
section ("We found no dated incident report of this; the example is our
reasoning") and in the list. Three guides describe the hazard without a dated
incident (GitLab's guide, the PostHog handbook, and the Strong Migrations
README, which says a dropped column "can cause exceptions until your app
reboots"), so the label is honest. Two pieces of reasoning are not in the
list: the consequence drawn from Pulumi's rule (F4 labels it in place) and
the opening explanation that a lock exists so nobody sees a half-changed
table. The second is harmless; add it to the list if there is room.

## Claims

"Where" names the section. Sources are named as in the ledger.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The answer in three parts: small steps, check the database's work, lock timeout with retries | Short answer, summary, self-check 1 | own inference | Labelled in the list. Consistent with every source read | none |
| 2 | In PostgreSQL 19, ALTER TABLE takes the strongest table lock unless a weaker one is noted | In plain words | supported | ALTER TABLE, Description: "An ACCESS EXCLUSIVE lock is acquired unless explicitly noted" | none |
| 3 | That lock blocks even plain reads | In plain words | supported | Explicit Locking: conflicts with all modes; tip on SELECT | none |
| 4 | The database locks the whole table while a schema statement runs | In plain words | supported with a wording fix | True as "takes a table-level lock" in both products. As worded it reads as blocking, and it names no product. MySQL 8.4 says the table "remains available for read and write operations" during an index build | F5 |
| 5 | Editing the description is quick at any size; row work grows with the rows | In plain words | own inference | Labelled. The manual calls the metadata-only add "very fast even on large tables" and says rebuilds "may take a significant amount of time" | none |
| 6 | A rolling deploy runs old and new code on one table, and old code again after a rollback | In plain words | own inference | General reasoning, in line with Sadalage and Fowler and the F1 paper's section 1 | none |
| 7 | Sadalage and Fowler make it a rule that the database stays compatible with every live release | In plain words | supported with a wording fix | They describe one method they found useful that forces the database to be "backwards compatible with all previous application releases that are live". A consequence of a method, not a stated rule | F11 |
| 8 | Old code does not notice a new column that may be empty | Question 1 | supported | Evolutionary Database Design: a nullable column is "a backwards compatible change"; an unused new column "will just go unused" | none |
| 9 | A rename, a split table or a required column is "destructive" in their word | Question 1 | supported | Same article: Make Column Non Nullable, Split Table and Rename Table under destructive changes | none |
| 10 | GitLab and Strong Migrations warn that running code keeps using the old name | Question 1 | supported with a wording fix | GitLab says so in those terms. Strong Migrations says only that renaming a column in use "will cause errors in your application" | F12 |
| 11 | Strong Migrations is a checking tool for Rails | Question 1 | supported | README opening and install steps | none |
| 12 | Table: PostgreSQL 19, add a column | Table | supported | See the table above | none |
| 13 | Table: PostgreSQL 19, change a type | Table | supported | See above | none |
| 14 | Table: PostgreSQL 19, add an index | Table | supported | See above | none |
| 15 | Table: PostgreSQL 19, NOT NULL | Table | supported | See above | none |
| 16 | Table: MySQL 8.4, add a column | Table | supported | See above | none |
| 17 | Table: MySQL 8.4, change a type | Table | supported | See above | none |
| 18 | Table: MySQL 8.4, add an index | Table | supported with a wording fix | True for a secondary index only | F6 |
| 19 | Table: MySQL 8.4, NOT NULL | Table | supported | See above | none |
| 20 | Constant default without a rewrite since version 11, 2018 | Table | supported | Version 11 release notes | none |
| 21 | Sato, on Fowler's site in 2014, named the pattern; two names, three phases | Expand, migrate, contract | supported | Parallel Change, dated 13 May 2014, opening sentence | F16 for wording |
| 22 | The six steps follow Strong Migrations' list; the example is ours | Expand, migrate, contract | supported | README, type change and rename sections | none |
| 23 | Step 1 expands, 2 to 5 migrate, 6 contracts | Expand, migrate, contract | own inference | Labelled. Holds against Sato's definitions | none |
| 24 | Strong Migrations' backfill rules: batch, throttle, outside the schema transaction | Expand, migrate, contract | supported | README, Backfilling data | none |
| 25 | Each step up to 4 is undone by redeploying; stale after 5; step 6 destroys data | Expand, migrate, contract | own inference | Labelled. The reasoning holds, but steps 1 and 3 are not code deploys, so "undone by redeploying" is loose | F15 |
| 26 | Bahrainwala: code using both columns is the rollback plan; drop only well after you are sure | Expand, migrate, contract | supported | Transcript: keep code compatible both ways when a migration is aborted; do not drop until far in the future | none |
| 27 | PostgreSQL 19: build an index with CONCURRENTLY | Background | supported | CREATE INDEX | none |
| 28 | NOT VALID checks new writes only; VALIDATE does not block ordinary reads and writes | Background | supported | ALTER TABLE: the scan is skipped, new rows still checked; validation "acquires only a SHARE UPDATE EXCLUSIVE lock". That mode does not conflict with the modes reads and writes take | none |
| 29 | A validated check lets SET NOT NULL skip its scan | Background, self-check 2 | supported | ALTER TABLE, SET NOT NULL: with a valid CHECK proving no null, "the table scan is skipped" | none |
| 30 | A new type on PostgreSQL 19 goes through steps 1 to 6 | Background | own inference | Labelled; the talk and the README give that route | none |
| 31 | MySQL 8.4: a type change blocks writes for the whole copy | Background | supported | Column table and usage note | none |
| 32 | A shadow-table tool: empty table, chunked copy while applying changes, swap; the swap is the cut-over | Background | supported | gh-ost announcement, the paragraph on how such tools work, and its use of "cut-over" | none |
| 33 | GitLab: add tables and columns before deploying the code that uses them | One statement | supported | Style guide: regular migrations "run before new application code is deployed"; new tables and columns must be regular migrations | none |
| 34 | A statement that cannot get its lock waits and others queue; a lock timeout makes it give up | Always | supported | See claim 50; lock_timeout entry | none |
| 35 | `lock_timeout` is off by default | Always | supported | Client Connection Defaults: zero, the default, disables it | none |
| 36 | The manual advises against setting it for the whole server | Always | supported | Same entry: setting it in the server's configuration file "is not recommended because it would affect all sessions" | none |
| 37 | The period with both shapes lasts months, or years where many applications share a database | Costs | supported with a wording fix | The article ties years to "some other organizations", not to how many applications share | F10 |
| 38 | Stripe, 2017, moved hundreds of millions of records to a new table this way | Costs | supported | Online migrations at scale, 2 February 2017 | none |
| 39 | Stripe calls changing every write path the hardest part; thousands of lines; a few hundred at a time | Costs | supported with a wording fix | "arguably the most challenging part"; the figures are as stated | F8 |
| 40 | The GoCardless quotation | Costs | supported | Exact, in its list of lessons | none |
| 41 | Noach, 2024: shadow-table tools take longer and need about as much extra disk as the table | Costs | supported with a wording fix | He writes that they "can and often will" take longer. The disk point is as stated | F9 |
| 42 | Noach is an author of gh-ost | Costs | supported | He wrote GitHub's 2016 announcement of it | none |
| 43 | gh-ost's documentation rules out tables with triggers or foreign keys | Costs | supported | Requirements and limitations: both "not supported" | none |
| 44 | MySQL 8.4 example timings: 0.07 s, 21.42 s, 1 min 35.54 s with 1,671,168 rows | Rough numbers | supported with a wording fix | Performance and Concurrency. The figures and labels match. The manual does not say the three are from one table | F13 |
| 45 | Lock timeouts in use run from 50 ms to 10 s: Samokhvalov 50 ms, GitLab 100 ms, Strong Migrations 10 s | Rough numbers | supported with a wording fix | All three figures confirmed. They are examples in documents, not measured use | F14 |
| 46 | Bahrainwala's company used 5 seconds in 2018 | Rough numbers | supported with a wording fix | The transcript advises a migration user with a five-second lock timeout. It does not say her company ran with it | F2 |
| 47 | GitLab's helper tries up to 50 times over at most about 40 minutes | Rough numbers | supported | Style guide: "a maximum of 50 times over 40 minutes" | none |
| 48 | GitLab's estimate; 100 million rows in batches of 10,000 every 2 minutes is about 14 days | Rough numbers | supported | Formula confirmed. Arithmetic redone: 10,000 batches, 20,000 minutes, 13.9 days. Inputs labelled as assumed | none |
| 49 | No trustworthy row threshold; time it on a copy | Rough numbers | own inference | Labelled | none |
| 50 | PostgreSQL: later conflicting requests wait behind a waiting schema statement, including reads | How it fails | supported | GitLab style guide; Slot; also the manual, see "The lock queue" | optional |
| 51 | MySQL's 8.4 manual states this queueing | How it fails | supported | A pending exclusive metadata lock "blocks subsequent transactions on the table" | none |
| 52 | GoCardless's account is undated, last edited June 2024, footnotes on 9.4 | How it fails | supported | Page as served | none |
| 53 | It re-created foreign keys on two new, empty tables | How it fails | not supported | The account says "the tables" and gives no count | F1 |
| 54 | A lock on the busy referenced tables, a long read, about 15 seconds, a few hundred milliseconds on a backup | How it fails | supported | Account, incident and analysis paragraphs | none |
| 55 | GoCardless says the strongest lock; the PostgreSQL 19 manual gives a weaker one that blocks writes to both tables, not plain reads | How it fails | supported | See "GoCardless and the lock level" | none |
| 56 | Defence: lock timeout with retries, short transactions | How it fails | supported | GoCardless's lessons; retries are GitLab's | none |
| 57 | Pulumi, 6 October 2023: reviewed foreign-key change, table copy under a long lock, pool exhausted, 74.7% failed for 24 minutes | How it fails | supported | Post-mortem, opening and cause paragraphs | none |
| 58 | Pulumi's rule, "so the statement fails where it would have fallen back to a copy" | How it fails | supported with a wording fix | The rule is Pulumi's. The consequence is not in the post. It holds for MySQL 8.4, whose manual says a lock clause that cannot be met "fails with an error", but the post names no product | F4 |
| 59 | A dropped column still read by old code fails; no dated incident found | How it fails | own inference | Labelled in the section and the list | none |
| 60 | PostHog: rolling back then fails too | How it fails | supported | Handbook, Dropping Columns: a rollback deployment fails because the column is gone | none |
| 61 | GitLab removes a column over three releases | How it fails | supported | Avoiding downtime: ignore, drop, remove the ignore rule | none |
| 62 | Autumn, 15 March 2026: about 10% failed for about 75 minutes; collation, four tables; indexes unused after the second; deadlocks; all connections closed | How it fails | supported | Post-mortem. The body gives 15:00 to 16:15; the subtitle says 15:00 to 16:00. The ledger says the 75 is our subtraction | none |
| 63 | Autumn's rule since: new column, double writes, batched backfill | How it fails | supported | Prevention section. Reading it as the six steps is labelled as ours | none |
| 64 | F1, 2013: a new element is delete-only, then write-only, then backfilled, then readable | Going deeper | supported with a wording fix | The paper gives that chain for required elements such as indexes. Optional elements need only the delete-only state | F3 |
| 65 | The F1 quotation | Going deeper | supported | Abstract, exact | none |
| 66 | The mapping to application code | Going deeper | own inference | Labelled | none |
| 67 | Stripe and Strong Migrations double write in code; GitLab's helpers and pgroll use triggers; pgroll is Xata's | Going deeper | supported | Stripe; README step 2; GitLab type-change section; Farries's post | none |
| 68 | GitLab drops; PostHog recommends leaving the column; Noach on the instant drop | Going deeper | supported | All three confirmed | F17 for wording |
| 69 | MySQL 8.4 presents in-place as online with three limits; Noach: replicas lag about as long as the change took | Going deeper | supported | Limitations page; Noach's list for in-place changes | none |
| 70 | GitHub, 27 November 2021: final rename, read replicas deadlocked and crashed, 2 hours 50 minutes | Going deeper | supported | Availability report | none |
| 71 | Stripe ran both read paths in production and compared | Going deeper | supported | The section on verifying reads | none |
| 72 | Self-check 2: SET NOT NULL scans under its lock; check, validate, then set | Check yourself | supported | Claims 2, 28 and 29 | none |
| 73 | Self-check 3 and the scenarios | Check yourself | own inference | Labelled | none |
| 74 | The Braintree guide "that two of our sources call the standard reference" | Left out | supported with a wording fix | In the ledger's sources, GoCardless calls it "a really good post" and the README lists it as further reading. Neither calls it the standard reference. The research notes lean on a podcast that is not in the ledger | F7 |
| 75 | The text inside the three pictures | Pictures | own inference | Consistent with the page and with claims 1, 6 and 50 | none |

## Wording close to a source

Two runs follow a source's words without quotation marks.

- "also known as expand and contract" is Sato's phrase word for word. Fix F16.
- "an unused column costs almost nothing" is the PostHog handbook's sentence
  with the capital changed. Fix F17.

Looked at and left alone: Stripe's "thousands of lines" and "a few hundred
lines" are figures and need their nouns; the three backfill rules restate a
credited list of three in other words; the MySQL limits are paraphrased. The
two marked quotations (GoCardless, F1) are exact and short.

## Pictures, table, steps, examples and scenarios against the sources

Plainly: none follows a source closely.

- **Pictures.** I read the three SVG files as source text and did not render
  them. The two-versions picture and the decision picture have no counterpart
  in any source text I read. The lock-queue picture has three actors in
  order, as do GoCardless's SQL listing, GitLab's worked example and the
  MySQL manual's three sessions. That is the smallest form of the mechanism,
  and ours uses its own actors (a report on `parcels`) and adds the timeout
  outcome. Figures inside the sources were not seen by me or by the
  researcher, so a likeness to a drawing in Stripe's, GitHub's, Sato's or
  the Fowler article could not be ruled out by eye.
- **Table.** Ours. The MySQL manual's tables run operations against five
  attributes for one product; the Strong Migrations README lists safe type
  changes. No source has a change-by-product layout or these four rows.
- **Numbered steps.** The six steps are Strong Migrations' list in order,
  credited, reworded, on our own columns.
- **Worked examples.** `parcels`, `weight_kg` and `weight_g` appear in no
  source. The sources use `users`, `customer`, `my_notes`, subscriptions and
  a grid of cells.
- **Scenarios.** Self-check 2 applies the manual's recipe to an invented
  table. Self-check 3 and "Old code still uses what you removed" describe a
  hazard that three guides state in general terms; they are not an incident
  with the name removed. The four real incidents are all named and dated or
  marked undated.

## Ledger findings

- Access levels match the research log for every row.
- Nothing on the page rests on a source at `model memory` or `secondary
  summary`. The talk is disclosed as transcript only, in the ledger and in
  the reading list.
- **F1 paper.** The ledger links the landing page on Google's research site.
  That page carries the abstract, including the quoted phrase. The sections
  on intermediate states were read in the PDF on Google's own file host,
  which the log records. The ledger should name the copy that was read.
- **gh-ost and Strong Migrations.** The ledger links the pages on the code
  host; the log read the raw files of the same repositories. Same text.
- **PostgreSQL 11 row.** The release note's words are "non-null default";
  "constant" is the page's simplification.
- **Lock queue.** A manual page not in the ledger states it; see above.
- **Autumn.** The post's subtitle and body differ by 15 minutes; the page
  follows the body and says the total is its own subtraction.
- The PostHog page opens with a note addressed to AI agents. It was treated
  as page text and not acted on.
- I read no source more fully than the log records, except the one
  `pg_blocking_pids` entry.

## Robots files and refusals

Robots files were read for every host before its page was opened.

- No rule against the paths used, for anyone: the PostgreSQL, MySQL, Stripe,
  Fowler, GitLab docs, Postgres.ai, PostHog, Google research, GoCardless and
  Autumn hosts. PlanetScale, Xata and Pulumi carry content signals that say
  yes to training and to input.
- No robots file: Citus Data, the conference site, the raw file host and
  Google's file host.
- The code host names AI clients in a block that disallows certain folders
  (raw, tree, blame, archive, commits and others). Under the folder ruling
  the two paths used, a repository's front page and a file view, are not
  among them, and were read.
- Both GitHub blog links answer with a redirect to a second blog host of the
  same company. That host's robots file has no rule, so the pages were read
  there. The links resolve; the writer may leave them.
- **Refused and not opened:** the Braintree host, Medium-hosted blogs
  (including the Gusto post and the later Braintree guide, which the Strong
  Migrations README links), the VLDB host and Buildkite. Nothing on the page
  rests on any of them. The Braintree guide and the Gusto post appear only
  under "Left out", and the F1 paper was read in Google's own copy.

## Link findings

All 28 distinct external links in the ledger and the reading list answered 200 and
point to what the page says. Stripe's link redirects to a regional copy on
the same host. The three internal links in "Before you read" point to files
that exist.

## What I could not check

- Figures and charts in the sources, and the rendered look of our pictures.
- The reading times, which the page labels as estimates.
- Which database Pulumi runs, which PostgreSQL version GoCardless ran, and
  when the foreign-key lock level changed. The page lists all three as
  unverified.
- Parts of long sources outside the passages named in the ledger.
