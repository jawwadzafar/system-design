---
title: "What does a transaction promise?"
slug: transactions
type: building-block
stage: building-blocks
learned:
  - "State the four promises of a transaction, and say which of them the log keeps."
  - "Name the anomaly a given pair of overlapping transactions produces, and the levels that rule it out."
  - "Say what your database's default isolation level is called, and what it still lets through."
summary: "A transaction makes a group of changes all-or-nothing and durable through the log, but isolation from other transactions comes in levels, and the default level is rarely the strongest."
minutes: 14
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/transactions/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/transactions/comprehension-1.md
last_reviewed: 2026-12-24
---

# What does a transaction promise?

## The short version

**A transaction is a group of changes the database treats as one: all of
them happen or none do, and everyone else sees them whole or not at all.**

The first half is kept by the database's log. The second half, isolation
from transactions running at the same time, is a menu of levels. In four
of the five databases this page looks at, the default is not the strongest
level, and what it lets through is wrong data with no error.

Know which level you run at, and what its name means in your database.

## Before you read

- [What can one machine do?](one-machine.md): scattered disk writes can
  become writes at the end of one file, a log.
- [What happens to one request?](one-request.md): each call to a database
  is a wait for your code.
- The step before this one, on how a database stores data: each change is
  flushed to the log before the database replies "committed".

## In plain words

A **transaction** is a group of reads and writes that you ask the database
to treat as one step. It ends in one of two ways. A **commit** makes every
change permanent. An **abort**, also called a rollback, discards them all.

One example runs through this page. A customer has two bank accounts, A and
B, with 50 in each. Moving 40 from A to B is two writes: take 40 from A,
add 40 to B. A crash between the two writes must not leave the 40 missing,
and a report that runs between them must not see it missing.

![A transfer of 40 from account A to account B inside a transaction. It starts with 50 in each account. A commit leaves A at 10 and B at 90. An abort or a crash leaves both at 50. The half-done state, A at 10 and B at 50, is never left behind and never shown to anyone else.](../assets/transactions/all-or-nothing.svg)

*Two ways out, and no third. Illustrative amounts.*

A transaction makes four promises, known by their initials as **ACID**.

- **Atomicity.** All of the changes happen, or none do.
- **Consistency.** The transaction takes the data from one state that
  satisfies your rules to another that does. The rules are yours, such as
  "the two accounts never total less than zero". This is not the
  consistency of copies of data on several machines, which
  [How fresh do reads need to be?](../decisions/how-consistent.md) covers.
- **Isolation.** Transactions running at the same time do not see each
  other's unfinished work. In its full form, the result is the same as if
  they had run one at a time, in some order. That full form is called
  **serializable**.
- **Durability.** Once the database has acknowledged the commit, the change
  survives a crash.

## How it works

### The log keeps atomicity and durability

The previous step showed that a database flushes a record of each change
to its log before it replies "committed". Jim Gray, a database researcher,
set out the rest in a 1981 paper.

Each log record carries the name of the transaction, the item changed, its
old value and its new value. The commit is itself a record written to the
log. To abort, the database goes through the transaction's records and puts
each old value back. After a crash it redoes committed changes that were
lost, and undoes the changes of transactions that were incomplete.

So a transfer is durable once its commit record is on disk, and atomic
because one that never committed is undone.

### Isolation is the hard promise: five ways to collide

The log does nothing for two transactions that are both in flight. Five
collisions between them, called **anomalies**, follow. Three of the names
are the SQL standard's. The other two, and the examples these are modelled
on, come from a 1995 paper by Berenson and five co-authors, Gray among
them, that criticised the SQL standard's definitions.

- **Dirty read.** A report sums the accounts while the transfer is half
  done. It reads A = 10 and B = 50: a total of 60, not 100. It has read a
  change that was not committed.
- **Non-repeatable read.** A transaction reads A = 50. The transfer
  commits. The same transaction reads A again and gets 10. Both values
  were committed, at different moments.
- **Lost update.** Two deposits arrive for A, of 20 and of 30. Both read
  50. One writes 70, the other writes 80, and both commit. A holds 80 where
  it should hold 100.
