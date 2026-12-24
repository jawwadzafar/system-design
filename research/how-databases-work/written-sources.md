# Research notes: "How does a database store and find data?" (written sources)

Researcher pass over written sources for step 12 of the path (slug `how-databases-work`, format
`building-block`). Talks and incidents are in `talks-and-incidents.md`. Date of access for every
URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and its text
(converted with `w3m -dump` or `pdftotext`, or raw Markdown for the project wikis) was read
directly, not through a summarising tool. Most sources were read in the passages named in the log,
found by section heading or keyword, so most levels are `partial read`. Images, diagrams and charts
were not seen. Nothing below is claimed as read unless it was.

**Scope kept out.** Which database to choose is settled on the published page
`content/decisions/which-database.md` (research in `research/which-database/`); nothing here
repeats it. Isolation and atomicity belong to the next step; the log is covered only as far as
durability and crash recovery need.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

Quotations are for the fact checker to match against the source. They are not for the page.

---

## 1. Source access log

"PG docs" means the PostgreSQL documentation at the `current` address, which on the access date
served version 19 (the page banner read "November 19, 2026: PostgreSQL 19 Released!"). Chapter
numbers are those of that version.

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | PG docs, "Write-Ahead Logging (WAL)" (chapter 28, section 3) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/wal-intro.html | 1 | full text read | Whole section (four paragraphs and the tip). |
| W2 | PG docs, "Reliability" (chapter 28, section 1) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/wal-reliability.html | 1 | full text read | Whole section. |
| W3 | PG docs, "Asynchronous Commit" (chapter 28, section 4) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/wal-async-commit.html | 1 | partial read | From the start to the paragraph comparing it with `fsync = off`. The closing paragraph on `commit_delay` was cut off. |
| W4 | PG docs, "WAL Configuration" (chapter 28, section 5) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/wal-configuration.html | 1 | partial read | The first six paragraphs (checkpoints, their triggers, their cost, spreading the I/O). The rest (WAL segment sizing, recovery, internals) not read. |
| W5 | PG docs, "Indexes: Introduction" (chapter 11, section 1) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/indexes-intro.html | 1 | full text read | Whole section. |
| W6 | PG docs, "Index Types" (chapter 11, section 2) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/indexes-types.html | 1 | partial read | The introduction and the B-Tree subsection. Hash, GiST, SP-GiST, GIN and BRIN not read. |
| W7 | PG docs, "B-Tree Indexes" (chapter 65, section 1), subsection "Implementation" | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/btree.html | 1 | partial read | "B-Tree Structure" in full; "Bottom-up Index Deletion" and "Deduplication" most of the way. The operator class and support function parts were not read. |
| W8 | PG docs, "Database Page Layout" (chapter 66, section 6) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/storage-page-layout.html | 1 | partial read | The overall layout: both tables, the page header, item identifiers, items, special space. The table row (heap tuple header) layout was not read. |
| W9 | PG docs, "Using EXPLAIN" (chapter 14, section 1) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/using-explain.html | 1 | partial read | Introduction and "EXPLAIN Basics" through the sequential scan, bitmap scan and single-row index scan examples. Joins, EXPLAIN ANALYZE and caveats not read. |
| W10 | PG docs, "Statistics Used by the Planner" (chapter 14, section 2) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/planner-stats.html | 1 | partial read | "Single-Column Statistics" up to the `pg_stats` example. Extended statistics not read. |
| W11 | PG docs, "Populating a Database" (chapter 14, section 4) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/populate.html | 1 | partial read | "Disable Autocommit", "Use COPY", "Remove Indexes". The rest not read. |
| W12 | PG docs, "Index-Only Scans and Covering Indexes" (chapter 11, section 9) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/indexes-index-only-scans.html | 1 | partial read | The first two paragraphs and the two restrictions. |
| W13 | PG docs, "Examining Index Usage" (chapter 11, section 12) | PostgreSQL Global Development Group | v19, 2026 | https://www.postgresql.org/docs/current/indexes-examine.html | 1 | partial read | Keyword-matched bullets only: real data versus small test data, forcing plans, wrong cost estimates. |
| W14 | "Database File Format" | SQLite project | page as served 2026 | https://www.sqlite.org/fileformat2.html | 1 | partial read | Section 1.2 "Pages" (opening) and section 1.6 "B-tree Pages" from its start through the description of table and index b-trees and cells. Header fields, record format, freelist, WAL format not read. |
| W15 | "Atomic Commit In SQLite" | SQLite project | page as served 2026 | https://www.sqlite.org/atomiccommit.html | 1 | partial read | Section 2 "Hardware Assumptions" (most), sections 3.5 to 3.10 of "Single File Commit" in full, section 9.2 "Incomplete Disk Flushes". Rollback, multi-file commit and optimisations not read. Diagrams are images. |
| W16 | "Write-Ahead Logging" | SQLite project | page as served 2026 | https://www.sqlite.org/wal.html | 1 | partial read | Section 1 "Overview" (advantages and disadvantages lists), the end of section 2.1 and section 2.3 "Performance Considerations" in part. The mechanism paragraphs at the start of section 2 and sections 3 to 11 were not read. |
| W17 | "Query Planning" | SQLite project | last updated 2026-03-22 (stated on page) | https://www.sqlite.org/queryplanner.html | 1 | partial read | Overview, sections 1.1 to 1.4, 1.7 (covering indexes), section 4. Sections 1.5, 1.6, 1.8, 2 and 3 not read. Figures are images. |
| W18 | "The Next-Generation Query Planner" | SQLite project | page as served 2026 | https://www.sqlite.org/queryplanner-ng.html | 1 | partial read | Keyword-matched passages: the query planner stability guarantee, section 3 "A Difficult Case" opening, 3.2 "Complications", and the start of the nearest-neighbour discussion. |
| W19 | "Architecture of SQLite" | SQLite project | page as served 2026 | https://www.sqlite.org/arch.html | 1 | partial read | Overview, "B-Tree", "Page Cache", "OS Interface". |
| W20 | MySQL 8.4 Reference Manual, "The Physical Structure of an InnoDB Index" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-physical-structure.html | 1 | full text read | Whole section (four paragraphs). |
| W21 | MySQL 8.4 Reference Manual, "Clustered and Secondary Indexes" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html | 1 | full text read | Whole section. |
| W22 | MySQL 8.4 Reference Manual, "Redo Log" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-redo-log.html | 1 | partial read | The opening three paragraphs only (what the redo log is, LSN, append and truncate). Capacity, archiving and configuration not read. |
| W23 | MySQL 8.4 Reference Manual, "Doublewrite Buffer" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-doublewrite-buffer.html | 1 | partial read | The first two paragraphs only. |
| W24 | MySQL 8.4 Reference Manual, "InnoDB Startup Options and System Variables", entry `innodb_flush_log_at_trx_commit` | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-parameters.html | 1 | partial read | That one entry, in full. |
| W25 | LevelDB, `doc/impl.md` ("Files", "Level 0", "Compactions", "Timing", "Number of files") | The LevelDB authors (Google) | file as on `main`, 2026; the file cites an experiment dated 4 Feb 2011 | https://github.com/google/leveldb/blob/main/doc/impl.md (read as raw Markdown) | 1 | partial read | From the start through the "Number of files" table. The final sections "Recovery" and "Garbage collection of files" were not read. |
| W26 | RocksDB wiki, "RocksDB Overview" | RocksDB project (Meta) | wiki as served 2026 | https://github.com/facebook/rocksdb/wiki/RocksDB-Overview (read as raw Markdown) | 1 | partial read | Keyword-matched paragraphs: the three basic constructs, the write-ahead log, compaction and compaction styles, memtables, flush. Each matched line was read to about 500 characters, so long paragraphs were cut short. |
| W27 | RocksDB wiki, "Write Stalls" | RocksDB project (Meta) | wiki as served 2026 | https://github.com/facebook/rocksdb/wiki/Write-Stalls (read as raw Markdown) | 1 | partial read | Introduction, "Causes of Write Stalls", "Non-blocking Writes". The mitigation section at the end was not read. |
| W28 | RocksDB wiki, "RocksDB Tuning Guide" | RocksDB project (Meta) | wiki as served 2026 | https://github.com/facebook/rocksdb/wiki/RocksDB-Tuning-Guide (read as raw Markdown) | 1 | partial read | "Amplification factors" and the worked level-compaction example (size and write amplification). Options and the rest not read. |
| W29 | Bigtable: A Distributed Storage System for Structured Data (OSDI '06) | Chang, Dean, Ghemawat, Hsieh, Wallach, Burrows, Chandra, Fikes, Gruber | 2006 | Copy read: Google's own hosting, https://static.googleusercontent.com/media/research.google.com/en//archive/bigtable-osdi06.pdf (landing page https://research.google/pubs/bigtable-a-distributed-storage-system-for-structured-data/) | 1 | partial read | The SSTable description in section 4, section 5.3 "Tablet Serving", section 5.4 "Compactions", and in section 6 "Bloom filters" plus the first lines of "Commit-log implementation". Figure 5 is an image. Data model, API, evaluation and the rest not read. |
| W30 | The Log-Structured Merge-Tree (LSM-Tree) (Acta Informatica) | Patrick O'Neil, Edward Cheng, Dieter Gawlick, Elizabeth O'Neil | The copy says "To be published: Acta Informatica" and refers to "now in 1995"; the journal year 1996 is model memory | Copy read: the first author's own page at cs.umb.edu, file `lsmtree.pdf` under his user directory (address not written out: its path trips this repository's home-path rule) | 1 | partial read | Abstract, the first page and a half of the introduction, and the opening of section 2 "The Two Component LSM-Tree Algorithm" (about 35 lines). The cost analysis, multi-component section, recovery and conclusions were not read. |
| W31 | Architecture of a Database System (Foundations and Trends in Databases 1(2), pp. 141 to 259) | Joseph M. Hellerstein, Michael Stonebraker, James Hamilton | 2007 | Copy read: co-author James Hamilton's own site, https://perspectives.mvdirona.com/content/binary/ArchitectureOfDatabaseSystem.pdf | 1 | partial read | Title page and abstract opening; in section 4.3 the "Selectivity estimation" bullet; in section 4 the paragraph on column stores; in section 6.4 "Log Manager" the three write-ahead logging rules and the paragraphs around them (about 40 lines). The rest of the 119 pages was not read. |
| W32 | Use The Index, Luke: "Anatomy of an SQL Index", "The Leaf Nodes", "The Search Tree (B-Tree)", "Slow Indexes, Part I", and "Insert" | Markus Winand | site as served 2026 (described on the page as still actively maintained) | https://use-the-index-luke.com/sql/anatomy , /sql/anatomy/the-leaf-nodes , /sql/anatomy/the-tree , /sql/anatomy/slow-indexes , /sql/dml/insert | 2 | partial read | The prose paragraphs of all five pages. Short lines, captions and side boxes were filtered out by line length, and all figures (including the insert-performance chart) are images that were not seen. |
| B1 | Database Internals | Alex Petrov | 2019 (memory) | https://www.databass.dev/ | 2 | model memory | Not opened. Supports no claim. (The author's free QCon talk is in the talks file.) |
| B2 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 (memory) | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |

