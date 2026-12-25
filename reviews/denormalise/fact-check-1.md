# Fact-check 1: `denormalise` (step 22, "Should you copy data to make reads fast?")

**Verdict: FAIL**

Date: 2026-12-25. Page checked: `content/decisions/denormalise.md` and its three
pictures in `content/assets/denormalise/`.

Two things block a pass, and both are small to fix:

1. The "Our own reasoning" list claims the third self-check scenario as ours.
   It is the inbox-and-unread-count example from Kleppmann's 2015 talk (claim 54).
2. The list "From freshest to oldest" puts a trigger below "in the same
   transaction". PostgreSQL, the only product the bullet cites, runs a trigger
   inside the writing transaction, so the ordering misleads on exactly the
   point a reader asked about (claim 11).

Every number on the page was found in its source. The 5.8 arithmetic is right,
and the note that the paper's "8×" disagrees with its megabytes is right.

Counts by verdict (63 claims): supported 41; supported with a wording fix 12;
not supported 1; could not verify 0; own inference that holds 8; own inference
that does not hold 1.

## How sources were read

Every cited page and the Noria PDF were downloaded again with one plain
request each, under the default client name, and read as raw text (HTML
through a text browser, the PDF through a text extractor). No summarising tool
was used. The robots file of each host was read first; none refuses the paths
used. Four source pictures were opened to compare with ours: Kleppmann's two
"update of denormalised data" drawings and Atwood's first schema picture.
One page outside the ledger was read: PostgreSQL's "Overview of Trigger
Behavior", for the trigger question.

## Claims

