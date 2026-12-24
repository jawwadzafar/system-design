# Research notes: "What does a transaction promise?" (written sources)

Researcher pass over written sources for step 13 of the path, a building block page (slug
`transactions`). Talks, slides and first-party incident reports are in `talks-and-incidents.md`;
they are cross-referenced here as T-rows and I-rows. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with one plain request under a generic
client name and its text (HTML stripped of tags, PDFs through `pdftotext`) was read directly, not
through a summarising tool. Two web searches were used only to find candidates; nothing is cited
from a search digest. Long documents were read by section: each row says which sections. Figures
and images were not seen, so no value that lives only in a figure is cited. Before fetching from a
personal or project site its robots file was read: jepsen.io disallows only its `/llm/` path
(not fetched); bailis.org and drkp.net allow everything public; martin.kleppmann.com serves a
content-signals preamble with no signal line and no disallow line, so it restricts nothing (only
one talk page was read there, see `talks-and-incidents.md`). Where a site refused the request the
source is logged `could not access` and no other route was tried.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple logic of my own from verified inputs.

Quotations are for the fact checker to locate passages. They are **for checking, not for the
page**. Each is under 25 words.

**Scope reminder.** Transactions across several machines are a later step: one sentence at most.
`how-consistent` owns "consistency" between copies of data; this page only has to say the C in
ACID is a different word.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | "A Critique of ANSI SQL Isolation Levels" (technical report MSR-TR-95-51; the SIGMOD 1995 paper) | Berenson, Bernstein, Gray, Melton, E. O'Neil, P. O'Neil | 1995 | https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-95-51.pdf (Microsoft Research, employer of three authors) | 1 | full text read | All sections 1 to 5 as extracted text. Tables 1 and 3 were legible. Table 2 and Table 4 extracted with columns scrambled: Table 2 was readable row by row, Table 4 was not, so nothing is cited from Table 4. Figure 2 was not seen as a picture. |
| S2 | "The Transaction Concept: Virtues and Limitations" (Tandem TR 81.3; VLDB 1981) | Jim Gray | 1981 | https://jimgray.azurewebsites.net/papers/theTransactionConcept.pdf (the Jim Gray archive hosted by Microsoft, his later employer; 25 pages) | 1 | partial read | Abstract, "Introduction: What is a transaction?", "A general model of transactions", the opening of "NonStop", "Update in place", "Time-domain addressing", the whole of "Logging and locking", the short summary after it. Not read: most of NonStop, nested and long-lived transactions, programming languages. |
| S3 | "Principles of Transaction-Oriented Database Recovery" (ACM Computing Surveys 15(4)), the paper that coined ACID | Theo Haerder, Andreas Reuter | 1983 | https://dl.acm.org/doi/10.1145/289.291 | 1 | could not access | The publisher's page answered 403. No author- or employer-hosted copy was found. Not even the abstract was read. |
| S4 | PostgreSQL documentation, 13.2 "Transaction Isolation" | PostgreSQL Global Development Group | page title says version 19 ("current" on the date read) | https://www.postgresql.org/docs/current/transaction-iso.html | 1 | full text read | The whole page: the table of levels and all three subsections. |
| S5 | PostgreSQL documentation, 13.1 "Introduction" (to concurrency control, MVCC) | same | version 19 | https://www.postgresql.org/docs/current/mvcc-intro.html | 1 | full text read | The whole page (three paragraphs). |
| S6 | PostgreSQL documentation, 28.3 "Write-Ahead Logging (WAL)" | same | version 19 | https://www.postgresql.org/docs/current/wal-intro.html | 1 | full text read | The whole page. |
| S7 | PostgreSQL documentation, 13.3 "Explicit Locking" | same | version 19 | https://www.postgresql.org/docs/current/explicit-locking.html | 1 | partial read | Only subsection 13.3.4 "Deadlocks". |
| S8 | PostgreSQL documentation, tutorial 3.4 "Transactions" | same | version 19 | https://www.postgresql.org/docs/current/tutorial-transactions.html | 1 | partial read | The explanatory opening (about 450 words) up to the first BEGIN example. Savepoints not read. |
| S9 | MySQL 8.4 Reference Manual, InnoDB section "Transaction Isolation Levels" | Oracle | manual for 8.4 | https://dev.mysql.com/doc/refman/8.4/en/innodb-transaction-isolation-levels.html | 1 | full text read | The whole section. |
| S10 | MySQL 8.4 Reference Manual, section "Deadlocks in InnoDB" | Oracle | manual for 8.4 | https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html | 1 | full text read | The whole section page (the three sub-pages were not read). |
| S11 | Oracle Database 19c *Concepts*, "Data Concurrency and Consistency" | Oracle | manual for 19c | https://docs.oracle.com/en/database/oracle/oracle-database/19/cncpt/data-concurrency-and-consistency.html | 1 | partial read | Introduction, "Multiversion read consistency", the table of read phenomena and the sentence after it, the overview of isolation levels, the first paragraphs of "Read Committed Isolation Level", the prose of "Serializable Isolation Level". The long worked tables and the whole locking half of the chapter were not read. |
| S12 | SQL Server documentation, "SET TRANSACTION ISOLATION LEVEL (Transact-SQL)" | Microsoft | page metadata: dated 2025-09-26, updated 2026-11-02; view for SQL Server 2022 | https://learn.microsoft.com/en-us/sql/t-sql/statements/set-transaction-isolation-level-transact-sql | 1 | partial read | The arguments section: READ COMMITTED, REPEATABLE READ, SNAPSHOT (opening), SERIALIZABLE. Remarks and examples skimmed only. |
| S13 | "Isolation In SQLite" | SQLite project | undated | https://www.sqlite.org/isolation.html | 1 | partial read | From the top through the paragraph on WAL mode and snapshot isolation (about the first half). The second half, on changes within one connection, was not read. |
| S14 | "SQLite is Transactional" | SQLite project | undated | https://www.sqlite.org/transactional.html | 1 | full text read | The whole short page. |
| S15 | "Serializable Snapshot Isolation in PostgreSQL" (VLDB 2012) | Dan Ports, Kevin Grittner | 2012 | https://drkp.net/papers/ssi-vldb12.pdf (Ports's own site; 12 pages) | 1 | partial read | Abstract, section 1, section 2 through the start of example 2, and the paragraphs of section 3 that define the "dangerous structure" and false positives. Implementation sections 4 to 8 not read; the benchmark figures were not seen. |
| S16 | "Serializable Isolation for Snapshot Databases" (SIGMOD 2008) and Cahill's thesis | Michael Cahill, Uwe Roehm, Alan Fekete | 2008 / 2009 | https://ses.library.usyd.edu.au/handle/2123/5353 (University of Sydney repository, the thesis) | 1 | could not access | The repository answered 403 with a challenge page. No author-hosted copy of the paper was found. What these notes say about the technique comes from S15 and S20, which describe it. |
| S17 | PostgreSQL wiki, "SSI" | PostgreSQL community | undated | https://wiki.postgresql.org/wiki/SSI | 1 | partial read | Only the overview (three paragraphs). The worked examples were not read. |
| S18 | "Highly Available Transactions: Virtues and Limitations" (VLDB 2014) | Bailis, Davidson, Fekete, Ghodsi, Hellerstein, Stoica | 2014 | http://www.bailis.org/papers/hat-vldb2014.pdf (Bailis's own site) | 1 | partial read | Abstract, the start of the introduction, and the part of section 3 around Table 2 including the table's rows and legend. The rest (the taxonomy, algorithms, evaluation) not read. |
| S19 | "When is 'ACID' ACID? Rarely." (blog post, the survey behind S18's table) | Peter Bailis | 22 Jan 2013 | http://www.bailis.org/blog/when-is-acid-acid-rarely/ | 1 | partial read | Opening, the table and its legend, the first paragraph after. Footnotes not read. |
| S20 | "PostgreSQL 12.3" (Jepsen analysis) | Kyle Kingsbury | 2020-06-12 | https://jepsen.io/analyses/postgresql-12.3 | 1 | partial read | Abstract, background, the first part of test design, the opening of results, the paragraphs on the cause of the bug, the discussion's first paragraph and the last recommendation. The anomaly diagrams were not seen. |
| S21 | "MySQL 8.0.34" (Jepsen analysis) | Peter Alvaro, Kyle Kingsbury | 2023-12-19 | https://jepsen.io/analyses/mysql-8.0.34 | 1 | partial read | Abstract, first two paragraphs of background, the opening of 3.3 "Lost Update at Repeatable Read", the opening of 3.6 on RDS, and single lines of the summary table found by search. Most of the body was not read. |
| S22 | Jepsen consistency pages: index and "Snapshot Isolation" | Jepsen | undated | https://jepsen.io/consistency and https://jepsen.io/consistency/models/snapshot-isolation | 1 | partial read | The index page in full; the snapshot isolation page from the second paragraph to "A Range of Snapshot Isolations". The clickable map of models is an image and was not seen. |
| S23 | Hermitage: "Testing transaction isolation levels" (README) | Martin Kleppmann and contributors | started 2014; file as on the default branch on the date read | https://github.com/ept/hermitage (README read as raw text) | 1 | partial read | Introduction, the results table and its legend (the first 90 lines). The per-database test files were not read. |
| S24 | "ACIDRain: Concurrency-Related Attacks on Database-Backed Web Applications" (SIGMOD 2017) | Todd Warszawski, Peter Bailis | 2017 | http://www.bailis.org/papers/acidrain-sigmod2017.pdf (Bailis's own site) | 1 | partial read | Abstract and single passages found by search: the Flexcoin paragraph, the count of vulnerabilities, the two classes of anomaly, the voucher invariant. See I1 and I3 in the other file. |
| S25 | "Understanding Weak Isolation Is a Serious Problem" (blog post) | Peter Bailis | 2014 | http://www.bailis.org/blog/understanding-weak-isolation-is-a-serious-problem/ | 1 | partial read | The middle of the post: "The core problem", "Why might weak isolation actually work", and the start of "Towards a better understanding". Footnotes not read. |
| S26 | "Why CockroachDB doesn't use EvalPlanQual" | Michael Erickson, Cockroach Labs | 5 Apr 2024 | https://www.cockroachlabs.com/blog/why-cockroachdb-doesnt-use-evalplanqual/ | 1 | partial read | Introduction, "What is EvalPlanQual?", the trade-off section and the conclusion. The step-by-step walk-throughs were not read. A vendor writing about a competitor: treat as a lead on PostgreSQL behaviour, confirmed in outline by S4. |
| S27 | *Designing Data-Intensive Applications*, chapter 7 "Transactions" | Martin Kleppmann | 2017 | paid book | 2 | model memory | Nothing opened. Supports no claim. |
| S28 | *Transaction Processing: Concepts and Techniques* | Jim Gray, Andreas Reuter | 1992 | paid book | 2 | model memory | Nothing opened. Supports no claim. |

Tally: 24 written sources opened (7 at `full text read`: S1, S4, S5, S6, S9, S10, S14; 17 at
`partial read`), 2 at `could not access` (S3, S16), 2 at `model memory` (S27, S28).

---

## 2. Findings

### 2.1 What a transaction is and what it is for

- Gray derives the idea from contract law: parties negotiate, then one act makes the deal binding.
  S2 `[verified: read in source]`. For checking: "The transaction concept derives from contract law."
- Gray's abstract definition: a transformation of state with three properties. S2 `[verified]`.
  For checking: "atomicity (all or nothing), durability (effects survive failures) and consistency
  (a correct transformation)".
- A transaction has exactly one of two outcomes, committed or aborted. Once committed, its effects
  can only be changed by running another transaction (a "compensating transaction"). S2 `[verified]`.
- Gray's 1981 paper names three properties, not four: isolation is not in his list, although the
  logging and locking section describes the need to hide a transaction's updates until commit.
  S2 `[verified]`. The four-letter word ACID is attributed to Haerder and Reuter 1983 (S3), which
  could not be opened: `[unverified: memory]`. The page must either cut the attribution or label it.
- PostgreSQL's tutorial states the purpose in everyday terms: several steps bundled into one
  all-or-nothing operation, whose intermediate states other transactions cannot see. S8 `[verified]`.
  For checking: "it bundles multiple steps into a single, all-or-nothing operation".
- The tutorial's own example is a bank payment touching four rows (two accounts, two branch
  totals), where a failure partway must not leave one side debited without the other credited.
  S8 `[verified]`.