- **Phantom.** A transaction asks for all of the customer's accounts and
  gets two rows. Another transaction opens a third account and commits. The
  first runs the same query again and gets three. No row it had read
  changed. The set of rows matching its condition did.
- **Write skew.** Say the bank lets either account go below zero so long
  as the two together do not. Two withdrawals of 90 arrive, one from each
  account. Each reads both balances, finds a total of 100, sees that
  100 − 90 leaves 10, and goes ahead. But each account goes from 50 to
  50 − 90 = −40, and the total is −80.

![A timeline of a lost update. Transaction 1 and transaction 2 both read account A as 50. Transaction 1 writes 70 and commits. Transaction 2 writes 80, worked out from the 50 it read earlier, and commits. The stored value ends at 80 where it should be 100: the deposit of 20 is lost.](../assets/transactions/lost-update.svg)

*A lost update. Time runs downward.*

![A timeline of write skew. Transaction 1 and transaction 2 each read both accounts and find a total of 100, so each decides a withdrawal of 90 is allowed. Transaction 1 writes minus 40 to account A and commits. Transaction 2 writes minus 40 to account B and commits. The total ends at minus 80 and the rule is broken, although the two transactions wrote different rows.](../assets/transactions/write-skew.svg)

*Write skew. The two transactions never write the same row.*

### Each level rules out some of the five

The SQL standard names four **isolation levels**: read uncommitted, read
committed, repeatable read and serializable. The first three are defined
by which of three anomalies must not happen: dirty read, non-repeatable read and phantom. Lost update and write skew are
not in the standard's table. Read uncommitted, the weakest, allows a dirty
read too, and is left out of the table below.

Berenson's paper describes a level the standard does not name. Under
**snapshot isolation** every read sees the committed data as it stood when
the transaction started. A commit succeeds only if no transaction that ran
at the same time, and has already committed, wrote something this one also
wrote.

Apply that rule to the two pictures. In the lost update both transactions
wrote A, and transaction 1 committed first, so transaction 2's write at
step 4 is refused. In the write skew one wrote A and the other wrote B.
The rule finds no row with two writers and lets both commit.

| Level | Rules out | Still lets through |
|---|---|---|
| Read committed | Dirty read | Non-repeatable read, lost update, phantom, write skew |
| Repeatable read, as the standard defines it | Dirty read, non-repeatable read | Phantom. Lost update and write skew are not named; Berenson's paper says the ban on non-repeatable read, read broadly as it argues was meant, rules out both |
| Snapshot isolation | Dirty read, non-repeatable read, lost update | Write skew, and some phantoms |
| Serializable | All five | None of the five |

Berenson's example of a phantom still possible under snapshot isolation
uses inserts: two transactions each add a row, and the two rows
together break a rule.

Your database may deliver something else under these names. "How it
fails" lists cases.

### Two ways to build it: locks, or several versions of a row

**Locks.** A transaction takes a shared lock on an item before reading it
and an exclusive lock before writing it. Two locks on one item conflict if
either is exclusive, and the later request waits. In Berenson's table of
lock rules, the serializable level holds every lock to the end of the
transaction. The weaker levels release some or all read locks early; the
weakest takes none.

Follow the transfer. Its exclusive lock on A is held to the end, so a
report asking for A mid-transfer waits: no dirty read. At read committed
the report drops its shared lock once it has read, the transfer can change
A and commit, and the report's second read gets 10. Hold the shared lock
to the end and the transfer waits instead. A phantom needs more, because
the third account does not exist to be locked: the lock must cover a
condition, and so every row that would match it.

**Versions.** The database keeps several versions of a row, and a reader is
given the version that was committed as of its **snapshot**, a fixed
moment. PostgreSQL's manual states the gain: "reading never blocks writing
and writing never blocks reading". A snapshot per statement gives read
committed. One for the whole transaction gives snapshot isolation. Writers
still collide: in PostgreSQL a second writer of a row waits for the first. If the first commits, then at read committed the
second goes on, working on the new version. At repeatable read, which is
PostgreSQL's name for snapshot isolation, the second is rolled back.

