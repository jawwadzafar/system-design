# Fact check 3: schema-changes

**Verdict: PASS**

Every fix of round 2 is applied exactly as worded. Each changed sentence
was checked against the source as served today and holds. No claim is `not
supported`, none is `could not verify`, the one new link resolves, and the
new and changed ledger rows are honest. No fix is required. Two optional
notes are at the end of the fixes section.

Checked 2026-12-25 by a fresh checker. This is a narrow round. Scope: what
`changes-after-round-2.diff` changed, and whether the changed sentences
still agree with the rest of the page. The diff has one file header pair,
for `schema-changes.md`, and seven hunks; it touches nothing else.
Unchanged text was not re-checked. Nine source pages were downloaded again,
one plain request each, under the tool's default client name. The research
notes were used only to find passages.

| Verdict | Count |
|---|---|
| supported | 13 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference, holds and is labelled | 3 |
| Total | 16 |

## Fixes

None required.

Optional, and carried over from round 2, not from this round's changes:

| # | Where | Replace | With |
|---|---|---|---|
| O1 | Ledger, GitLab style-guide row | `50 tries over about 40 minutes` | `50 tries over at most 40 minutes` |

O1 is one character longer than what it replaces, so it is offered only as
an alignment with the body's "at most 40 minutes". Both wordings fit the
guide. Leave it if the length rule is strict.

A note for the writer, with no fix asked: the sentence before the table now
says the in-place method "avoids a table copy", and the table's last MySQL
cell says "In place, but rebuilds the table". These do not contradict each
other. The manual makes the same distinction in one sentence: the method
avoids copying table data "but may rebuild the table in place". The "but"
in the cell carries it.

## Round 2's fixes, one by one

| Fix | Applied as worded |
|---|---|
| B1a `For the last MySQL cell, the manual's table says writes continue.` | Yes |
| B1b the sentence on MySQL writes removed from "Left out"; the list now runs on to `A GitLab estimate` | Yes |
| B2 `because Rails, by GitLab and Strong Migrations, caches a table's columns; GitLab: from start-up, used or not.` | Yes |
| B3a `Our reading: at that level a long read would not block it; a long write would, and writes queue.` | Yes |
| B3b `that at the weaker level a long write, not a read, starts the queue.` | Yes |
| W1 `avoids a table copy, usually allowing reads and writes.` | Yes |
| W2 `slowed the main query after two tables, "due to missing indexes".` | Yes |
| W3 `Autumn pledges the six steps:` | Yes |
| L1 `; why batches are throttled` | Yes |
| L2 `dropping, renaming, constraints, type changes (opening), large tables, data migrations` | Yes |
| L3 `The MySQL column of the table; which changes run in place` | Yes |
| New ledger row for the MySQL 8.4 ALTER TABLE page | Yes, with the access level and reader as round 2 gave them |
| `What "instant" means` added to the Performance and Concurrency row | Yes |

No trace of the replaced wording is left on the page: no "does not say
whether", no "inside the engine", no "either way", no "every column".

## Claims

Only changed text. "Where" names the section.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | MySQL's in-place method avoids a table copy | Question 2 | supported | MySQL 8.4 ALTER TABLE page, the three definitions under "Performance and Space Requirements": in-place operations "avoid copying table data but may rebuild the table in place" | none |
| 2 | It usually allows reads and writes | Question 2 | supported | Same definition: "Typically, concurrent DML is supported". The Performance page adds that queries and data changes can proceed during an online operation | none |
| 3 | For making a column `NOT NULL` on MySQL 8.4, the manual's table says writes continue | Note under the table | supported | Online DDL Operations, Table 17.17, row "Making a column NOT NULL": Instant No, In Place Yes*, Rebuilds Table Yes*, Permits Concurrent DML Yes, Only Modifies Metadata No. The usage note's example runs it with the lock clause that permits reads and writes | none |
| 4 | The cell beside it, "In place, but rebuilds the table", agrees | Table | supported | Same row; the usage note reads "Rebuilds the table in place" | none |
| 5 | "Left out" no longer says the point is unverified | Left out | supported | The sentence is gone; nothing else on the page calls the point unknown | none |
| 6 | The PostgreSQL 19 lock for adding a foreign key is weaker than the strongest, and blocks writes to both tables but not plain reads (unchanged sentence, read again because claims 7 to 9 rest on it) | How it fails | supported | PostgreSQL 19 ALTER TABLE: adding a foreign key "requires only a SHARE ROW EXCLUSIVE lock", also taken on the referenced table. Explicit Locking: that mode conflicts with the mode writes take and not with the mode a plain `SELECT` takes | none |
| 7 | Our reading: at that level a long read would not block the statement | How it fails | own inference | Holds. Explicit Locking: a plain read's lock conflicts with the strongest mode only, and the page's tip says only that mode blocks a plain `SELECT`. A read with a row-locking clause takes the next mode up, which does not conflict either. Labelled "Our reading" in place | none |
| 8 | Our reading: a long write would block it, and writes queue | How it fails | own inference | Holds. The mode `INSERT`, `UPDATE` and `DELETE` take is on the conflict list of the foreign-key mode, so a transaction that has written holds the statement up, and later writes conflict with the waiting request. Plain reads do not. The sentence does not say writes are the only thing that conflicts, so other conflicting commands do not undo it | none |
| 9 | Reasoning list: at the weaker level a long write, not a read, starts the queue | Our own reasoning | own inference | Same reasoning as 7 and 8, listed as ours | none |
| 10 | By GitLab and Strong Migrations, Rails caches a table's columns | How it fails | supported | GitLab downtime guide, Dropping columns: "Rails caches the columns and re-uses this cache". Strong Migrations README, Removing a column: Active Record "caches database columns at runtime". Both say cache, and no more is credited to both | none |
| 11 | GitLab: from start-up, used or not | How it fails | supported | Same GitLab section: the cache is filled "when it boots even if the columns are not referenced". Credited to GitLab alone, which is right: Strong Migrations says "at runtime" and speaks of a reboot only as the cure | none |
| 12 | Autumn: changing the collation table by table slowed the main query after two tables, "due to missing indexes" | How it fails | supported | Autumn's post, What happened: after the first two tables the main query's performance fell, in its words, "due to missing indexes". The quoted four words are exact | none |
| 13 | Autumn pledges the pattern, and does not report using it | How it fails | supported | Post, Prevention: all future changes "will be done" with a new column, writes to both, a backfill in small batches, then a cut-over. Calling this "the six steps" is our reading and is in the reasoning list | none |
| 14 | Ledger: the Operations page is used for the MySQL column and for which changes run in place | Sources | supported | Both uses are in the page's table. Claim 3's sentence rests on the same summary table, which the row lists as read | none |
| 15 | Ledger: the Performance page gives what "instant" means; the ALTER TABLE page gives what "in place" means | Sources | supported | Performance page: instant operations "only modify metadata in the data dictionary". ALTER TABLE page: claim 1. Both meanings are stated in question 2 | none |
| 16 | Ledger: GitLab downtime guide sections as listed; batched page used for why batches are throttled | Sources | supported | The downtime guide has all six sections named; the strain sentence is in "Changing the schema for large tables". Batched page, Throttling: the jobs are "update heavy" and throttling exists because of past incidents. The body gives this as GitLab's reason for batching and throttling | none |