### 2.2 The four promises, stated precisely

- **Atomicity**: all of the changes happen or none do. S2, S8, S14 `[verified]`.
- **Consistency** (the C in ACID): the transaction moves the data from one state that satisfies
  the system's rules to another such state. In Gray's model the rules are "assertions about the
  values of records", which he calls consistency constraints, and "Transactions preserve the system
  consistency constraints". S2 `[verified]`. Berenson repeats it: "A transaction groups a set of
  actions that transform the database from one consistent state to another." S1 `[verified]`.
- This C is about the application's own rules (invariants) holding. It is not the "consistency" of
  whether copies of data on different machines agree, which `how-consistent` covers. That the two
  uses differ is `[derived]` from S2's definition; no source read here states the contrast in one
  sentence. Jepsen's index page uses "consistency model" for the set of histories a system may
  execute, a third, broader use. S22 `[verified]`.
- Bailis's post ties C to I: with serializability, each transaction runs as if alone, "which
  ensures database correctness, or consistency"; without it, consistency is generally not
  guaranteed. S19 `[verified]`. So C is partly the application's job (write correct transactions)
  and partly depends on the isolation level. `[derived]`
- **Isolation**: concurrent transactions do not see each other's incomplete work. S8 `[verified]`.
  The textbook definition is serializability: the result equals some one-at-a-time order. S19, S4
  `[verified]`.
