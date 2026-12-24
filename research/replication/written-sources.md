# Research notes: "How do copies of data stay in step?" (written sources)

Researcher pass over written sources for the building-block page `replication` (step 14): official
database documentation, papers, lecture notes and analyses. Talks and first-party incident reports
are in the companion file `talks-and-incidents.md`; its IDs (T1, I1 to I6) are used here for
cross-reference. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain command-line client and its
text (converted with `w3m` or `pdftotext`) was read directly, not through a summarising tool. Three
web searches were used only to find candidates; nothing from a search digest is evidence. Where
only part of a document was read, the level is `partial read` and the row says which part. Figures
and diagrams did not survive text extraction; nothing that appears only in a picture is cited.
Two-column PDFs (S12, S17) extracted with the columns interleaved in places; passages were read in
context and the quotes below are from unbroken lines.

**Robots files.** Before fetching, the robots file of every site was read. What they said:

- `aphyr.com` (Kingsbury's personal site): lists AI clients by name, including this kind, and
  disallows everything for them. **Refused. Nothing was fetched.** See X1.
- `vldb.org`: the request for the robots file itself returned 403. Treated as a refusal; the
  publisher's copy of the PBS paper was not fetched. The authors' own copy was read (S17).
- `jepsen.io`: disallows only `/llm/` for everyone. The analyses are outside that path and were
  fetched. The index page carries a footer line saying more information for LLM scrapers is
  available; it links into the disallowed path and was not opened. Flagged for the owner.
- `martin.kleppmann.com`: the file contains only a commented "content signals" preamble. It has no
  `User-agent` line, no `Disallow` line and no signal value. Its own clause (c) says that where no
  signal is given, permission is neither granted nor restricted. I read that as no refusal and
  fetched one post (S23). **Flagged for the owner**: if the owner reads the preamble as a refusal,
  S23 must be dropped; nothing on the page should rest on S23 alone (see 4.2).
- `www.cl.cam.ac.uk` (Kleppmann's employer at the time, hosting his lecture notes): no AI rules; the
  notes' path is not disallowed.
- `www.bailis.org`: allows everything except `/private/`.
- `about.gitlab.com`: names AI clients, but gives them the same disallowed folders as everyone plus
  one partner-papers folder. The blog is not disallowed for them. Read as no refusal for the blog.
- `www.allthingsdistributed.com`, `www.postgresql.org`, `dev.mysql.com`, `cassandra.apache.org`
  (allows `/doc/latest`), `docs.riak.com` (disallows only old version paths), `kafka.apache.org`,
  `www.mongodb.com`, `github.blog`, `sre.google`, `www.infoq.com`: no rule against AI clients and
  none of the paths used is disallowed.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <file>]`: verified by the researcher of a published page, recorded in that
  page's research folder, and not re-opened by me. Reusable, but the fact checker should treat it as
  that folder's claim.
- `[unverified: memory]`: from model memory, not checked against a source.
- `[derived]`: my own arithmetic or logic.

Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker can
find the passage. They are not for the page.

Vocabulary note: the sources say primary/standby (PostgreSQL), source/replica (MySQL),
primary/secondary (MongoDB), leader/follower (Kafka, Kleppmann), coordinator/replica (Dynamo,
Cassandra). These notes say "leader" and "follower" except when reporting a source's own term.

Section numbers of manuals are written as "26.2.8 part 1" where the manual uses a fourth level.

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S23 (twenty-three).

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | PostgreSQL documentation, 26.2 "Log-Shipping Standby Servers" | PostgreSQL Global Development Group | PostgreSQL 19 docs (page banner: "Current (19)") | https://www.postgresql.org/docs/current/warm-standby.html | 1 | `partial read` | The introduction, the first paragraphs of 26.2.1, all of 26.2.2 Standby Server Operation, 26.2.5 Streaming Replication (main text and part 2 Monitoring), the opening and caution of 26.2.6 Replication Slots, all of 26.2.7 Cascading Replication, all of 26.2.8 Synchronous Replication (parts 1 to 4), all of 26.2.9 Read-Your-Writes Consistency. Not read: 26.2.3, 26.2.4, 26.2.5 part 1, the two sub-parts of 26.2.6, 26.2.10. |
| S2 | PostgreSQL documentation, 26.3 "Failover" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/warm-standby-failover.html | 1 | `full text read` | Whole section. |
| S3 | PostgreSQL documentation, 19.5 "Write Ahead Log" settings | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/runtime-config-wal.html | 1 | `partial read` | Only the `synchronous_commit` entry with its Table 19.1, and the `wal_writer_delay` entry. Nothing else on the page. |
| S4 | PostgreSQL documentation, 19.6 "Replication" settings | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/runtime-config-replication.html | 1 | `partial read` | Only the `wal_sender_timeout` and `wal_receiver_timeout` entries. |
| S5 | PostgreSQL documentation, 28.3 "Write-Ahead Logging (WAL)" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/wal-intro.html | 1 | `full text read` | Whole section (it is short). |
| S6 | PostgreSQL documentation, Chapter 29 "Logical Replication" (chapter opening) and 29.8 "Conflicts" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/logical-replication.html and https://www.postgresql.org/docs/current/logical-replication-conflicts.html | 1 | `partial read` | The first three paragraphs of the chapter opening; in 29.8, the opening paragraph and the first four conflict types. The rest was not read. |
| S7 | MySQL 8.4 Reference Manual, Chapter 19 "Replication" (chapter opening) | Oracle | MySQL 8.4 manual (footer: 2026) | https://dev.mysql.com/doc/refman/8.4/en/replication.html | 1 | `full text read` | The whole chapter-opening page. The site did not refuse. |
| S8 | MySQL 8.4 Reference Manual, 19.4.10 "Semisynchronous Replication" and 19.4.10 part 2 "Configuring Semisynchronous Replication" | Oracle | MySQL 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html and https://dev.mysql.com/doc/refman/8.4/en/replication-semisync-interface.html | 1 | `full text read` | Both pages whole. The installing and monitoring sub-pages were not opened. |
| S9 | MySQL 8.4 Reference Manual, 19.2 "Replication Implementation", 19.2.1 "Replication Formats", 19.2.1 part 1 "Advantages and Disadvantages of Statement-Based and Row-Based Replication" | Oracle | MySQL 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/replication-implementation.html , https://dev.mysql.com/doc/refman/8.4/en/replication-formats.html , https://dev.mysql.com/doc/refman/8.4/en/replication-sbr-rbr.html | 1 | `partial read` | 19.2 opening page whole; 19.2.1 opening page whole; in part 1, the advantages of statement-based, the first disadvantages of statement-based (through the list of unsafe functions' first item) and the advantages of row-based. Not read: the rest of part 1, and 19.2.2 to 19.2.5. |
| S10 | MySQL 8.4 Reference Manual, 19.4.8 "Switching Sources During Failover" | Oracle | MySQL 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/replication-solutions-switch.html | 1 | `partial read` | From the start through the steps for promoting one replica and repointing the others. The closing part (returning the old source) was not read. Figures not seen. |
| S11 | MySQL 8.4 Reference Manual, 20.1.1 part 2 "Group Replication" | Oracle | MySQL 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/group-replication-summary.html | 1 | `partial read` | The first five paragraphs (what a group is, total order, certification, first-commit-wins). The rest was not read. |
| S12 | Dynamo: Amazon's Highly Available Key-value Store (SOSP '07) | DeCandia, Hastorun, Jampani, Kakulapati, Lakshman, Pilchin, Sivasubramanian, Vosshall, Vogels (Amazon) | 2007 | https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf | 1 | `partial read` | The copy on Werner Vogels's own site (he is an author and Amazon's CTO). Read: abstract; the passage in section 2.3 on who resolves conflicts; sections 4.3 Replication, 4.4 Data Versioning, 4.5 Execution of get and put, 4.6 Hinted Handoff, the start of 4.7 (Merkle trees); the three usage patterns and the N, R, W discussion that open section 6; the divergent-versions passage in 6.3. Not read: sections 1, 3, 4.1, 4.2, 4.8, 4.9, 5, 6.1, 6.2, 6.4 onward. Figures not seen. Columns interleaved in extraction. |
| S13 | Apache Cassandra documentation, "Dynamo" architecture page, and "Hints" | Apache Cassandra project | "latest" docs, undated | https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html and https://cassandra.apache.org/doc/latest/cassandra/managing/operating/hints.html | 1 | `partial read` | Dynamo page: the overview list, the versioning paragraph under "Dataset Partitioning", the opening of "Multi-master Replication", then "Data Versioning", "Replica Synchronization", "Tunable Consistency" and "Picking Consistency Levels" in full. Hints page: the three opening paragraphs and the first paragraph of "Hinted Handoff". Not read: token ring, gossip, the rest of the hints page. The read-repair page was downloaded and not read. |
| S14 | Riak KV documentation, "Replication Properties" | Riak (Basho's documentation, now hosted by Riak) | docs for Riak KV 2.2.3 (the version the "latest" address serves) | https://docs.riak.com/riak/kv/latest/developing/app-guide/replication-properties/index.html | 1 | `partial read` | Introduction, the "Available Parameters" table, the openings of "R Value and Read Failure Tolerance" and "W Value and Write Fault Tolerance", all of "Primary Reads and Writes with PR and PW", "Durable Writes with DW". Not read: the N value section, `notfound_ok` detail, client examples, the scenarios table. |
| S15 | Apache Kafka documentation, Design, section "Replication" (with "Replicated Logs: Quorums, ISRs, and State Machines", "Unclean leader election", "Availability and Durability Guarantees", start of "Replica Management") | Apache Kafka project | Kafka 4.4 docs (page: "Last modified October 26, 2026") | https://kafka.apache.org/44/design/design/ | 1 | `full text read` of that section | The whole Replication section and its sub-sections, through the first two paragraphs of "Replica Management". The rest of the Design page was not read. |
| S16 | MongoDB Manual: "Replication", "Write Concern", "Rollbacks During Replica Set Failover", "Replica Set Elections" | MongoDB | manual version shown as "9.0 (Current)" | https://www.mongodb.com/docs/manual/replication/ , https://www.mongodb.com/docs/manual/reference/write-concern/ , https://www.mongodb.com/docs/manual/core/replica-set-rollbacks/ , https://www.mongodb.com/docs/manual/core/replica-set-elections/ | 1 | `partial read` | Replication: from the start through "Read Preference", plus footnote 1. Write Concern: from the start through "Implicit Default Write Concern" (first bullet). Rollbacks: whole page. Elections: whole page. Diagrams seen only as captions. |
| S17 | Probabilistically Bounded Staleness for Practical Partial Quorums (PVLDB 5(8)) | Bailis, Venkataraman, Franklin, Hellerstein, Stoica (UC Berkeley) | 2012 | http://www.bailis.org/papers/pbs-vldb2012.pdf | 1 | `partial read` | The first author's own copy. Read: abstract, section 1, section 2.2 (Dynamo-style quorums), 2.3 (typical configurations), 5.6 (observed t-visibility). Not read: sections 3, 4, 5.1 to 5.5, 5.7 onward, apart from isolated lines. Figures not seen. Table 4 was read from a second, layout-preserving text extraction; the numbers cited are also stated in running text except where the Numbers section says otherwise. The first request returned a gateway error (522); a second, identical request succeeded. |
| S18 | Distributed Systems lecture notes (University of Cambridge, Michaelmas 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | 2 (course text by a recognised author) | `partial read` | All of chapter 5 "Replication" (5.1, 5.2, 5.3; slides 87 to 104); the opening of chapter 6 (slide 105) and the passage around slides 109 and 110 (two leaders, terms); the passage in 7.2 around slides 132 to 134 (quorum reads are not linearizable; the ABD fix). The rest of the 80-odd pages was not read. Slide drawings extracted as scattered text. |
| S19 | Jepsen analysis: MongoDB 3.4.0-rc3 | Kyle Kingsbury (Jepsen) | 2017 (7 Feb) | https://jepsen.io/analyses/mongodb-3-4-0-rc3 | 1 | `partial read` | Abstract, section 1 Background, section 2 Protocol Version 0, section 3 Verification (with its result), and the first three paragraphs of section 4. Not read: the rest of section 4 onward. The abstract says the work was funded by MongoDB. |
| S20 | Jepsen analysis: Amazon RDS for PostgreSQL 17.4 | Kyle Kingsbury (Jepsen) | 2025 (29 Apr; update 3 May) | https://jepsen.io/analyses/amazon-rds-for-postgresql-17.4 | 1 | `partial read` | Abstract, the update note, Background, and the start of Test Design. Results sections not read. |
| S21 | Jepsen analysis: MariaDB Galera Cluster 12.1.2 | Kyle Kingsbury (Jepsen) | 2026 (16 Mar) | https://jepsen.io/analyses/mariadb-galera-cluster-12.1.2 | 1 | `partial read` | Abstract and the first part of Background (through 1.1 Safety, first paragraphs). Results not read. |
| S22 | Site Reliability Engineering, chapter 23 "Managing Critical State: Distributed Consensus for Reliability" | Laura Nolan, ed. Tim Harvey (Google; O'Reilly) | 2016 book; page footer "Copyright 2017 Google" | https://sre.google/sre-book/managing-critical-state/ | 1 | `partial read` | The paragraphs on partitions and on BASE and multimaster replication, and the three case studies (split brain, failover needing a human, faulty group membership) with the paragraph that follows them. The body of the chapter (how consensus works, performance, deployment) was not read. Free official copy. |
| S23 | How to do distributed locking | Martin Kleppmann | 2016 (8 Feb) | https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | 1 | `partial read` | The passage on a paused lock holder, and "Making the lock safe with fencing". The Redlock analysis was not read. Diagrams seen only as captions. See the robots note above. |
| R1 | Sources verified for `read-replicas` and reused here without re-opening: GitLab "Database Load Balancing" docs; GitHub "Mitigating replication lag ... with freno"; Shopify "Read Consistency with Database Replicas"; Datadog "When failover isn't safe"; PostgreSQL 26.4 "Hot Standby" | various | various | see `research/read-replicas/written-sources.md` rows S13, S14, S16, S17, S2 | 1 | as recorded there | Not opened by me. Cited below only with the tag `[verified earlier: read-replicas]`. |
| R2 | Sources verified for `how-consistent` and reused here without re-opening: Vogels "Eventually Consistent - Revisited"; Terry "Replicated Data Consistency Explained Through Baseball"; Jepsen MongoDB 4.2.6 | various | various | see `research/how-consistent/written-sources.md` rows S1, S2, S13 | 1 | as recorded there | Not opened by me. Cited below only with the tag `[verified earlier: how-consistent]`. |
| X1 | Kingsbury's posts on aphyr.com ("Call me maybe" series: Redis Sentinel, MongoDB, Elasticsearch, and others) | Kyle Kingsbury | 2013 to 2015 | aphyr.com | 1 | `could not access` | The site's robots file refuses AI clients by name. Nothing fetched. Supports no claim. |
| X2 | PBS paper, publisher's copy | as S17 | 2012 | vldb.org | 1 | `could not access` | The site returned 403 to the request for its robots file. Not fetched. S17 (author's copy) was read instead and is the copy named. |
| X3 | Session Guarantees for Weakly Consistent Replicated Data (PDIS 1994) | Terry, Demers, Petersen, Spreitzer, Theimer, Welch | 1994 | not fetched | 1 | `could not access` | The only copy I know of is on a university course page, which is a third-party copy and is not used under the current rule. No author-hosted or employer-hosted copy was located. Supports no claim. Its ideas are reported below only through Vogels and Terry (R2). |
| X4 | Jepsen analysis: Redis-Raft; Google SRE book chapter 26 "Data Integrity"; Cassandra "Read repair" page | various | various | downloaded | 1 | not read | Downloaded and not read. Cited nowhere. |
| B1 | Designing Data-Intensive Applications (1st ed. 2017; 2nd ed. 2026 with Chris Riccomini), chapters on replication | Martin Kleppmann | 2017 / 2026 | https://dataintensive.net/ | 2 | `model memory` | Not opened. Paid. Supports no claim. |
| B2 | Database Internals | Alex Petrov | 2019 | (not fetched) | 2 | `model memory` | Not opened. Paid. Supports no claim. |

Failed or refused fetches: X1 and X2 (refusals, not retried by other means); S17's first request
(gateway error, same request repeated once). Everything else returned normally.

---

## 2. Findings

Grouped to match the building-block anatomy: what it is and why (2.1), how it works (2.2 to 2.5),
the other shapes (2.6, 2.7), what it costs (2.8), how it fails (2.9), defences and subtleties (2.10).

### 2.1 What replication is, and the three reasons to keep copies

- Replication means keeping a copy of the same data on several machines, each called a replica. It
  is easy if the data never changes (copy it once); the whole problem is handling changes. (S18,
  section 5) `[verified: read in source]`
  **Quote for checking:** "the main problem in replication is managing changes to the data".
- **Survive a machine loss.** If one replica is faulty the others can still be reached (S18). MongoDB
  states the purpose as tolerating "the loss of any single server" (S16). PostgreSQL frames a
  standby as a server "ready to take over operations if the primary server fails" (S1).
  `[verified: read in source]`
- **Serve more reads.** MySQL lists "scale-out": all writes go to the source, reads may go to
  replicas (S7). MongoDB says replication "can provide increased read capacity" (S16).
  `[verified: read in source]`
- **Be nearer to users.** Kleppmann's slide: replicas "can be distributed around the world, near
  users" (S18, slide 87). MongoDB: copies in different data centres "can increase data locality"
  (S16). MySQL lists "long-distance data distribution" (S7). `[verified: read in source]`
- Other uses the manuals list, out of the page's scope but real: backups taken from a replica,
  analytics on a replica, a deliberately delayed replica (S7). `[verified: read in source]`
- **Copies only help if the system keeps working when one is down.** With more replicas, the chance
  that at least one is faulty goes up; the chance that all are faulty at once goes down sharply.
  Kleppmann's table, assuming each replica is unavailable with probability 0.01 independently: with
  three replicas, about 0.03 that at least one is faulty and 10 to the power of minus 6 that all
  three are. He marks the independence assumption as untrue in practice. (S18, slide 96)
  `[verified: read in source]`
  **Quote for checking:** "Without fault tolerance, having multiple replicas would make reliability worse".

### 2.2 How a copy is kept: ship the log from one leader

- **The log already exists.** A database writes each change to a sequential log and flushes that
  before it touches the data files, so that after a crash it can redo the changes from the log
  (S5). Step 13 of the path (`how-databases-work`) covers this; the replication page can lean on
  it. `[verified: read in source]`
  **Quote for checking:** "changes to data files ... must be written only after those changes have been logged".
- **Replication reuses that log.** A PostgreSQL standby runs in continuous recovery: it reads the
  primary's log and applies it, for ever, instead of once after a crash. The log can arrive as
  whole 16 MB files (file-based log shipping) or as a stream of records over a TCP connection as
  they are generated (streaming replication). (S1) `[verified: read in source]`
  **Quote for checking:** "the server continuously applies WAL received from the primary server".
  **Quote for checking:** "streams WAL records to the standby as they're generated, without waiting for the WAL file to be filled".
- **One leader gives one order.** Many databases designate one replica as leader (primary,
  master); every transaction that changes data runs there; the leader commits them in one total
  order and sends the changes to followers, which apply them in that same order. Kleppmann calls
  this passive or primary-backup replication. (S18, section 5.3, slide 103)
  `[verified: read in source]`
  **Quote for checking:** "the followers apply those changes in commit order".
- **Why order matters: same start, same inputs, same order, same result.** A replica is a state
  machine; if every replica applies the same deterministic updates in the same order, all end in
  the same state. Even errors must be deterministic. (S18, slide 101) `[verified: read in source]`
- **MySQL's version.** The source records every change in its binary log. Each replica asks for a
  copy (the replica pulls; the source does not push), writes it to a local relay log, then executes
  it. Each replica proceeds at its own pace and can stop and start without affecting the source.
  (S9) `[verified: read in source]`
  **Quote for checking:** "it pulls the data from the source, rather than the source pushing the data to the replica".
- **Kafka's version.** Each partition has one leader and zero or more followers; all writes go to
  the leader; followers fetch from the leader as an ordinary consumer would and append to their own
  log; follower logs are identical to the leader's apart from a few not-yet-copied messages at the
  end. (S15) `[verified: read in source]`
- **MongoDB's version.** The primary records all changes in its operation log (oplog); secondaries
  copy the oplog and apply the operations. (S16) `[verified: read in source]`
- **What is in the log: the statement, or the changed data.** MySQL can log the SQL statements
  (statement-based) or the changed rows (row-based); row-based is the default. Statement-based
  logging is smaller but any nondeterministic statement is hard to replicate: the manual's examples
  include a nondeterministic function and `DELETE` or `UPDATE` with `LIMIT` and no `ORDER BY`.
  Row-based "is the safest form of replication". (S9) `[verified: read in source]`
  **Quote for checking:** "Any nondeterministic behavior is difficult to replicate when using statement-based replication."
- PostgreSQL has both shapes too: physical replication ships the log with "exact block addresses
  and byte-by-byte replication"; logical replication ships row changes identified by a key, to
  subscribers, in the publisher's order. (S6) Physical log shipping needs the same hardware
  architecture and, in general, the same major version on both sides. (S1)
  `[verified: read in source]`
- **A follower that falls too far behind cannot simply resume.** Without an archive, a PostgreSQL
  primary may recycle old log segments before a standby has received them; the standby must then
  be rebuilt from a fresh base backup. A replication slot makes the primary keep the segments
  instead, at the risk of filling the primary's disk. (S1) `[verified: read in source]` This is the
  mechanism behind the GitLab incident (I4 in the talks file).
  **Quote for checking:** "the standby will need to be reinitialized from a new base backup".
- **A new follower starts from a copy, then catches up.** A standby is first in "catchup mode";
  once its lag reaches zero for the first time it is "streaming". The catch-up can be long just
  after creation or after downtime. (S1, 26.2.8 part 4) `[verified: read in source]`
- **Followers can feed followers.** A standby can relay the log to further standbys (cascading
  replication) to reduce connections to the primary; in PostgreSQL this relaying is always
  asynchronous. (S1, 26.2.7) `[verified: read in source]`

### 2.3 Waiting for a copy before answering, or not

The single question: when the leader tells the client "committed", where is the change?

- **Asynchronous: on the leader only.** This is the default in PostgreSQL, MySQL and (for applying)
  MongoDB. (S1, S7, S16) `[verified: read in source]`
  - PostgreSQL: if the primary crashes, some committed transactions may not have reached the
    standby; the loss is proportional to the replication delay at the moment of failover. (S1,
    26.2.8)
    **Quote for checking:** "The amount of data loss is proportional to the replication delay at the time of failover."
  - MySQL: the source does not know whether or when a replica has received a transaction; failing
    over may land on a server that is missing transactions. (S8)
    **Quote for checking:** "there is no guarantee that any event ever reaches any replica".
- **Synchronous: on the leader and on at least one follower's disk.** PostgreSQL: each commit waits
  until the commit record is on disk on both primary and standby; data is then lost only if both
  crash together. The price is response time: the minimum added wait is the network round trip
  between them. (S1, 26.2.8) `[verified: read in source]`
  **Quote for checking:** "The minimum wait time is the round-trip time between primary and standby."
- **Synchronous has an availability price as well.** A commit waiting on a synchronous standby
  "may never be completed" if that standby crashes; and while it waits it holds its locks, which
  raises contention. PostgreSQL's advice is to name more candidate standbys than you require.
  (S1, 26.2.8 parts 3 and 4) `[verified: read in source]`
  **Quote for checking:** "Such transaction commits may never be completed if any one of the synchronous standbys should crash."
- **"Wait for all" is what MySQL calls fully synchronous**, and it does not offer it in ordinary
  replication: all replicas have committed before the source answers, so any replica can take over
  at any time, at the cost of "a lot of delay". (S8) `[verified: read in source]`
- **Semi-synchronous: wait for one (or k) of several, and for receipt only.** MySQL: the source
  waits until at least one replica has received the transaction's events and flushed them to its
  relay log; it does not wait for all replicas, and not for the replica to have executed them. The
  number of acknowledgements is configurable; the default is one. (S8) `[verified: read in source]`
  **Quote for checking:** "it is known that the data exists in at least two places".
- **MySQL semi-sync silently falls back.** If no replica acknowledges within a timeout, the source
  reverts to asynchronous replication and returns to semi-sync when a replica catches up. The
  default timeout is 10000 ms (10 seconds). (S8) `[verified: read in source]` So "semi-sync is on"
  does not by itself mean "every acknowledged commit is in two places".
  **Quote for checking:** "If a timeout occurs without any replica having acknowledged the transaction, the source reverts to asynchronous replication."
- **Where exactly the wait sits changes what other clients can see.** MySQL's default wait point
  (`AFTER_SYNC`) waits for the replica before committing in the storage engine, so no client sees
  the change before a replica has it. The alternative (`AFTER_COMMIT`) commits first: other clients
  can see a change that is then lost on failover. (S8, part 2) `[verified: read in source]`
- **PostgreSQL offers a ladder, per transaction.** `synchronous_commit` can be `off` (do not even
  wait for the local disk), `local`, `remote_write` (standby has it in its operating system, not
  on disk), `on` (standby has flushed it to disk), `remote_apply` (standby has replayed it, so
  queries there see it). It can be set per user, per database, per session or per transaction.
  (S3; S1, 26.2.8 part 1) `[verified: read in source]`
  - `off` risks losing recent commits on a crash but not corrupting the database; the window is at
    most three times `wal_writer_delay`. (S3)
  - Only `remote_apply` makes a commit visible on the standby before the client is told; the manual
    notes it causes "much larger commit delays" because it waits for replay. (S3)
- **Choosing which followers count.** PostgreSQL can require the first k standbys of a priority
  list (`FIRST 2 (s1, s2, s3)`) or any k of a list (`ANY 2 (s1, s2, s3)`); the second is
  quorum-based. (S1, 26.2.8 part 2) `[verified: read in source]`
- **MongoDB: the same choice is called write concern.** `w: 1` is acknowledged by the primary
  alone and can be rolled back if the primary steps down before a secondary has it.
  `w: "majority"` waits until a majority of data-bearing voting members have the change durably in
  their oplogs; it is the default "for most MongoDB deployments" since version 5.0. (S16)
  `[verified: read in source]`
  **Quote for checking:** "Data can be rolled back if the primary steps down before the write operations replicate to any of the secondaries."
- **Kafka: the same choice is called acks.** The producer waits for 0, 1 (leader only) or all
  replicas. "All" means all replicas currently in the in-sync set, not all assigned replicas; if
  the in-sync set has shrunk to one, an `acks=all` write succeeds with one copy. A topic setting,
  the minimum in-sync replica count, refuses such writes instead. (S15)
  `[verified: read in source]`
  **Quote for checking:** "“acknowledgement by all replicas” does not guarantee that the full set of assigned replicas have received the message".
- **The in-sync set (ISR).** The leader tracks which followers are caught up; a follower is removed
  if its session with the controller lapses or it falls behind for longer than
  `replica.lag.time.max.ms`. A message is committed only when every in-sync replica has it, and
  only committed messages are given to consumers. Only in-sync replicas may be elected leader.
  (S15) `[verified: read in source]`
  **Quote for checking:** "A write to a Kafka partition is not considered committed until all in-sync replicas have received the write."
- **Why Kafka does this instead of a majority vote.** To survive f failures a majority scheme
  needs 2f+1 copies; the ISR scheme needs f+1. The cost is that the ISR scheme waits for the
  slowest in-sync replica, where a majority scheme waits only for the fastest majority. (S15)
  `[verified: read in source]`
- **The general trade stated once.** The more followers the leader waits for before declaring a
  write committed, the more followers are safe to elect afterwards. (S15)
  `[verified: read in source]`
  **Quote for checking:** "if we tell the client a message is committed, and the leader fails, the new leader we elect must also have that message".

### 2.4 Replication lag, and what a reader can see because of it

- **Lag is the gap between a commit on the leader and its appearing on a follower.** PostgreSQL:
  "typically under one second" for streaming replication, provided the standby can keep up (S1).
  MongoDB defines it as the delay between an operation on the primary and its application on the
  secondary (S16). `[verified: read in source]`
- **Lag has parts, and they have different causes.** PostgreSQL's monitoring text separates: log
  generated but not yet sent (primary under heavy load); sent but not yet received (network, or a
  loaded standby); received but not yet replayed (the standby is replaying slower than it
  receives). (S1, 26.2.5 part 2) `[verified: read in source]` Only the last kind is still "lag" for
  a reader once the first two are closed, and `on` versus `remote_apply` in 2.3 is the difference
  between closing the first two and closing all three.
- **Reading your own write.** A client writes on the leader, reads from a follower straight away,
  and does not see what it wrote; to the user it looks lost. Kleppmann's definition: after a client
  writes a value, the same client reads that value or a later one. (S18, slide 97)
  `[verified: read in source]`
  **Quote for checking:** "from the client’s point of view it looks as if the value it has written has been lost".
  PostgreSQL's manual names the same thing and gives a mechanism: after the commit, take the
  primary's log position; on the standby, wait until replay has reached that position; then read.
  (S1, 26.2.9) `[verified: read in source]`
- **Going back in time.** A client that reads from one follower and then from a more lagged one
  sees newer data followed by older data. The guarantee that forbids this is monotonic reads.
  Defined in Vogels and Terry `[verified earlier: how-consistent]`; PBS names "session-based
  monotonic reads consistency" as one of the properties it gives probabilities for (S17)
  `[verified: read in source]`. Kleppmann's notes show the same anomaly across two clients with
  quorums (S18, slide 132), see 2.7. I did not find the phrase "going back in time" in a source
  opened this session; it is plain description, not a quotation.
- **MongoDB says the same of its secondaries**: because replication is asynchronous, reads from
  secondaries may return data that does not reflect the primary's state. (S16)
  `[verified: read in source]`
- **A reader can also see data that will be undone.** On MongoDB, clients reading at the "local"
  level can see a write before it is acknowledged, and can read data that a later failover rolls
  back. (S16, Rollbacks page) `[verified: read in source]` This is a different anomaly from
  staleness: the reader is ahead of what is durable, not behind.
- **Follower order is not always leader order.** Jepsen found that Amazon RDS for PostgreSQL
  multi-AZ clusters let primary and secondaries disagree about the order in which two transactions
  became visible, in healthy clusters with no failover: the primary makes transactions visible in
  the order of an in-memory lock, secondaries in log order. (S20, abstract and update note)
  `[verified: read in source]` Senior-level detail for "Going deeper"; it shows that "the follower
  is the leader, a moment ago" is not exactly true even with synchronous replication.
- How applications cope (stick to the leader for a few seconds after a write, carry a log position,
  skip lagged replicas) is settled on `read-replicas` and `how-consistent`; the notes are in
  `research/read-replicas/written-sources.md`. `[verified earlier: read-replicas]` Do not repeat.

### 2.5 When the leader dies: failover

Four steps, each with its own way to go wrong.

**Step 1: decide the leader is dead.**

- There is no way to see a crash directly; a follower sees only silence. PostgreSQL's timeouts for
  a silent replication connection default to 60 seconds on both sides; the manual notes a smaller
  value detects failure faster and a larger one judges a distant server more fairly. (S4)
  `[verified: read in source]`
- PostgreSQL itself does not decide. (S2) `[verified: read in source]`
  **Quote for checking:** "PostgreSQL does not provide the system software required to identify a failure on the primary and notify the standby database server."
- MongoDB members send heartbeats to each other every two seconds; a member not heard from for 10
  seconds is marked inaccessible, and an eligible secondary calls an election. (S16)
  `[verified: read in source]`
- **The timeout is a dial between two errors.** MongoDB: lowering the election timeout detects a
  dead primary sooner but calls more elections on healthy primaries during brief network delay,
  which increases rollbacks of `w: 1` writes. (S16) `[verified: read in source]` Kleppmann: a
  timeout-based detector may suspect a node that is working fine. (S18, around slide 109)
  **Quote for checking:** "the cluster may call elections more frequently due to factors such as temporary network latency even if the primary is otherwise healthy".
- A leader that is slow under load looks the same as a dead one. GitHub's September 2012 outage
  began exactly so (I2 in the talks file).

**Step 2: choose the new leader.**

- It should be the follower with the most complete log. MongoDB: a member cannot become primary
  unless it has the highest optime of any member it can see, and it needs a majority of votes.
  (S16) Kafka: only a member of the in-sync set. (S15) MySQL semi-sync: the manual's promise is
  that at least one replica has every acknowledged transaction; finding that replica is left to
  the operator or tooling. (S8) `[verified: read in source]`
- **"Longest log" and "latest timestamp" are both wrong rules.** Jepsen's MongoDB analysis walks
  through why: an isolated old leader can keep appending writes nobody acknowledged and end with a
  longer log, or a later clock time, than the side that did the real work. MongoDB's first
  protocol ordered log entries by wall-clock time and could elect such a node, discarding
  majority-acknowledged writes; its second protocol orders by an election counter (term) first.
  (S19) `[verified: read in source]`
  **Quote for checking:** "isolated nodes with more attempted ops could win elections".
- Choosing by agreement among the nodes is consensus, a later step on the path. One sentence at
  most on the page. Kleppmann: automatic leader transfer "is exactly what consensus algorithms do"
  (S18, chapter 6 opening). `[verified: read in source]`
- A human can choose instead. Kleppmann: manual failover is used in many databases and is fine for
  planned maintenance, but for a sudden outage an operator takes minutes at best. (S18, slide 105)
  `[verified: read in source]`

**Step 3: move the writers.** Clients must be sent to the new leader. PostgreSQL mentions IP
address migration as the job of external tooling (S2); MySQL's manual says web clients "should be
redirected" and the other replicas repointed with a command (S10). `[verified: read in source]`
GitHub's account of doing this with a proxy layer, and why virtual IPs and DNS were worse, is I3 in
the talks file.

**Step 4: deal with the old leader.**

- **Writes that are lost.** Whatever the old leader had committed and not yet shipped is not on
  the new leader. With asynchronous replication this is the normal outcome, sized by the lag at
  that moment (S1, S8). `[verified: read in source]`
- **The old leader's extra writes must be removed before it can rejoin.** MongoDB calls this a
  rollback: when the former primary rejoins as a secondary it reverts the writes the others never
  received, and by default saves them to files for a human to inspect. (S16, Rollbacks page)
  `[verified: read in source]`
  **Quote for checking:** "it reverts, or \"rolls back,\" its write operations to maintain database consistency with the other members".
  MySQL's instruction for semi-sync is blunter: do not reuse the failed source at all, because it
  may hold transactions no replica acknowledged. (S8) PostgreSQL names `pg_rewind` as the tool to
  bring the former primary back as a standby. (S2) `[verified: read in source]`
- **Two machines both believing they lead (split brain).** If the old leader comes back, or was
  never dead, and still accepts writes, the two diverge. PostgreSQL: you must have a way to tell
  the old primary it is no longer primary; this is "sometimes known as STONITH (Shoot The Other
  Node In The Head)". (S2) `[verified: read in source]`
  **Quote for checking:** "both systems think they are the primary, which will lead to confusion and ultimately data loss".
- MongoDB admits the state openly: two nodes may "transiently believe" they are primary; only one
  can complete majority writes; the other is a former primary that has not noticed, clients
  connected to it may read stale data even though they asked for the primary, and its new writes
  will roll back. (S16, footnote 1) `[verified: read in source]`
- **Why shooting the other node is not a complete answer.** Google's SRE book, case study 1: two
  file servers watch each other by heartbeat and each is set to shut the other down and take over.
  When the network turns slow or lossy, both time out and both fire; some commands do not arrive;
  the pair ends with both active, or both down. (S22) `[verified: read in source]`
  **Quote for checking:** "the system is trying to solve a leader election problem using simple timeouts".
- **After failover there is one copy.** PostgreSQL calls it a "degenerate state": the former
  standby is now primary and has no standby until one is rebuilt. Switching is fast; re-preparing
  the pair takes time. (S2) `[verified: read in source]`
- **Practise it.** PostgreSQL recommends switching over regularly as a test that failover works
  "when you need it". (S2) `[verified: read in source]`

### 2.6 The other shapes, in outline: several leaders

- **Why anyone wants it:** every site accepts writes locally, so a write need not cross the world
  and a site can keep working when cut off. (Framing only; S22 notes that systems with weaker
  semantics mostly "rely on multimaster replication".) `[verified: read in source]` for the S22
  sentence; the motivation is `[derived]`.
- **The price is conflicts.** Two leaders can accept changes to the same item at the same time.
  S22: writes are committed in different places concurrently and "there is some mechanism to
  resolve conflicts (often as simple as 'latest timestamp wins')", with surprising results under
  clock drift or partition. `[verified: read in source]`
- **Three ways sources resolve a conflict:**
  1. *Last write wins by timestamp.* Simple, and it discards one of the writes. Kleppmann marks it
     "Note: data loss!" (S18, slide 95). Cassandra does this per column and says plainly that its
     correctness depends on synchronised clocks (S13). `[verified: read in source]`
     **Quote for checking:** "Cassandra’s correctness does depend on these clocks".
  2. *Keep both and let the application merge.* Dynamo returns all versions that are not
     ancestors of one another, and the shopping-cart service merges them; an added item is never
     lost, but a deleted item can come back. (S12, section 4.4) Riak calls the kept versions
     siblings (S14, S18). `[verified: read in source]`
     **Quote for checking:** "an “add to cart” operation is never lost. However, deleted items can resurface."
  3. *Prevent it: order all transactions first, abort the loser.* MySQL Group Replication lets
     every server execute, then broadcasts each transaction in one agreed order and checks for two
     concurrent transactions touching the same row; the one ordered second is rolled back
     ("distributed first commit wins"). (S11) `[verified: read in source]` This buys conflict
     freedom with a coordination step on every commit.
- **A single-leader system becomes multi-leader by accident** when someone writes to a replica, or
  when split brain happens. PostgreSQL logical replication applies an incoming change even if the
  row was changed locally on the subscriber; a constraint violation stops replication until a
  human resolves it. (S6, 29.8) `[verified: read in source]`
- Detecting which of two writes came first without trusting clocks (version vectors) belongs to
  the later step on ordering events. One sentence. Dynamo's use of vector clocks is in S12 4.4.

### 2.7 The other shapes, in outline: leaderless with quorums

- **The model.** Every item is stored on N replicas. Any node can take a write. A coordinator
  sends the write to all N and reports success when W have answered; a read asks all N (Dynamo) or
  enough of them (Cassandra) and returns when R have answered. (S12, sections 4.3 and 4.5; S13;
  S17, section 2.2) `[verified: read in source]`
  **Quote for checking:** "Write operations are always sent to all replicas, regardless of consistency level." (S13)
- **What W + R > N gives.** The set that acknowledged the write and the set that answered the read
  share at least one replica, so the read sees that write or a later one. With N = 3, W = R = 2
  does it. (S18, slides 98 and 99; S13 "Picking Consistency Levels"; S12 4.5)
  `[verified: read in source]`
  **Quote for checking:** "Read quorum and write quorum share ≥ 1 replica" (S18).
- **What it tolerates.** Reads survive N minus R replicas being unreachable, writes N minus W.
  (S18, slide 99) `[verified: read in source]`
- **Latency follows the slowest replica you wait for**, which is why operators set R and W below
  N. (S12) `[verified: read in source]`
  **Quote for checking:** "the latency of a get (or put) operation is dictated by the slowest of the R (or W) replicas".
- **How the laggards catch up.** Three mechanisms, all in S12, S13 and S18:
  read repair (a reader that sees an old answer writes the new value back), hinted handoff (a
  stand-in node holds the write and forwards it when the intended node returns), and anti-entropy
  (replicas compare hash trees of their data in the background). Cassandra calls the first two
  "best-effort" and says only the third guarantees convergence. (S13) `[verified: read in source]`
- **What W + R > N does not give.** Each is sourced:
  1. *It holds only "under normal operation".* (S17, section 2.2) Dynamo does not insist on the
     item's own N replicas: reads and writes go to "the first N healthy nodes", so during a failure
     a write can be acknowledged by stand-ins that a later read does not ask (a "sloppy quorum").
     (S12, section 4.6) Riak has the same default and offers a strict mode (PR, PW) that is more
     current and fails more often. (S14) `[verified: read in source]`
     **Quote for checking:** "it does not enforce strict quorum membership and instead it uses a “sloppy quorum”".
  2. *A write that "failed" may still be there.* If fewer than W replicas answer, the client is
     told it failed, but the replicas that did take it keep it. Riak's note on PW says so directly.
     (S14) `[verified: read in source]`
     **Quote for checking:** "this does not necessarily mean that the write has failed completely".
  3. *Two concurrent writes still conflict.* Quorum overlap says a read meets the write; it does
     not say which of two simultaneous writes wins. Dynamo keeps both; Cassandra keeps the later
     timestamp (2.6). PBS states the extra condition for concurrent writes: W greater than half of
     N. (S17, section 2.2; the formula's brackets were damaged in extraction, re-check)
     `[verified: read in source]`
  4. *Reads can still go back in time.* Kleppmann's example with N = 3 and quorums of two: while a
     write is still in flight, one client reads the new value from one quorum, then a second
     client, starting after the first finished, reads the old value from a different quorum. The
     slide's title is "Not linearizable, despite quorum reads/writes". The fix (the reader writes
     the newest value back to a quorum before returning) costs every read a write. (S18, slides
     132 to 134) `[verified: read in source]`
  5. *It is a choice per request, and the common choice has been not to overlap.* PBS surveyed
     2012 practice: Cassandra then defaulted to N = 3, R = W = 1; Riak to N = 3, R = W = 2;
     LinkedIn ran Voldemort at N = 3, R = W = 1 where latency mattered. (S17, section 2.3)
     `[verified: read in source]` These are 2012 defaults; Riak's current page still shows quorum
     defaults (S14); Cassandra's current default was not checked.
- **How stale, in practice, when quorums do not overlap.** PBS measured it by simulation over
  latency distributions supplied by LinkedIn and Yammer; the figures are in section 3. The summary:
  the window is usually milliseconds, with a long tail driven by write latency. (S17)
  `[verified: read in source]`
- **Dynamo's own production figure.** With (N, R, W) = (3, 2, 2), a 24-hour profile of the
  shopping-cart service found 99.94% of requests saw exactly one version. (S12, 6.3)
  `[verified: read in source]` See section 3 for the full figures and a caveat.

### 2.8 What replication costs

- **Commit latency**, if you wait: at least one network round trip per commit (S1, S8).
  Semi-sync "works best for close servers communicating over fast networks" (S8).
  `[verified: read in source]`
- **Availability of writes**, if you wait and the follower is gone (S1; Kafka's minimum in-sync
  setting makes the same trade explicit, S15). `[verified: read in source]`
  **Quote for checking:** "it reduces availability since the partition will be unavailable for writes if the number of in-sync replicas drops below the minimum threshold".
- **Durability**, if you do not wait (2.3).
- **Stale reads** from followers (2.4), which the application has to handle.
- **Every replica does every write.** Each follower re-executes or re-applies all changes; copies
  add read capacity, not write capacity. MySQL's own "scale-out" bullet claims replication "can
  improve the performance of writes (since the source is dedicated to updates)"; that is the gain
  from moving reads off the source, not from sharing writes. (S7) `[verified: read in source]`
  Kafka on majority schemes: five copies means "5x the disk space requirements and 1/5th the
  throughput". (S15) `[verified: read in source]`
- **Disk on the leader** when a follower is slow or absent and the leader must keep log for it
  (replication slots, S1). MongoDB notes that growing lag builds "cache pressure on the primary"
  and by default throttles the primary's writes to keep majority lag under a target (flow control).
  (S16) `[verified: read in source]`
- **Network bandwidth** at least the rate at which the log is generated. (S1, 26.2.8 part 3)
  `[verified: read in source]`
- **Operations**: a failover procedure that must be written down and rehearsed (S2), and a rebuild
  path for a follower that has fallen off the log (S1).

### 2.9 How it fails (mechanisms; the incidents are in the talks file)

| Failure | How it shows itself | Source |
|---------|---------------------|--------|
| Acknowledged writes lost at failover (asynchronous, or semi-sync that had fallen back) | Rows that users saw are gone after promotion; the old leader holds extra log | S1, S8, S16; I1 |
| Two leaders | Both sides accept writes; identifiers generated twice; the sides cannot be merged by replay | S2, S16 footnote, S22; I1, I2 |
| Failover that should not have happened | A slow leader is declared dead; the new leader is cold or behind; flapping | S16 (timeout trade), S22; I2 |
| No failover when one was needed | Synchronous standby lost, commits hang; or nobody is safe to promote | S1 (26.2.8 part 4), S15 (unclean election); T1 |
| Follower falls off the log | Replication stops and the follower must be rebuilt from a full copy; during the rebuild there is no standby | S1; I4 |
| Lagging follower serves reads | Missing own writes, time going backwards | S1 (26.2.9), S16, S18 |
| Reader sees a write that is later rolled back | A value was displayed, acted on, and then never existed | S16 (Rollbacks), S19 |
| Election picks the wrong node | Majority-acknowledged writes discarded | S19 |
| Quorum that was not a quorum | Stale read or lost write despite W + R > N, during a failure | S12, S14, S17 |
| Conflict resolved by clock | One of two concurrent writes vanishes without an error | S13, S18, S22 |

- **Kafka's "what if they all die" is the cleanest statement of the last-resort choice.** Either
  wait for a replica that was in sync to come back (unavailable until then, possibly for ever), or
  take the first replica that returns as the new truth (available, and it may lack committed
  messages). Kafka's default since its 0.11 release is to wait. (S15) `[verified: read in source]`
  **Quote for checking:** "This is a simple tradeoff between availability and consistency."
- **Jepsen's reminder that documentation claims are not guarantees.** MariaDB Galera Cluster's
  documentation says "no lost transactions"; Jepsen's 2026 analysis reports committed transactions
  lost when nodes crash in quick succession under the recommended settings, and with crashes plus
  partitions. (S21, abstract) `[verified: read in source]` Only the abstract and background were
  read; cite it for the existence of the finding, not for detail.

### 2.10 Defences and subtleties (for "Going deeper")

- **Fencing: make the old leader's writes fail, instead of trusting it to stop.** Give each new
  leader (or lock holder) a number that only goes up, send it with every write, and have the
  storage reject any write carrying a number lower than one it has already seen. (S23)
  `[verified: read in source]` MongoDB's term and Kafka's persisted in-sync set are the same idea
  inside one system (S19, S15); Kleppmann's notes show a leader checking with a quorum that no
  later term exists before each decision (S18, slide 110). `[verified: read in source]`
  **Quote for checking:** "a fencing token is simply a number that increases".
- **A process cannot know it is still the leader.** It may be paused (garbage collection, a page
  fault, a stopped process) for longer than its lease and resume believing nothing happened; a
  check just before the write does not help because the pause can fall between the check and the
  write. (S23) `[verified: read in source]`
- **The durable copy and the visible copy are different things.** PostgreSQL's ladder (2.3)
  separates "on the standby's disk" from "visible on the standby"; MongoDB's `w: "majority"`
  waits for the oplog on a majority, after which members "asynchronously apply changes" (S16).
  So a system can be lossless at failover and still serve stale reads from a synchronous follower.
  `[verified: read in source]`
- **An acknowledged-by-majority write can still be lost if "acknowledged" did not mean "on disk".**
  MongoDB: with journaling of majority writes turned off, a majority write can roll back after a
  crash and restart of a majority (S16). Kafka deliberately does not require a flush to disk per
  write, saying it would cost "two to three orders of magnitude" in performance, and instead makes
  a returning replica re-sync fully before rejoining the in-sync set (S15).
  `[verified: read in source]`
- **Open argument: automatic or human failover.** GitHub turned automatic failover of its main
  database off in 2012 and had rebuilt it by 2018 (I2, I3). Google's SRE book argues a human is no
  better placed than a consensus system when the network is bad, and that human intervention
  scales poorly (S22, case study 2). `[verified: read in source]`
- **Open argument: majority or in-sync set.** Kafka's case for the in-sync set (fewer copies for
  the same failures tolerated) against waiting on the slowest member (S15).
- **Open argument: is last-write-wins acceptable.** Cassandra adopts it as the design (S13);
  Kleppmann's notes set an exercise asking students to critique that position (S18, exercise 17).

---

## 3. Numbers

Each is one vendor's documentation or one paper's measurement. Use for order of magnitude and for
"what the manual says today", with the date and condition attached. All accessed 2026-12-24.

| # | Number | What it measures, and under what conditions | Source |
|---|--------|---------------------------------------------|--------|
| N1 | Asynchronous streaming delay "typically under one second" | PostgreSQL 19 manual; "assuming the standby is powerful enough to keep up with the load". A general statement, not a measurement. | S1 |
| N2 | WAL files are 16 MB | PostgreSQL 19 manual; the unit of file-based log shipping. | S1 |
| N3 | Minimum added commit wait under synchronous replication = one network round trip | PostgreSQL 19 and MySQL 8.4 manuals. A lower bound stated in words, not a measured figure. | S1, S8 |
| N4 | Replication connection timeouts default to 60 seconds | PostgreSQL 19, `wal_sender_timeout` and `wal_receiver_timeout`. PostgreSQL itself takes no failover action on them. | S4 |
| N5 | With `synchronous_commit = off`, at most three times `wal_writer_delay` between "success" and safe on disk | PostgreSQL 19. Local durability, no replica involved. The default `wal_writer_delay` is 200 ms (same page), so the stated maximum is 600 ms `[derived]`. | S3 |
| N6 | MySQL semi-sync: waits for 1 replica by default; falls back to asynchronous after 10000 ms (10 seconds) by default | MySQL 8.4 manual, 2026. | S8 |
| N7 | MongoDB: heartbeats every 2 seconds; member marked inaccessible after 10 seconds; election timeout 10 seconds by default; "median time before a cluster elects a new primary should not typically exceed 12 seconds" | MongoDB manual, version shown as 9.0, default settings. The 12 seconds is the vendor's expectation, including detection and election, not a published measurement; the manual says network latency may extend it. | S16 |
| N8 | MongoDB: at most 7 voting members in a replica set of up to 50 | MongoDB manual. | S16 |
| N9 | MongoDB rollback: no size limit with the default algorithm; 300 MB with the older one; rollback time limit 24 hours by default | MongoDB manual. | S16 |
| N10 | Cassandra keeps hints for a down replica for 3 hours by default | Cassandra "latest" docs. After that, only repair brings the replica level. | S13 |
| N11 | Kafka: tolerating f failures needs 2f+1 copies with majority voting, f+1 with the in-sync set; per-write flush to disk would cost "two to three orders of magnitude" | Kafka 4.4 design docs. The second is the project's own estimate, no method given. | S15 |
| N12 | Dynamo's common configuration (N, R, W) = (3, 2, 2) | Amazon, 2007. | S12 |
| N13 | Dynamo shopping cart, 24 hours: 99.94% of requests saw exactly one version; 0.00057% saw 2; 0.00047% saw 3; 0.00009% saw 4 | Amazon production, 2007, configuration (3, 2, 2), "a couple hundred nodes". **Caveat: these four figures as printed do not add up to 100%.** Use the 99.94% with that note, or say "almost all". The paper attributes the rise in divergent versions to concurrent writers (automated clients), not failures. | S12 |
| N14 | Dynamo latency: 99.9th percentile "around 200 ms", about ten times the average | Amazon production, 2007, same configuration. Context for "latency is set by the slowest of R or W". | S12 |
| N15 | PBS, LinkedIn SSD latencies, N = 3, R = W = 1: 97.4% chance a read just after commit is consistent; over 99.999% after 5 ms; 99.9% reached at 1.85 ms | Simulation (Monte Carlo) over latency distributions fitted to LinkedIn's production Voldemort data, published 2012. Not a measurement of stale reads in production. Normal operation, no failures. The "immediately after commit" percentages in N15 to N17 come from the passage describing Figure 6, whose caption does not state R and W; that they are for R = W = 1 is inferred, because the passage's 1364 ms for Yammer matches the R = 1, W = 1 column of Table 4. | S17 |
| N16 | PBS, LinkedIn spinning disks, N = 3: with R = W = 1, 43.9% consistent immediately after commit, 92.5% after 10 ms, 99.9% reached at 45.5 ms; with R = 2, W = 1, 99.9% reached at 13.6 ms | As N15. The 43.9% and 92.5% are from the running text of section 5.6; 45.5 ms is in the introduction and in Table 4 (R = 1, W = 1 column); 13.6 ms is in section 5.6 and Table 4 (R = 2, W = 1 column). Table 4 was read from a second, layout-preserving extraction of the PDF; its caption says the 99.9% figure is over 50,000 reads and writes. | S17 |
| N17 | PBS, Yammer latencies: R = W = 1 gives 99.9% consistency only after 1364 ms; R = 2, W = 1 after 202 ms, with combined 99.9th-percentile latency 81.1% lower than the fastest strict quorum | As N15, Yammer's production Riak latencies, 2012. Shows the tail: the usual case is fast, the 99.9% bound is over a second. | S17 |
| N18 | PBS: on LinkedIn SSD figures with R = 2, W = 1, no staleness in 10 million simulated writes | As N15. | S17 |
| N19 | 2012 defaults: Cassandra N = 3, R = W = 1; Riak N = 3, R = W = 2 | PBS's survey, 2012. Historical. Riak's current docs still show `quorum` for R and W with N = 3 (S14). | S17, S14 |
| N20 | Jepsen, MongoDB old replication protocol, majority write concern: of 4525 attempted inserts, 322 were preserved and 93 were acknowledged then lost | A deliberately hostile test, published February 2017: five nodes, every primary repeatedly isolated, its clock advanced two minutes, then killed. Shows the loss is possible, not how often it happens in production. Fixed by the newer protocol, default for new replica sets since MongoDB 3.2. Work funded by MongoDB. | S19 |
| N21 | Independent-failure arithmetic: with per-replica unavailability 0.01, three replicas give about 0.03 chance that at least one is down and 10 to the minus 6 that all are | Kleppmann's lecture table; he states the independence assumption is not true in practice. Illustration, not data. | S18 |

Numbers verified by earlier researchers and reusable with their conditions
(`[verified earlier: read-replicas]`, see that file's table): GitHub sample lag readings of 0.04 to
0.39 seconds across four clusters (October 2017, one moment); GitHub semi-sync timeout 500 ms and
automated failover outage of 10 to 13 seconds in most cases, up to 25 in extreme ones (June 2018;
re-read by me this session, see I3 in the talks file); Datadog's latency cost by
`synchronous_commit` level (June 2026, baseline not stated); GitLab's load-balancer defaults.
Incident numbers are in `talks-and-incidents.md`, section 4.

### Derived arithmetic

- **Overlap check** `[derived]`: N = 3. W = 2, R = 2: 2 + 2 = 4 > 3, overlap of at least one.
  W = 1, R = 1: 2 is not greater than 3, a read may miss the write. W = 3, R = 1: overlap, but one
  replica down blocks every write. W = 1, R = 3: overlap, one replica down blocks every read.
- **Failures tolerated** `[derived]` from S18's rule: with N = 3, W = R = 2, one replica may be
  down for both reads and writes. With N = 5, W = R = 3, two.
- **Loss window under asynchronous replication** `[derived]` from S1's "proportional to the
  replication delay": writes lost at failover are about write rate times lag at that moment. At
  500 writes a second and 0.2 seconds of lag, about 100 writes. The inputs are illustrative, not
  sourced. GitHub's 954 un-replicated writes on one busy cluster (I1) is a real instance of the
  same quantity; GitHub did not publish that cluster's write rate or lag.
- **Why a follower cannot keep up when it is also serving reads** `[derived]`: a follower's work is
  the full write stream plus its share of reads; adding followers divides the reads, never the
  writes. (The decision page `read-replicas` already carries this arithmetic; do not repeat it.)

---

## 4. Disagreements, open questions, and what could not be verified

### 4.1 Disagreements between sources

1. **Is shooting the other node a sound defence?** PostgreSQL's manual presents STONITH as the
   necessary mechanism (S2). Google's SRE book calls it an "industry standard" that is
   "conceptually unsound" because it rests on timeouts (S22). GitHub in 2018 was building exactly
   that and conceded a short split-brain window would remain (I3). The page should present fencing
   by a rising number (S23) as the sounder idea and say the argument is live.
2. **What "synchronous" means.** PostgreSQL: on disk on the standby (S1). MySQL: "fully
   synchronous" means committed on all replicas, and its own offering is semi-synchronous (S8).
   Jepsen describes RDS multi-AZ as synchronous to "at least one" secondary (S20). MariaDB's
   documentation for Galera claims commit on all nodes, which Jepsen calls "obviously wrong" (S21).
   The page must define its three words itself and note that vendors' usage differs.
3. **What "semi-synchronous" means.** MySQL's meaning is specific: wait for receipt by k replicas,
   fall back on timeout (S8). Cloudflare's talk uses "semi-synchronous" for a topology of one
   synchronous replica plus asynchronous ones, with no fallback: they halt instead (T1). Two
   different things under one word.
4. **Majority or in-sync set** (S15 against the consensus tradition S18 describes). Kafka's own
   text gives both sides.
5. **Last write wins**: design choice (S13) or data loss (S18)?
6. **Does MySQL replication improve write performance?** S7's bullet says it can; the mechanism in
   S9 (every replica executes every change) says replicas add no write capacity. Not a real
   contradiction (S7 means the source is relieved of reads) but the page must not repeat the bullet
   bare.

### 4.2 Not verified, or weak

- **S23 rests on my reading of an unusual robots file** (see the top). The fencing idea is also
  supported, less directly, by S18 (terms and quorum checks) and S19 (terms replacing clock-based
  election IDs). If the owner rules S23 out, keep the idea and cite those.
- **PBS numbers N15 to N17**: the per-setting figures were matched against Table 4 in a second
  extraction of the PDF that kept the table's layout. The table's columns are close together; a
  human look at the PDF is worth it before a figure goes on the page.
- **PBS's condition for concurrent writes** (W above half of N): the formula was damaged in
  extraction.
- **Dynamo percentages (N13)** do not sum to 100% as printed. Known oddity of the paper as far as I
  recall `[unverified: memory]`; verify the four figures against the PDF.
- **Cassandra's current default consistency level** was not checked. Only the 2012 figure from PBS
  is sourced.
- **Whether hinted writes count toward W in Cassandra** was not established from the pages read.
  The Cassandra page describes the level `ANY` as the one where a stored hint is enough, which
  implies hints do not count at other levels, but I did not read a sentence saying so. Riak's page
  says its default does use fallback nodes to meet W (S14). Do not state the Cassandra behaviour
  as fact.
- **MongoDB version label "9.0 (Current)"** is as the page displayed it on the access date.
- **Kafka's "0.11" release** for the unclean-election default is from the docs' text; the release
  date was not looked up.
- **RDS long-fork finding (S20)**: only the abstract, update and background were read.
- **Galera finding (S21)**: abstract and background only.
- Nothing in this file about DDIA is sourced; the book was not opened.

### 4.3 What the fact checker should re-check first

1. Every **Quote for checking** against its page (manual pages are "current" and can change).
2. N6, N7 (defaults drift between versions).
3. N13, N15 to N18 against the PDFs.
4. S19's result line (4525, 322, 93) and the description of the test.
5. The four-part claim in 2.7 that W + R > N "does not give".

---

## 5. Further reading picks

1. **Kleppmann, Distributed Systems lecture notes, chapter 5 "Replication"** (S18). About nine
   pages of an 80-page free PDF. The cleanest first-principles treatment of quorums, read repair
   and why a leader gives order; the videos exist but were not watched. Read in full by me.
2. **PostgreSQL manual, 26.2.8 "Synchronous Replication" and 26.3 "Failover"** (S1, S2). Two short
   sections. The most candid vendor text on what waiting buys and on what the database does not do
   for you at failover. Read in full.
3. **Apache Kafka design docs, "Replication"** (S15). One section, roughly 1,800 words. Explains
   the in-sync set against majority voting and the "what if they all die" choice better than most
   textbooks. Read in full.
4. **DeCandia et al., "Dynamo"** (S12), sections 4.3 to 4.6 and 6. Sixteen pages in all. The
   origin of N, R, W, sloppy quorums and hinted handoff, with production figures. Senior. Partly
   read (those sections).
5. **Jepsen, "MongoDB 3.4.0-rc3"** (S19), sections 1 to 3. A worked demonstration of why "elect
   the node with the latest timestamp" loses acknowledged writes. Senior. Partly read.
6. **Bailis et al., "Probabilistically Bounded Staleness"** (S17), sections 1, 2 and 5.6. Twelve
   pages. How stale is "eventually", with numbers. Senior. Partly read.

Not recommended because not opened: DDIA (paid; model memory only).

---

## 6. Could not source

- **A vendor-neutral measurement of replication lag under load.** Only the PostgreSQL manual's
  "typically under one second" (a general statement), one organisation's sample readings (GitHub,
  via `read-replicas`) and one organisation's target (Cloudflare, T1) were found.
- **A typical lag figure from Oracle's MySQL manual.** The pages read give none.
- **A failover time for PostgreSQL itself.** The manual gives none and says it ships no failure
  detector. Figures exist only per tool or per organisation (GitHub 2018 in I3; MongoDB's own
  12-second expectation in N7).
- **A first-party incident report whose cause was a multi-leader write conflict.** None found.
  The multi-leader section rests on documentation and papers only.
- **A first-party incident report of a stale quorum read or lost quorum write in a Dynamo-style
  store.** None found. That section rests on S12, S13, S14, S17, S18.
- **Kingsbury's aphyr.com posts** (the original partition tests of Redis Sentinel, MongoDB,
  Elasticsearch and others): refused by the site's robots file. `could not access`.
- **The publisher's copy of the PBS paper** (vldb.org): refused. The author's copy was read.
- **Terry et al., "Session Guarantees" (1994)**: no author-hosted or employer-hosted copy located;
  the course-page copy used by an earlier researcher is not usable under the current rule.
- **"Designing Data-Intensive Applications"**: paid, not opened, `model memory`, supports nothing.
- **Cassandra's current default consistency level**, and whether hints count toward W there.
- **Kleppmann's recorded lectures and conference talks**: not watched (cannot be); only his
  written notes were read. See T2 in the talks file.