## Do the changed sentences agree with the rest of the page?

- **The last MySQL cell.** The cell, the note under the table and "Left
  out" now say one thing: in place, a rebuild, writes continue. The deeper
  section on whether the in-place method is online lists limits (no pause,
  costly rollback, replica lag) and none of them denies writes. The
  background section sends only a change that "would block writes" to a
  shadow-table tool and names a type change, not this one. No conflict.
- **The lock level in the GoCardless paragraph.** The paragraph gives
  GoCardless's own account (a long read in the way, the strongest lock),
  then the version 19 fact, then our reading. The three are kept apart and
  the reading is labelled in place and in the list, in matching words. The
  section's opening example and its picture (a long report holding up a
  schema statement) describe the general case, where `ALTER TABLE` takes
  the strongest lock unless a weaker one is noted, as "In plain words"
  says. The new sentence narrows that for one form on one version and
  does not contradict it. The short answer and the self-check answers
  speak only of a lock timeout and retries, which hold at either level.
- **The Rails sentence.** The reasoning list says the dropped-column
  account is ours apart from the point credited to PostHog. The changed
  sentence is in the defence and is credited to its two sources. The
  Strong Migrations ledger row ("Rails and a removed column") and the
  GitLab row ("why Rails must ignore it first") both still fit.
- **The Autumn paragraph.** The section title, the revert, the deadlocks
  and the defence agree with the changed sentences. The reasoning list
  says reading Autumn's new rule as the six steps is ours, which matches
  "pledges".
- **The picture and its alt text** are untouched by this round and are not
  affected by any changed sentence.

## Ledger findings

- **MySQL 8.4 ALTER TABLE row (new).** Honest. It says partial read, names
  the three definitions only, and names the fact checker of round 2 as the
  reader. I read the same three definitions in this round and no more, so
  the level stays as it is. Its one use is on the page.
- **Performance and Concurrency row.** The added use is on the page
  ("instant edits the description only") and the passage is on that page.
  Its access level was not changed and was not re-checked.
- **Operations row.** The use no longer claims the meanings of the two
  methods, only which changes run in place. True of the page.
- **GitLab downtime-guide row.** The section list now includes large
  tables, which the research log records as read. The log says the
  "opening" of the section on dropping columns; the ledger says
  "dropping". Everything the page takes from that section (the three
  releases, the cache at start-up, the reason for ignoring first) is in
  its opening and first step, so the shorter label does not overstate
  what was needed.
- **GitLab batched-migrations row.** The use now matches what that page
  supplies.
- No use listed in a changed row is absent from the page.
- Nothing changed in this round rests on `model memory` or `secondary
  summary`. No talk or video is involved.
- I read no source more fully than the ledger records.

## Close wording

No run of words in the changed text follows a source closely without
quotation marks. The nearest are "avoids a table copy" beside the manual's
"avoid copying table data", and "caches a table's columns" beside the
README's "caches database columns": two or three plain words each, with no
other way to say them shorter. The one marked quotation is four words and
exact. Every quotation in this report is under 25 words.

## Robots files and refusals

Robots files were read first for every host opened: the PostgreSQL, MySQL,
GitLab docs and Autumn hosts have no rule against the paths used and no
rule naming AI clients. The code host names AI clients in a block that
disallows certain folders only; the repository front page read here is not
among them. Hosts the notes record as refused were not opened, and nothing
changed in this round rests on them.

## Link findings

The one link added in this round, to the MySQL 8.4 ALTER TABLE page,
resolves and carries the definitions the ledger says it does. The eight
other pages opened again (two PostgreSQL, two MySQL, two GitLab, the
Strong Migrations repository, Autumn's post) all answered and are the
pages the ledger names. The PostgreSQL "current" address serves version
19, as the page says.

## What I could not check

- Text this round did not change, by the terms of the round. That includes
  the unchanged halves of the GoCardless and Autumn paragraphs, apart from
  the lock-level sentence read again as claim 6.
- Whether the diff is complete: I compared its seven hunks with the page as
  it stands and each matches, but I had no earlier copy of the page to
  compare against.
- Figures and charts inside the sources, and the rendered look of the
  page's pictures.