- **Durability**: once the database has acknowledged the commit, the change survives a crash.
  S8 `[verified]`. For checking: "logged in permanent storage (i.e., on disk) before the
  transaction is reported complete".
- SQLite states all four in one sentence and lists the failures it claims to survive: a program
  crash, an operating system crash, a power failure. S14 `[verified]`.

### 2.3 How atomicity and durability are built: the log

- Gray's rule: every action that can be undone leaves an undo record; every action that can be
  redone leaves a redo record; the records go to stable storage. S2 `[verified]`. A log record
  carries the transaction's name, the object, the old value and the new value. S2 `[verified]`.
- **Rollback**: to undo a transaction, undo each action in its log. The same mechanism cleans up
  transactions that were incomplete when the system failed. S2 `[verified]`.
- **Commit**: "transaction commit is signaled by writing the commit record to the log." S2
  `[verified]`.
- **Recovery**: if current state is lost, rebuild it from an older stable state by redoing all
  committed actions in the log. Undo and redo must be restartable (safe to repeat), because a
  failure can happen during recovery itself; version numbers on pages make this possible. S2
  `[verified]`.
- Write-ahead logging, PostgreSQL's wording: changes to data files "must be written only after
  those changes have been logged", that is, after the log records are flushed to permanent storage.
  S6 `[verified]`.
