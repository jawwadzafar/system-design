---
title: "How does a database store and find data?"
slug: how-databases-work
type: building-block
stage: building-blocks
learned:
  - "Explain why a database flushes a change to its log before it touches the data pages."
  - "Work out a B-tree's depth, and the page reads one lookup costs, from the entries each page holds."
  - "Diagnose a query that turned slow with no code change, and say what one more index costs on every write."
summary: "A database is a log that makes writes safe plus structures, most often B-trees, that make reads fast; every structure that speeds a read is paid for on each write."
minutes: 13
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/how-databases-work/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/how-databases-work/comprehension-1.md
last_reviewed: 2026-12-24
---

# How does a database store and find data?

## The short version

**A database is a log that makes writes safe, plus structures that make
reads fast.**

Every change is first added to the end of a log file, and the log is forced
onto the disk before the database says "done". The data files catch up
later. To find a row without reading the whole table, the database keeps an
**index**: most often a B-tree, a shallow tree of fixed-size pages that
reaches any row in a handful of page reads.

Every structure that speeds a read is paid for on each write.

## Before you read

- [What can one machine do?](one-machine.md): disk is far slower than
  memory, reading in order is far faster than jumping about, and scattered
  writes can be turned into writes at the end of one file, a log.
- [What happens to one request?](one-request.md): each call to a database
  is a wait for your code.

## In plain words

A relational database does two jobs: it keeps what you gave it, and it
finds it again.

**Keeping.** A **write** is any change: an insert, an update, a delete. A
**commit** is the moment the database tells you a change is permanent. The
manual of PostgreSQL, a widely used open-source relational database, states
the promise: data recorded by a committed transaction (a group of changes
committed together) should be stored somewhere that survives a power cut, a
crash of the operating system and hardware failure, short of losing the
storage itself.

**Finding.** A **read** is a query that fetches rows. With no preparation,
finding one row means reading every row of the table, a **full table
scan**. The documentation of SQLite, a small database engine that runs
inside an application, gives the scale: on a table of 7 million rows a scan
might read megabytes to find a single 8-byte number.

An index avoids the scan. It is a separate structure that holds a sorted
copy of the indexed values, each with a reference to its row. PostgreSQL's
manual compares it to the index at the back of a book.

![A database as three parts on disk. The log holds every change in order and is forced to disk first. The table pages hold the rows. The index pages hold sorted keys that point to rows. One write goes to all three. A read goes through the index to the table.](../assets/how-databases-work/three-parts.svg)

*The three parts. A write touches all of them; a read uses two.*

## How it works

### "Written" does not mean "on the disk"

When a program writes to a file, the data first sits in caches: the
operating system's, perhaps a disk controller's, and the drive's own.
PostgreSQL's manual notes that some of these lose their contents when the
power fails. The operating system offers a call, `fsync`, that forces its
cache out to the device. Doing that is a **flush**, and SQLite's
documentation says it "takes a lot of time".

That leaves two bad options. Answer before anything is flushed, and a
power cut can lose a committed change. Flush every data file the change
touched, and every commit is slow.

### The log goes to disk first

The way out is the **write-ahead log** (WAL): a file to which the database
adds a short record of each change, at the end. PostgreSQL's manual gives
the rule. A change may be written to the data files only after the log
records describing it have been flushed. A 2007 survey of database
architecture by Joseph Hellerstein, Michael Stonebraker and James Hamilton
adds the rule for commit: the commit's own log record is flushed before the
commit returns.

So at commit only the log is flushed. The change itself is made to a copy
of the page that the database holds in memory, and reads are answered from
that copy. The data files on disk catch up later. If the machine crashes
first, the database reads the log when it restarts and redoes the changes
the data files missed.

PostgreSQL's manual says why this is cheaper. The log is written in order,
the cheap case from the one-machine page, and one flush can commit many
transactions at once.

From time to time PostgreSQL does a **checkpoint**: it flushes every
changed page to the data files and marks the point in the log. Recovery
starts from the latest checkpoint, and older log can be reused.