### Failed, refused or unused fetches

- **Comer, "The Ubiquitous B-Tree" (ACM Computing Surveys, 1979)**, `dl.acm.org`: HTTP 403.
  `could not access`. Not retried by any other route; no author- or employer-hosted copy was
  looked for beyond this. Supports no claim.
- **Hellerstein and others (W31) at the Berkeley address** (`dsf.berkeley.edu` and
  `db.cs.berkeley.edu`): the connection failed certificate verification on two tools. Not forced.
  The paper was read from co-author Hamilton's own site instead, and the log names that copy.
- **The same paper on the publisher's site** (`nowpublishers.com`): HTTP 403. Not worked around.
- **CMU 15-445 course notes** (`15445.courses.cs.cmu.edu`): connection timed out after 60 seconds.
  `could not access`.
- **PostgreSQL source, `src/backend/access/nbtree/README`** (raw file on GitHub): downloaded, not
  read. Not cited.
- **MySQL manual, "Optimization and Indexes"**; **PG docs, "Row Estimation Examples"**;
  **Use The Index, Luke, "Testing and Scalability"**: downloaded; only a few lines glanced at.
  Not cited.
- **Dan Luu, "Files are hard"** (`danluu.com/file-consistency/`) and **Martin Kleppmann's talk
  write-up "Using logs to build a solid data infrastructure"**: downloaded, not read. Not cited.
  Both remain candidates for "Read or watch next" only if someone reads them first.