- Why it is fast as well as safe: only the log needs flushing at commit, not every changed data
  page; the log is written sequentially; one flush can commit several transactions. S6 `[verified]`.
  For checking: "one fsync of the WAL file may suffice to commit many transactions".
- After a crash, changes not yet in the data pages are redone from the log ("roll-forward
  recovery, also known as REDO"). S6 `[verified]`.
- SQLite shows the two shapes side by side: in rollback mode it changes the database file and
  keeps a rollback journal able to restore the original; in WAL mode it leaves the file alone and
  appends changes to a separate log, moved back later by a "checkpoint". S13 `[verified]`.
- Dirty writes and rollback: if two uncommitted transactions could overwrite the same item, undo
  by restoring the before-value stops working. S1 `[verified]`. For checking: "Even the weakest
  locking systems hold long duration write locks. Otherwise, their recovery systems would fail."
  This is the link between isolation and atomicity.
- Sequences in PostgreSQL are a stated exception to rollback: a sequence's changes are visible at
  once and are not rolled back. S4 `[verified]`. (Explains gaps in serial ids.)

### 2.4 What goes wrong when two transactions run at once

Each anomaly below has a definition from a source and an example. Examples in S1 are written as
histories; the page should restate them as stories.

- **Dirty write** (P0): T2 overwrites an item T1 has changed but not committed. S1 `[verified]`.
  S1's example: T1 writes 1 to x and y, T2 writes 2 to both, interleaved so that x=2 and y=1,
  breaking the rule x=y.
- **Dirty read** (P1): a transaction reads data written by another that has not committed. S1, S4
  `[verified]`. S1's example (history H1): a transfer of 40 between two balances of 50; a reader
  between the two writes sees a total of 60 instead of 100.
- **Non-repeatable (fuzzy) read** (P2): a transaction reads an item, another changes it and
  commits, a re-read gives a different value. S1, S4 `[verified]`. S1's related case, **read skew**
  (A5A): reading x before and y after another transaction's committed transfer, seeing a total of
  140 (history H2).
- **Lost update** (P4): T1 reads an item, T2 updates it, T1 then writes a value computed from its
  earlier read. S1 `[verified]`. S1's example (H4): both read 100; T2 writes 120 and commits; T1
  writes 130; only T1's increment of 30 survives.
- **Phantom** (P3): a transaction reads the set of rows matching a condition; another inserts,
  updates or deletes a row so the set changes. S1, S4 `[verified]`. S1's example (H3): T1 lists
  active employees, T2 inserts one and updates the count, T1 reads the count and finds it disagrees
  with its list.
- **Write skew** (A5B): two transactions read overlapping data, each writes a different item, and
  together they break a rule that each alone would have kept. S1 `[verified]`. S1's example (H5):
  two balances of 50 that may go negative only if their sum stays non-negative; each transaction
  withdraws 90 from a different one. S15's example: two doctors on call, each transaction checks
  that at least two are on call and takes a different doctor off; both commit and nobody is on
  call. S15 `[verified]`. S15 credits the doctors example to Cahill and others.
- Why write skew escapes the row-level check: the two transactions change different rows, so
  write locks or first-committer-wins see no conflict. S15, S20 `[verified]`.
- Write skew can also come through a predicate: S1's "tasks may not total more than 8 hours"
  example, where two transactions each insert a new task. S1 `[verified]`.
- Under snapshot isolation these "typically manifest themselves as silent data corruption", found
  much later and hard to reproduce. S15 `[verified]`.
- Bailis's framing for an engineer: the anomalies "are really just different kinds of race
  conditions", and need concurrency to appear, which is why low-traffic applications rarely see
  them. S25 `[verified]`. He marks this as conjecture, not a measured result.

### 2.5 The isolation levels and what each prevents

- The SQL standard names four levels: read uncommitted, read committed, repeatable read,
  serializable. Serializable is defined by a paragraph (same effect as some serial order); the
  other three by which phenomena must not occur. S4, S1 `[verified]`.
- The standard's table (S1 Table 1; S4 Table 13.1; S11 Table 1 agree): read committed forbids
  dirty read; repeatable read also forbids non-repeatable read; serializable also forbids phantoms.
  `[verified]`.
- S1's criticisms of that table: the English definitions are ambiguous (a strict and a broad
  reading); dirty writes are not excluded at all; forbidding the three phenomena does not give
  serializability; and several real levels (cursor stability, snapshot isolation) cannot be placed
  by the three phenomena. S1 `[verified]`. For checking: "a common misconception that disallowing
  the three phenomena implies serializability".