![The write path in three steps. One: a record of the change is added to the end of the log. Two: the log is flushed to disk, and only then does the database reply that the change is committed. Three, later: a checkpoint writes the changed page from memory to the data files. After a crash, the log is replayed from the last checkpoint.](../assets/how-databases-work/write-path.svg)

*The write path. The reply waits for step 2 and not for step 3.*

The log is also how a group of changes is made all-or-nothing. The next
step on the path, on transactions, takes that up.

### Data is kept in fixed-size pages

Tables and indexes are stored as **pages**: pieces of one fixed size. A
PostgreSQL page is usually 8 kB.

PostgreSQL's manual says disk sectors are commonly 512 bytes, so its page
is 16 of them, and a power cut in the middle of a write can leave some
sectors new and some old. This is a **torn page**. PostgreSQL's defence is
to put a full copy of a page in the log the first time the page changes
after a checkpoint.

### A B-tree finds a row in a few page reads

The usual index is a **B-tree**. PostgreSQL's manual describes its shape.
The bottom level is **leaf pages**: index entries in sorted order, each
pointing to a table row. Each page above holds entries that point to pages
one level down. The single page at the top is the **root**. Alex Petrov, a
committer on the Cassandra database, said in a 2018 talk that the tree
balances itself: every leaf is the same distance from the root.

A lookup starts at the root, picks the entry whose range covers the value
wanted, follows it down, and repeats until it reaches a leaf. Then it
fetches the row from the table.

![A B-tree lookup for the key 14, in a tree of 27 keys with three entries on every page. The root page holds the ranges 1 to 9, 10 to 18 and 19 to 27; the lookup follows 10 to 18. The middle page holds 10 to 12, 13 to 15 and 16 to 18; the lookup follows 13 to 15. The leaf page holds the keys 13, 14 and 15, and the entry for 14 points to a row in a table page. Four pages are read and numbered: root, one middle page of three, one leaf page of nine, and the table page. Leaf pages are linked to their neighbours.](../assets/how-databases-work/btree-lookup.svg)

*One page read per level, then the table page. Illustrative keys.*

The number of index pages read is the depth of the tree, and the depth is
small because each page points to many pages below it. That number is the
**fan-out**. Petrov says the tree's height is a logarithm of the number of
keys, and is the number of disk transfers a lookup needs.

Suppose each page holds 100 entries. One level reaches 100 rows. Two reach
100 × 100 = 10,000. Three reach 10,000 × 100 = 1,000,000. Four reach
1,000,000 × 100 = 100,000,000. So an index on 100 million rows is four
levels deep. In PostgreSQL, where the table is stored apart from its
indexes, a lookup reads four index pages and one table page: five page
reads, against a scan of the whole table.

For any other size, keep multiplying until the reach is at least the row
count. Five million rows are more than three levels reach, so they also
need four.

A **range scan** (all orders from last week, say) is cheap as well. The
entries are sorted and each leaf is linked to its neighbours, so after one
trip down the tree the scan walks along the leaves. SQLite's documentation
notes that the next entry is often on the same page.

### The other design defers the sorting

A B-tree changes pages in place: each write must find its leaf. The other
main design for keeping data sorted by key, the **log-structured merge
tree** (LSM tree), defers that work and does it in batches. Bigtable,
Google's storage system, described one in a 2006 paper.

A write goes to a log, then into a sorted buffer in memory. When the buffer
reaches a set size it is written out as one sorted file, which is never
changed again. So the same key can have versions in several files, and a
delete is written as a marker. A read must look in memory and in the files
and merge what it finds, newer versions hiding older ones. In the
background, **compaction** merges files into fewer, larger ones and drops
the versions that newer ones replaced.

![A log-structured merge tree. A write goes to the log and into a sorted buffer in memory. When the buffer is full it is written out as a new sorted file on disk, which is never changed. Compaction merges several files into fewer, larger ones in the background. A read checks memory and then the files, and merges what it finds.](../assets/how-databases-work/lsm-tree.svg)

*Sort in memory, write whole files, merge later.*

Petrov says what this buys: the LSM tree's writes need no random disk
access.