---

## 2. Findings

Grouped to the building-block anatomy: what it is and why, how it works, what it costs, how it
fails, going deeper.

### 2.1 In plain words: the two jobs (keep it, find it)

- A database's durability promise, as PostgreSQL states it: data recorded by a committed
  transaction is stored somewhere that survives power loss, operating system failure and hardware
  failure other than failure of the storage itself. (W2) `[verified: read in source]`
  For checking: "all data recorded by a committed transaction should be stored in a nonvolatile
  area that is safe from power loss".
- Without an index, finding rows means reading the whole table. PostgreSQL: with no preparation
  the system "would have to scan the entire test1 table, row by row". SQLite calls this a full
  table scan and gives the example that with 7 million rows it "might read megabytes of content in
  order to find a single 8-byte number". (W5, W17) `[verified: read in source]`
- An index is a separate, redundant structure: it takes its own disk space and holds a copy of the
  indexed column values, with a reference to the row. Both PostgreSQL and Winand use the analogy
  of the index at the back of a book. (W5, W32) `[verified: read in source]`
  For checking (W32): "an index is pure redundancy".

### 2.2 How it works: pages

- Tables and indexes are stored as arrays of fixed-size pages. PostgreSQL: "usually 8 kB",
  changeable only when compiling the server. A page has a 24-byte header, an array of 4-byte item
  identifiers growing from the front, the items (rows or index entries) growing from the back,
  free space in the middle, and a special area used by index access methods. (W8)
  `[verified: read in source]`