- S1 on the name: "ANSI's choice of the term Repeatable Read is doubly unfortunate". S1 `[verified]`.
- **Read committed** permits lost update, non-repeatable read, read skew, phantom and write skew.
  S1 `[verified]` (P4 "is possible at the READ COMMITTED isolation level").
- **Snapshot isolation**: every read in the transaction sees the committed data as of the
  transaction's start; a commit succeeds only if no concurrent committed transaction wrote
  something this one also wrote ("first-committer-wins"). S1 `[verified]`. It prevents dirty read,
  non-repeatable read, read skew and lost update, and has no phantoms in the strict sense, but
  allows write skew. S1 `[verified]`.
- Snapshot isolation and (locking) repeatable read are incomparable: each allows something the
  other forbids. S1 Remark 9 `[verified]`.
- **Serializable**: equivalent to some one-at-a-time order, which rules out all of the above. S4
  `[verified]`. The practical benefit, in PostgreSQL's words: if a transaction is right when run
  alone, it is right in any mix of serializable transactions, or it does not commit. S4, S17
  `[verified]`.

### 2.6 The names do not mean the same thing in every database

Every row carries the version or the date read.

| Database | Default (source, version) | What its "repeatable read" is | What its "serializable" is |
|---|---|---|---|
| PostgreSQL | Read committed (S4, docs for version 19, read 2026-12-24) | Snapshot isolation: S4 says it is implemented with the technique "known ... as Snapshot Isolation"; S23 and S20 confirm by test | True serializability by serializable snapshot isolation since version 9.1 (S4, S15). Before 9.1, "serializable" gave snapshot isolation (S4 note, S15, S20) |
| MySQL InnoDB | Repeatable read (S9, manual for 8.4, read 2026-12-24) | Weaker than snapshot isolation: allows lost update and more (S23 table; S21 tests on 8.0.34) | Like repeatable read, with plain SELECTs turned into locking reads when autocommit is off (S9); S23 rates it serializable |
| Oracle Database | Read committed (S11, 19c manual, read 2026-12-24) | Not offered: Oracle offers read committed, serializable and read-only (S11) | Snapshot isolation by test (S23); S15 says users requesting it "actually received snapshot isolation (as they still do in the Oracle DBMS)", written in 2012. S11 itself does not use the words snapshot isolation; it describes a transaction-level snapshot and error ORA-08177 on a conflicting update |
| SQL Server | Read committed, with locks (S12, page updated 2026-11-02). READ_COMMITTED_SNAPSHOT is off by default on SQL Server and on by default on Azure SQL Database (S12) | Locking repeatable read: shared locks held to the end; phantoms possible (S12) | Key-range locks held to the end of the transaction (S12); a separate level called SNAPSHOT exists (S12) and S23 rates it snapshot isolation |
| SQLite | All transactions are "serializable" unless shared cache with read_uncommitted is used (S13, read 2026-12-24) | Not applicable | Achieved by allowing only one writer at a time. In WAL mode readers get snapshot isolation (S13) |