Location names the page section. "Fix" is exact wording, never longer than
what it replaces. Fixes are collected again under "Fixes" below.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Kleppmann is "an author on data systems" | In plain words | supported | His own site lists his book on data-intensive applications; the 2015 transcript mentions the book too. Not in the notes, but true | none |
| 2 | 2014 talk: no repetition favours writing, copies favour reading | In plain words | supported | 2014 transcript, under "Reason 1: Better data" | none |
| 3 | Atwood, co-founder of Stack Overflow, 2008 | Whether | supported | Post dated 14 July 2008; author line says co-founder | none |
| 4 | Both designs perform about the same until many millions of rows, given tuned queries | Whether | supported | Post: "until you have millions and millions of rows"; the tuned-queries proviso follows it | none |
| 5 | Post measures nothing; advice is to measure and denormalise in part | Whether | supported | No measurement in the post; "do measure performance"; partial denormalising where it makes sense | none |
| 6 | MongoDB: a rarely updated copy costs less than a join on every read | Whether | supported | "Handle Duplicate Data", the factors list | none |
| 7 | Materialised view: stored result of a query; the query is kept and can be run again | Which form | supported | PostgreSQL "Materialized Views", opening paragraphs | none |
| 8 | Embedded record: child records inside the parent, read and written together | Which form | supported | MongoDB "Embedded Data Models": one read operation, one atomic write | none |
| 9 | The table of forms, "Fits when", extra column as default | Which form | own inference, holds | Labelled in the list under Sources | none |
| 10 | A trigger is code the database runs when a table changes; PostgreSQL's manual shows one maintaining a summary table | Who keeps the copy current | supported | "Trigger Functions", the summary-table example and its introduction | see 11 |
| 11 | "From freshest to oldest", with the trigger second | Who keeps the copy current | own inference, does not hold | PostgreSQL "Overview of Trigger Behavior": "a trigger is executed as part of the same transaction as the statement that triggered it". A trigger copy is as fresh as an in-transaction copy, and an error in either undoes both | F1, F2 |
| 12 | Refresh replaces the whole stored result; the manual's example runs nightly | Who keeps the copy current | supported | REFRESH page: "completely replaces the contents"; "Materialized Views": a job "could be scheduled" each night | none |
| 13 | GitLab is "a code hosting service" | Who keeps the copy current | supported | Not stated on the cited case study. GitLab's own documentation on repositories says you store your code there. Fair as a short introducer, though GitLab does more | none |
| 14 | On read: up to 1.2 seconds for groups with more than 15,000 projects | Who keeps the copy current | supported | Case study, "Problem": "over 15k projects" | none |
| 15 | Updating in the write rejected: that transaction already among those taking most total time | Who keeps the copy current | supported | Case study, "Problem", the paragraph on the callback | none |
| 16 | A job; totals up to 1.5 hours old; accepted because no limit was yet enforced | Who keeps the copy current | supported | Case study, attempt E and its closing paragraph | none |
| 17 | Cassandra's guide makes the same point about an invoice and its prices | A copy that is the truth | supported | "RDBMS Design", section "Denormalization" | none |
| 18 | SQL Server: write performance can fall significantly on a table with many materialised views | What it costs | supported with a wording fix | "Create indexed views": applies to many indexed views "or fewer but complex" ones. The page drops the second condition | F3 |
| 19 | Oracle: update-on-commit may not suit tables many users change at once | What it costs | supported | "Basic Materialized Views", refresh modes. Two notes, no fix needed: the sentence covers the on-statement mode too, and the source calls the delay "slightly longer than usual" | none |
| 20 | 2018 benchmark: most votes went to popular stories; databases with a stored count had writers contending for the same rows | What it costs | supported with a wording fix | Noria 8.2: write contention in MariaDB and a commercial database. "The same rows" is not in the paper, and one of the two kept the count in a maintained view, not a column | F4 |
| 21 | Atwood's phrase "your job now" | What it costs | supported | Post: the phrase is exact, about integrity the database used to enforce | none |
| 22 | MongoDB's and Google's documentation call extra space usually worth it; both sell such databases | What it costs | supported | MongoDB "Handle Duplicate Data"; BigQuery page, "Data denormalization" | none |
| 23 | A month of traffic from two live applications: 88% to 97% of queries were reads | Rough numbers | supported | Noria section 2: one HotCRP site and production Lobsters | none |
| 24 | Lobsters page mix against MariaDB: about 1,000 pages a second with stored counts before 16 cores saturate; 20 without; conditions listed | Rough numbers | supported with a wording fix | Noria 8.1. All four conditions are in the set-up text. The baseline stores "aggregate values like vote counts", so 20 is the rate with none of those values stored, not vote counts alone | F5 |
| 25 | 1,000 ÷ 20 = 50 | Rough numbers | supported | Redone: 50 | none |
| 26 | Storing the results of all the site's queries took 789 MB against 137 MB of tables | Rough numbers | supported with a wording fix | Noria 8.4. The 789 MB is Noria's own in-memory state with every operator keeping full state. The page does not say which system, and the paragraph above is about MariaDB | F6 |
| 27 | 789 ÷ 137 = about 5.8 | Rough numbers | supported | Redone: 5.76 | none |
| 28 | Very short text, "which the authors say understates the tables" | Rough numbers | supported with a wording fix | Noria 8.4: the benchmark "understates its size", where "its" is the Lobsters deployment. The authors do not single out the tables | F7 |
| 29 | No measured cost for one join; PostgreSQL: about ten tables, slow at six or seven | Rough numbers | supported | "Controlling the Planner with Explicit JOIN Clauses" | none |
| 30 | We found no published outage report | How it fails | own inference, holds | A statement about our own search; matches the notes | none |
| 31 | 2015 talk: the mismatch is permanent and does not heal by itself | The second write fails | supported | 2015 transcript, "Stop doing dual writes!": "permanent inconsistency" | none |
| 32 | Apache James, open-source mail server, 2020, counts per mailbox beside the messages in Cassandra | The second write fails | supported | Decision record 23, dated 2020-03-07; context section | none |
| 33 | A failure partway through "left counts wrong, and mail programs showed wrong totals" | The second write fails | supported with a wording fix | The record says failures "will lead to inconsistencies" and that wrong counts "can be reported". It describes what can happen. It does not log an event that did | F8 |
| 34 | Quoted phrase "can go out of sync" | The second write fails | supported | Exact | none |
| 35 | The fix: a task an administrator runs, recount, reset a count that differs | The second write fails | supported | Record, "Decision" | none |
| 36 | Changes arriving during a recount are ignored; running again eventually corrects it | The second write fails | supported | Record, "Consequences". It records one more limit the page omits: entries missing from the per-mailbox message list are not noticed. No fix required | none |
| 37 | A transaction helps only when both writes are in one database | Two writers race | supported | 2015 transcript, after "Wrapping two writes in a transaction" | none |
| 38 | Two clients, same item, two stores, opposite orders, every write succeeded | Two writers race | supported | 2015 transcript, the dual-writes race | none |
| 39 | A plain refresh can block connections trying to read it; an option avoids that but needs a unique index | A refresh blocks readers | supported with a wording fix | REFRESH page, `CONCURRENTLY`. True, but the first half tracks the manual's sentence closely | F9 |
| 40 | Oracle: after a failed automatic refresh "the view is no longer refreshed until someone repairs it by hand" | A refresh blocks readers | supported with a wording fix | Source: no longer refreshed *automatically* until the error is fixed and a refresh is run by hand. The page drops "automatically" and tracks the source's wording | F10 |
| 41 | Rails guide: until the backfill is done, code relying on the count may return wrong results | The copy was never complete | supported with a wording fix | Counter cache section. True; the wording tracks the source's sentence | F11 |
| 42 | MongoDB: an endless list can pass the 16 mebibyte limit; embed a short fixed number, keep the rest apart | An embedded list keeps growing | supported with a wording fix | True. But "Avoid Unbounded Arrays" writes the limit as "16MB"; "16 mebibytes" is on "Embedded Data Models". The ledger credits the wrong page for the unit | F12 |
| 43 | 2014 talk: indexes, caches and views as derived data; who maintains each; views rated between | Going deeper | supported | 2014 transcript, the recap of four aspects: caching "a complete mess", views "so-so" | none |
| 44 | PostgreSQL recomputes the whole view on command; wiki, last edited 2023, says changed-rows-only is not built in | Going deeper | supported | REFRESH page; wiki overview, edited 12 June 2023. The version 19 manual pages for creating and refreshing a view offer no incremental option either | none |
| 45 | Oracle and SQL Server can update a stored view as part of the write, under restrictions | Going deeper | supported | Oracle refresh modes table; SQL Server requirements | none |
| 46 | Cassandra maintains its views itself and marks them experimental | Going deeper | supported | Data-modelling introduction: "experimental as of the 4.0 release" | none |
| 47 | Views fed from a log: same order, remembered position, rebuild from the start | Going deeper | supported | 2015 transcript, "Instead, embrace the log"; 2014 transcript on consuming the log from the beginning | none |
| 48 | Moving the counts into views the research database maintained "raised throughput from 1,000 to 5,000" | Going deeper | supported with a wording fix | Noria 8.1. 1,000 is MariaDB. Noria on the same hand-kept counts already reached 2.3 times that. Moving the counts took Noria from there to 5,000. The page credits one change with the effect of two | F13 |
| 49 | The paper adds that this removes bugs from missed updates; own system and benchmark | Going deeper | supported | Noria 8.1 | none |
| 50 | Atwood: problems often overstated, fixable with scheduled jobs; Kleppmann and James treat drift as expected | Going deeper | supported | Atwood's closing paragraph ("cron jobs") | none |
| 51 | Cassandra: no joins, one table per query; needing to denormalise a relational database "makes one question that choice" | Going deeper | supported with a wording fix | "RDBMS Design". True; "makes one question" is the source's own turn of phrase | F14 |
| 52 | Atwood and MySQL treat a copy as a local adjustment; we side with them | Going deeper | supported | MySQL "Optimizing Data Size", second point under "Normalization"; the siding is labelled ours | none |
| 53 | Self-check answers 1 and 2 | Check yourself | own inference, holds | Consistent with the page | none |
| 54 | "The second and third self-check scenarios" are our own | Sources, own reasoning | not supported | Scenario 3 (an inbox whose stored unread count is wrong, with no error) is the example in Kleppmann's 2015 talk, and close to the Apache James unseen count | F15 |
| 55 | Read-next entries: titles, links, "5 min read", sections named | Read or watch next | supported | Atwood's page states the reading time; other times are labelled as estimates | none |
| 56 | The three conditions as a set, each with its source | Sources, own reasoning | own inference, holds | Atwood (measure); DynamoDB and Cassandra guides (known queries); MongoDB (rare change) | none |
| 57 | "Prefer a method the database runs" | Who keeps the copy current | own inference, holds | Labelled; follows from Kleppmann's argument and the Noria result | none |
| 58 | A count on a parent row turns many inserts into updates of one row | What it costs | own inference, holds | Labelled | none |
| 59 | The defences | How it fails | own inference, holds | Labelled | none |
| 60 | The paper's storage multiple does not match its megabytes | Sources, left out | supported | Noria 8.4 says "8×"; 789 ÷ 137 is 5.76. See "Noria memory figures" below | none |
| 61 | The three pictures and their alt text | Pictures | own inference, holds | See "Pictures and examples" below | none |
| 62 | The previous step said a normalised design can answer unplanned questions | Whether | supported | Step 21 says so; DynamoDB "NoSQL design" | none |
| 63 | Lobsters is a news site that stores each story's vote count as a column | Rough numbers | supported | Noria section 1 and 8.2 | none |

