# Research notes: "Should you add read replicas?" (written sources)

Researcher pass over written sources: official database documentation, papers and first-party
engineering articles. Talks and incident reports are in the companion file
`talks-and-incidents.md`; where a finding here rests on an incident report, it cites that file's
IDs (I1 to I5, T1, T2). Date of access for every URL: 2026-12-24.

**How sources were read.** Web access was available. Each page or PDF was downloaded and its text
(converted with `w3m` or `pdftotext`) was read directly, not through a summarising tool. Two web
searches were used only to find candidates; nothing from a search digest is used as evidence.
Where only some sections of a document were read, the access level is `partial read` and the row
says which parts. Nothing below is claimed as read unless it was.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked against a source.
- `[derived]` means simple arithmetic or logic of my own, no source needed.

Vocabulary note: sources call the two roles primary/standby (PostgreSQL), source/replica (MySQL),
primary/secondary (MongoDB, GitLab), writer/reader (Aurora) and leader/follower (Kleppmann). These
notes use "primary" and "replica" except when reporting a source's own term.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | Notes on what was actually read |
|----|-------|-----------|------|-----|------|--------------|---------------------------------|
| S1 | PostgreSQL documentation, 26.2 "Log-Shipping Standby Servers" | PostgreSQL Global Development Group | PostgreSQL 19 docs (page banner: version 19 released 19 Nov 2026) | https://www.postgresql.org/docs/current/warm-standby.html | 1 | partial read | Read the introduction, 26.2.1 Planning, 26.2.2 Standby Server Operation, 26.2.5 Streaming Replication (main text and 26.2.5 part 2 Monitoring), the opening and caution of 26.2.6 Replication Slots, all of 26.2.8 Synchronous Replication (including 26.2.8 part 1 to 26.2.8 part 4), 26.2.9 Read-Your-Writes Consistency and 26.2.10. Not read: 26.2.3, 26.2.4, 26.2.5 part 1, 26.2.6 part 1, 26.2.6 part 2, 26.2.7. |
| S2 | PostgreSQL documentation, 26.4 "Hot Standby" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/hot-standby.html | 1 | partial read | Read 26.4.1 User's Overview and 26.4.2 Handling Query Conflicts in full, and the first paragraph of 26.4.3. Not read: the rest of 26.4.3, 26.4.4, 26.4.5 Caveats. |
| S3 | PostgreSQL documentation, 26.3 "Failover" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/warm-standby-failover.html | 1 | full text read | Whole section. |
| S4 | PostgreSQL documentation, 26.1 "Comparison of Different Solutions" | PostgreSQL Global Development Group | PostgreSQL 19 docs | https://www.postgresql.org/docs/current/different-replication-solutions.html | 1 | partial read | All the prose descriptions and the feature matrix down to the "No conflict resolution necessary" row. The last rows of the matrix were not read. |
| S5 | MySQL 8.4 Reference Manual, 19.4.10 "Semisynchronous Replication" | Oracle | MySQL 8.4 manual (page footer: 2026) | https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html | 1 | full text read | Whole section page. The three sub-pages (installing, configuring, monitoring) were not opened. |
| S6 | MySQL 8.4 Reference Manual, 19.4.11 "Delayed Replication" | Oracle | MySQL 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/replication-delayed.html | 1 | partial read | Opening paragraphs and the list of purposes. Not read: the timestamp and monitoring subsections. |
| S7 | Amazon RDS User Guide, "Working with DB instance read replicas" | AWS | current docs, undated | https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html | 1 | partial read | Introduction (including billing paragraph), "Use cases for read replicas", "How read replicas work", "Read replicas in a Multi-AZ deployment", start of "Cross-Region read replicas", the storage types table. Not read: the remaining subsections. Diagrams not seen. |
| S8 | Amazon RDS User Guide, "Working with read replicas for Amazon RDS for PostgreSQL" | AWS | current docs, undated | https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PostgreSQL.Replication.ReadReplicas.html | 1 | full text read | Whole page body (the limitations list). |
| S9 | Amazon RDS User Guide, "Differences between read replicas for DB engines" | AWS | current docs, undated | https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.Overview.Differences.html | 1 | full text read | Whole page body. |
| S10 | Amazon Aurora User Guide, "Replication with Amazon Aurora" | AWS | current docs, undated | https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Replication.html | 1 | partial read | The "Aurora Replicas" section in full. The Aurora MySQL and Aurora PostgreSQL sections were only skimmed by keyword. |
| S11 | MongoDB Manual, "Read Preference" | MongoDB | current manual (mentions behaviour "starting in MongoDB version 8.2") | https://www.mongodb.com/docs/manual/core/read-preference/ | 1 | partial read | Introduction, the mode table, "Behavior", and the detailed descriptions of `primary`, `primaryPreferred`, `secondary`, `secondaryPreferred` and the first half of `nearest`. Not read: the rest of the page (tag sets, maxStalenessSeconds detail, hedged reads). |
| S12 | Cloud SQL for MySQL documentation, "Replication lag" | Google Cloud | page says "Last updated 2026-12-22 UTC" | https://docs.cloud.google.com/sql/docs/mysql/replication/replication-lag | 1 | partial read | Overview, "Faster replica configuration" (start), "Ensure replica is adequately provisioned", "Optimize queries and schema" through "Long-running transactions in the read replica". Not read: the monitoring tables and later sections, beyond keyword-matched lines. |
| S13 | GitLab documentation, "Database Load Balancing" | GitLab | current docs, undated | https://docs.gitlab.com/administration/postgresql/database_load_balancing/ | 1 | partial read | "Stale reads" (with its defaults table), "Balancing queries", "Primary sticking" and the first lines of "Failover handling". Not read: setup, service discovery, the rest. |
| S14 | Mitigating replication lag and reducing read load with freno | Miguel Fernández, Shlomi Noach (GitHub) | 2017 (13 Oct; updated 7 Mar 2019) | https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/ | 1 | full text read | Whole post. One results chart is an image and was not seen. |
| S15 | MySQL High Availability at GitHub | Shlomi Noach (GitHub) | 2018 (20 Jun; updated 21 May 2020) | https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/ | 1 | partial read | From the start through "orchestrator/raft failure detection" (first paragraphs), then from the end of "Quicker advertisement" through "Semi-synchronous replication", "Heartbeat injection", "Limitations and drawbacks", "The results" and "Conclusion". A stretch in the middle (the rest of failure detection and the start of "Quicker advertisement") was not read. Diagrams not seen. |
| S16 | Read Consistency with Database Replicas | Thomas Saunders (Shopify) | 2021 (22 Feb) | https://shopify.engineering/read-consistency-database-replicas | 1 | partial read | From the start through the description of the `consistent_read_id` algorithm and the first sentence of "A Couple of Bumps in the Road". The two "bumps" and the conclusion were not read. Diagrams not seen. |
| S17 | When failover isn't safe: Building high-availability PostgreSQL on Kubernetes | Shree Sampath (Datadog) | 2026 (4 Jun, per the page's own metadata) | https://www.datadoghq.com/blog/engineering/postgresql-ha-kubernetes | 1 | partial read | Read the markdown rendition the site serves (same URL with `.md`): from the start through the benchmark results and failure scenario 1. Not read: failure scenarios 2 onward and the conclusion. Charts not seen; the percentages cited are stated in the text. |
| S18 | Session Guarantees for Weakly Consistent Replicated Data (PDIS 1994) | Terry, Demers, Petersen, Spreitzer, Theimer, Welch (Xerox PARC) | 1994 | https://www.cs.cornell.edu/courses/cs734/2000FA/cached%20papers/SessionGuaranteesPDIS_1.html | 1 | partial read | Abstract, section 1, sections 3.1 and 3.2, the Read Your Writes and Monotonic Reads paragraphs of section 4, and the start of section 5. Not read: 2, 3.3, 3.4, 6 to 8. This is an HTML copy hosted by a university course page, not the publisher's PDF. The 1994 date is from memory plus a reference line; the page header itself shows no year. |
| S19 | FlightTracker: Consistency across Read-Optimized Online Stores at Facebook (OSDI '20) | Shi, Pruett, Doherty, Han, Petrov, Carrig, Hugg, Bronson | 2020 | https://www.usenix.org/system/files/osdi20-shi.pdf | 1 | partial read | Abstract, section 1, the start of section 2.1, and a handful of keyword-matched lines (the 60-second window). Not read end to end. |
| S20 | Distributed Systems lecture notes (University of Cambridge, Michaelmas 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | 2 (a university course text by a recognised author; arguably 1) | partial read | The read-after-write passage in section 5.2 (around slide 97), the "Database leader replica" passage in 5.3 (slide 103) and the opening of chapter 6 on manual failover (slide 105). The rest of the 80-odd pages was not read. |
| B1 | Designing Data-Intensive Applications (1st ed. 2017; 2nd ed. 2026 with Chris Riccomini) | Martin Kleppmann | 2017 / 2026 | https://dataintensive.net/ | 2 | model memory | Not opened. Paid. Supports no claim. |
| B2 | Database Internals | Alex Petrov | 2019 (from memory) | https://www.databass.dev/ | 2 | model memory | Not opened. Paid. Supports no claim. |
| B3 | High Performance MySQL | Schwartz, Zaitsev, Tkachenko (3rd ed.); Botros, Tinley (4th ed.) | 2012 / 2021 (from memory) | (publisher page not fetched) | 2 | model memory | Not opened. Paid. Supports no claim. Not in the library survey. |

Failed or unused fetches:

- An InfoQ URL guessed from memory for a GitHub MySQL talk returned 404. No such talk is cited.
- A guessed URL for a second GitHub post about the October 2018 incident returned 404. Not cited.
- Google Cloud SQL for PostgreSQL "replication" overview was downloaded but not read. Not cited.
- Amazon RDS "Monitoring read replication" was downloaded but not read. Not cited.
- The first GitLab incident post (1 Feb 2017) was downloaded; only a few keyword-matched lines were
  looked at. It is logged in `talks-and-incidents.md` and supports no claim here.

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S20 (twenty). Gate met.

---

## 2. Findings

### 2.1 What a read replica is, at the level the decision needs

- One server (the primary) accepts all writes. It commits transactions in a single order and sends
  the resulting changes to the other servers, which apply them in that same order. Kleppmann calls
  this passive or primary-backup replication. (S20) `[verified: read in source]`
- In PostgreSQL the thing that is shipped is the write-ahead log. A standby runs in continuous
  recovery, replaying log records received from the primary; with streaming replication the records
  are sent as they are generated, without waiting for a log file to fill. (S1)
  `[verified: read in source]`
- A standby that also answers read-only queries is a "hot standby". Connections to it are strictly
  read-only; not even temporary tables can be written. (S1, S2) `[verified: read in source]`
- In MySQL the primary writes events to its binary log and replicas request them when they are
  ready. By default the primary does not know whether or when a replica has received a
  transaction. (S5) `[verified: read in source]`
- Physical log shipping in PostgreSQL covers the whole database server; you cannot pick tables.
  Logical replication can work per table. (S4) `[verified: read in source]`
- A managed read replica is the same mechanism with the setup automated: RDS takes a snapshot of
  the source, starts a read-only instance from it, and then uses the engine's own asynchronous
  replication to keep it updated. (S7) `[verified: read in source]`
- The defining property for the reader: writes do not scale with replicas. Every replica has to
  apply every write the primary takes. PostgreSQL's docs note that a large data load on the primary
  produces a matching stream of log records for the standby to apply, so standby queries compete
  with replay for I/O. GitHub says the same of MySQL: a busy replica can struggle to handle both
  read traffic and the incoming change stream. (S2, S14) `[verified: read in source]`

### 2.2 Synchronous, asynchronous and what sits between

- **Asynchronous is the default** in both PostgreSQL streaming replication and MySQL. The primary
  commits and acknowledges without waiting for any replica. (S1, S5) `[verified: read in source]`
- The cost of asynchronous: if the primary crashes, committed transactions that had not reached a
  replica are lost when that replica is promoted. PostgreSQL states the loss is proportional to the
  replication delay at the moment of failover. MySQL states there is no guarantee any event ever
  reaches any replica. (S1, S5) `[verified: read in source]`
- **Synchronous** (PostgreSQL): each write commit waits until the commit record is on disk on both
  the primary and a named standby. The minimum added wait is the network round trip between them.
  Read-only transactions do not wait. (S1) `[verified: read in source]`
- Synchronous replication is not a single switch. PostgreSQL's `synchronous_commit` has levels:
  `remote_write` (standby has passed the record to its operating system, not yet flushed), `on`
  (standby has flushed to disk) and `remote_apply` (standby has replayed it, so queries there can
  see it). Only `remote_apply` gives a reader on that standby the committed data. The setting can
  be chosen per transaction, so an application can pay for synchronous commit only on the writes
  that matter. (S1) `[verified: read in source]`
- The plain `on` level does **not** make the standby readable-consistent: the standby has the data
  durably but may not have applied it. Datadog's table makes the same point. (S1, S17)
  `[verified: read in source]`
- The availability price of synchronous: if the named synchronous standby is unreachable, commits
  that wait for it "may never be completed". The defence is to list more than one candidate
  (priority-based `FIRST n` or quorum-based `ANY n`). (S1) `[verified: read in source]`
- Holding locks while waiting: a waiting commit uses no CPU but keeps its transaction locks, so
  careless synchronous replication raises contention as well as response time. (S1)
  `[verified: read in source]`
- **Semi-synchronous** (MySQL): the primary waits until at least one replica has received and
  logged the transaction (not applied it), then returns. If no replica acknowledges within a
  timeout, the primary silently reverts to asynchronous and returns to semi-synchronous when a
  replica catches up. The slowdown is at least one network round trip per commit. (S5)
  `[verified: read in source]`
- That fallback is the catch: "semi-sync" protects against loss only while it has not timed out.
  GitHub ran with a 500 ms timeout, enabled it only for replicas in the primary's own data centre,
  and described failover as expected, but not strictly enforced, to be lossless. (S15)
  `[verified: read in source]`
- After a semi-synchronous failover, the old primary must not be put back into service as it is: it
  may hold transactions no replica ever acknowledged. (S5) `[verified: read in source]`
- A common shape is mixed: one or two synchronous standbys kept only as failover candidates, and
  asynchronous replicas for read traffic. Datadog moved to exactly this (failover candidates
  synchronous, read replicas asynchronous and excluded from promotion). RDS documents the same
  split: the Multi-AZ standby is synchronous and cannot serve reads; read replicas are
  asynchronous. Cloudflare describes a primary, one synchronous replica and several asynchronous
  ones. (S17, S7, T1 in the talks file) `[verified: read in source]`
- Aurora is a different design: readers and the writer share one storage volume, so there is little
  per-replica replication work. It still has lag (see numbers). (S10) `[verified: read in source]`

### 2.3 What replicas are for, and telling the needs apart

Sources list four distinct uses. They pull the design in different directions, so the page should
make the reader pick which one they actually have.

| Need | What the sources say | Source |
|------|----------------------|--------|
| Read scaling | Send read traffic that exceeds one instance's compute or I/O to replicas. Works for read-heavy workloads. | S7, S10, S14 `[verified: read in source]` |
| Failover / availability | A standby holds almost all the primary's data and can be promoted quickly. Restoring from a base backup takes much longer, so backups alone give disaster recovery, not high availability. | S1, S4, S10 `[verified: read in source]` |
| Analytics and reporting | Run reporting queries on a replica so they do not load the production primary. | S7, S4 `[verified: read in source]` |
| Operational safety (backups, delayed copy) | Take dumps from a replica because a dump puts pressure on a database (GitLab ran `pg_dump` against a secondary). A deliberately delayed replica lets you go back to just before a mistake. | I2 in the talks file, S6 `[verified: read in source]` |

- **A replica is not a backup.** Replication copies mistakes as faithfully as it copies data. GitLab
  listed replication among its recovery mechanisms and noted it was for failover, not disaster
  recovery; when the primary's data directory was deleted, the only replica had already been wiped
  for a rebuild. (I2) `[verified: read in source]`
- **A failover standby and a read replica want opposite settings.** PostgreSQL says a standby kept
  for high availability should have short conflict-delay settings so it never falls far behind,
  while a standby meant for long-running queries may want a long or infinite delay. One server
  cannot be good at both. (S2) `[verified: read in source]`
- Datadog and RDS both keep the two roles on separate machines for this reason. (S17, S7)
  `[verified: read in source]`
- **A replica that carries read load becomes load-bearing.** If the primary could not serve all
  reads alone, losing the replicas is an outage, not a slowdown. Cloudflare's 2 November 2020
  incident is this: after a clean failover the replicas needed a rebuild, the new primary had to
  take a read-heavy authentication workload alone, and it was overloaded for hours. Razorpay saw
  the milder version: moving replica reads back to the primary raised its CPU load by 50%. (I3, I4)
  `[verified: read in source]`
- The cache page's distinction applies directly: a replica added for headroom is safe to lose; a
  replica the primary cannot live without is a capacity dependency. `[derived]` from I3, I4 and the
  latency-cache versus capacity-cache idea recorded in `research/add-a-cache/written-sources.md`.
- GitHub's stated reason for reading from replicas is plain capacity: one primary can only serve so
  many reads, so reads from it "do not scale" and are kept to a minimum. (S14)
  `[verified: read in source]`
- Counter-example worth showing: in January 2017 GitLab.com ran one primary and one standby used
  only for failover, with all load on the primary, and described that as "not ideal". Load
  balancing across replicas was the project in progress when the incident happened. (I2)
  `[verified: read in source]`

### 2.4 What replicas do not help with

- **Write load.** All writes still go to one server, and every replica must also apply them. (S14,
  S15, S20) `[verified: read in source]`
- **Data size.** Each replica is a full copy. PostgreSQL physical replication cannot replicate a
  subset. Cloudflare's speakers call streaming replication "all or nothing". (S4, T1)
  `[verified: read in source]`
- **A slow query.** A replica runs the same query on the same data and, for physical replication,
  the same indexes; it moves the query, it does not speed it up. `[derived]` from S4 (block-level
  copy) and S7 (replica is created from a snapshot of the source). Not stated in this form by any
  source read. A related sourced point: an under-provisioned replica makes things worse, because a
  replica smaller than its primary can lag. (S12) `[verified: read in source]`
- **Reads that must see the latest write.** These go back to the primary; see 2.5. GitHub found
  that this "consistent read" traffic was a large share of primary reads. (S14)
  `[verified: read in source]`
- **Transactions that mix reads and writes.** MongoDB requires transactions containing reads to use
  the primary; a PostgreSQL hot standby rejects writes, row locks (`SELECT ... FOR UPDATE`) and
  sequence updates. (S11, S2) `[verified: read in source]`

### 2.5 Stale reads: the problems

- **Replication lag** is the delay between a change being visible on the primary and being visible
  on a replica. With asynchronous replication it is never zero. (S14, S1, S2)
  `[verified: read in source]`
- PostgreSQL's own wording: the same query run nearly simultaneously on primary and standby may
  return different results; the standby is "eventually consistent" with the primary. (S2)
  `[verified: read in source]`
- **Not reading your own write.** A user saves something, the next page load reads from a replica
  that has not applied it, and the change appears lost. Kleppmann's example is posting an update
  and not seeing it after a refresh. Terry et al. give an older one: a user changes their password
  and the next login is checked against a server that has not received it. (S20, S18)
  `[verified: read in source]`
- Precisely, read-after-write does not promise you read back exactly your value, since someone else
  may have written since. It promises your value or a later one. (S20, S18)
  `[verified: read in source]`
- **Going back in time.** Two successive reads land on replicas with different lag, and the second
  shows an older state than the first. Terry et al. name the guarantee that prevents it Monotonic
  Reads: later reads never see less than earlier reads did. Their examples are calendar entries and
  deleted mail that appear and disappear between refreshes. (S18) `[verified: read in source]`
- **Related queries that disagree.** Shopify's framing: one logical read is assembled from several
  queries; if they hit replicas with different lag, a row returned by the first query can be absent
  from a related table in the second. If such a mixed result is then used to decide a write, the
  damage becomes permanent. (S16) `[verified: read in source]`
- These problems appear with a single user and no concurrent writers; they are caused by routing,
  not by contention. (S18) `[verified: read in source]`
- Staleness is also a correctness risk for automation, not only a display problem. Background jobs
  triggered by a write often run within about a hundred milliseconds, sooner than a replica has the
  data. GitHub's search-indexing jobs read from the primary for this reason until they were changed
  to wait. (S14) `[verified: read in source]`
- When the primary is down, replicas keep answering with data that stops advancing. RDS lists
  "serve reads while the source is unavailable" as a use case and warns the data may be stale.
  (S7) `[verified: read in source]`

### 2.6 Stale reads: the defences

Ordered roughly from cheapest to most involved.

1. **Read from the primary when it matters.** Decide per query or per code path. MongoDB makes this
   the default (read preference `primary`), and its docs say to use other modes only if the
   application can tolerate stale data. (S11) `[verified: read in source]`
2. **Stick to the primary for a while after a write.** After a user writes, route that user's reads
   to the primary for a fixed window.
   - GitHub used five seconds before 2017, calling the number "pseudo-arbitrary": if replicas were
     more than five seconds behind there were worse problems. (S14) `[verified: read in source]`
   - GitLab's load balancer uses up to 30 seconds, but returns to replicas as soon as they have
     caught up. (S13) `[verified: read in source]`
   - Weakness: a fixed window is a guess about lag. If lag exceeds the window, the guarantee is
     silently gone; if lag is far below it, the primary serves reads it did not need to.
     `[derived]`, consistent with S14's reason for moving on.
3. **Use measured lag instead of a fixed window.** GitHub's later scheme: on a read after a write,
   ask the lag-monitoring service for the maximum lag across the cluster; if that is less than the
   time since the user's last write, a replica is safe. This moved about 30% of the requests that
   had been going to the primary over to replicas. For background jobs they stored the write's
   timestamp in the job and delayed the job until replicas had caught up. (S14)
   `[verified: read in source]`
4. **Wait for a known log position.** Record where the log was when the write committed and make the
   replica wait until it has replayed that far.
   - PostgreSQL documents this as its read-your-writes mechanism: after commit, fetch the log
     position from the primary, pass it to the standby (through the application or a connection
     pooler), and issue a `WAIT FOR LSN` command there before reading. (S1)
     `[verified: read in source]` This section and command are in the PostgreSQL 19 documentation
     as fetched on 2026-12-24; which release first shipped the command was not checked.
   - The same idea with MySQL global transaction identifiers: make the read conditional on the
     replica having a given GTID. Shopify began building this and stopped, judging the extra
     moving parts unnecessary for their cases. (S16) `[verified: read in source]`
   - The general form is in Terry et al.: the session remembers the set of its own writes, and a
     read may only go to a server that already has all of them; the compact representation is a
     version vector. If no server qualifies, the system reports that the guarantee cannot be met.
     (S18) `[verified: read in source]`
   - Facebook's FlightTracker does this at scale with a per-user "Ticket" of recent writes attached
     to every read; it stops tracking a write after 60 seconds on the assumption that replication
     lag plus clock skew is well under that. (S19) `[verified: read in source]`
5. **Pin a session or job to one replica** to get monotonic reads. Shopify hashes an identifier the
   application supplies onto one server in the pool, so a series of related reads sees a single
   timeline. It does not give read-your-writes; it only stops time going backwards. (S16)
   `[verified: read in source]` Open point: what happens when that replica is removed from the pool
   was discussed in a part of S16 that was not read.
6. **Take lagging replicas out of rotation.**
   - GitHub removes a replica from the serving pool after "a few seconds" of lag. (S14)
   - GitLab skips a replica more than 60 seconds or 8 MB behind by default, checked every 60
     seconds. (S13)
   - MongoDB drivers can filter by `maxStalenessSeconds`, an estimate made by comparing last-write
     times. (S11)
   - All `[verified: read in source]`.
   - Hazard, `[derived]`: under a write surge every replica lags together, so this rule removes all
     of them at once and sends all reads to the primary at the worst moment. GitLab's docs confirm
     the fallback: if no secondaries are available, reads go to the primary. (S13)
     `[verified: read in source]` for the fallback; the hazard is my inference, supported by I3
     and I4.
7. **Make the standby synchronous at the apply level** (`remote_apply`). Then a commit does not
   return until that standby can show it. PostgreSQL says this permits load balancing with causal
   consistency "in simple cases". It taxes every write, and applies only to the named standbys.
   (S1) `[verified: read in source]`
8. **Guarantees have an availability cost.** Any rule that narrows which servers may answer a read
   can leave no server able to answer. Terry et al. say this directly and make the guarantees
   opt-in per session for that reason. (S18) `[verified: read in source]`

Shopify's summary of the trade is a fair one to echo: making every replica fully current before any
read is expensive and cancels the benefit of having replicas; anything weaker is a compromise you
choose deliberately. (S16) `[verified: read in source]`

### 2.7 How lag behaves under load

- In normal conditions it is small. PostgreSQL says streaming lag is typically under one second if
  the standby is powerful enough to keep up. GitHub in 2017 expected sub-second lag and showed
  per-cluster readings of roughly 40 to 400 ms. Aurora says usually much less than 100 ms. (S1,
  S14, S10) `[verified: read in source]`
- It is not bounded. Each of those sources adds the condition. Aurora: lag rises during periods of
  heavy writes. GitHub: a bulk change to some 100,000 rows makes a replica stale, and by the time
  it finishes it is further behind. Shopify speaks of "seconds or even minutes". (S10, S14, S16)
  `[verified: read in source]`
- **What causes it** (S12, Cloud SQL for MySQL, unless marked):
  - The primary cannot send fast enough, the replica cannot receive fast enough, or the replica
    cannot apply fast enough. Network lag and apply lag are measured separately.
  - Large transactions. MySQL sends a transaction's changes only after it commits, so one statement
    touching many rows arrives as a sudden burst.
  - A replica smaller than its primary, or one whose CPU is saturated.
  - Long-running queries on the replica itself, which can block or slow the apply.
  - Tables without primary keys under row-based replication.
  - All `[verified: read in source]`.
  - Historically the MySQL replica applied changes on a single thread while the primary executed
    them concurrently. `[unverified: memory]` S9 and S12 only confirm that parallel apply threads
    are now available for MySQL and MariaDB on those services; S9 says PostgreSQL uses a single
    process for replication. `[verified: read in source]` for those two statements.
- **Read load on the replica causes lag too.** A PostgreSQL standby must either delay applying a log
  record that conflicts with a running query, or cancel the query. While it delays, every session
  on that standby sees older data. The two settings (`max_standby_streaming_delay`,
  `max_standby_archive_delay`) cap the delay; past the cap the query is cancelled. On heavily
  updated tables, long queries on the standby get cancelled quickly. (S2)
  `[verified: read in source]`
- The alternative, `hot_standby_feedback`, stops the primary cleaning up rows the standby still
  needs. That avoids cancellations and pushes the cost back to the primary as table bloat. (S2)
  `[verified: read in source]`
- So a long analytics query on a replica has three possible outcomes: it is cancelled, it makes
  that replica stale for everyone else, or it bloats the primary. This is the concrete reason to
  give analytics its own replica. `[derived]` from S2.
- **The feedback loop.** Reads slow the apply; a lagging replica is removed from rotation; its reads
  move to the remaining replicas; they lag more. GitHub lived the reverse during recovery from its
  October 2018 incident: replicas were hours behind and falling further behind at peak traffic
  until extra replicas were added to spread the read load, which let replication catch up. (I1)
  `[verified: read in source]` for the incident; the loop description is `[derived]`.
- **Catch-up is not linear.** GitHub estimated catch-up time by straight-line extrapolation and was
  wrong; catch-up followed a decay curve and slowed further as daytime write load rose. (I1)
  `[verified: read in source]`
- **Throttle the writers.** GitHub's practice: never change 100,000 rows at once; split bulk work
  into chunks of about 50 to 100 rows and check replica lag between chunks, pausing while lag is
  above threshold. They built one central service for this after several per-tool throttlers
  disagreed with each other. Cloudflare gives the same advice (batch writes into smaller chunks).
  (S14, T1) `[verified: read in source]`
- **Lag can break replication outright.** If a replica falls far enough behind that the primary has
  already recycled the log segments it needs, a PostgreSQL standby must be rebuilt from a fresh
  base backup. Defences: keep more log (`wal_keep_size`), a replication slot, or a log archive the
  standby can read. This is what started GitLab's 2017 incident. (S1, I2)
  `[verified: read in source]`
- The defence has its own failure: a replication slot for a replica that is down makes the primary
  keep log without limit until its disk fills, unless `max_slot_wal_keep_size` caps it. (S1)
  `[verified: read in source]`
- **Measuring lag.** PostgreSQL: compare the primary's current log position with the standby's
  received and replayed positions; a gap between received and replayed means the standby is
  receiving faster than it can apply. GitHub: write a timestamp row on the primary every 100 ms and
  read it back on each replica. (S1, S14) `[verified: read in source]`
- **A lag metric can mislead.** RDS for PostgreSQL computes lag as now minus the last replayed
  commit's timestamp, so an idle primary shows lag climbing to as much as five minutes although
  nothing is missing. (S8) `[verified: read in source]`

### 2.8 Failover hazards

- **Lost writes.** With asynchronous replication, whatever had not reached the promoted replica is
  gone from the new primary. (S1, S5) `[verified: read in source]` In GitHub's October 2018
  incident this was a few seconds of writes per cluster; one of the busiest clusters had 954 such
  writes. (I1) `[verified: read in source]`
- **Divergence is worse than loss.** After GitHub's automated promotion, the old primaries held
  writes the new ones lacked and the new ones had accepted about 40 minutes of fresh writes, so
  neither side could simply be made a replica of the other. (I1) `[verified: read in source]`
- **Split brain.** If the old primary comes back, or was never really dead, two servers accept
  writes. PostgreSQL says there must be a mechanism to tell the old primary it has been replaced
  (fencing, "STONITH") and that without one the result is confusion and data loss. (S3)
  `[verified: read in source]`
- GitHub's write-up of its own setup admits the gap: when a data centre is cut off with the primary
  inside it, applications in that data centre can still write to it, and there may be a short
  period of split brain. Their words: the cost of avoiding split brain altogether "is very high".
  (S15) `[verified: read in source]`
- **PostgreSQL does not ship failover.** It provides no software to detect primary failure and
  notify the standby; that is external tooling. (S3) `[verified: read in source]`
- **A safe failover can be an unavailable one.** Datadog's failover manager refused to promote any
  standby because all were lagging beyond its threshold, leaving the cluster with no writable
  primary until the network recovered. Refusing was correct; the design (asynchronous candidates)
  was the fault. (S17) `[verified: read in source]`
- **After failover there is one server until a new standby is built.** PostgreSQL calls this the
  degenerate state. `pg_rewind` can shorten the rebuild. (S3) `[verified: read in source]`
  Cloudflare's incident shows the cost when the rebuild is slow. (I3) `[verified: read in source]`
- **Clients must find the new primary.** GitHub's earlier design moved a virtual address or changed
  DNS; both depended on the failed server cooperating or on caches expiring. (S15)
  `[verified: read in source]`
- **Unique identifiers can be reused across the gap.** Razorpay: the new primary reissued an
  auto-increment value that the read replicas had already received from the old primary, so
  replication on all five replicas stopped with duplicate-key errors. GitLab advanced every
  database sequence by 100,000 after its restore for the same reason. (I4, I2)
  `[verified: read in source]`
- **Practise it.** PostgreSQL recommends switching roles regularly as a test and keeping written
  procedures. GitLab's root cause list includes a rebuild procedure that was manual, undocumented
  and rarely exercised. (S3, I2) `[verified: read in source]`

### 2.9 Cost

- A managed replica is billed as a full instance of its class. In-region replication traffic is not
  charged on RDS; cross-region is. (S7) `[verified: read in source]`
- So N replicas cost about N extra database instances, plus N more copies of storage on
  non-shared-storage engines. `[derived]` from S7 and S4.
- A replica should be at least as large as the primary or it may lag. Shrinking replicas to save
  money defeats them. (S12) `[verified: read in source]` Aurora recommends failover targets be the
  same instance class as the writer. (S10) `[verified: read in source]`
- Synchronous standbys cost write latency instead of money; see N15.
- The largest cost is in the application: every read path must be classified as "may be stale" or
  "must be current", something a single-database application never had to decide. `[derived]`,
  supported by S11 (default to primary), S14 and S16 (both needed routing machinery).
- Operational cost: a rebuild procedure, lag monitoring and alerting, and a failover plan. (S3, I2)
  `[verified: read in source]` for the items; the grouping is mine.

---

## 3. Numbers

### 3.1 Sourced numbers

Each is one vendor's documentation or one organisation's report. Use for order of magnitude and for
"what the docs currently say", with the date and condition attached.

| # | Number | Context and conditions | Source |
|---|--------|------------------------|--------|
| N1 | Streaming replication delay "typically under one second" | PostgreSQL 19 docs, asynchronous streaming, "assuming the standby is powerful enough to keep up with the load". A general statement, not a measurement. Accessed 2026-12-24. | S1, https://www.postgresql.org/docs/current/warm-standby.html |
| N2 | WAL segment files are 16 MB | PostgreSQL 19 docs (default segment size), relevant to file-based shipping. | S1 |
| N3 | Aurora replica lag "usually much less than 100 milliseconds" | AWS documentation claim for Aurora Replicas in the same cluster (shared storage). Stated to rise with write rate. No methodology. Undated page, accessed 2026-12-24. | S10, https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Replication.html |
| N4 | Up to 15 Aurora Replicas per cluster | AWS documentation limit, same page, accessed 2026-12-24. | S10 |
| N5 | Up to five cross-region binlog read-replica clusters per Aurora MySQL cluster | Seen in a keyword-matched line of S10 that was cut off mid-sentence. Re-check before use. | S10 |
| N6 | RDS for PostgreSQL reports lag of up to 5 minutes on an idle source | Artefact of the metric (now minus last committed transaction time) and the default 5-minute WAL segment switch on RDS. Accessed 2026-12-24. | S8, https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PostgreSQL.Replication.ReadReplicas.html |
| N7 | Cascading read replicas and automated backups on replicas need RDS for PostgreSQL 14.1 or higher | AWS documentation, accessed 2026-12-24. | S8, S9 |
| N8 | GitHub expected sub-second lag; sample readings 0.04 s to 0.39 s across four clusters; throttle threshold shown as 0.8 s | GitHub MySQL, October 2017. Readings are from a chat-bot example in the post, one moment in time. | S14, https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/ |
| N9 | Bulk changes split into chunks of "some 50 or 100 rows" | GitHub practice, 2017. | S14 |
| N10 | Heartbeat timestamp written every 100 ms | `pt-heartbeat` as used by GitHub, 2017. Sets the resolution of the lag measurement. | S14 |
| N11 | Reads went to replicas only if the user's last write was more than 5 seconds ago | GitHub, before 2017. | S14 |
| N12 | Lag-aware routing moved about 30% of the requests previously sent to the primary onto replicas; search-indexing jobs had been another 11% of primary reads; delayed jobs waited under 600 ms 95% of the time | GitHub, 2017, their workload. The before-and-after chart was not seen. | S14 |
| N13 | Semi-sync timeout of 500 ms | GitHub MySQL, June 2018, semi-sync to same-data-centre replicas only. | S15, https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/ |
| N14 | Automated failover: 10 to 13 seconds of total outage in most cases, up to 20 seconds less often, up to 25 seconds in extreme cases | GitHub, June 2018, orchestrator with Consul and a proxy layer. Four months before the October 2018 incident. | S15 |
| N15 | Average latency increase by `synchronous_commit` level: 53% `remote_apply`, 46% `on`, 38% `remote_write`, 32% `local`. Throughput reduction: 34%, 31%, 27%, 23% | Datadog, published June 2026. `pgbench` TPC-B-like workload, Patroni 3.2.1, one synchronous standby. The post does not state the baseline these percentages are measured against (presumably `off`), the hardware, or the network distance. Datadog reports no significant application-level impact in production afterwards. Treat as one benchmark. | S17, https://www.datadoghq.com/blog/engineering/postgresql-ha-kubernetes |
| N16 | GitLab load balancer defaults: skip a replica more than 60 seconds or 8 MB behind; check every 60 seconds; stick to primary up to 30 seconds after a write | GitLab documentation, accessed 2026-12-24. | S13, https://docs.gitlab.com/administration/postgresql/database_load_balancing/ |
| N17 | FlightTracker tracks a user's writes for 60 seconds | Facebook, 2020, on the assumption that replication lag plus clock skew is much smaller. Production default. | S19, https://www.usenix.org/system/files/osdi20-shi.pdf |
| N18 | Replica CPU above 90% given as an example level at which to add replica CPU | Cloud SQL for MySQL docs, last updated 2026-12-22. Advice, not a limit. | S12, https://docs.cloud.google.com/sql/docs/mysql/replication/replication-lag |
| N19 | MySQL semi-sync waits for one replica acknowledgement by default | MySQL 8.4 manual. | S5, https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html |

Incident numbers (durations, lost writes, rebuild times) are in `talks-and-incidents.md`, section 4.

Numbers looked for and **not found** in any source read: the maximum number of read replicas for
RDS MySQL or RDS PostgreSQL instances (the pages read do not state it; "5" and "15" are from
memory and unverified), any typical lag figure for MySQL from Oracle's own manual, and any
vendor-neutral measurement of lag under load.

### 3.2 Derived arithmetic (no source needed)

Let `R` be read rate, `W` write rate, `N` the number of replicas, `f` the fraction of reads that
must be current (and so go to the primary).

- **Primary load after adding replicas:** `W + f * R`. Replicas remove at most `(1 - f) * R` from
  the primary. If most reads follow a write by the same user, `f` is large and replicas buy little.
  GitHub's numbers illustrate this: sharpening the rule for `f` moved 30% of primary-bound requests.
- **Each replica's load:** `W_apply + (1 - f) * R / N`. The apply cost does not shrink as `N`
  grows. As `W` rises, the share of each replica spent applying writes rises with it, which is why
  replicas stop helping a write-heavy system.
- **Losing one replica of N** raises the others' read load by a factor `N / (N - 1)`: 2 to 1
  doubles it, 3 to 2 adds 50%, 5 to 4 adds 25%. Size replicas so `N - 1` can carry the reads.
- **Losing all replicas** puts `R` on the primary. If the primary cannot carry `W + R`, the replicas
  are a capacity dependency (the Cloudflare case).
- **Fixed stick-to-primary window `T`:** a user who writes every `t` seconds on average has roughly
  `min(1, T / t)` of their reads pinned to the primary. With `T = 5 s`, only users idle for more
  than five seconds are served by replicas at all.
- **Upper bound on data lost in an asynchronous failover:** about `lag at failure * W`. At 0.5 s of
  lag and 200 writes per second that is about 100 transactions (illustrative inputs, not sourced).
- **Synchronous commit floor:** every write waits at least one round trip to the standby. A 1 ms
  round trip inside one data centre is negligible beside a typical commit; a 60 to 70 ms
  cross-continent round trip is not (round-trip figures are illustrative, not sourced here).

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **Is semi-synchronous replication lossless?** MySQL's manual says it guarantees committed
   transactions have reached at least one replica (S5), and in the same section says the primary
   reverts to asynchronous on timeout. GitHub calls the result "typically lossless", expected but
   not enforced (S15). Four months later the October 2018 incident lost writes across a
   data-centre boundary where semi-sync was not in force (I1). The page should say "lossless only
   while it has not fallen back, and only to the replicas it covers".
2. **Does synchronous replication fix stale reads?** PostgreSQL: only at `remote_apply`, and only
   "in simple cases" (S1). Datadog chose `remote_apply` for durability, not for reads, and keeps
   read replicas asynchronous (S17). MySQL semi-sync acknowledges receipt, not apply, so it never
   helps reads (S5). Common belief treats "sync replica" as "consistent replica"; the sources do
   not support that.
3. **Should a fallback to the primary exist when replicas lag?** GitLab's load balancer and
   MongoDB's `secondaryPreferred` send reads to the primary when no replica qualifies (S13, S11).
   Cloudflare's incident shows a primary overloaded by exactly that shift (I3). Same tension as the
   cache page's "fall back to the database": safe only if the primary has the headroom.
4. **How much staleness to tolerate.** GitHub pulls a replica after a few seconds (S14); GitLab's
   default is 60 seconds (S13); Cloudflare tells application teams to expect up to 60 seconds (T1);
   Facebook assumes well under 60 seconds (S19). There is no agreed number; it is a product
   decision.
5. **Automatic failover: how eager?** GitHub optimised for short outage (10 to 13 seconds, S15) and
   then had an automated cross-region promotion it could not undo (I1); afterwards it restricted
   promotion across regions. Datadog's manager refuses to promote a lagging standby and accepts
   being unavailable (S17). Kleppmann notes manual failover is slow because humans are (S20). The
   trade is outage length against the risk of a wrong promotion.
6. **Fixed window or log position for read-your-writes.** GitLab and early GitHub use a time window
   (S13, S14). PostgreSQL's docs and Terry et al. describe position-based waiting (S1, S18).
   Shopify judged position-based tracking not worth its complexity (S16). Reasonable synthesis:
   start with a window, move to positions when the primary's read load forces it.
7. **Cloudflare's talk and blog differ slightly** on the 2020 incident: the talk (T1) says the newly
   promoted primary failed a second time; the blog (I3) says it was overloaded. Prefer the blog, it
   is the written first-party account closest to the event.
8. **Replica as backup.** RDS lists "disaster recovery" as a read-replica use case (S7). GitLab's
   postmortem and PostgreSQL's docs separate the two (I2, S1). They are compatible only if
   "disaster" means losing the primary's hardware, not losing or corrupting the data.

**Could not verify this session**

- Managed-service replica count limits other than Aurora's 15 (N4). Not found in the pages read.
- Which PostgreSQL release introduced `WAIT FOR LSN` and section 26.2.9. Seen only in the current
  (version 19) documentation.
- That MySQL replicas historically applied changes single-threaded. Memory only.
- That a replica "does not speed up a slow query". Sound reasoning, but no source read states it.
- Cross-region replication cost and lag. Out of scope and not read.
- The publication year of S18 on the page itself (taken from memory and a reference line).
- S16's handling of a pinned replica leaving the pool, and S17's failure scenarios 2 onward.
- Values that appear only in charts or diagrams in S14, S15, S16 and S17 were not seen and are not
  cited.
- N5 (cut-off line) and N15's baseline.

**What the non-free books are believed to cover (model memory only, not opened)**

- B1 Kleppmann, DDIA: the replication chapter is the standard treatment of leader-follower
  replication, synchronous versus asynchronous followers, replication lag and its three named
  anomalies (reading your own writes, monotonic reads, consistent prefix reads), and failover
  problems including split brain and discarded writes. It is believed to cite the GitHub incident
  class of failure. `[unverified: memory]`
- B2 Petrov, Database Internals: replication and consistency models from the distributed-systems
  side; less about operating replicas. `[unverified: memory]`
- B3 High Performance MySQL: operational detail on MySQL replication topologies, lag causes and
  measuring lag with heartbeats. `[unverified: memory]`

None of these may be cited on the page as if read. S20 (free lecture notes by the same author as
B1) covers read-after-write and leader-based replication and was actually read in part.

**Open questions for the writer and fact checker**

- "Consistent prefix reads" (the third anomaly in B1's list) was not found in any source read. If
  the page mentions it, it needs a source or an unverified label. Shopify's "related queries that
  disagree" (S16) is the nearest sourced relative.
- The page's audience probably has one primary and is considering its first replica. Most first-
  party evidence here is from much larger fleets (GitHub: dozens of replicas per cluster). The
  stale-read problems and the "replica is not a backup" lesson apply at any size; central lag
  services and consensus-run failover managers do not.
- Whether to present managed services (RDS, Aurora, Cloud SQL) as the default path. The docs read
  make setup trivial and leave routing and staleness entirely to the application.

---

## 5. Best further-reading picks

1. **GitHub, "Mitigating replication lag and reducing read load with freno"** (S14; the page states
   15 minutes). The clearest practitioner account of what lag is, why bulk writes cause it, and how
   read-after-write routing evolved from a fixed five-second rule to measured lag. Free.
   https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/
2. **PostgreSQL documentation, chapter 26, sections 26.2.5 to 26.2.9 and 26.4.2** (S1, S2; about 30
   minutes). Primary source for asynchronous versus synchronous commit levels, the read-your-writes
   mechanism, and the query-conflict trade-off on a hot standby. Free.
   https://www.postgresql.org/docs/current/warm-standby.html and
   https://www.postgresql.org/docs/current/hot-standby.html
3. **GitHub, "October 21 post-incident analysis"** (I1; the page states 14 minutes). What an
   automated failover with asynchronous replication looks like when it goes wrong: diverged
   primaries, replicas hours behind, and a 24-hour recovery. Free.
   https://github.blog/news-insights/company-news/oct21-post-incident-analysis/
4. **Shopify, "Read Consistency with Database Replicas"** (S16; short, roughly 10 minutes by length,
   not stated on the page as read). A compact comparison of three consistency options for replica
   reads and a simple pinning scheme. Free.
   https://shopify.engineering/read-consistency-database-replicas
5. **Terry et al., "Session Guarantees for Weakly Consistent Replicated Data"** (S18; a short paper,
   about 30 minutes). Where "read your writes" and "monotonic reads" were named and defined, with
   everyday examples. For readers who want the precise definitions. Free copy on a university
   course page.
   https://www.cs.cornell.edu/courses/cs734/2000FA/cached%20papers/SessionGuaranteesPDIS_1.html
6. **MySQL 8.4 manual, "Semisynchronous Replication"** (S5; 5 minutes). One page that states exactly
   what semi-sync does and does not promise, including the fallback to asynchronous. Free.
   https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html