- A PostgreSQL row is addressed by page number plus the index of its item identifier, so the row
  can move within its page without its address changing. (W8) `[verified: read in source]`
- The page header's first field records the position of the last log record that changed the page
  (this ties pages to the log). (W8) `[verified: read in source]`
- SQLite: the file is a sequence of pages, all one size, a power of two between 512 and 65536
  bytes; the default is 4096 bytes. The b-tree module asks a page cache for fixed-size pages; the
  page cache also provides rollback and atomic commit. (W14, W19) `[verified: read in source]`
- InnoDB: the default index page size is 16KB, set by `innodb_page_size` when the instance is
  initialised. (W20) `[verified: read in source]`

### 2.3 How it works: why durable writes are hard, and the log

- "Written" does not mean "on disk". Between the database and the storage medium sit several
  caches: the operating system's buffer cache, possibly a disk controller cache, and the drive's
  own cache. Some are write-back caches whose contents are lost on power failure. The operating
  system gives applications a way to force writes out of its cache (fsync and relatives), and
  PostgreSQL uses it. (W2) `[verified: read in source]`
- SQLite says the same from its side: a new or changed file first exists only in the operating
  system's disk cache; a flush is needed to reach non-volatile storage; that flush "takes a lot of
  time". (W15) `[verified: read in source]`
- Flushes can lie. PostgreSQL: many SSDs "do not honor cache flush commands by default"; the
  operating system can do little to confirm data reached truly non-volatile storage. SQLite: it
  has "received reports" that the flush interfaces do not work as advertised on many systems, and
  that a disk controller may report data as written while it is still in a volatile cache. (W2,
  W15) `[verified: read in source]`
- Torn pages. A page is larger than a disk sector (commonly 512 bytes; PostgreSQL typically writes
  8192 bytes, 16 sectors), so power loss mid-write can leave some sectors new and some old.
  PostgreSQL guards against this by writing a full image of a page to the log the first time the
  page changes after a checkpoint (`full_page_writes`). InnoDB guards against it with the
  doublewrite buffer: pages are first written to a separate area, then to their real position, so
  a good copy exists for recovery. (W2, W4, W23) `[verified: read in source]`
- The write-ahead log, in one rule. PostgreSQL: changes to data files "must be written only after
  those changes have been logged", that is, after the log records are flushed to permanent
  storage. Then data pages need not be flushed at every commit, because after a crash any change
  not yet in the data pages can be redone from the log. (W1) `[verified: read in source]`
- The three rules, as Hellerstein, Stonebraker and Hamilton state them: (1) each change to a page
  generates a log record, flushed before the page is flushed; (2) log records are flushed in
  order; (3) a commit log record is flushed before the commit request returns. They add that the
  first rule lets incomplete transactions be undone, and rules 2 and 3 together give durability.
  (W31) `[verified: read in source]`
  For checking: "a commit log record must be flushed to the log device before the commit request
  returns successfully".
- Why the log is cheaper than flushing the data. Only the log has to be flushed to commit, not
  every data file the transaction touched; the log is written sequentially, so syncing it costs
  much less than flushing scattered data pages; and one fsync of the log can commit many
  concurrent transactions (group commit). (W1) `[verified: read in source]` Bigtable also uses
  group commit on its commit log for many small mutations. (W29) `[verified: read in source]`
- Checkpoints bound recovery. At a checkpoint all dirty data pages are flushed and a checkpoint
  record is written to the log; recovery starts redo from the latest checkpoint; log before that
  point can be recycled. Defaults in PostgreSQL 19: a checkpoint every 5 minutes
  (`checkpoint_timeout`) or when `max_wal_size` (1 GB) is about to be exceeded. More frequent
  checkpoints mean faster recovery but more I/O, and more full-page images in the log. (W4)
  `[verified: read in source]`
- InnoDB's version: the redo log is a disk-based structure used in crash recovery; data is
  appended as changes occur and the oldest data is truncated as the checkpoint advances; position
  is an ever-increasing log sequence number. (W22) `[verified: read in source]`
- The durability dial. PostgreSQL's asynchronous commit returns success before the log records
  reach disk; a crash can lose the most recent transactions but cannot corrupt the database. The
  risk window is at most three times `wal_writer_delay`. InnoDB's
  `innodb_flush_log_at_trx_commit`: 1 (default) flushes at every commit; 0 and 2 flush about once
  per second and can lose up to about a second of transactions. SQLite in WAL mode with
  `synchronous=NORMAL` does not sync at each commit, so transactions "are no longer durable" across
  a power failure. (W3, W24, W16) `[verified: read in source]`