### The planner chooses between the index and the table

SQL says what you want and not how to get it. The **planner** decides how.
PostgreSQL's planner gives every candidate plan an estimated cost and
picks the cheapest.

An index does not always win. PostgreSQL's manual says fetching rows one at
a time through an index costs much more than reading them in order. On its
example table of 10,000 rows, a query matching 7,000 rows scans the table;
one matching 100 rows, or one row, uses the index.

The planner estimates how many rows will match from statistics that
PostgreSQL's `ANALYZE` command gathers by sampling the table. The manual
calls them "always approximate even when freshly updated". A wrong estimate
gives a wrong plan, with no change to your query.

## What it costs

This page makes no choice of database.
[Relational, document or key-value: which database?](../decisions/which-database.md)
does that. These are the costs built into the mechanism.

- **Every index must be kept in step with the table.** PostgreSQL's manual
  says this adds overhead to changes of the table, and that seldom-used
  ones should be removed. The manual also says a table row can be stored in
  any page, while an index entry that does not fit its leaf can split the page. Petrov: the write must first find that leaf.
- **An index takes space.** Its pages are also kept partly empty: the MySQL
  manual says pages of InnoDB, MySQL's default storage engine, are between
  half and fifteen sixteenths full when rows arrive in random order.
- **Safety costs a flush.** PostgreSQL and InnoDB both let you commit
  without waiting for it. With InnoDB's two relaxed settings, a crash can
  lose up to about a second of transactions.
- **The LSM tree pays in rewriting.** Compaction writes the same data
  again.

## Rough numbers

Each is a default or a documented example, not a measurement of ours.

- **Page size.** PostgreSQL: usually 8 kB. SQLite: 4,096 bytes by default.
  InnoDB: 16 KB by default.
- **Depth.** No passage we read gives one. Our four levels rest on
  the supposed 100 entries a page.
- **Index or scan.** In the PostgreSQL manual's example, scanning a table
  of 345 pages and 10,000 rows is costed at 1.0 for each page and 0.01 for
  each row: (345 × 1.0) + (10,000 × 0.01) = 345 + 100 = 445 units. Fetching
  one row through the index is costed at 8.30. The units are arbitrary, set
  so that one page read in order costs 1.0; they are not time.
- **Compaction.** The tuning guide of RocksDB, an LSM storage engine from
  Meta, works one example and arrives at about 33 bytes written to storage
  for each byte written to the database. It illustrates one configuration.

**No trustworthy number.** The parts of PostgreSQL's manual that we read
do not say how many entries a page holds. We found no measured, dated
comparison of B-tree and LSM write cost on current hardware.

## How it fails

**The plan changes and the query does not.** On 24 October 2020
GitLab.com, a code hosting service, was degraded for 69 minutes for most of
its services. Its own incident report says an automatic job rebuilt an
index on an expression and swapped it in, which left statistics missing for
that index and made every query that used it very inefficient. Running the
statistics again on the table changed the query plan.

Neon, a cloud database service, describes a like failure in its
post-mortem of an outage on 16 May 2025. A scheduled query against a table
of tens of millions of rows changed plan in one region, and began scanning
millions of pages for a few thousand rows. The database's processors
saturated. Running `ANALYZE`, the command that refreshes the statistics,
restored the plan.

It shows as a busy database and a far slower query, with no deploy to
blame.

**There is no index the query can use.** The lookup becomes a full scan,
and its cost grows with the table. Small test data hides this:
PostgreSQL's manual warns that the planner will hardly use an index to pick
1 row of 100. We read no first-party account of an outage from an index
that was never created.

**The index is used and the query is still slow.** PostgreSQL's manual:
matching index entries sit close together, but the rows they point to can
be anywhere in the table, so fetching many of them is a lot of random
access.

**Compaction falls behind.** RocksDB's documentation says that when
flushing or compaction cannot keep up with writes, the engine deliberately
slows or stops them, because otherwise space and read cost would grow
without limit. Discord, a chat service, wrote in 2023 that its Cassandra
database often fell behind on compaction: reads cost more, and it took
servers out of service in turn to let them catch up. We found no
post-mortem of a single dated stall.