All cells `[verified: read in source]` against the source named in the cell.

- S9's wording on the MySQL default, for checking: "The default isolation level for InnoDB is
  REPEATABLE READ."
- S4's wording, for checking: "Read Committed is the default isolation level in PostgreSQL."
- S11's wording, for checking: "Oracle Database offers the read committed (default) and
  serializable isolation levels."
- S12's wording, for checking: "This option is the SQL Server default."
- S13's wording, for checking: "SQLite implements serializable transactions by actually
  serializing the writes."
- Survey of defaults: of 18 databases surveyed as of January 2013, three had serializability as
  the default and eight did not offer it at all. S18 `[verified]`. For checking: "only three out
  of 18 databases provided serializability by default".
- Hermitage's stated purpose is to pin down what databases "actually mean with their isolation
  levels". S23 `[verified]`. Its table marks the default of each: PostgreSQL, Oracle and SQL Server
  default to a level it classes as "monotonic atomic view"; MySQL's default "repeatable read" is
  classed the same, preventing two anomalies only in read-only use. S23 `[verified]`.
- PostgreSQL read committed and lost updates, a subtlety: a single UPDATE statement that finds
  its row changed by a concurrent committed transaction re-evaluates its WHERE clause and applies
  itself to the new version (S4 `[verified]`; S26 names the mechanism EvalPlanQual). So
  `SET balance = balance - 100` in one statement does not lose an update, while a SELECT followed
  by an UPDATE of a value computed in the application can. The second half is `[derived]` from
  S4 plus S23's "P4 not prevented" mark for PostgreSQL read committed; the fact checker should
  confirm against Hermitage's PostgreSQL test file, which was not read.

### 2.7 How isolation is built, in outline

**Locks.**

- A transaction takes a read (shared) lock before reading and a write (exclusive) lock before
  writing; two locks on the same item conflict if either is a write lock; a conflicting request
  waits. S1, S2 `[verified]`.
- Two-phase locking: a transaction takes no new lock after releasing one. If every transaction
  locks what it touches and is two-phase, the result is serializable. S1 `[verified]`. For
  checking: "well-formed two-phase locking guarantees serializability".
- The weaker levels are the same machine with read locks released early: read committed holds
  read locks only for the duration of the read, write locks to the end; repeatable read holds item
  read locks to the end but predicate read locks briefly; serializable holds all to the end.
  S1 Table 2 `[verified]`, read row by row from scrambled text: the fact checker should re-read
  Table 2 in the PDF.
- Phantoms need a lock on a condition, not on rows that exist: a predicate lock covers rows that
  would match if inserted. S1 `[verified]`. Real systems approximate it: InnoDB with gap and
  next-key locks on index ranges (S9), SQL Server with key-range locks (S12). `[verified]`
- History, per Bailis: read committed came from System R shortening its long read locks because
  serializability by two-phase locking was expensive. S25 `[verified]` as his account; it is a
  blog post's telling, not a primary history.

**Multi-version concurrency control (MVCC).**

- Keep several versions of each row; each statement or transaction reads the version that was
  committed as of its snapshot. S5, S11, S1 `[verified]`.
- The headline property, PostgreSQL's wording, for checking: "reading never blocks writing and
  writing never blocks reading". S5 `[verified]`.
- The level is set by when the snapshot is taken: per statement gives read committed; once per
  transaction gives snapshot isolation (PostgreSQL's repeatable read, Oracle's serializable). S4,
  S11 `[verified]`.
- Writers still conflict with writers. In PostgreSQL a second updater of the same row waits for
  the first; at repeatable read, if the first commits, the second is rolled back with "could not
  serialize access due to concurrent update". S4 `[verified]`.
- Oracle rebuilds older versions from undo data kept in undo segments. S11 `[verified]`. The idea
  of versioned objects is in Gray 1981 as "time-domain addressing", credited to Reed. S2
  `[verified]`.

**Serializable snapshot isolation (SSI).**