- A second way to get atomic durable writes, for contrast: SQLite's default rollback journal
  saves the original content of each page to a journal file, flushes the journal, then changes
  the database file, then flushes that. It is an undo log: content is written twice. SQLite's
  write-ahead-log mode writes content once and sequentially. (W15, W16)
  `[verified: read in source]`

### 2.4 How it works: the B-tree

- Shape. A PostgreSQL B-tree index is a multi-level tree. Leaf pages hold entries that point to
  table rows; internal pages hold entries that point to the next level down; "typically, over 99%
  of all pages are leaf pages". Each level is a doubly-linked list of pages. (W7)
  `[verified: read in source]`
- SQLite states the node rule exactly: an interior page holds K keys and K+1 child pointers (a
  pointer is a 32-bit page number); the upper bound on K is as many keys as fit on the page. All
  leaves are at the same depth in a well-formed database. (W14) `[verified: read in source]`
- Why it is shallow. Winand: the tree is balanced (every leaf is the same distance from the root)
  and depth grows logarithmically, with the number of entries per node as the base. Databases put
  "as many entries as possible into each node—often hundreds", so "every new index level supports
  a hundred times more entries". He states: "Real world indexes with millions of records have a
  tree depth of four or five. A tree depth of six is hardly ever seen." (W32)
  `[verified: read in source]`
- What a lookup costs. Winand: an index lookup is three steps: the tree traversal, following the
  leaf node chain, and fetching the table data. Only the traversal has an upper bound (the index
  depth). The other two are what make an indexed query slow: one table access per matching entry,
  scattered across many table blocks. (W32) `[verified: read in source]`
- SQLite's cost model in one line: with an ordinary index a single-row lookup is two binary
  searches (the index, then the table by rowid); for K result rows the cost is proportional to
  (K+1) times log N. (W17) `[verified: read in source]`
- Why range scans are cheap. Entries are stored in key order and leaves are chained, so after one
  descent the scan walks to the next entry. SQLite: advancing to the next row is "much less
  costly than doing a binary search since the next row is often located on the same database
  page". PostgreSQL: B-trees handle equality and range comparisons and can return rows in sorted
  order; a pattern match can use one only if anchored at the start of the string. (W17, W6, W32)
  `[verified: read in source]`
- How it grows. A full leaf is split: some entries move to a new page and a new pointer goes into
  the parent, which may split in turn; splits cascade upward; only a root split adds a level.
  (W7, W32) `[verified: read in source]`