**The disk says "flushed" and has not.** PostgreSQL's manual warns that
many solid-state drives do not honour a flush command by default. Around
2018 the PostgreSQL project found that `fsync` errors on Linux and other
systems were not reported the way it had assumed. By default PostgreSQL
now crashes on purpose when a flush of a data file fails, and recovers from
its log. We found no incident report in
which the log itself was the cause.

## Going deeper

**You cannot have all three.** Petrov passes on a conjecture from database
researchers: a store can be tuned for cheap reads, cheap updates or low
memory overhead, and setting a limit on two of them sets a floor under the
third. RocksDB's guide names the same
three as read, write and space **amplification**, and calls compaction the
control that trades among them.

**"LSM is faster for writes" is not settled by what we read.** The paper
that proposed the LSM tree, written in 1995 by Patrick O'Neil and
colleagues, argued from the disk costs of its day, and said plainly that
lookups needing an immediate answer lose efficiency in some cases.
RocksDB's own example writes each byte about 33 times. Take the mechanism,
and measure before believing a ranking.

**Where the row lives differs by engine.** PostgreSQL keeps the table
apart from every index. InnoDB stores the row inside the leaves of the
primary key's B-tree; any other index holds the primary key and looks the
row up a second time.

**Rows or columns.** Everything above stores a row's values together.
Hellerstein and colleagues describe the other layout, each column stored
separately. It suits wide tables queried a few columns at a time, and it
compresses well. Its difficulty is keeping row positions in step across
columns, which the survey calls a big problem for transaction processing
and not for a warehouse that mostly appends.

## Check yourself

<details>
<summary>1. What are the two parts of a database on this page, and what does the second cost?</summary>

A log that makes writes safe: each change is recorded and flushed before
the commit returns. And structures such as B-tree indexes that make reads
fast. Each one must be kept up to date on every write.

</details>

<details>
<summary>2. A table will hold 3 billion rows. Suppose 100 index entries fit on a page and the table is stored apart from the index. How many page reads does one lookup by an indexed key cost?</summary>

Four levels reach 100,000,000 rows, which is too few. Five reach
100,000,000 × 100 = 10,000,000,000, which is enough. So a lookup reads
five index pages and one table page: six.

</details>

<details>
<summary>3. On a Sunday with no deploy, a database's processors go to 100% and one query that took milliseconds starts timing out. What do you suspect and check?</summary>

The planner has changed that query's plan, because its statistics are
stale or missing. Look at the plan the query now gets, which PostgreSQL's
`EXPLAIN` command shows. Refresh the statistics with `ANALYZE`, and see
whether the plan returns.

</details>

## Read or watch next