- Run on snapshots, track which transactions read data that a concurrent transaction wrote, and
  abort one transaction when a "dangerous structure" appears: a transaction with both an incoming
  and an outgoing read-write dependency. S15 `[verified]`; S20 gives the same description.
- The check is conservative: it may abort transactions that would have been serializable ("false
  positives"). S15 `[verified]`.
- In PostgreSQL the read tracking uses "predicate locks" (shown as SIReadLock) that never block
  and so cannot cause deadlock. S4 `[verified]`.
- The technique is Cahill, Roehm and Fekete's (2008), per S15 and S20. The original paper was not
  opened (S16).

### 2.8 What it costs

- **Waiting.** Under locking, a conflicting request waits. PostgreSQL waits indefinitely for a
  lock unless a deadlock is found, so a transaction left open (for user input, say) blocks others.
  S7 `[verified]`.
- **Deadlock.** Two transactions each hold a lock the other wants. S2, S7, S10 `[verified]`.
  S7's example: two transfers updating the same two account rows in opposite orders. Databases
  detect it and abort one transaction: PostgreSQL (S7); InnoDB, which calls the loser "the victim"
  (S10). Deadlock can arise from ordinary row locks without any explicit locking. S7 `[verified]`.
- **Retries.** Both manuals say the application must be ready to run the transaction again: after
  a deadlock (S7, S10) and after a serialization failure at repeatable read or serializable (S4).
  For checking (S10): "you must still handle the case where a transaction must be retried". For
  checking (S4): "must be prepared to retry transactions due to serialization failures".
  PostgreSQL's serialization failures carry SQLSTATE 40001. S4 `[verified]`.
- A retry repeats the whole transaction from the start, and results read in the failed attempt
  must be discarded. S4, S17 `[verified]`.
- **Throughput.** Oracle's manual: running many applications in serializable mode "can seriously
  compromise application throughput". S11 `[verified]`. SQL Server's: serializable has lower
  concurrency, "use this option only when necessary". S12 `[verified]`.
- **Why defaults are weak.** Weak isolation is faster and aborts less than serializability. S25,
  S18 `[verified]` as the authors' statement of the reason, not a measurement read here.
- **Old versions.** MVCC must keep superseded versions while a snapshot may need them. S1
  `[verified]` ("as long as the snapshot data ... can be maintained"). The cost of cleaning them
  up (vacuum, undo growth) was not read in any source: `[unverified: memory]`.
- **One writer.** SQLite's route to serializability is one writer at a time. S13 `[verified]`.

### 2.9 Failure modes worth a line on the page

- A database not delivering the level it names: PostgreSQL's serializable level had a bug, found
  in 2020, that let non-serializable results commit; see I2 in `talks-and-incidents.md`. S20
  `[verified]`.
- A level's name promising more than it gives: MySQL repeatable read allows lost update (S21,
  S23); Oracle serializable allows write skew (S23, S15). `[verified]`
- The transaction drawn too small: ACIDRain's "scope-based" anomalies, where the application
  splits one logical operation across several transactions so no isolation level can help. 17 of
  the 22 vulnerabilities it found were of this kind. S24 `[verified]`.
- Serialization failures that exhaust the retry limit under load: see I4 in the other file.
- Durability depends on the log flush really happening at commit, and that is a setting. In
  Jepsen's test of MySQL 8.0.34, with `innodb_flush_log_at_trx_commit` at its default of 1, a
  crash that lost unflushed data lost no committed transaction; with the setting at 0 (flush only
  periodically) they observed data loss. S21 `[verified]`, one paragraph of the discussion read.
  For checking: "process crashes followed by the loss of un-fsynced data did not result in the
  loss of committed transactions".

---

## 3. Numbers

Only numbers with a source, date and conditions.

| Number | Source | Date | Conditions |
|---|---|---|---|
| 3 of 18 databases had serializability as the default; 8 of 18 did not offer it | S18 text beside Table 2 | survey "as of January 2013", paper 2014 | Bailis's own survey of vendor documentation for 18 named products and versions. Old: versions such as MySQL 5.6, Postgres 9.2.2, Oracle 11g. |
| Serializable mode cost "less than 7%" relative to snapshot isolation | S15 abstract | 2012, PostgreSQL 9.1 | The authors' own benchmarks (a transaction processing and a web application benchmark); the benchmark sections and figures were not read, so workload details are not verified. |
| 22 vulnerabilities in 12 e-commerce applications; 17 from wrong transaction scope | S24 | 2017 | Self-hosted applications in four languages, analysed with the authors' tool; "deployed on over 2M websites" is the authors' figure. |
| Waits about one transaction in 1,000; deadlock rate rising as the square of concurrency and fourth power of transaction size | S2 | 1981 | Gray citing studies of systems of the 1970s. Historical only; do not present as a current figure. |
| PostgreSQL versions with the serializable bug: 9.5.22, 10.13, 11.8, 12.3 and 13 (then in development) | S20 | June 2020 | Versions Jepsen and the PostgreSQL contributors confirmed. |