**Versions plus a check.** PostgreSQL's serializable level runs on
snapshots and adds a check on what each transaction read. Dan Ports and
Kevin Grittner, who built it, give the pattern it looks for: a transaction that read something a concurrent one wrote, and
also wrote something a concurrent one read. In the write skew picture
both transactions fit, since each read the row the other went on to write.
One of them is aborted. They add that the check sometimes aborts a
transaction that would have been harmless.

## What it costs

This page chooses no level and no database; for the second see
[Relational, document or key-value: which database?](../decisions/which-database.md)

- **Waiting.** Under locks, a conflicting request waits. PostgreSQL's
  manual says it waits with no time limit unless a deadlock, described
  next, is found. A transaction left open, for user input say, blocks
  others.
- **Deadlocks.** Two transfers update the same two account rows in opposite
  orders. Each holds the lock the other wants, and neither can go on. This
  is a **deadlock**. PostgreSQL and InnoDB, the storage engine of MySQL,
  both detect it and abort one of the two. InnoDB's detection can be
  switched off.
- **Refusals you must retry.** After a deadlock, or a **serialization
  failure** (a refusal by the commit rule or the check above), the
  database has aborted your transaction. PostgreSQL's manual says the
  application must be ready to run it again; MySQL's says the same of
  deadlocks. PostgreSQL's adds that the retry repeats the whole transaction from the start, and
  that anything read in the failed attempt must be discarded. If your
  transaction also did something outside the database, the retry does it
  again:
  [How do you make a retry safe?](../decisions/idempotency.md)
- **Throughput.** Oracle's manual warns that running many applications at
  its serializable level can seriously reduce throughput.

## Rough numbers

The defaults first, each from the vendor's own documentation.

- **PostgreSQL**: read committed (manual for version 19, read December
  2026).
- **MySQL with InnoDB**: repeatable read (manual for 8.4; Jepsen's 2023
  report says the same of 8.0.34).
- **Oracle Database**: read committed (manual for 19c).
- **SQL Server**: read committed, built with locks (page updated November 2026; its views for SQL Server 2022 and 2025 agree).
- **SQLite**: serializable, achieved by allowing one writer at a time (page last updated April 2022, read December 2026).

**How common that is.** Peter Bailis and colleagues surveyed the
default and strongest isolation levels of 18 databases as of January 2013, for a paper published in
2014. Three had serializable as the default, and eight did not offer it.

**What the strong level costs.** Ports and Grittner report that
PostgreSQL's serializable level cost less than 7% against snapshot
isolation in their own benchmarks on version 9.1, in 2012. We did not read
the benchmark sections.

**No trustworthy number.** We print no general figure for how long a commit takes, how often transactions wait or deadlock, or what share must be retried at serializable. Our sources hold two, both too narrow to generalise: Gray in 1981 cites about one transaction in 1,000 waiting, and Ports and Grittner report a serialization failure rate well under 1% in their 2012 benchmarks.

## How it fails

**The name gives less than it says.** Hermitage, a test suite that Martin
Kleppmann started in 2014 to pin down what databases mean by their level
names, and Jepsen, a project that tests databases against the guarantees
they claim, record three cases.

- PostgreSQL's "repeatable read" is snapshot isolation, as its own manual
  says. It lets write skew through.
- MySQL's "repeatable read", the default, lets a lost update through.
  Jepsen showed it on version 8.0.34 in December 2023 and listed it as
  unresolved.
- Oracle's "serializable" behaved as snapshot isolation in Hermitage's
  tests, which name Oracle 11g release 2 and carry no date (the project
  began in 2014). Ports and Grittner said the same in 2012. We found no test
  of a later version. Oracle's 19c manual does not use those words.

None of these raises an error. Ports and Grittner write that anomalies under snapshot isolation typically appear as silent data corruption, often found much later and hard to reproduce.

**The database does not deliver the level.** In June 2020 Jepsen reported
that PostgreSQL 12.3, on one machine with no crash and no network fault,
committed transactions at serializable whose results no one-at-a-time
order explains. With three concurrent transactions the conflict check
could blame the wrong one. The fault was confirmed in five versions.

