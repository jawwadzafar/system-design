# Fact-check 2: `denormalise` (step 22, "Should you copy data to make reads fast?")

**Verdict: PASS**

Date: 2026-12-25. Checked: what `changes-after-round-1.diff` changed in
`content/decisions/denormalise.md`, the whole ledger, and the "Our own
reasoning" list. Unchanged text was not checked again.

No claim is unsupported, every link answers, and the ledger is honest. Four
wording fixes are listed. One of them matters: the answer to self-check 3
says a trigger makes "every path" keep the copy. That holds in PostgreSQL,
the only product the page names for triggers. It does not hold everywhere,
and the exception is the very case in the question, a bulk upload (claim 39,
fix W1).

Counts by verdict (46 claims): supported 32; supported with a wording fix 4;
not supported 0; could not verify 0; own inference that holds 10; own
inference that does not hold 0.

## How sources were read

Each source was downloaded again with one plain request under the default
client name and read as raw text (HTML through a text browser, the Noria PDF
through a text extractor). No summarising tool was used. The robots file of
each host was read first; none refuses the paths used. The Apache James
record was read as the raw file from the project's own repository.

Opened for the passage itself: the Noria paper, Kleppmann's 2014 and 2015
transcripts, the Apache James record, the GitLab case study, Atwood's post,
four PostgreSQL manual pages (trigger behaviour, trigger functions,
materialised views, the refresh command), Cassandra's "RDBMS Design" and
data-modelling introduction, SQL Server's indexed views page, Oracle's
chapter, the Rails guide, and two MongoDB pages. The other ledger links
(PostgreSQL wiki, MongoDB "Handle Duplicate Data", DynamoDB, BigQuery, MySQL,
the James repository's front page) were checked only for an answer, since no
text resting on them changed.

Two pages outside the ledger were read for claim 39: PostgreSQL's `COPY`
reference and SQL Server's `BULK INSERT` reference.

## Round 1 fixes, one by one

| Fix | Applied as worded? | Note |
|---|---|---|
| F1 | yes | "Freshest first:" |
| F2 | yes | Both sentences exact. The new ledger row is present, links `trigger-definition.html`, and that page is titled "Overview of Trigger Behavior". Its access level names the fact checker and the paragraph read |
| F3 | yes | |
| F4 | yes | |
| F5 | yes | Both replacements |
| F6 | yes | The page ends the phrase "for the tables", as worded |
| F7 | yes | |
| F8 | yes | The quotation that followed was cut, and the ledger no longer lists it |
| F9 | yes | The unique-index sentence after it was cut |
| F10 | yes | |
| F11 | yes | |
| F12 | yes | Both ledger rows |
| F13 | yes | The ledger row now lists "2.3 times" |
| F14 | yes | |
| F15 | done differently | See "Self-check 3" below. The outcome meets the finding |

## Claims

"Fix" refers to the list under "Fixes".

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "Freshest first", with the trigger second but called "as fresh" | Who keeps the copy current | own inference, holds | The ordering no longer puts a trigger behind the transaction | none |
| 2 | PostgreSQL runs a trigger in the writing transaction | Who keeps the copy current | supported | "Overview of Trigger Behavior": a trigger runs "as part of the same transaction as the statement that triggered it", and an error in either undoes both | none |
| 3 | The manual shows a trigger keeping a summary table | Who keeps the copy current | supported | "Trigger Functions", the summary-table example | none |
| 4 | Scheduled refresh: the whole query runs again, the stored result is replaced, the manual's example is nightly | Who keeps the copy current | supported | Refresh page: "completely replaces the contents"; "Materialized Views": a job scheduled each night | none |
| 5 | A job recomputes only the noted item; the last two methods lag; a refresh redoes everything | Who keeps the copy current | own inference, holds | Labelled in the list. Consistent with claims 4 and 10 | none |
| 6 | Cassandra has no joins; its guide designs one table per query; copies are normal there | First: whether | supported | "RDBMS Design": joins cannot be performed. Introduction: each query is backed by a table. "RDBMS Design": denormalising is called "perfectly normal" | none |
| 7 | Atwood, shortened: tuned queries; measures nothing; advice is to measure | First: whether | supported | Post: "do measure performance". Nothing new is claimed by the shortening | none |
| 8 | GitLab: a stored total of storage per group of projects; up to 1.2 seconds on read for groups with more than 15,000 projects | Who keeps the copy current | supported | Case study, "Problem" | none |
| 9 | Updating inside the write was rejected; that transaction already among those taking most total time | Who keeps the copy current | supported | Case study, "Problem" | none |
| 10 | "the write records which group changed, and the job recomputes that group's total" | Who keeps the copy current | supported with a wording fix | Attempt E: a row naming the top-level group is added to a schedule table, and a worker then updates that group's totals. But the source says the row is added "in a different transaction" and by a job, to keep the write short. The write itself records nothing | W2 |
| 11 | Totals can be 1.5 hours old; accepted because storage limits were not yet enforced | Who keeps the copy current | supported | Attempt E, closing paragraph: "up to 1.5 hours after the change" | none |
| 12 | The recommendation: in the writing transaction, by a trigger where one runs there, lag only when the write cannot afford it, write down the oldest value | Who keeps the copy current | own inference, holds | Labelled as ours, with what it is inferred from. Conditioned on the product, as it should be | none |
| 13 | A trigger inside the transaction counts as "Same transaction" | The decision in one picture | own inference, holds | Follows from claim 2. The picture has a box with that label | none |
| 14 | Cassandra's guide says the same of an invoice and its prices | A copy that is the truth | supported | "RDBMS Design", second reason under "Denormalization" | none |
| 15 | SQL Server: writes can slow significantly on a table with many or complex stored views | What it costs | supported | "Create indexed views": many indexed views "or fewer but complex" ones | none |
| 16 | "As the transactions step showed, a second writer of a row waits for the first" | What it costs | supported | `content/blocks/transactions.md` says it twice: under locks, the later of two conflicting requests waits; under versions, "in PostgreSQL a second writer of a row waits for the first". The recall drops the product name, which the lock paragraph covers | none |
| 17 | 2018 benchmark: most votes went to popular stories; databases with a stored count per story suffered contention between writers | What it costs | supported | Noria 8.2: "write contention problems" in MariaDB and a commercial database | none |
| 18 | The paper "replayed its real mix of page requests" | Rough numbers | supported with a wording fix | Noria 8.1: the workload "models" production traffic and generates database operations by the production page frequencies. Nothing recorded is replayed | W3 |
| 19 | MariaDB on 16 cores: about 1,000 pages a second with stored totals, 20 without; 1,000 ÷ 20 = 50 | Rough numbers | supported | Noria 8.1. Arithmetic redone: 50 | none |
| 20 | Conditions: Noria's authors, a competing system, 40,000 stories at the real site's size, storage in memory, no forced write to disk | Rough numbers | supported | Noria 8.1 set-up text | none |
| 21 | In Noria, stored results for all the site's queries took 789 MB against 137 MB; about 5.8 times | Rough numbers | supported | Noria 8.4. Redone: 789 ÷ 137 = 5.76 | none |
| 22 | "That is every query's result, not one count column" | Rough numbers | own inference, holds | Listed as ours. The 789 MB is the state of every stateful operator for all the site's queries, so it is not the weight of one count. It also includes working state between queries and results, which makes the contrast stronger, not weaker | none |
| 23 | Very short text, which the authors say understates the site | Rough numbers | supported | Noria 8.4: the benchmark "further understates its size" | none |
| 24 | No measured cost found for a single join; no published outage report found | Rough numbers; How it fails | own inference, holds | Statements about our own search. The sentence that followed the first was cut cleanly | none |
| 25 | The parcel shows "Leeds depot" while its scans say "delivered" | The second write fails | supported | Now matches the picture and its alt text | none |
| 26 | Kleppmann's 2015 talk: such a mismatch is permanent and does not heal by itself | The second write fails | supported | 2015 transcript: "permanent inconsistency" | none |
| 27 | Apache James: a failure partway leaves counts wrong and mail programs show wrong totals; a recount misses changes that arrive while it runs; running again eventually corrects it | The second write fails | supported | Record 23, "Context" and "Consequences" | none |
| 28 | A transaction protects only code that uses it; a path that forgets the copy still drifts | The second write fails | own inference, holds | Listed as ours. A transaction covers the statements issued inside it and no others | none |
| 29 | Kleppmann describes two writes reaching two stores in opposite orders | Two writers race | supported | 2015 transcript, the race between two clients and two stores | none |
| 30 | Parcel 7731: scanned "on the van" then "delivered"; main database receives them in order, the screen's reversed; every write succeeds; the scans end at "delivered" and the screen shows "on the van" | Two writers race | own inference, holds | Redone by hand below. Listed as ours, with the race credited to Kleppmann | none |
| 31 | A plain refresh can make readers of that view wait | A refresh blocks readers | supported | Refresh page, the option that avoids it | none |
| 32 | Oracle: after a failed automatic refresh, it stops until someone fixes the error and refreshes by hand | A refresh blocks readers | supported | "Basic Materialized Views", after the refresh modes table | none |
| 33 | Rails: until the backfill is done, code that reads the count can get wrong answers | The copy was never complete | supported | Counter cache section | none |
| 34 | 2014 talk, shortened: the database keeps an index current, your code an application's cache; views rated between | Going deeper | supported | 2014 transcript: caching "a complete mess", views "so-so" | none |
| 35 | Noria served 2.3 times MariaDB's 1,000 pages a second with the same hand-kept counts, and 5,000 once it maintained them itself | Going deeper | supported | Noria 8.1 prose and the chart's caption: "2.3×" with the same baseline queries; 5,000 with all totals moved into Noria | none |
| 36 | Cassandra's guide adds that needing to denormalise a relational database casts doubt on that choice | Going deeper | supported | "RDBMS Design", first reason under "Denormalization" | none |
| 37 | Self-check 3 is our own scenario | Check yourself; own reasoning | own inference, holds | See "Self-check 3" below | none |
| 38 | Answer 3: the copy drifted through a path that never updates it, so no write failed; rebuild from each parcel's newest scan; schedule the rebuild | Check yourself | own inference, holds | Each step is taught on the page: drift, the path that forgets the copy, the rebuild task | none |
| 39 | Answer 3: "move the update into a trigger so every path keeps the copy" | Check yourself | supported with a wording fix | True in PostgreSQL: its `COPY` reference says a bulk load "will invoke any triggers". Not true everywhere: SQL Server's `BULK INSERT` reference says that unless an option is given "no insert triggers execute". "Every path" drops that condition, in a question about a bulk upload | W1 |
| 40 | Read next: Kleppmann's entry reworded; GitLab weighing five ways; Noria entry; one pick removed | Read or watch next | supported | GitLab lists attempts A to E. The removed pick leaves no reference behind | none |
| 41 | Ledger: new row for "Overview of Trigger Behavior" | Sources | supported | See F2 above | none |
| 42 | Ledger: the 16 mebibyte limit credited to "Embedded Data Models"; the growing list to "Avoid Unbounded Arrays" | Sources | supported | The first page writes "16 mebibytes"; the second "16MB" | none |
| 43 | Ledger rows trimmed after cuts: Noria, James, GitLab, Atwood, the refresh command, Oracle | Sources | supported | Every use still listed is on the page. Atwood's "denormalise in part" survives under "Read or watch next" | none |
| 44 | Ledger: the Cassandra row still names "the materialised views reference" and "the view description and its limitations" | Sources | supported with a wording fix | Nothing on the page rests on that page now that the sentence on Cassandra's views is gone | W4 |
| 45 | "Our own reasoning" list, item by item | Sources | supported | See "Own-reasoning list" below | none |
| 46 | Ledger: Kleppmann's 2015 row | Sources | supported | Every use listed is on the page and in the transcript. The row no longer needs to mention self-check 3 | none |

## The race, redone by hand

Two scans of parcel 7731: S1 "on the van", then S2 "delivered". Each is
written to the main database (a row in `scans`) and to the screen's database
(overwrite `last_place`).

- Main database receives S1, then S2. `scans` holds both rows. The newest is
  "delivered".
- Screen's database receives S2, then S1. `last_place` is set to "delivered",
  then overwritten with "on the van".
- All four writes succeed. End state: scans say "delivered", screen says "on
  the van". As the page states.

This is Kleppmann's race with one difference that does not change the
result: his first store is overwritten too, and ours gains rows. The reversal
needs the two scans to be handled by two writers at once, which the heading
says.

## Self-check 3

The round 1 finding was that the old scenario (an inbox with a wrong unread
count) was Kleppmann's example. The new one is a different mechanism, not the
same example with details swapped: no write fails; a second tool writes scans
through a path that never touches the copy.

- Kleppmann's 2015 transcript has no bulk upload and no skipped path. His
  two cases are a failed second write and a race.
- The Apache James record speaks of failures during the writes.
- The Rails guide's case is a column never filled in for old rows.
- The Noria paper mentions "missed updates" as a class of bug in four words,
  with no scenario.
- The research notes contain no bulk-upload or skipped-path example.

The answer follows from the page: "a path that inserts a scan and forgets the
copy still drifts", the rebuild task, and the recommendation to let the
database remember the copy. One clause goes beyond what the page teaches and
would need a source as worded (claim 39, fix W1).

The line "The second and third self-check scenarios" in the own-reasoning
list is now true.

## Own-reasoning list

- Two methods current and two that lag; the line telling a refresh from a
  job; the one recommendation: on the page, labelled, hold.
- "That a second writer of a row waits is from the transactions step": true
  (claim 16).
- "Noting that the 789 MB covers every query and not one column": on the
  page, holds (claim 22).
- "The arithmetic in Rough numbers": the reference to PostgreSQL's planning
  limits is gone from both the page and the list.
- "That a transaction does not protect a code path which skips the copy is
  ours": on the page, holds (claim 28).
- The two parcel scans, with the race credited to Kleppmann: accurate
  (claims 29 and 30).
- Nothing new on the page that is ours is missing from the list.

## What was cut

No dangling reference was found for any of these:

- PostgreSQL join-planning figures: gone from the page, the ledger and the
  own-reasoning list.
- Oracle's on-commit cost: gone from the page and the ledger row.
- The unique-index option: gone from the page and the ledger row.
- Cassandra's experimental views: gone from the page and the row's uses. The
  row's source and access cells still name that reference (W4).
- The drift debate: gone, with "drift called overstated" removed from
  Atwood's row.
- The Apache James quotation: gone, with "the quoted phrase" removed from
  the row.
- The reading pick for PostgreSQL's "Materialized Views": gone. Its ledger
  row stays, correctly, since the page still uses that source.

"Kleppmann's remedy for the two failures above" still points at two
failures. "The previous step" and "the transactions step" both exist and say
what is recalled.

## Wording close to a source

No new run of words follows a source closely. The four runs flagged in round
1 are reworded. Checked and acceptable in the changed text: "copies are
normal there" (Cassandra's guide uses the one word "normal"), "storage limits
were not yet enforced" (GitLab), and the new ledger entry "A trigger runs in
the transaction of the statement that fired it", a plain statement of fact
with few other ways to say it. The page now has one marked quotation, "your
job now", which is exact.

## Fixes

None blocks the pass. In order of importance:

- **W1.** In the answer to self-check 3, replace
  `move the update into a trigger so every path keeps the copy,`
  with
  `move the update into a trigger that the tool's inserts fire,`
  This needs no new source: it states a condition, not a rule about all
  databases.
- **W2.** In the GitLab paragraph, replace
  `the write records which group changed`
  with
  `a row records which group changed`
  (the phrase runs over a line break on the page).
- **W3.** Replace `replayed its real mix of page` with
  `modelled its real mix of page`
- **W4.** In the Cassandra ledger row, replace
  `, the introduction, and the materialised views reference`
  with `, and the introduction`, and delete
  `; the view description and its limitations`

## Ledger findings

- Access levels match the research log for every row. The trigger-behaviour
  row is not in the log; it says so by naming the fact checker and the round.
- Nothing rests on model memory or a secondary summary. No talk is implied
  to have been watched.
- No row lists a use that is gone from the page. One row names a page that
  no longer supports anything (W4).
- Read in this round and not in the log: PostgreSQL's `COPY` reference (the
  note on triggers) and SQL Server's `BULK INSERT` reference (the trigger
  option). Neither needs a ledger row if W1 is applied as worded.
- The paragraph of "Overview of Trigger Behavior" named in the new row was
  read again in this round and says what the row records.

## Link findings

Every external link on the page answered. The pages whose text was read
carry the titles the page gives them. The BigQuery link is served after a
redirect to Google's documentation host, as in round 1. The three internal
links point to existing pages, and the three picture files exist.

## What could not be checked

- The Noria paper's charts were seen only as captions and axis labels. Every
  number used is in the prose; "2.3×" is in both the prose and a caption.
- Whether triggers run inside the writing transaction, or fire on bulk
  loads, was checked for PostgreSQL and (bulk loads only) SQL Server. The
  page names PostgreSQL only, which is right.
- Text the diff did not change was not checked again.
- Reading times are the page's own estimates.
