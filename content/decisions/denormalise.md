---
title: "Should you copy data to make reads fast?"
slug: denormalise
type: decision
stage: decisions
learned:
  - "Say when storing a second copy of a fact is worth it, and what to try first."
  - "Choose how a copy is kept current, and state how old it may be."
  - "Diagnose a copy that has drifted from the original rows, and rebuild it."
summary: "Store each fact once until a read you have measured stays too slow after an index and a better query; then copy one value, have the database update it with the write, and keep a way to rebuild it."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/denormalise/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/denormalise/comprehension-1.md
last_reviewed: 2026-12-25
---

# Should you copy data to make reads fast?

## The short answer

**Not until a read you have measured is too slow.** Store each fact once and
let the database combine rows when you read. That is a **normalised** design,
with nothing to keep in step.

Store a second copy, or a result worked out in advance, only for a known read
still too slow after an index and a better query. Update the copy in the
same transaction as the write, and keep a way to rebuild it.

The verdict flips when your database cannot combine rows, or when the copy
records how things stood at one moment.

## Before you read

- An index lets a database find rows without reading them all. See
  [How does a database store and find data?](../blocks/how-databases-work.md)
- A transaction makes several changes all-or-nothing. See
  [What does a transaction promise?](../blocks/transactions.md)
- A join combines matching rows from two tables. See
  [Relational, document or key-value?](which-database.md)

## In plain words

A parcel tracker has a `parcels` table with one row for each parcel, and a
`scans` table that gains a row each time a parcel is scanned at a depot or
a door. The "my parcels" screen shows each parcel with its latest
place, so on every load the database must find the newest scan for each
parcel listed.

Each fact is stored once here: a **normalised** design. A change is made in
one place, so no two copies can disagree. You pay on every
read, when the database joins the two tables.

The alternative is a `last_place` column on `parcels`, updated on every scan.
Now the screen reads one table. This is **denormalising**: storing a fact a
second time, or storing a result worked out from other rows, shaped for one
read. Such a result (a latest value, a count, a total) is a **derived value**.