## What the writer asked about

**Noria benchmark conditions.** All stated conditions are in the paper's
set-up text: authors of a competing system, 40,000 stories at the real site's
size, a memory-backed disk, and no flush to disk after transactions. Not on
the page, and not required: the benchmark sends database operations directly
with the web framework removed, and MariaDB used a thread pool.

**Noria memory figures.** The arithmetic is right: 789 ÷ 137 = 5.76. The
megabytes are the figures to trust, because two other ratios in the same
paragraph agree with them and not with "8×": 73 MB is given as 53% of the
base tables (73 ÷ 137 = 53%), and 525 MB as 3.8 times them (525 ÷ 137 = 3.8).
The note under Sources is accurate. Two wording fixes remain (F6, F7).

**Oracle and SQL Server.** Both paraphrases are true. SQL Server drops a
condition (F3). Oracle's failed-refresh sentence drops "automatically" and
sits close to the source (F10).

**Triggers and the transaction.** In PostgreSQL a trigger always runs inside
the transaction of the statement that fired it. If either fails, both are
undone. The copy is therefore as fresh as one updated in the same transaction
by application code, and it cannot drift through a failed second write. The
page should say so, naming PostgreSQL, since other products differ (F1, F2).

**Apache James.** The recount limits are reported correctly. The page turns a
described risk into a past event (F8).