- Two table layouts. PostgreSQL keeps the table as a heap separate from every index ("all indexes
  in PostgreSQL are secondary indexes"), so an index scan fetches from both. InnoDB stores the
  row data in the leaf pages of the primary key's B-tree (the clustered index); each secondary
  index entry carries the primary key, which is then looked up in the clustered index. SQLite's
  ordinary tables are b-trees keyed by a 64-bit rowid with all data in the leaves. (W12, W21,
  W14) `[verified: read in source]`
- Covering. If the index holds every column the query needs, the table is never visited
  (PostgreSQL "index-only scan", SQLite "covering index"). (W12, W17) `[verified: read in source]`

### 2.5 How it works: the log-structured merge tree

- The original motivation (O'Neil and others): maintaining a B-tree index on a fast-growing
  history table in real time "will effectively double the I/O cost of the transaction". The LSM
  tree "defers and batches index changes", moving them from a memory component to disk components
  in a way "reminiscent of merge sort". Each insert is first written to the sequential log; the
  entry then goes into the in-memory component at no I/O cost. (W30) `[verified: read in source]`
- The original paper states the trade plainly: finds needing an immediate response "will lose I/O
  efficiency in some cases", so it suits workloads where inserts are more common than finds.
  (W30) `[verified: read in source]`
- The design as built (Bigtable): a write goes to a commit log, then into a sorted in-memory
  buffer, the memtable. When the memtable reaches a threshold it is frozen and written out as an
  SSTable, an immutable sorted file ("minor compaction"). A read runs on a merged view of the
  memtable and the sequence of SSTables. Because each flush adds a file, background "merging
  compaction" rewrites several SSTables into one; a "major compaction" rewrites all into one and
  is the point at which deleted data actually disappears. Deletes before that are special
  entries that hide older data. (W29) `[verified: read in source]`
- An SSTable is "a persistent, ordered immutable map from keys to values", made of blocks
  (typically 64KB, configurable) with a block index. (W29) `[verified: read in source]`
- Levels (LevelDB): flushed files land in level 0, where files may overlap in key range. Other
  levels hold non-overlapping files, and each level is about ten times the size of the one
  before (10MB for level 1, 100MB for level 2, and so on). When a level exceeds its limit, a
  file is merged with the overlapping files of the next level. Deletion markers are dropped only
  once no deeper level could hold the key. (W25) `[verified: read in source]`
- Bloom filters cut the read cost: a filter per SSTable answers "might this file contain the
  key?", so most lookups for absent keys need not touch disk. They do not help range scans. (W29,
  W28) `[verified: read in source]`
- RocksDB names the three costs: write amplification (bytes written to storage per byte written
  to the database), read amplification (disk reads per query) and space amplification (file size
  over data size), and says compaction is the lever that trades among them. Its worked example of
  level compaction gives a write amplification of about 33 and a space amplification of 1.14.
  (W28) `[verified: read in source]`

### 2.6 What it costs: an index speeds reads and slows writes

- Every index must be kept in step with the table on every change. PostgreSQL: "This adds
  overhead to data manipulation operations", and seldom-used indexes "should be removed". (W5)
  `[verified: read in source]`
- Winand: the number of indexes is "the most dominant factor for insert performance"; a heap
  insert can go in any block with room, but an index entry "belongs to a specific leaf node",
  which must be found, and may need a split. He states that adding a single index is enough to
  increase insert time "by a factor of a hundred" in his test; the test setup is in a chart that
  was not seen. (W32) `[verified: read in source]` (the wording), conditions not verified.
- Bulk loading shows the same cost from the other side: PostgreSQL recommends loading the data
  first and creating indexes afterwards, because building an index on existing data is quicker
  than updating it row by row. (W11) `[verified: read in source]`
- PostgreSQL-specific amplifier: an update that changes one indexed column needs a new entry in
  every index on the table, including indexes whose columns did not change. (W7)
  `[verified: read in source]` (The Uber account of this is in `research/which-database/`.)
- Space: B-tree pages are deliberately not full. InnoDB leaves one sixteenth of a page free on
  sequential inserts; with random-order inserts pages are between half and fifteen sixteenths
  full. (W20) `[verified: read in source]`

### 2.7 The planner: index or table

- SQL says what to compute, not how; the planner picks among many correct algorithms. (W17)
  `[verified: read in source]`
- PostgreSQL's planner assigns each candidate plan an estimated cost in arbitrary units,
  conventionally "units of disk page fetches", and picks the cheapest. The documented example: a
  sequential scan of a table with 345 pages and 10000 rows costs (345 × 1.0) + (10000 × 0.01) =
  445. For a condition matching 7000 of the 10000 rows it stays with the sequential scan; for 100
  rows it uses the index through a bitmap scan; for one row a plain index scan. Fetching rows
  one by one through an index is "much more expensive than reading them sequentially", so the
  index only wins when few pages are visited. (W9) `[verified: read in source]`
- The choice rests on statistics: row and page counts per table and index, and per-column
  statistics gathered by ANALYZE from a random sample, "always approximate even when freshly
  updated". (W10, W9) `[verified: read in source]`
- Small test data misleads: selecting 1 of 100 rows will hardly use an index where 1000 of
  100000 would. (W13) `[verified: read in source]`
- Hellerstein and others: modern systems estimate selectivity from histograms and other summary
  statistics, often by sampling, and "considerable progress remains to be made". (W31)
  `[verified: read in source]`
- SQLite offers a stability guarantee as an option: the plan will not change so long as the
  schema, the ANALYZE data and the SQLite version do not, and it notes that client/server engines
  "do not normally make this guarantee". (W18) `[verified: read in source]`

### 2.8 Row versus column layout

- Storing each column separately is efficient when tables are wide and queries touch few columns,
  and it compresses well because a column holds one type. The difficulty is keeping row positions
  consistent across columns, "a big problem for OLTP" but not for append-mostly warehouses. (W31)
  `[verified: read in source]`

### 2.9 How it fails

- A missing or unusable index turns a lookup into a full scan; cost then grows with table size.
  (W5, W17) `[verified: read in source]` Incidents are in the talks file.
- Stale statistics flip a plan from index to scan with no code change. (W10, W13 for the
  mechanism) `[verified: read in source]` Incidents are in the talks file.
- An indexed query can still be slow: a range scan that matches many entries does one table
  access per entry. Rebuilding the index does not fix this. (W32) `[verified: read in source]`
- Checkpoints cause I/O bursts; PostgreSQL spreads them over 0.9 of the checkpoint interval by
  default. (W4) `[verified: read in source]`
- LSM: when flush or compaction cannot keep up with writes, RocksDB deliberately slows or stops
  writes. Triggers: too many memtables waiting to flush, too many level 0 files, too many bytes
  pending compaction. Without this, space use and read cost would grow without bound. A stalled
  write thread can block indefinitely. (W27) `[verified: read in source]`
- LevelDB's own notes describe the read-side symptom: if compaction is throttled while writes
  continue, level 0 files pile up and every read must merge more files. (W25)
  `[verified: read in source]`
- Durability settings relaxed for speed lose recent commits on a crash (see 2.3). Turning
  PostgreSQL's `fsync` off is different and worse: it risks "arbitrarily bad corruption". (W3)
  `[verified: read in source]`
- Storage that acknowledges a flush it has not done defeats the log. (W2, W15)
  `[verified: read in source]`

### 2.10 Going deeper

- B-tree versus LSM is a three-way trade among read cost, write cost and space, which RocksDB
  frames as the three amplification factors. (W28) `[verified: read in source]`
- RocksDB's overview says most LSM engines "cannot support an efficient range scan API" because a
  scan must look into multiple files, and describes its prefix-based mitigation. (W26)
  `[verified: read in source]` (line read to about 500 characters)
- Hellerstein and others: recovery logic is not generic; it is tied to each access method's
  implementation, and the simple three-rule story "is complicated by the need for extreme
  performance". (W31) `[verified: read in source]`
- The names ARIES, "steal" and "no-force" appear in W31 next to the passage read; their
  definitions were not read. `[unverified: memory]` for anything beyond the names.

---

## 3. Numbers

Only numbers read in a source. Each is a default or a stated example, not a measurement of mine.

| Number | Source | Date of source | Conditions |
|--------|--------|----------------|------------|
| Page size "usually 8 kB" | W8 | PG 19 docs, 2026 | PostgreSQL default; changeable only at compile time |
| Page header 24 bytes; item identifier 4 bytes | W8 | PG 19 docs, 2026 | PostgreSQL page layout |
| Default page size 4096 bytes; allowed 512 to 65536, powers of two | W14, W19 | SQLite docs as served 2026 | SQLite |
| Default index page size 16KB | W20 | MySQL 8.4 manual | InnoDB, `innodb_page_size` default |
| Disk sectors "commonly 512 bytes"; a PostgreSQL write is 8192 bytes, 16 sectors | W2 | PG 19 docs, 2026 | The torn-page explanation |
| "over 99% of all pages are leaf pages" | W7 | PG 19 docs, 2026 | "Typically", PostgreSQL B-tree |
| Entries per node "often hundreds"; depth "four or five" for "millions of records"; six "hardly ever seen" | W32 | site as served 2026 | Winand's general statement; no engine or key size given |
| Winand's toy tree: 4 entries per node, depth 3, holds up to 64 entries; a million records would need ten levels at that fan-out | W32 | site as served 2026 | Illustration only |
| Checkpoint every 5 minutes or at 1 GB of log; completion target 0.9 | W4 | PG 19 docs, 2026 | PostgreSQL defaults |
| Asynchronous commit risk window: at most 3 × `wal_writer_delay` | W3 | PG 19 docs, 2026 | PostgreSQL; the default value of the delay was not read |
| Up to about one second of transactions lost with settings 0 or 2 | W24 | MySQL 8.4 manual | InnoDB `innodb_flush_log_at_trx_commit`; "not 100% guaranteed" |
| Sequential scan cost (345 × 1.0) + (10000 × 0.01) = 445 | W9 | PG 19 docs, 2026 | The docs' regression-test table `tenk1`; planner cost units, not time |
| Index scan for one row: cost 8.30; bitmap scan for 100 rows: 224.98 | W9 | PG 19 docs, 2026 | Same table; estimates "might vary slightly" |
| A full scan of 7 million rows "might read megabytes" to find one 8-byte number | W17 | page updated 2026-03-22 | SQLite's illustration |
| Rowid lookup on 10 million rows "about 1 million times faster" than a full scan | W17 | page updated 2026-03-22 | SQLite's own estimate, N over log N |
| Log file about 4MB before it becomes a sorted table; level 0 compacts at four files; 2MB output files; level L limit 10^L MB | W25 | file on `main`, 2026 | LevelDB defaults as documented |
| Worst-case ordinary compaction reads and writes 26MB, about 0.5 second at 100MB/s | W25 | written around 2011 (the file's only date is 4 Feb 2011) | LevelDB's own estimate; "ballpark" disk rate of that era |
| SSTable block "typically" 64KB | W29 | 2006 | Bigtable |
| Write amplification about 33 (1 + 2 + 10 + 10 + 10); size amplification 1.14 | W28 | wiki as served 2026 | RocksDB's worked example: level compaction, level 1 same size as level 0, each later level ten times larger, 500GB of data |
| Write amplification 50 at 500 MB/s disk gives a 10 MB/s sustainable write rate | W28 | wiki as served 2026 | RocksDB's illustration, not a measurement |
| Sustained write rate up to 10 times higher with multi-threaded compaction on SSD | W26 | wiki as served 2026 | "It is observed"; no setup given. Treat as weak |
| B-tree index on a history table doubles transaction I/O cost, raising system cost up to fifty percent | W30 | written 1995 | The paper's TPC-A example on 1995 disks; historical |
| Pages one sixteenth free on sequential insert; half to fifteen sixteenths full on random insert; merge threshold 50% | W20 | MySQL 8.4 manual | InnoDB clustered index |
| Insert time up by "a factor of a hundred" with one index | W32 | site as served 2026 | Conditions are in a chart that was not seen. Do not use as a general figure |

### Derived arithmetic (mine, labelled `[derived]`)

- With 100 entries per node, four levels can address 100^4 = 100 million entries and five levels
  10 billion. This is consistent with Winand's "four or five" for millions of records but is my
  arithmetic, not his. `[derived]`
- A lookup in a depth-4 index on a heap table reads 4 index pages plus 1 table page, so 5 page
  reads, before any caching. `[derived]` from W32's three steps and W12.
- 8 kB page ÷ 512-byte sector = 16 sectors (the docs state this too). `[derived]`, agrees with W2.
- PostgreSQL does not state a fan-out for its B-tree in the passages read. Any entries-per-page
  figure for PostgreSQL would be my estimate and is not offered.

---

## 4. Disagreements and open questions

- **"Database" is not one design.** PostgreSQL keeps a heap plus secondary indexes; InnoDB and
  SQLite store rows inside a B-tree. The page must not describe one as universal. (W12, W21, W14)
- **Undo journal versus redo log.** SQLite's default is a rollback journal (old content saved
  first); PostgreSQL's log and SQLite's WAL mode are redo logs. InnoDB's manual text read here
  covers only redo. The page should say which it is describing. Undo in PostgreSQL and InnoDB was
  not researched: it belongs to the transactions step.
- **Depth figures.** Winand's "four or five" is a general statement with no engine, page size or
  key size. No primary documentation read here gives depth for a row count. The O(log N) binary
  search framing in SQLite's planner page is a logical model, not a page-read count.
- **Is LSM "faster for writes"?** O'Neil's claim is about disk-arm cost in 1995. RocksDB's own
  example shows about 33 bytes written per byte stored under level compaction. Whether an LSM
  engine writes less than a B-tree engine on modern SSDs was not settled by anything read. The
  page should state the mechanism (sequential appends, deferred sorting) and not a speed ranking.
- **Sector size.** PostgreSQL says sectors are commonly 512 bytes; SQLite's page notes the move
  to 4096-byte sectors. Both are dated remarks.
- **Not verified:** how B-tree deletes and page merges work beyond InnoDB's 50% merge threshold;
  the default `wal_writer_delay`; the buffer pool (mentioned in W23, not researched); how
  compaction interacts with snapshots; any measured lookup latency. Nothing on the page should
  rest on these.
- **Comer's survey and the two paid books** support nothing.

---

## 5. Further reading picks

1. **Markus Winand, "Anatomy of an SQL Index"** (Use The Index, Luke), three short web pages,
   perhaps 15 minutes. Free, author-published. The clearest account of leaf chain plus tree and
   of why an indexed query can still be slow. Read here in part (figures not seen).
2. **SQLite, "Query Planning"**, one long web page. Free, first-party. Builds from full scan to
   covering index with one running example. Read here in part.
3. **SQLite, "Atomic Commit In SQLite"**, one long web page. Free, first-party. Step-by-step
   account of what must be flushed and when, and what hardware can do wrong. Read here in part.
4. **PostgreSQL documentation, chapter 28 "Reliability and the Write-Ahead Log"**, sections 1 and
   3, about ten minutes. Free, first-party. Read here in full for those two sections.
5. **Chang and others, "Bigtable"** (OSDI 2006), sections 5.3 and 5.4, about one page of a
   14-page paper. Free on Google's site. The log-structured design as built, in a few paragraphs.
6. **Hellerstein, Stonebraker and Hamilton, "Architecture of a Database System"** (2007), 119
   pages, senior. Free on a co-author's site. The whole engine in one document. Read here only in
   three short passages, so the recommendation rests on those and on its standing.

---

## Could not source

- Comer, "The Ubiquitous B-Tree" (1979): the publisher refused the request (HTTP 403).
- Petrov, *Database Internals*, and Kleppmann, *Designing Data-Intensive Applications*: paid
  books, `model memory`, supporting nothing.
- A primary-source statement of B-tree depth for a given row count in a named engine (only
  Winand's general statement was found).
- A measured, dated comparison of B-tree and LSM write or read cost on current hardware.
- PostgreSQL's B-tree fan-out or entries per page.
- The conditions behind Winand's "factor of a hundred" insert figure (they are in a chart).
- CMU 15-445 course notes (timed out).
- The final journal year of the LSM-tree paper (1996 is model memory; the copy read says "to be
  published").
- The mechanism paragraphs of SQLite's WAL page (section 2 opening) and the LevelDB recovery
  section: fetched but not read, so nothing rests on them.