**The transaction is drawn too small.** A 2017 study by Todd Warszawski and
Peter Bailis of Stanford examined 12 self-hosted shop applications and
found 22 flaws, such as spending a gift voucher more often than its limit
by sending requests at once. In 17 of them the application had not put the
whole operation inside one transaction. Those happen even at the strongest
level.

**The retries run out.** Nirvana, an insurance technology company, wrote in
2024 about a service that ran at PostgreSQL's serializable level and
retried up to 30 times. On its first day it recorded over 1 million
requests, 1.9 million serialization errors and about 1,000 transactions
that failed every retry. Many transactions updated the same row. Later, a
scan of a ten-row table marked the whole table as read, so unrelated
transactions were judged to conflict.

**The commit was not flushed.** Whether the log reaches disk at commit is
a setting. In Jepsen's 2023 report on MySQL 8.0.34, the database lost no
committed transaction in a crash test at its default flush setting, and
lost data when set to flush only periodically.

We found no first-party account of money spent twice in which a weak
isolation level is named as the cause.

## Going deeper

**Is snapshot isolation allowed to be called repeatable read?**
PostgreSQL's manual says yes: the standard sets minimum protections.
Jepsen's 2020 report says PostgreSQL's level is weaker than repeatable
read as researchers later formalised it, and that the standard is ambiguous
enough to permit the name. Berenson's paper shows why no ranking settles
it: snapshot isolation and lock-based repeatable read each allow something
the other forbids.

**Ruling out three anomalies is not serializable.** Berenson's paper calls
that belief a common misconception, and write skew is the counter-example.

**Consistency depends on isolation.** Bailis ties the two together: when
each transaction runs as if alone, correct transactions keep the data
correct, and below serializable that is not guaranteed in general.

**One statement or two.** At read committed, PostgreSQL's manual says, an
`UPDATE` that finds its row changed by a transaction that has since
committed re-checks its condition and then works on the new version. So
arithmetic done inside one `UPDATE` is not lost. A value read first and
written back later can be: Hermitage's test of PostgreSQL 9.3.5 at read
committed shows the first write overwritten.

A transaction that spans several machines needs more than one log, and is
a later step on the path.

## Check yourself

<details>
<summary>1. What does a transaction promise, and which promise comes in levels?</summary>

Its changes happen all or not at all, keep your rules, are hidden from
other transactions until done, and survive a crash once committed.
Isolation comes in levels, and the default is usually not the strongest.

</details>

<details>
<summary>2. A clinic requires one doctor on call. Two doctors each ask to go off call at the same moment; each request checks that two are on call, then updates its own row. The database is PostgreSQL at its default. What can happen?</summary>

Write skew: both checks pass, both rows change, nobody is on call. Read
committed allows it, and so does PostgreSQL's repeatable read. Serializable
aborts one request, which must then be retried.

</details>

<details>
<summary>3. A shop on MySQL at its default level reads a customer's points, adds to them in code and writes the total back. Under load some additions vanish, with no error. What went wrong?</summary>

A lost update. Two requests read the same total and the later write
replaced the earlier one. MySQL's default, repeatable read, lets this
through, so the name did not protect you.

</details>

## Read or watch next