**"Our own reasoning" list.** Every item holds except the self-check line
(F15) and the freshest-to-oldest ordering (F1, F2).

**Introducers.** Both are accurate. Neither rests on the cited page: see
claims 1 and 13.

## Wording close to a source

No sentence is copied. These runs follow a source's phrasing without
quotation marks and should be put in our own words:

- "can block connections trying to read it" follows the PostgreSQL manual (F9).
- "is no longer refreshed until" follows Oracle's guide (F10).
- "relying on the count may return wrong results" follows the Rails guide (F11).
- "makes one question that choice" follows Cassandra's guide (F14).

Checked and acceptable: "bugs from missed updates" (a four-word common phrase
for the Noria finding), "running it again eventually corrects it" (James),
and the MongoDB paraphrase in claim 6. The two marked quotations are exact
and short.

## Pictures and examples

- `one-fact-or-a-copy.svg`: our own. No source has this drawing. Atwood's
  pictures are a six-table user schema and a single wide table; the Noria
  paper's figures are architecture diagrams and charts.
- `second-write-fails.svg`: our own drawing. The scenario, a first write that
  succeeds and a second that fails, is Kleppmann's, and the page credits him
  in the next sentence. His picture is a hand-drawn timeline of a client and a
  database with an inbox count. Ours is two numbered steps and a table state
  for a parcel. It does not follow his figure.
- `three-questions.svg`: our own. No source read has a decision flow.
- The parcel tracker, its tables and pseudocode: our own. No source uses
  parcels or scans.
- Self-check 2 (a product rating averaged over reviews): our own. MongoDB's
  worked example also uses products and reviews, but copies recent reviews
  and computes no average. Not a close follow.
- Self-check 3 (inbox showing a wrong unread count): follows Kleppmann's
  example closely. See F15.

## Fixes

Blocking:

- **F1.** Replace `From freshest to oldest:` with `Freshest first:`
- **F2.** Replace
  `PostgreSQL's manual shows one maintaining a summary table. Your application code does not need to know the copy exists.`
  with
  `PostgreSQL runs it in the writing transaction, so the copy is as fresh. Its manual shows one keeping a summary table.`
  Add a ledger row for the PostgreSQL manual page "Overview of Trigger
  Behavior" (`trigger-definition.html` in the current documentation), partial
  read by the fact checker: the paragraph on deferred triggers and the
  transaction.