Derived: 18 minus 8 gives 10 databases in S18's table that offered serializability at all
`[derived]`. S19 (the blog post behind the table) says "only nine". See section 4.

No latency or throughput figure for commit, lock waits or retries was found in a source read
here. "Rough numbers" on the page will be thin: the writer should say so and not invent any.

---

## 4. Disagreements and open questions

1. **Nine or ten.** S19 (2013 blog) says nine of 18 databases offer serializability at all; S18
   (2014 paper) says eight do not, which leaves ten. The two tables differ in at least two cells
   (IBM Informix maximum: RR in S19, S in S18; Clustrix maximum: "?" in S19, RR in S18). Cite the
   paper, and cite only "three of 18 by default", on which both agree.
2. **Is PostgreSQL "repeatable read" allowed to be snapshot isolation?** S4 says yes, the standard
   sets minimum protections. S20 says it is weaker than repeatable read as formalised by Berenson
   and Adya, and that the standard is ambiguous enough to permit it. Both can be reported.
3. **Does MySQL repeatable read meet the standard?** S9 presents it as the standard's level. S21
   claims to "demonstrate violations of ANSI SQL's requirements for Repeatable Read". The section
   with the demonstration was not read; cite only lost update, which S23 and S21's abstract both
   state.
4. **Oracle's own words.** S11 says serializable transactions "do not experience dirty reads,
   fuzzy reads, or phantom reads", which is true of snapshot isolation in the strict reading (S1
   Remark 10) and still not serializable. The claim "Oracle serializable is snapshot isolation"
   rests on S23 (tests of an unstated recent version) and S15 (2012), not on Oracle's manual.
5. **Who coined ACID, and in which words.** S3 could not be opened. Unverified.
6. **Hermitage's test dates and versions.** The README table read does not state the database
   versions tested; the per-database files do and were not read.
7. **SQL Server default wording.** S12 also says Azure Synapse Analytics defaults to read
   uncommitted. Not needed on the page, but a sign that "the default" depends on the product.
8. Not verified from any source read: the cost of version clean-up under MVCC; group commit
   beyond the one sentence in S6; fsync behaviour and battery-backed caches; ARIES.

---

## 5. Further reading picks

1. Berenson and others, "A Critique of ANSI SQL Isolation Levels" (S1). About 10 pages, dense
   notation. The source of the anomaly names and of snapshot isolation. Senior.
2. PostgreSQL documentation, "Transaction Isolation" (S4). About 4,000 words. The clearest vendor
   account of what each level does in one real database, with worked examples.
3. Hermitage README (S23). Five minutes for the table. Shows at a glance that names and behaviour
   differ across databases.
4. Jepsen, "PostgreSQL 12.3" (S20). About 3,000 words. A readable case of testing a level's claim
   and finding it false.
5. Gray, "The Transaction Concept" (S2). 25 pages, plain prose; the logging section is about 5
   pages. Where commit, undo and redo are explained from nothing.
6. Ports and Grittner, "Serializable Snapshot Isolation in PostgreSQL" (S15). 12 pages; sections 1
   to 3 are enough for the idea. Senior.

---

## 6. Could not source

- Haerder and Reuter 1983 (S3): publisher refused; no legitimate open copy found. The origin of
  the word ACID is unverified.
- Cahill, Roehm and Fekete 2008 and Cahill's thesis (S16): the university repository refused. SSI
  is described only through S15 and S20.
- *Designing Data-Intensive Applications* and Gray and Reuter's book: paid, `model memory`,
  support nothing.
- The SQL standard itself (ISO/ANSI SQL-92): paid; quoted only as S1 and S4 report it.
- Adya's thesis and "Generalized Isolation Level Definitions" (the source of names such as
  G2-item used by S20, S21, S23): not opened.
- Any current, sourced figure for the latency of a commit, the rate of lock waits or deadlocks,
  or the retry rate at serializable in general (I4 in the other file has one company's figures).
- Oracle's manual stating in its own words that its serializable level permits write skew.
- The storage cost and clean-up of old row versions under MVCC.