- **SQLite, "Query Planning"** (one long page). From full scan to index,
  with one running example. We read part.
  [Read](https://www.sqlite.org/queryplanner.html)
- **PostgreSQL manual, "Reliability" and "Write-Ahead Logging"** (about
  ten minutes). What can go wrong under a flush, and the rule. Both read
  in full.
  [Read](https://www.postgresql.org/docs/current/wal-reliability.html)
- **Alex Petrov, "Algorithms Behind Modern Storage Systems"** (49-minute
  talk with a transcript). Both designs side by side. We read part of the
  transcript and did not watch it.
  [Watch or read](https://www.infoq.com/presentations/storage-algorithms/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen. "PostgreSQL
manual" means the documentation served at the `current` address in December
2026, which was version 19.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL manual, [Reliability](https://www.postgresql.org/docs/current/wal-reliability.html), version 19, 2026 | full text read | The durability promise; the caches under a write and `fsync`; sectors of 512 bytes and a page of 16; torn pages; drives that do not honour a flush |
| PostgreSQL manual, [Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html), version 19, 2026 | full text read | The log-first rule; redo after a crash; the log written in order; one flush committing many transactions |
| PostgreSQL manual, [Asynchronous Commit](https://www.postgresql.org/docs/current/wal-async-commit.html), version 19, 2026 | partial read: from the start to the comparison with turning `fsync` off | Committing without waiting for the flush |
| PostgreSQL manual, [WAL Configuration](https://www.postgresql.org/docs/current/wal-configuration.html), version 19, 2026 | partial read: the first six paragraphs | Checkpoints; recovery from the latest one; the full page copy after a checkpoint |
| PostgreSQL manual, [Indexes: Introduction](https://www.postgresql.org/docs/current/indexes-intro.html), version 19, 2026 | full text read | The scan without an index; the book comparison; overhead on every change; removing seldom-used indexes |
| PostgreSQL manual, [B-Tree Indexes](https://www.postgresql.org/docs/current/btree.html), version 19, 2026 | partial read: "B-Tree Structure" in full, most of the two sections after it | Leaf and internal pages; pages linked to neighbours; a full leaf splitting |
| PostgreSQL manual, [Database Page Layout](https://www.postgresql.org/docs/current/storage-page-layout.html), version 19, 2026 | partial read: the overall layout, not the row layout | Fixed-size pages, usually 8 kB; a row stored in any page |
| PostgreSQL manual, [Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html), version 19, 2026 | partial read: the introduction and the basics, through the single-row index scan | What `EXPLAIN` shows; estimated cost and the cheapest plan; statistics from a sample; the 445 and 8.30 figures and their units; 7,000, 100 and one row; index fetches costing more than reading in order |
| PostgreSQL manual, [Statistics Used by the Planner](https://www.postgresql.org/docs/current/planner-stats.html), version 19, 2026 | partial read: single-column statistics up to the first example | `ANALYZE` gathering the statistics; the quotation |
| PostgreSQL manual, [Index-Only Scans and Covering Indexes](https://www.postgresql.org/docs/current/indexes-index-only-scans.html), version 19, 2026 | partial read: the first two paragraphs and the two restrictions | The table kept apart from every index; index entries close together and their rows anywhere in the table |
| PostgreSQL manual, [Examining Index Usage](https://www.postgresql.org/docs/current/indexes-examine.html), version 19, 2026 | partial read: bullets matched by keyword | Small test data: 1 row of 100 |
| SQLite, [Architecture of SQLite](https://www.sqlite.org/arch.html), read 2026 | partial read: the overview and the B-tree and page cache sections | The 4,096 byte default page |
| SQLite, [Atomic Commit In SQLite](https://www.sqlite.org/atomiccommit.html), read 2026 | partial read: hardware assumptions, six sections of the single-file commit, and incomplete disk flushes | A flush taking a lot of time (the quotation) |
| SQLite, [Query Planning](https://www.sqlite.org/queryplanner.html), updated March 2026 | partial read: the overview, four sections on lookups, covering indexes and section 4 | The full table scan and its 7 million row example; SQL saying what and not how; the next entry on the same page |
| MySQL 8.4 manual, [The Physical Structure of an InnoDB Index](https://dev.mysql.com/doc/refman/8.4/en/innodb-physical-structure.html) | full text read | The 16 KB default page; how full pages are kept |
| MySQL 8.4 manual, [Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) | full text read | Rows in the leaves of the primary key's tree; the second lookup |
| MySQL 8.4 manual, [InnoDB Startup Options and System Variables](https://dev.mysql.com/doc/refman/8.4/en/innodb-parameters.html) | partial read: the one entry on flushing the log at commit | About a second of transactions lost with the two relaxed settings |
| Markus Winand, Use The Index, Luke (a web guide to SQL indexes) | could not access: the site's robots file refuses AI clients; text fetched before that was noticed supports nothing | Nothing |
| Hellerstein, Stonebraker and Hamilton, [Architecture of a Database System](https://perspectives.mvdirona.com/content/binary/ArchitectureOfDatabaseSystem.pdf), 2007, the copy on a co-author's site | partial read: about 40 lines on the log manager and the paragraph on column stores, of 119 pages; three sentences on the buffer pool in sections 2.1.4, 4.4.2 and 4.5 (fact checker, round 2) | The commit rule; the log's part in undoing unfinished work; column layout; reads served from pages in memory |
| Chang and others, [Bigtable: A Distributed Storage System for Structured Data](https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf), 2006, Google's copy | partial read: the file format in section 4, sections 5.3 and 5.4, and part of section 6 | The log-structured write and read path; files never changed; delete markers; compaction |
| O'Neil, Cheng, Gawlick and O'Neil, "The Log-Structured Merge-Tree", written 1995, the first author's own copy | partial read: the abstract, the start of the introduction and the opening of section 2 | Deferring and batching index changes; the argument from disk cost; lookups losing efficiency in some cases |
| RocksDB wiki, [RocksDB Tuning Guide](https://github.com/facebook/rocksdb/wiki/RocksDB-Tuning-Guide), read 2026 | partial read: amplification factors and the worked example | The three amplification factors; compaction as the control; the figure of about 33 |
| RocksDB wiki, [Write Stalls](https://github.com/facebook/rocksdb/wiki/Write-Stalls), read 2026 | partial read: the introduction, causes, and non-blocking writes | Writes slowed or stopped when compaction falls behind, and why |
| Alex Petrov, [Algorithms Behind Modern Storage Systems](https://www.infoq.com/presentations/storage-algorithms/), QCon San Francisco, 2018 | partial read: the official transcript's sections on on-disk structures, LSM trees, B-trees and the closing trade-off (fact checker, round 1); video not watched | The self-balancing tree; fan-out; height as a logarithm and as disk transfers; changed pages held in memory before they reach disk; a write must find its leaf; no random disk access on an LSM write; versions of a key in several files, and merging on read; the conjecture about reads, updates and memory |
| GitLab, [2020-10-24: Increased backend errors](https://gitlab.com/gitlab-com/gl-infra/production/-/work_items/2885), 2020 | full text read of the issue body; comments not read (fact checker, round 1) | The GitLab.com incident |
| Bojin and Sherman, Neon, [Delayed Start Compute Operations: Triggering Event](https://neon.com/blog/delayed-start-compute-operations-triggering-event), 2025 | partial read: the summary, architecture, chain of events and the first two remedies | The Neon incident |
| Bo Ingram, Discord, [How Discord Stores Trillions of Messages](https://discord.com/blog/how-discord-stores-trillions-of-messages), 2023 | partial read: the passage on compactions (read in full for the earlier page on choosing a database) | Falling behind on compactions |
| PostgreSQL wiki, [Fsync Errors](https://wiki.postgresql.org/wiki/Fsync_Errors), last edited 2023 | partial read: the introduction, current status and closing history | The 2018 finding |
| PostgreSQL manual, [Error Handling](https://www.postgresql.org/docs/current/runtime-config-error-handling.html), version 19, 2026 | partial read: the entry on `data_sync_retry` (fact checker, round 1) | The server crashing on a failed flush, and recovering from its log |

**Our own reasoning, not taken from a source:**

- The sentence that a database is a log plus structures for reading, and
  the general form "every structure that speeds a read is paid for on each
  write". The sources say it of indexes and of compaction; Petrov's
  conjecture, under Going deeper, is the nearest general statement.
- The plain definitions of write, read, commit and flush, and setting the
  flush problem out as two bad options. The facts in it are the manuals'.
- Tying the log's sequential writes to the one-machine page.
- The supposed 100 entries a page, the arithmetic from it, the rule for
  sizes between two levels, the five and six page reads, and the second
  self-check answer.
- The name "torn page" for what the manual calls a partial page write.
- That a wrong estimate gives a wrong plan with no change to the query.
- The picture of the lookup for key 14, and its keys.
- The summary of how a plan change shows, and the third self-check answer,
  drawn from the two incidents.
- "Take the mechanism, and measure before believing a ranking."

We could not open Douglas Comer's 1979 survey of B-trees, or Markus
Winand's web guide "Use The Index, Luke", whose robots file refuses AI
clients. Two books often
recommended on this subject, by Alex Petrov and by Martin Kleppmann, were
not opened, and nothing here rests on them. The research notes for this
page are kept in the project repository.