- **PostgreSQL manual, "Transaction Isolation"** (about 4,000 words). What
  each level does in one real database, with worked examples. Read in full.
  [Read](https://www.postgresql.org/docs/current/transaction-iso.html)
- **Berenson and others, "A Critique of ANSI SQL Isolation Levels"** (13 dense pages). Where two of the anomaly names and snapshot isolation come
  from. Read in full.
  [Read](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-51.pdf)
- **Hermitage** (five minutes for the table). Names against behaviour,
  database by database. We read the table and its legend.
  [Read](https://github.com/ept/hermitage)
- **Jepsen, "PostgreSQL 12.3"** (about 3,000 words). How a level's claim is
  tested, and what a failure looks like. We read part.
  [Read](https://jepsen.io/analyses/postgresql-12.3)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures inside the sources were not seen. "PostgreSQL manual" means
the documentation served at the `current` address in December 2026, which
was version 19.

| Source | Access | Used for |
|---|---|---|
| Berenson, Bernstein, Gray, Melton, O'Neil and O'Neil, [A Critique of ANSI SQL Isolation Levels](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-51.pdf), 1995, Microsoft Research's copy | full text read: all five sections. Tables 2 and 4 re-read legibly by the fact checker, 2026-12-24 | Two of the anomaly names, that the other three are the standard's, and the examples ours are modelled on (the total of 60, the two withdrawals of 90); the standard's three anomalies and what read uncommitted allows; what read committed permits; the broad reading of non-repeatable read ruling out lost update and write skew; snapshot isolation, its commit rule, what it prevents and allows, and phantoms sometimes possible under it through inserted rows; shared and exclusive locks, which locks each level holds and for how long, and the lock on a condition; snapshot isolation and lock-based repeatable read each allowing what the other forbids; the misconception |
| Jim Gray, [The Transaction Concept: Virtues and Limitations](https://jimgray.azurewebsites.net/papers/theTransactionConcept.pdf), 1981, the Jim Gray archive | partial read: the abstract, the introduction, the general model, and "Logging and locking" in full, of 25 pages | Two outcomes, commit or abort; consistency as rules about the data; what a log record carries; commit as a log record; undo and redo; locks that conflict and wait; about one transaction in 1,000 waiting |
| PostgreSQL manual, [Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html), version 19, 2026 | full text read | The standard's four levels and how they are defined; serializable as some one-at-a-time order; the default; repeatable read as snapshot isolation; the second writer waiting, then going on at read committed or being rolled back at repeatable read; arithmetic inside one `UPDATE` not being lost; retrying the whole transaction; the `UPDATE` that re-checks its condition; the standard setting minimum protections |
| PostgreSQL manual, [Introduction to concurrency control](https://www.postgresql.org/docs/current/mvcc-intro.html), version 19, 2026 | full text read | Several versions and snapshots; the quotation |
| PostgreSQL manual, [Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html), version 19, 2026 | full text read | The log flushed before the data files change; redo after a crash |
| PostgreSQL manual, [Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html), version 19, 2026 | partial read: the subsection on deadlocks only | Waiting with no time limit; the open transaction; the two transfers in opposite orders; detection; retry after a deadlock |
| PostgreSQL manual, [tutorial: Transactions](https://www.postgresql.org/docs/current/tutorial-transactions.html), version 19, 2026 | partial read: the opening, up to the first example | All-or-nothing; unfinished work hidden from others; durability once acknowledged; a bank transfer as the example |
| MySQL 8.4 manual, [Transaction Isolation Levels](https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html) | full text read by the researcher. The site refused fact check 1 and answered fact check 2, both on 2026-12-24; the passage on the default read | The InnoDB default |
| MySQL 8.4 manual, [Deadlocks in InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html) | full text read by the researcher: the section page, not its three sub-pages. The site refused fact check 1 and answered fact check 2, both on 2026-12-24; the passage on detection and retry read | Detection and abort of one transaction; being ready to retry |
| Oracle Database 19c Concepts, [Data Concurrency and Consistency](https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/data-concurrency-and-consistency.html) | partial read: the introduction, read consistency, the overview of levels and the prose on serializable; not the locking half | The default; the warning on throughput; that the manual does not call its serializable level snapshot isolation |
| Microsoft, [SET TRANSACTION ISOLATION LEVEL](https://learn.microsoft.com/en-us/sql/t-sql/statements/set-transaction-isolation-level-transact-sql), updated November 2026 | partial read: the arguments section, in the views for SQL Server 2022 and 2025 | The default and its locks |
| SQLite, [Isolation In SQLite](https://www.sqlite.org/isolation.html), last updated 2022-04-18, read 2026 | partial read: about the first half | Serializable by one writer at a time |
| Ports and Grittner, [Serializable Snapshot Isolation in PostgreSQL](https://drkp.net/papers/ssi-vldb12.pdf), 2012, an author's own copy | partial read: the abstract, section 1, part of sections 2 and 3; not the implementation or benchmark sections | Tracking reads, the pattern the check looks for and aborting on it; harmless transactions aborted; write skew escaping a check on rows; silent corruption under snapshot isolation; Oracle's level in 2012; the figure of less than 7%; a failure rate well under 1% in their benchmarks |
| Bailis and others, [Highly Available Transactions: Virtues and Limitations](http://www.bailis.org/papers/hat-vldb2014.pdf), 2014, an author's own copy | partial read: the abstract, the start of the introduction and the text around Table 2 | Three of 18 databases serializable by default, eight not offering it |
| Peter Bailis, [When is "ACID" ACID? Rarely.](http://www.bailis.org/blog/when-is-acid-acid-rarely/), 2013 | partial read: the opening, the table and the paragraph after it | Isolation in full as one-at-a-time; consistency depending on it |
| Kyle Kingsbury, Jepsen, [PostgreSQL 12.3](https://jepsen.io/analyses/postgresql-12.3), 2020 | partial read: the abstract, background, the cause of the bug and the start of the discussion; diagrams not seen | The serializable fault, its versions and its cause; repeatable read as snapshot isolation and the argument over the name |
| Alvaro and Kingsbury, Jepsen, [MySQL 8.0.34](https://jepsen.io/analyses/mysql-8.0.34), 2023 | partial read: the abstract, the opening of two sections, lines of the summary table and one paragraph on crashes | Repeatable read as the default of 8.0.34; lost update at repeatable read, listed unresolved; the crash test at two flush settings |
| Martin Kleppmann and contributors, [Hermitage](https://github.com/ept/hermitage), started 2014, read 2026 | partial read: the introduction, the results table and its legend. The table does not state the versions tested; the test files do: PostgreSQL 9.3.5, MySQL 5.6.21, Oracle 11g release 2 (the first lines of those three files and the PostgreSQL lost-update test read by the fact checker, 2026-12-24) | Its purpose; PostgreSQL repeatable read and Oracle serializable as snapshot isolation; MySQL repeatable read not preventing lost update; the lost update at PostgreSQL's read committed; the Oracle version tested |
| Warszawski and Bailis, [ACIDRain](http://www.bailis.org/papers/acidrain-sigmod2017.pdf), 2017, an author's own copy | partial read: the abstract and passages found by search | The 12 applications, 22 flaws and 17 from the transaction's scope; the voucher |
| Sarthak Agrawal, Nirvana, [Investigating serialization anomalies in PostgreSQL](https://www.nirvanatech.com/blog/investigating-serialization-anomalies-in-postgresql), 2024 | partial read: most of the post, not its final section or its images | The retry storm and its two causes |

**Our own reasoning, not taken from a source:**

- The picture of the levels as a menu, and the advice to know which level
  you run at and what its name means there.
- The sentence that the consistency in ACID is not the
  consistency of copies. It follows from Gray's definition; no source we
  read states the contrast.
- Carrying one bank example through all five anomalies. The amounts in the
  lost update, the non-repeatable read of 50 then 10, and the third account
  in the phantom are ours, on the pattern of Berenson's examples.
- "Four of the five databases this page looks at", counted from the list of
  defaults.
- The sentence that the log does nothing for two transactions in flight.
- The link from a retried transaction to work done outside the database.
- Walking the commit rule, the lock rules and the serializable check
  through our own example and pictures. The rules are the sources'; the
  walks are ours.
- The three self-check questions and their answers. The clinic follows an
  example in Ports and Grittner's paper.

We could not open the 1983 paper by Theo Haerder and Andreas Reuter on
database recovery, so this page says nothing about where the word ACID
comes from. We could not open the 2008 paper by Michael Cahill and
colleagues on serializable snapshot isolation, or his thesis. One
exchange's statement about a theft by concurrent transfers is known to us
only as quoted in the 2017 study, and we left it out. Two books often
recommended on this subject, by Martin Kleppmann and by Jim Gray and
Andreas Reuter, were not opened, and nothing here rests on them. The
research notes for this page are kept in the project repository.