![Two versions of a parcel tracker's tables. Normalised: a parcels table and a scans table, and a read joins them to find the newest scan. Denormalised: the parcels table gains a last place column holding a copy of the newest scan, so the read uses one table, and every scan must now write to both tables.](../assets/denormalise/one-fact-or-a-copy.svg)

*The same data, stored once and stored with a copy.*

```text
on scan(parcel, place):
  insert into scans (parcel, place)
  update parcels set last_place = place
```

The catch: each scan is now two writes, and the two can disagree. Martin Kleppmann, an author on data
systems, summed up the trade in a 2014 talk: a design with no repetition
favours writing, and one with copies favours reading.

## When to choose what

### First: whether

Stay normalised until all three are true:

1. **One known read is too slow, and you have measured it.**
2. **An index and a better query did not fix it.**
3. **The value is read far more often than it changes.**

A copy is shaped for one question, so wait until you know it. A normalised
design, the previous step said, can answer questions nobody planned.

Jeff Atwood, co-founder of Stack Overflow, judged in 2008 that the two designs perform about the same until
tables hold many millions of rows, given tuned queries. His post measures
nothing; its advice is to measure.

On the third condition, MongoDB's manual says a rarely updated copy costs
less than a join on every read.

All this assumes a database that can join. Cassandra has no joins, so its
guide designs one table per query, and copies are normal there.

### Then: which form

| Form | What is stored | Fits when |
|---|---|---|
| **Extra column** | One value on a row you already read: a count, a total, a latest status | Default. One read needs one value |
| **Summary table** | A small table of totals, updated as a large table changes | Reports over a large table, such as totals per day |
| **Materialised view** | The stored result of a whole query. The database keeps the query and can run it again | A read needs many rows worked out in advance, and they may be hours old |
| **Embedded record** | In a document database, child records kept inside their parent | They are read and written together, and the list stays short |

### Then: who keeps the copy current

Freshest first:

- **In the same transaction as the write.** The copy is never old. Every
  write does more work.
- **By a trigger**, code the database runs itself when a table changes.
  PostgreSQL runs it in the writing transaction, so the copy is as fresh.
  Its manual shows one keeping a summary table.
- **By a scheduled refresh.** On a timer, the database runs the whole query
  again. PostgreSQL's refresh command replaces the whole stored result, and
  the manual's example runs it nightly.
- **By a background job.** The write only notes which item changed, and a
  job recomputes that item afterwards.

The last two lag, by as long as the interval or the job's delay. A refresh
redoes everything; a job redoes only what changed.

GitLab, a code hosting service, documents this choice for a stored total of
the storage used by each group of projects. Computing it on read took up to
1.2 seconds for groups with more than 15,000 projects. Updating it inside
the write was rejected: that transaction was already among those taking the
most total time in production. GitLab chose a job: a row records which group changed, and the job recomputes that group's total. Totals can be 1.5
hours old, which GitLab accepted because storage limits were not yet
enforced using the total.

Our recommendation: update the copy inside the writing transaction, by a
trigger where one runs there, as in PostgreSQL, so the database and not
each code path remembers it. Lag only when the write cannot afford the
work, as at GitLab, and write down the oldest value a reader may see.

### A copy that is the truth

A parcel should keep the delivery address as it was when sent, even if the
customer later moves. That copy is a different fact from the customer's
current address, so storing it is correct. Cassandra's guide says the same
of an invoice and its prices.

### The decision in one picture

![Three questions in order. Is one known, measured read still too slow after an index and a better query? If no, keep one copy. Is the value read far more often than it changes? If no, keep one copy. Must readers always see the current value? If yes, update the copy in the same transaction as the write. If no, refresh it on a schedule or by a job and write down how old it may be. In both cases keep a way to rebuild the copy.](../assets/denormalise/three-questions.svg)

In words: a "no" to either of the first two questions means keep one copy.
The third picks how the copy is kept current; a trigger that runs inside
the transaction counts as "Same transaction".

## What it costs

- **Slower writes.** Every write to the original also writes the copy.
  Microsoft's documentation for SQL Server, a relational database, warns
  that writes can slow significantly on a table with many or complex stored
  views.
- **Writers queue on one row.** A count on a parent row turns many separate
  inserts into updates of that one row. As the transactions step showed, a
  second writer of a row waits for the first. In a 2018 benchmark of a news
  site, most votes went to popular stories, and the databases that kept a
  stored count per story suffered contention between writers.
- **Old answers**, for any copy not updated in the writing transaction.
- **More code that must be right.** Every path that writes the original
  must also write the copy. Atwood's phrase for the consistency the
  database used to guarantee: it is "your job now".
- **Lost flexibility.** A copy serves the read it was shaped for.
- **Storage.** MongoDB's and Google's documentation call the extra space
  usually worth it. Both sell databases that favour copies.

## Rough numbers

**Reads dominate.** A 2018 research paper introducing a database called
Noria examined a month of traffic from two live web applications. Between
88% and 97% of their queries were reads.

**What stored totals bought.** Lobsters is a news site that stores each
story's vote count as a column. The paper modelled its real mix of page
requests against the MariaDB database on 16 processor cores. With stored
totals it served about 1,000 pages a second before the cores were fully
busy. Without them it served 20. That is 1,000 ÷ 20 = 50 times.

The conditions: a benchmark by Noria's authors, whose system competes with
MariaDB, at the real site's size (40,000 stories), with storage held in
memory and no forced write to disk.

**What copies weigh.** In Noria, stored results for all the site's queries
took 789 MB, against 137 MB for the tables: 789 ÷ 137 = about 5.8 times.
That is every query's result, not one count column. The test used very
short text, which the authors say understates the site.

**What a join costs.** We found no measured cost for a single join.

## How it fails

We found no published outage report about a copy gone wrong, only
engineering records and documentation.

### The second write fails

The scan row is inserted. The update to `last_place` then fails. The parcel
shows "Leeds depot" although its scans say "delivered", and nothing corrects
it. When a copy and its original rows disagree like this, the copy has
**drifted**.

![A scan is written in two steps. Step one inserts the scan row saying delivered, and succeeds. Step two updates the last place column on the parcel row, and fails. The scans table now says delivered while the parcel row still says Leeds depot, and no later step corrects it.](../assets/denormalise/second-write-fails.svg)

Kleppmann's 2015 talk stresses that such a mismatch is permanent: it does
not heal by itself.

Apache James, an open-source mail server, recorded the problem in 2020. It
stored message counts for each mailbox beside the messages, in Cassandra.
A failure partway through the writes leaves counts wrong, and mail programs
show wrong totals. The fix was a task an administrator runs: recount from
the messages and reset any count that differs. A recount misses changes
that arrive while it runs, so a run can itself be wrong, and running it
again eventually corrects it.

*Defence:* put both writes in one transaction. That protects only code
that uses it: a path that inserts a scan and forgets the copy still drifts.
So keep a rebuild task, and run it on a schedule.

### Two writers race, and nothing reports an error

A transaction helps only when both writes are in one database. Kleppmann
describes two writes reaching two stores in opposite orders. In our terms,
suppose `last_place` lives in a separate database that serves the screen.
Parcel 7731 is scanned "on the van", then "delivered", and each scan is
written to both. The main one receives them in that order; the screen's
receives them reversed. Every write succeeded, yet the scans end at
"delivered" and the screen shows "on the van".

*Defence:* keep the copy in the same database as its original.

### A refresh blocks readers, or stops

PostgreSQL's manual says a plain refresh of a materialised view can make
readers of that view wait. Oracle's documentation says that if an automatic refresh
fails, it stops until someone fixes the error and refreshes by hand.

*Defence:* monitor the age of every copy.

### The copy was never complete

A count column added to an existing table starts empty. Filling it in for
old rows is a **backfill**. The guide for Rails, a web framework, warns that
until the backfill is done, code that reads the count can get wrong answers.

### An embedded list keeps growing

MongoDB's manual warns that a list which grows without end can pass the 16
mebibyte limit for one document. Its fix: embed a short, fixed number of
items and keep the rest separately.

## Going deeper

For readers with more experience.

**An index is the same idea, done well.** Kleppmann's 2014 talk treats
indexes, caches and materialised views as one kind of thing: data derived
from other data to speed up reads. What separates them is who keeps them
current: the database for an index, your code for an application's cache.
He rates materialised views between the two.

**"The database maintains it" depends on the product.** PostgreSQL
recomputes the whole view on command; its community wiki, last edited in
2023, says updating only the changed rows is not built in. Oracle and SQL
Server can update a stored view as part of the write, under restrictions on
what the view may contain.

**Views fed from a log.** Kleppmann's remedy for the two failures above is
to write once, to an ordered log. Each copy reads the log in the same order
and remembers its position, so there is no race and a failed copy resumes.
A copy can be rebuilt by reading the log from the start.

**A database built to maintain the copies.** In the Noria benchmark, the
research database served 2.3 times MariaDB's 1,000 pages a second with the
same hand-kept counts, and 5,000 once it maintained them itself. The paper
adds that this removes bugs from missed updates. It is the authors' own
system and benchmark.

**A schema choice or a database choice?** Cassandra's guide, which treats
copies as normal, adds that needing to denormalise a relational database
casts doubt on that choice. Atwood and MySQL's manual treat a copy as a
local adjustment. We side with them.

## Check yourself

<details>
<summary>1. In one sentence, when should you store a second copy of a fact?</summary>

When one known, measured read stays too slow after an index and a better
query, and the value is read far more often than it changes.

</details>

<details>
<summary>2. A product page shows a rating averaged over 40,000 reviews, and the query is slow even with an index. What do you do?</summary>

Store the average, or a total and a count, as columns on the product row.
Update them in the transaction that inserts a review, or by a job if a
slightly old rating is acceptable. Keep a task that recomputes them.

</details>

<details>
<summary>3. The tracker updates last_place in each scan's transaction. Since a depot tool began uploading scans in bulk, some parcels show "Leeds depot" though their newest scan says "delivered". No error was logged. What happened, and what do you do?</summary>

The copy drifted: the tool inserts scans by a path that never updates
`last_place`, so no write failed. Rebuild `last_place` from each parcel's
newest scan, move the update into a trigger that the tool's inserts fire,
and schedule the rebuild.

</details>

## Read or watch next

- **Martin Kleppmann, "Using logs to build a solid data infrastructure"**
  (written talk; about 10 minutes for the section on writing twice). How a
  stored count goes wrong with no error.
  [Read](https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html)
- **GitLab, "Database case study: Namespaces storage statistics"** (about 10
  minutes). A team weighing five ways to maintain one stored total.
  [Read](https://docs.gitlab.com/development/database/namespaces_storage_statistics/)
- **Jeff Atwood, "Maybe Normalizing Isn't Normal"** (about 5 minutes).
  Measure first, then denormalise in part.
  [Read](https://blog.codinghorror.com/maybe-normalizing-isnt-normal/)
- **Gjengset and others, the Noria paper** (sections 1, 2 and 8.1, about 20
  minutes). The one measured before-and-after we found. We read parts.
  [Paper](https://www.usenix.org/system/files/osdi18-gjengset.pdf)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. For the two talks we read parts of the
speaker's own written version.

| Source | Access | Used for |
|---|---|---|
| Gjengset and others, [Noria: dynamic, partially-stateful data-flow for high-performance web applications](https://www.usenix.org/system/files/osdi18-gjengset.pdf), OSDI 2018 | partial read: abstract, sections 1 and 2, the paragraph on transactions, the experimental set-up, 8.1, the start of 8.2, the memory paragraphs of 8.4. Charts not seen | The share of reads; Lobsters storing vote counts; 1,000 and 20 pages a second and their conditions; 789 MB and 137 MB; writer contention on popular stories; 2.3 times and 5,000 pages a second; bugs from missed updates |
| Martin Kleppmann, [Turning the database inside-out with Apache Samza](https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html), talk at Strange Loop 2014, written version 2015 | partial read: the speaker's written version, from the introduction to the start of the three reasons. Video not watched | Normalised favours writing and denormalised favours reading; indexes, caches and materialised views as derived data, and who maintains each |
| Martin Kleppmann, [Using logs to build a solid data infrastructure](https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html), talk at Craft Conference 2015 | partial read: the speaker's written version: introduction, "Same data in different form", the section on writing twice, the start of the log proposal, the closing section. Video not watched | The failed second write; the mismatch being permanent; the race between two stores; a transaction helping only inside one database; the ordered log as remedy |
| Apache James project, architecture decision record 23, "Cassandra Mailbox Counters inconsistencies", 2020, in the [project's repository](https://github.com/apache/james-project) under `src/adr/` | full text read; linked discussions not opened | The mailbox counts that drift; the recount task and its limits |
| GitLab, [Database case study: Namespaces storage statistics](https://docs.gitlab.com/development/database/namespaces_storage_statistics/) | full text read; linked issues not opened | 1.2 seconds, 15,000 projects, the rejected in-transaction update, the job that recomputes the groups recorded as changed, 1.5 hours |
| Jeff Atwood, [Maybe Normalizing Isn't Normal](https://blog.codinghorror.com/maybe-normalizing-isnt-normal/), 2008 | full text read; pictures not seen | No real difference until many millions of rows; measure and denormalise in part; "your job now" |
| PostgreSQL documentation, [Materialized Views](https://www.postgresql.org/docs/current/rules-materializedviews.html) | full text read | What a materialised view stores; the nightly refresh example |
| PostgreSQL documentation, [REFRESH MATERIALIZED VIEW](https://www.postgresql.org/docs/current/sql-refreshmaterializedview.html) | full text read | Refresh replaces the whole result; a refresh can make readers wait |
| PostgreSQL documentation, [Trigger Functions](https://www.postgresql.org/docs/current/plpgsql-trigger.html) | partial read: the summary-table example and its introduction | A trigger maintaining a summary table |
| PostgreSQL documentation, [Overview of Trigger Behavior](https://www.postgresql.org/docs/current/trigger-definition.html) | partial read, by the fact checker in review round 1: the paragraph on deferred triggers and the transaction | A trigger runs in the transaction of the statement that fired it |
| PostgreSQL wiki, [Incremental View Maintenance](https://wiki.postgresql.org/wiki/Incremental_View_Maintenance), last edited 2023 | partial read: overview, start of the theory section, when views are maintained | Updating only changed rows is not built in to PostgreSQL |
| MongoDB manual, [Handle Duplicate Data](https://www.mongodb.com/docs/manual/data-modeling/handle-duplicate-data/) | partial read: the opening, the factors to weigh, the end of the example | A rarely updated copy costs less than a join on every read; extra storage called worth it |
| MongoDB manual, [Embedded Data Models](https://www.mongodb.com/docs/manual/data-modeling/embedding/) | partial read: from the top to the section on many small documents | Embedding related records; the 16 mebibyte limit |
| MongoDB manual, [Avoid Unbounded Arrays](https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/unbounded-arrays/) | partial read: the opening and the start of the subset pattern | The growing list passing the limit; embedding a fixed number |
| AWS, [NoSQL design for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html) | full text read | A normalised design needs no list of questions in advance; a design shaped for known questions serves others poorly |
| Apache Cassandra documentation, data modelling: [RDBMS Design](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/data-modeling_rdbms.html), and the introduction | partial read: the sections on joins, referential integrity and denormalisation; query-driven modelling | No joins; one table per query; the invoice that keeps its own prices; questioning the relational choice |
| Microsoft, [Create indexed views](https://learn.microsoft.com/en-us/sql/relational-databases/views/create-indexed-views), SQL Server documentation | partial read: introduction, steps, the passages on write cost, the start of the requirements | Write performance with many stored views; restrictions on what a view may contain |
| Oracle, Database Data Warehousing Guide 19c, [Basic Materialized Views](https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/basic-materialized-views.html) | partial read: the subsections on refresh modes and refresh types | Refresh as part of the write; a failed refresh stops automatic refresh; restrictions |
| Ruby on Rails Guides, [Active Record Associations](https://guides.rubyonrails.org/association_basics.html) | partial read: the counter cache section | The backfill, and wrong results until it is done |
| Google, [Use nested and repeated fields](https://cloud.google.com/bigquery/docs/best-practices-performance-nested), BigQuery documentation | partial read: from the top through the first example | Extra storage called worth it |
| MySQL 8.4 Reference Manual, [Optimizing Data Size](https://dev.mysql.com/doc/refman/8.4/en/data-size.html) | partial read: the two points under "Normalization" | A copy as a local adjustment where speed matters more |

**Our own reasoning, not taken from a source:**

- The verdict and its three conditions as a set. Each has a source (measure
  first: Atwood; known questions: the DynamoDB and Cassandra guides; copy
  what changes rarely: MongoDB); the combination and "an index and a better
  query first" are ours.
- The parcel tracker example, its tables, the pseudocode and all three
  pictures.
- The table of forms and its "Fits when" column, and "extra column" as the
  default.
- Listing the four ways of keeping a copy current as two that are current
  and two that lag, and the line that tells a refresh from a job. The one
  recommendation (in the writing transaction, by a trigger where it runs
  there, lagging only when the write cannot afford it), which we infer
  from Kleppmann's argument and the Noria result.
- The address kept on a parcel. The idea of a copy that must not change
  comes from Cassandra's guide; calling it a different fact is ours.
- "A count on a parent row turns many inserts into updates of one row."
  That a second writer of a row waits is from the transactions step.
- Noting that the 789 MB covers every query and not one column.
- The arithmetic in "Rough numbers".
- The defences in "How it fails": keeping a rebuild task on a schedule,
  keeping the copy in the same database, monitoring the age of a copy. The
  recount itself is what Apache James and the Rails guide do. That a
  transaction does not protect a code path which skips the copy is ours.
- The two parcel scans that reach two databases in opposite orders. The
  race itself is Kleppmann's; the parcel, the places and the screen's
  database are ours.
- Siding with a copy as a local adjustment.
- The second and third self-check scenarios.

**Left out.** The Noria paper also gives its storage figure as a multiple
of the base tables, and that multiple does not match its own megabyte
figures; we use the megabytes. We could not verify, and so left out:
Twitter's precomputed timelines, any stored-count account from Instagram,
the textbook names for the faults that duplicated facts cause, which lock a
PostgreSQL refresh takes, and any measured rate of drift. A site with a
well-known free chapter on joins refuses automated readers, so we did not
read it.

The research notes and review reports for this page are kept in the project
repository.