- **F15.** Replace `- The second and third self-check scenarios.` with
  `- The second self-check scenario.` and, in the ledger row for Kleppmann's
  2015 talk, replace `The failed second write; the mismatch being permanent;`
  with `A failed second write (and self-check 3); permanence;`

Wording:

- **F3.** Replace
  `warns that write performance can fall significantly on a table with many materialised views.`
  with
  `warns that writes can slow significantly on a table with many or complex stored views.`
- **F4.** Replace `had writers contending for the same rows` with
  `suffered contention between writers`
- **F5.** Replace `**What a stored count bought.**` with
  `**What stored totals bought.**` and `With stored counts it served` with
  `With stored totals it served`
- **F6.** Replace
  `Storing the results of all the site's queries took 789 MB, against 137 MB for the tables themselves`
  with
  `In Noria, stored results for all the site's queries took 789 MB, against 137 MB for the tables`
- **F7.** Replace `which the authors say understates the tables.` with
  `which the authors say understates the site.`
- **F8.** Replace
  `A failure partway through the writes left counts wrong, and mail programs showed wrong totals.`
  with
  `A failure partway through the writes leaves counts wrong, and mail programs show wrong totals.`
- **F9.** Replace `can block connections trying to read it` with
  `can make readers of that view wait`
- **F10.** Replace
  `the view is no longer refreshed until someone repairs it by hand`
  with
  `it stops until someone fixes the error and refreshes by hand`
- **F11.** Replace `code relying on the count may return wrong results` with
  `code that reads the count can get wrong answers`
- **F12.** In the ledger, replace
  `Embedding records that are read and written together` with
  `Embedding related records; the 16 mebibyte limit`, and replace
  `The growing list, the 16 mebibyte limit, embedding a fixed number` with
  `The growing list passing the limit; embedding a fixed number`
- **F13.** Replace
  `moving the counts out of application code and into views the research database maintained raised throughput from 1,000 to 5,000 pages a second.`
  with
  `the research database served 2.3 times MariaDB's 1,000 pages a second with the same hand-kept counts, and 5,000 once it maintained them itself.`
- **F14.** Replace `makes one question that choice` with
  `casts doubt on that choice`

## Ledger findings

- Access levels match the research log for every row.
- Nothing on the page rests on model memory or a secondary summary. No talk
  is implied to have been watched; the ledger says so plainly.
- The ledger's "bugs from missed updates", "your job now" and "can go out of
  sync" entries match what the page uses.
- The Cassandra row links one of the three pages it names. The
  "experimental" statement is on the data-modelling introduction, which has
  no link. Add the link or leave as is; it is named in words.
- The unit of the document size limit is credited to the wrong MongoDB page
  (F12).
- The own-reasoning list overclaims one item (F15) and one item of its
  reasoning does not hold (F1, F2).
- Read more fully than the log records, by the fact checker on 2026-12-25:
  the caption of the Noria throughput chart (it states the 5 times and 2.3
  times figures); Kleppmann's two drawings of the failed counter update;
  Atwood's first schema picture. No access level needs to change.

## Link findings

All external links answered and point to what the page says: the Noria PDF,
both Kleppmann transcripts, the Apache James repository (decision record 23
is present under `src/adr/` on the master branch), the GitLab case study,
Atwood's post, four PostgreSQL manual pages and the wiki page, three MongoDB
pages, the DynamoDB page, the Cassandra page, the SQL Server page, the Oracle
chapter, the Rails guide, the BigQuery page (served after a redirect to
Google's documentation host) and the MySQL page. The three internal links
point to existing pages. The three picture files exist.

## What could not be checked

- The Noria paper's charts were seen only as extracted axis labels and
  captions. Every number used is in the prose.
- The issues and merge requests linked from the GitLab case study and the
  discussions linked from the Apache James record were not opened. Nothing
  on the page rests on them.
- Whether triggers in products other than PostgreSQL run inside the writing
  transaction was not checked. F2 names PostgreSQL only for that reason.
- Reading times under "Read or watch next" are the page's own estimates,
  apart from Atwood's, which his page states.
