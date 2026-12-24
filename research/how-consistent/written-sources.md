# Research notes: "How fresh do reads need to be?" (written sources)

Researcher pass over written sources only (papers, official documentation, first-party engineering
articles). Talks and incident reports are in `talks-and-incidents.md` in this folder. Date of access
for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded and its text (converted with `pdftotext`
or `w3m`) was read directly, not through a summarising tool. Where only some sections of a document
were read, the access level is `partial read` and the row says which parts. Figures and animations
did not survive text extraction; nothing that appears only in a chart is cited. Two-column PDFs
extracted with damaged tables in places; affected numbers are flagged.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked against a source.
- `[derived]` means simple arithmetic or logic of my own.

Gate check: tier 1 sources at `full text read` or `partial read`: S1 to S15 (fifteen). Gate met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Eventually Consistent - Revisited | Werner Vogels | 2008 (23 Dec; also printed in ACM Queue / CACM) | https://www.allthingsdistributed.com/2008/12/eventually_consistent.html | 1 | `full text read` | Whole post, about 3,300 words. |
| S2 | Replicated Data Consistency Explained Through Baseball (MSR technical report) | Doug Terry | 2011 (October) | https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf | 1 | `full text read` | All 14 pages including the four tables. This is the tech report, not the later CACM version. |
| S3 | Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story | Daniel J. Abadi | 2012 (IEEE Computer, February) | https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf | 1 | `full text read` | All six pages. Author-hosted copy. |
| S4 | CAP Twelve Years Later: How the "Rules" Have Changed | Eric Brewer | 2012 (IEEE Computer; InfoQ republication dated 30 May 2012) | https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/ | 1 | `partial read` | Read the introduction, "Why 2 of 3 is misleading", the "ACID, BASE, and CAP" sidebar, "CAP-latency connection", the start of "CAP confusion", the first half of "Which operations should proceed?", the first half of "Compensating for mistakes", and the whole ATM sidebar. Did NOT read the partition-detection, partition-recovery and CRDT sections. |
| S5 | Please stop calling databases CP or AP | Martin Kleppmann | 2015 (11 May) | https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html | 1 | `full text read` | Whole post. Two diagrams seen only as alt text. |
| S6 | Consistency levels in Azure Cosmos DB | Microsoft | page last updated 2026-04-27 | https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels | 1 | `full text read` | Whole page including the quorum table and the durability (RPO) table. The five animations were seen only as their text descriptions. |
| S7 | DynamoDB read consistency (Developer Guide) | AWS | current docs, undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html | 1 | `full text read` | Whole page (it is short). |
| S8 | Apache Cassandra documentation, "Dynamo" architecture page | Apache Cassandra project | current docs ("latest"), undated | https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html | 1 | `partial read` | Read "Data Versioning", "Replica Synchronization", "Tunable Consistency" and "Picking Consistency Levels" in full. Did not read the partitioning, transient-replication or gossip sections. |
| S9 | TrueTime and external consistency (Spanner docs) | Google Cloud | current docs, undated in the text captured | https://cloud.google.com/spanner/docs/true-time-external-consistency | 1 | `full text read` | Whole article body including the comparison table. Reference list skimmed. |
| S10 | Timestamp bounds (Spanner docs) | Google Cloud | page last updated 2026-12-17 | https://cloud.google.com/spanner/docs/timestamp-bounds | 1 | `full text read` | Whole page. |
| S11 | Existential Consistency: Measuring and Understanding Consistency at Facebook (SOSP '15) | Haonan Lu, Kaushik Veeraraghavan, Philippe Ajoux, Jim Hunt, Yee Jiun Song, Wendy Tobagus, Sanjeev Kumar, Wyatt Lloyd | 2015 | https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/240-lu.pdf | 1 | `partial read` | Read the abstract, section 1, section 2 (storage design and consistency models), section 3.1 (trace, clock skew), section 3.3 (results), most of 3.4 (discussion, limitations), 5.1 to 5.3 (experience and errors), related work and conclusion. Did NOT read the checker algorithms (3.2) or section 4 (the phi-consistency monitor) beyond its opening. Tables 3 and 4 lost their column alignment in extraction; values were matched against the running text and Figure 8's labels. |
| S12 | Probabilistically Bounded Staleness for Practical Partial Quorums (PVLDB 5(8)) | Peter Bailis, Shivaram Venkataraman, Michael J. Franklin, Joseph M. Hellerstein, Ion Stoica | 2012 | http://vldb.org/pvldb/vol5/p776_peterbailis_vldb2012.pdf | 1 | `partial read` | Read the abstract, section 1, the practitioner survey of quorum settings in section 2, the description of the production latency fits in section 5, sections 5.6 and 5.7 (observed t-visibility, quorum sizing) and the conclusion. Did NOT read the theory (sections 3 and 4) beyond isolated passages, and did not see the figures. |
| S13 | Jepsen analysis: MongoDB 4.2.6 | Kyle Kingsbury (Jepsen) | 2020 (15 May; update note 26 May) | https://jepsen.io/analyses/mongodb-4.2.6 | 1 | `partial read` | Read the abstract, the update note, "Background" (which summarises the earlier 3.6.4 findings), "Discussion" and "Recommendations". Did not read the individual result sections 4.2 to 4.7 line by line. |
| S14 | Zanzibar: Google's Consistent, Global Authorization System (USENIX ATC '19) | Ruoming Pang, Ramon Caceres, Mike Burrows, Zhifeng Chen, Pratik Dave, and others | 2019 | https://www.usenix.org/system/files/atc19-pang.pdf | 1 | `partial read` | Read the abstract passages on scale, section 2.2 (consistency model, the "new enemy" problem, the zookie protocol), section 4.1 (request categories) and the first part of 4.2 (latency). Not read end to end. Table 2 was damaged in extraction and is not cited. |
| S15 | Diving Deep on S3 Consistency | Werner Vogels | 2021 (20 April) | https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html | 1 | `full text read` | Whole post, about 1,900 words. |
| X1 | Jepsen "Consistency" reference index | Jepsen | undated | https://jepsen.io/consistency | 1 | `partial read` | Only the short index page (definitions of "model", "phenomena", "dependencies"). The per-model pages were not opened. Supports no claim below. |
| X2 | Cosmos DB "consistency levels tradeoffs" page | Microsoft | n/a | https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels-tradeoffs | 1 | `could not access` | The URL (guessed from memory) returned the same content as S6; it appears to have been merged into that page. |
| P1 | Session Guarantees for Weakly Consistent Replicated Data (PDIS 1994) | Terry, Demers, Petersen, Spreitzer, Theimer, Welch | 1994 | not fetched | 1 | `model memory` | Not opened. Known here only through the descriptions in S1, S2 and S12. |
| P2 | Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services | Seth Gilbert, Nancy Lynch | 2002 | not fetched | 1 | `model memory` | Not opened. Its definitions are reported below only as quoted or paraphrased by S3 and S5. |
| P3 | Spanner: Google's Globally-Distributed Database (OSDI '12) | Corbett et al. | 2012 | https://research.google/pubs/spanner-googles-globally-distributed-database-2/ | 1 | `model memory` | Not opened this session. S9 and S10 (Google's current docs) were used instead. |
| B1 | Designing Data-Intensive Applications (1st and 2nd ed.) | Martin Kleppmann (2nd ed. with Chris Riccomini) | 2017 / 2026 | https://dataintensive.net/ | 2 | `model memory` | Not opened. Paid book. Supports no claim. |
| B2 | Database Internals | Alex Petrov | 2019 | (publisher page not fetched) | 2 | `model memory` | Not opened. Paid book. Supports no claim. |

Fetches that failed: none returned an error. X2 resolved to S6's content.

---

## 2. Findings

### 2.1 What the question is, and why it exists

- As soon as data is copied to more than one machine, a read can be answered from a copy that has
  not yet received the latest write. The ideal is a single model in which every observer sees an
  update once it is made; replication makes that expensive, so systems expose weaker guarantees.
  (S1) `[verified: read in source]`
- Vogels's vocabulary, defined by what a client observes after process A completes a write: **strong**
  (any later read by anyone returns the new value), **weak** (no such promise; the gap before
  everyone sees the value is the "inconsistency window"), and **eventual** (if writes stop, all
  reads eventually return the last value). DNS is his example of a widely used eventually
  consistent system. (S1) `[verified: read in source]`
- This "consistency" is not the C in ACID. ACID's C is about a transaction preserving database rules
  (for example, money is conserved across a transfer). The C in CAP is about replicas looking like
  one up-to-date copy. (S1, S4, S5) `[verified: read in source]`
- Eventual consistency is not exotic: an ordinary relational database with asynchronous replication
  whose replicas serve reads is already eventually consistent, with an inconsistency window set by
  how often the log is shipped. (S1) `[verified: read in source]`
- Two reasons to tolerate inconsistency, per Vogels: better read and write performance under high
  concurrency, and staying up when a partition would otherwise make a majority-based system refuse
  requests. (S1) `[verified: read in source]`
- The trade-off is real in both directions: stronger guarantees generally mean lower performance
  and reduced availability for reads, writes or both. (S2) `[verified: read in source]`

### 2.2 The ladder, described by what a reader can observe

Terry's six read guarantees are the cleanest implementation-independent statement found. Each is
defined by which earlier writes a read is allowed to see. (S2) `[verified: read in source]`

| Guarantee | A read sees | What can still surprise the user |
|-----------|-------------|----------------------------------|
| Strong | all previous writes | nothing; one possible answer |
| Bounded staleness | everything older than a bound T (or K versions), maybe more | a value up to T old |
| Read my writes | everything this client wrote | other clients' recent writes may be missing |
| Monotonic reads | a growing set: never older than what this client saw before | arbitrarily old on first read |
| Consistent prefix | some initial sequence of the writes, in order | an old state, but one that really existed |
| Eventual | any subset of previous writes | old values, values going backwards, and states that never existed |

- The worked example makes the levels concrete. For one game whose true score is 2-5, a strong read
  has one possible answer; an eventual read has 18, many of which "were never the actual score"; a
  consistent-prefix read is limited to the 8 scores that existed at some time. (S2)
  `[verified: read in source]`
- The four middle guarantees are all forms of eventual consistency and none is stronger than
  another; an application may need two at once. Terry's radio reporter needs consistent prefix (no
  invented scores) and monotonic reads (the score must not go backwards between bulletins); neither
  is enough alone. (S2) `[verified: read in source]`
- Vogels's list overlaps: causal, read-your-writes, session (read-your-writes for the life of a
  session), monotonic read, monotonic write. He singles out monotonic reads plus read-your-writes as
  the pair most worth having in an eventually consistent system. (S1) `[verified: read in source]`
- **Linearizability** in one sentence (Kleppmann's informal version): if operation B starts after
  operation A has completed, B must see the state as of A's completion or newer. The system must
  look as if there is a single copy of the data. (S5) `[verified: read in source]`
- Why "someone else's write" matters even though the two users never share a session: Alice sees a
  final score and tells Bob; Bob reloads, hits a lagging replica and sees the game still in
  progress. Bob knows his read came after Alice's only because of a channel the database cannot see.
  A database cannot know what back channels its clients have, which is why read-your-writes is not a
  substitute for linearizability when people or systems coordinate outside the database. (S5)
  `[verified: read in source]`
- Facebook's paper gives the anomaly a social-network face: Alice comments, Bob replies after
  seeing her comment, and a third user sees Bob's reply before Alice's comment. The second cost of
  weak models is programming complexity, for example an album that refers to a photo a replica has
  not received yet. (S11) `[verified: read in source]`
- Stronger than linearizability, for multi-object transactions: Spanner's **external consistency**.
  The system behaves as if transactions ran one after another, and if one transaction finishes
  before another starts to commit, no reader can ever see the second without the first. Google's
  docs position linearizability as the single-operation, single-object special case, and plain
  serializability as weaker because the serial order need not match real time. (S9)
  `[verified: read in source]`

### 2.3 Deciding per piece of data (and per reader)

- Terry's most useful result for this page: the level needed "depends as much on who is reading the
  data as on the type of data". The common shorthand that bank data needs strong and shopping-cart
  data needs eventual is, in his words, something "generally assumed"; his example shows six readers
  of the same two numbers needing five different guarantees. (S2) `[verified: read in source]`
- The decisive question is whether the reader will **act irreversibly or write back** based on the
  value. The scorekeeper reads the score and writes score + 1; a stale read produces a wrong score
  permanently. The umpire reads the score to decide whether to end the game; a stale read ends it
  wrongly. Both need the current value. The reporter and the fan only display it. (S2)
  `[verified: read in source]`
- You can often get the effect of a strong read for less, using knowledge the database lacks:
  - If you are the only writer, read-my-writes returns the same result as a strong read. A strong
    read has to assume anyone anywhere may have just written and so must consult a majority (or a
    fixed set) of servers; read-my-writes only needs one server that has this client's writes. (S2)
    `[verified: read in source]`
  - If you know nothing has been written for a while, bounded staleness with a bound shorter than
    that quiet period returns the final value. (S2) `[verified: read in source]`
- Brewer's version of "what goes wrong if it is old": list the invariants. For each, decide whether
  to keep it during a partition (and refuse or delay the operation) or risk it and repair
  afterwards. Unique keys are usually risked because duplicates are easy to detect and merge later.
  Externalised actions such as charging a card are different: record the intent and execute it
  after recovery. (S4) `[verified: read in source]`
- Even money is not automatically "strong". Brewer's ATM sidebar: a cash machine cut off from the
  bank keeps dispensing up to a limit (his illustrative figure is $200) and the bank corrects
  overdrafts afterwards with fees. Banking relies on "auditing and compensation", not on every read
  being fresh. The lesson is that a bounded, compensable error can be an acceptable price for
  availability; an unbounded or irreversible one is not. (S4) `[verified: read in source]`
- Permissions are the clearest case where a stale read is a security bug, and Google's Zanzibar
  paper names it the "new enemy" problem: Alice removes Bob from a document's access list, then new
  content is added; if the check is evaluated against a stale list from before the removal, Bob
  sees content he should not. (S14) `[verified: read in source]`
- Zanzibar does not answer that with "always read the latest". It says always-latest would mean
  "high-latency round trips and limited availability". Instead the client stores a token (a
  "zookie") with each content version, and a check must use a snapshot at least as fresh as that
  token. Everything else may be served from slightly stale, already-replicated data. This is
  bounded staleness with an application-supplied lower bound. (S14) `[verified: read in source]`
- Facebook reports the same split by sensitivity: the login framework marks reads as "critical",
  which forces them through the primary and gives linearizable results, while the bulk of the
  social graph is read from eventually consistent caches. (S11) `[verified: read in source]`
- Vendor guidance at the cheap end: Cosmos DB's docs suggest eventual consistency where no ordering
  is needed, naming retweet counts, likes and non-threaded comments. (S6) `[verified: read in source]`
- A rule of thumb for user-facing pages from Vogels: the inconsistency window needs to be shorter
  than the time before the same user's next page load, so the update has propagated by the time
  they look again. (S1) `[verified: read in source]`
- Operator and developer comprehension is itself a cost of weak levels. Terry argues the burden need
  not be large if the guarantees are simple to state. (S2) `[verified: read in source]` Amazon's
  experience ran the other way: customers built their own consistency layers on top of S3 (Netflix's
  s3mper, Hadoop's S3Guard) until S3 itself became strongly consistent. (S15)
  `[verified: read in source]`

### 2.4 What CAP says, what it does not, and PACELC

- CAP as Brewer restates it: a networked shared-data system can have at most two of consistency
  (a single up-to-date copy), high availability for updates, and tolerance of network partitions.
  He calls the "2 of 3" phrasing "always misleading". (S4) `[verified: read in source]`
- What CAP actually forbids is small: perfect consistency and perfect availability **while a
  partition is in progress**. With two nodes on either side of a broken link, either one side
  accepts updates and they diverge, or one side refuses and is unavailable. (S4, S5)
  `[verified: read in source]`
- Three corrections Brewer makes to the folk version: partitions are rare, so there is little reason
  to give up either property the rest of the time; the choice can be made many times at fine grain,
  per subsystem, per operation, even per user or data item; and all three properties are matters of
  degree, not yes or no. (S4) `[verified: read in source]`
- CAP in practice is a timeout decision. When a reply does not arrive in time the program must
  either cancel (less available) or proceed (risk inconsistency). Retrying forever is choosing
  consistency. A tighter timeout means entering "partition mode" more often, including when the
  network is merely slow. (S4) `[verified: read in source]`
- The definitions in the proof are narrow. Consistency means linearizability. Availability means
  every non-failing node must answer every request, which most "highly available" systems do not
  satisfy. The model is a single read-write register, so it says nothing about multi-object
  transactions. The only fault considered is a partition. It says nothing about latency: a system
  may be arbitrarily slow and still "available". (S5; the Gilbert and Lynch definition is also
  quoted in S3) `[verified: read in source]`
- Consequence: many real systems are neither. A single-leader database with asynchronous replicas
  is not CAP-available (a client cut off from the leader cannot write) and, if replicas serve
  reads, not CAP-consistent either. ZooKeeper's default reads are not linearizable (a `sync` call
  is needed first). Kleppmann's conclusion is that "CP" and "AP" are not useful labels for a
  product; say which operation, under which setting, gives which guarantee. (S5)
  `[verified: read in source]`
- Choosing linearizability does not have to mean an outage in a partition: if clients can be moved
  to the side that holds the leader, they see no downtime. (S5) `[verified: read in source]`
- **PACELC** (Abadi): if there is a Partition, trade Availability against Consistency; Else, in
  normal operation, trade Latency against Consistency. His argument is that the second trade-off
  shaped Dynamo, Cassandra, Riak and PNUTS more than CAP did, because it applies on every request,
  whereas CAP applies only during the comparatively rare partition. (S3) `[verified: read in source]`
- Why the latency trade is unavoidable once data is replicated: updates go to all replicas at once
  (needs an ordering protocol, which costs time), or to a primary first (synchronous replication
  waits for the slowest replica; asynchronous replication either forces reads to the primary, which
  may be far away or overloaded, or lets replicas serve stale reads), or to any node (the same
  problems plus conflict handling). Over a wide-area network there is "no way around" it. (S3)
  `[verified: read in source]`
- Abadi's classifications, as of 2012: Dynamo, Cassandra and Riak defaults PA/EL; VoltDB, Megastore,
  Bigtable and HBase PC/EC; MongoDB PA/EC; PNUTS PC/EL. These describe 2012 defaults and at least
  the MongoDB one sits awkwardly with later test results (section 4). (S3) `[verified: read in source]`
- Availability and latency blur into each other: a system slower than the caller's timeout is, to
  that caller, unavailable. (S3) `[verified: read in source]`
- Both Kleppmann and Abadi say the real reason multi-datacentre systems replicate asynchronously is
  usually wide-area latency, not partition tolerance. (S3, S5) `[verified: read in source]`

### 2.5 How products expose the choice, with documented costs

**Azure Cosmos DB: five named levels, set per account, overridable per request** (S6)
`[verified: read in source]` for everything in this block.

- Strong, bounded staleness, session, consistent prefix, eventual. The docs frame the choice with
  PACELC.
- Strong: linearizable; a write commits only after replication to all regions (with a "dynamic
  quorum" that can drop slow regions in accounts with three or more). Not available with multiple
  write regions.
- Bounded staleness: lag between regions is capped at K versions or T time, whichever comes first.
  If a region falls further behind than the bound, **writes are throttled** until it catches up.
  The docs call it an anti-pattern for multi-region-write accounts.
- Session: read-your-writes and write-follows-reads inside one client session, implemented with a
  session token the client sends with reads; a replica that has not reached the token cannot answer
  and the client retries elsewhere. Tokens are per partition. A new client instance, or a client
  that never wrote to that partition, has no token and gets eventual-consistency behaviour until it
  writes. The docs call session "the most widely used" level.
- Consistent prefix: a transactional batch is always seen whole; single-document writes behave as
  eventual.
- Eventual: a read goes to any one replica and may return values older than ones the same client
  has already seen.
- Costs stated: strong and bounded-staleness reads consult two replicas of four, so they cost twice
  the request units and give half the read throughput for the same provisioned capacity. Write cost
  in request units is the same at every level. Write latency under strong consistency across
  regions grows with distance (formula in section 3). Durability in a regional outage also depends
  on the level (recovery point of zero only with strong).
- Override rule worth knowing: a per-request override only relaxes **reads**. An account set to
  strong still replicates every write synchronously to all regions.
- The service exposes a "probabilistically bounded staleness" metric so operators can see how often
  weaker levels in fact return fresh data.

**Amazon DynamoDB: a per-read flag** (S7) `[verified: read in source]`

- Reads are eventually consistent by default; `ConsistentRead=true` on `GetItem`, `Query` or `Scan`
  returns a result reflecting all prior successful writes.
- Eventually consistent reads are "half the cost" of strongly consistent reads.
- Strongly consistent reads are not offered on global secondary indexes or streams; those are
  always eventual. Tables and local secondary indexes support both.
- Global tables have two modes: multi-Region eventual consistency (default; changes reach other
  Regions "typically within a second") and multi-Region strong consistency (the write is
  synchronously replicated to another Region before it returns).
- A separate point the page makes: reads only ever return committed values, but that does not stop
  the item changing immediately after you read it.

**Apache Cassandra: per-operation consistency level on both reads and writes** (S8)
`[verified: read in source]`

- Levels are a menu (ONE, TWO, THREE, QUORUM, ALL, LOCAL_QUORUM, EACH_QUORUM, LOCAL_ONE, and ANY for
  writes only) instead of raw R and W numbers.
- The rule: a write is visible to later reads when read level plus write level exceed the
  replication factor (W + R > RF). With RF = 3, QUORUM on both sides means 2 + 2 > 3.
- The level only controls how many acknowledgements the coordinator **waits for**. Writes are always
  sent to all replicas.
- LOCAL_QUORUM gives read-your-writes for clients pinned to one datacentre, without waiting on
  remote datacentres.
- Lower levels (ONE, LOCAL_ONE) are offered explicitly "to improve throughput, latency, and
  availability".
- Conflicts resolve by last write wins on timestamps taken from client or coordinator clocks, so
  correctness depends on clock synchronisation.

**Google Spanner: strong by default, staleness as an opt-in per read** (S9, S10)
`[verified: read in source]`

- Default reads are strong: they reflect every transaction committed before the read started,
  whichever replica answers.
- A read can instead carry a timestamp bound: **bounded staleness** (Spanner picks the newest
  timestamp within the bound that the nearest replica can serve without blocking) or **exact
  staleness** (a specific timestamp or age).
- Even stale reads are consistent snapshots: every row in one read reflects the same set of
  transactions. Google contrasts this with eventual consistency, where a reader "can observe a state
  that never existed".
- The docs say stale reads pay off in multi-region configurations and advise a staleness of at least
  10 seconds to see a benefit. Bounded-staleness reads are "usually a little slower" than exact
  ones (they negotiate a timestamp) but usually fresher.
- The price of external consistency on writes is "commit wait": Spanner waits out the clock
  uncertainty before a commit becomes visible, which the docs say typically takes a few
  milliseconds and usually overlaps with replication. No figure beyond "a few milliseconds" is
  given on the page.

**Amazon S3: the level changed under customers' feet** (S15) `[verified: read in source]`

- S3's eventual consistency came from a metadata cache built for availability: a write could pass
  through one part of the cache while a read asked another.
- It moved to strong consistency for every request with, Amazon says, no extra charge and no
  performance or availability trade-off, by adding a "witness" that tells the cache whether its view
  of an object is stale. Amazon reports the verification effort (proofs, model checking) was more
  work than the implementation. The post does not give the launch date.

### 2.6 Server-side mechanics in one paragraph (detail belongs to `read-replicas`)

- With N replicas, W acknowledgements per write and R replicas consulted per read: W + R > N makes
  the read set and write set overlap; W + R <= N leaves a window where a read can miss the latest
  write. Typical fault-tolerant setting N = 3, W = 2, R = 2. Read-scaled systems use R = 1 with
  many replicas. (S1) `[verified: read in source]`
- Read-your-writes and monotonic reads are easy if a client always talks to the same server
  ("stickiness"), at some cost to load balancing and failover; or the client can carry a version
  and discard anything older. (S1) `[verified: read in source]`
- A real example of stickiness by time: after a user updates their page, Facebook (as described in
  2012) sent that user's reads to the primary copy for 20 seconds, then back to the nearby replica.
  (S4, citing Facebook's own engineering note, which was not opened) `[verified: read in source]`

### 2.7 How stale is "eventual" in practice

- **Facebook TAO, measured (2015).** Logging every request to a random one-in-a-million sample of
  objects for 12 days, the authors found about 0.0004% of reads to vertices returned a result a
  linearizable system would not have. They call TAO "highly consistent" and say they found fewer
  anomalies than expected. (S11) `[verified: read in source]`
- Why so few, in the authors' own analysis: writes are rare (about 1 in 450 vertex operations);
  each cluster gives read-after-write consistency, so the vulnerable window exists only for readers
  elsewhere; and, importantly, **sensitive applications do not use the eventually consistent path**
  at all (they mark reads critical or run their own stores). The low rate is therefore partly a
  result of the per-data decision this page is about, not evidence that the decision is unnecessary.
  (S11) `[verified: read in source]`
- Anomalies grow with distance from the write: read-after-write violations were fewest within a
  cluster, more within a region, most globally, tracking replication lag. (S11)
  `[verified: read in source]`
- Hot, frequently written data is where staleness concentrates: one edge type, "like", accounted
  for about 60% of observed edge anomalies, and ten types for about 95%. (S11)
  `[verified: read in source]`
- The paper's own caveats: results are for one system; they report only anomalies that happened,
  not ones that could; sampling may miss rare objects with high rates; and the method cannot measure
  what transactions would have prevented. (S11) `[verified: read in source]`
- **Dynamo-style quorums, modelled (2012).** Bailis et al. define t-visibility (the chance a read
  that starts t after a write commits sees it) and k-staleness (the chance of being within k
  versions). Fitting latency distributions supplied by LinkedIn and Yammer and simulating, they
  conclude such systems are "often consistent after tens of milliseconds". (S12)
  `[verified: read in source]`
- The spread is wide and driven by the tail of write latency: one disk-backed profile had only a
  43.9% chance of a consistent read immediately after commit; one profile needed 1,364 ms to reach
  99.9%. Faster, less variable writes (SSDs) shrank the window sharply. (S12)
  `[verified: read in source]`
- More replicas with R = W = 1 lowers the chance of a fresh read right after a write, though the
  time to reach high confidence barely moves. (S12) `[verified: read in source]`
- The paper also documents that in 2012 operators commonly ran R = W = 1 for speed, and that
  practitioner accounts mostly did not mention staleness at all. (S12) `[verified: read in source]`
- Staleness is not only a property of healthy systems. Under eventual consistency the bound is
  unbounded in the worst case (S12), and a replica can be hours behind after a failure; see the
  incidents in `talks-and-incidents.md`. `[verified: read in source]` for the first half.

### 2.8 Failure modes

- **Going backwards.** With eventual reads a client can see a newer value and then an older one
  (S2, S6). `[verified: read in source]`
- **States that never existed.** Reading two related items from replicas at different points gives a
  combination no single moment contained (the 1-0 score that never happened). (S2, S9)
  `[verified: read in source]`
- **Read-modify-write on a stale read.** Reading a counter, adding one and writing back from a stale
  value silently loses updates; Terry's statistician undercounts the season's runs this way. (S2)
  `[verified: read in source]`
- **Acting on stale authorisation.** The "new enemy" problem. (S14) `[verified: read in source]`
- **Session guarantees that quietly lapse.** Cosmos session consistency degrades to eventual for a
  recreated client or a partition the client has not written to; Vogels notes a new session carries
  nothing over from the old one. Read-your-writes across devices, processes or after a restart
  needs the token to be passed along explicitly. (S6, S1) `[verified: read in source]`
- **Defaults weaker than the label.** Jepsen's 2020 analysis of MongoDB 4.2.6 found the default
  read concern could return uncommitted data and the default write concern could lose acknowledged
  writes; stale reads occurred unless read concern linearizable was set; database-level settings
  were ignored inside transactions; and the "snapshot" read concern did not give snapshot isolation
  without majority write concern. MongoDB's own research, as cited there, suggested about 80% of
  users of its hosted service kept the default write concern and 99.6% the default read concern.
  (S13) `[verified: read in source]` These findings are for that version; later defaults were not
  checked.
- **Quorum arithmetic that does not deliver linearizability.** Sloppy quorums and read repair create
  edge cases where W + R > N holds on paper and reads are still not linearizable; Kleppmann advises
  against relying on it. (S5) Abadi also says quorum overlap alone does not meet Gilbert and
  Lynch's definition. (S3) `[verified: read in source]`
- **Clock dependence.** Cassandra's last-write-wins needs synchronised clocks (S8); Spanner's
  guarantee rests on a clock with bounded uncertainty (S9). `[verified: read in source]`
- **Strong levels fail closed.** Under bounded staleness Cosmos throttles writes when a region lags
  beyond the bound; regions dropped from a strong account's quorum stop serving reads. (S6)
  `[verified: read in source]` The price of freshness is paid in availability exactly when
  something is already wrong. `[derived]`
- **Not everything in a "consistent" database is consistent.** DynamoDB global secondary indexes
  are always eventual even when the table read is strong. (S7) `[verified: read in source]`
  Secondary structures (indexes, caches, search) are a common place for a stale read to hide.
  `[derived]`

### 2.9 Defences

- Decide per read, not per database: several products allow it (DynamoDB flag, Cassandra level,
  Spanner timestamp bound, Cosmos per-request override). (S6, S7, S8, S10) `[verified: read in source]`
- Send the few critical reads to the primary or request a strong read; leave the rest on replicas.
  (S11 "critical" reads; S7) `[verified: read in source]`
- Carry a token from the write to the later read so the read is "at least as fresh as" the write:
  Cosmos session tokens, Zanzibar zookies. This gives causality where it matters without making
  every read strong. (S6, S14) `[verified: read in source]`
- Pin a user to the primary (or one replica) for a short period after they write. (S1, S4)
  `[verified: read in source]`
- Client-side version check: remember the highest version seen and discard anything older, which
  gives monotonic reads without server support. (S1) `[verified: read in source]`
- Bound the damage instead of the staleness: cap what can be done on stale data and compensate
  afterwards (the ATM limit). (S4) `[verified: read in source]`
- Delay externalised actions until the truth is known; record the intent now. (S4)
  `[verified: read in source]`
- Measure it. Facebook has run a real-time consistency checker since 2012 that compares what
  replicas return and alarms on spikes; the authors say those alarms are often the first sign of a
  problem. Cosmos exposes a PBS metric. (S11, S6) `[verified: read in source]`
- Check what you actually configured. Jepsen's recommendation is to set read and write concern
  explicitly on each operation or transaction and not rely on defaults or on a marketing label.
  (S13) `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

All are single-organisation, vendor or model figures. Use for order of magnitude and for showing
that the cost is documented, not as portable benchmarks.

| # | Number | Conditions and caveats | Source |
|---|--------|------------------------|--------|
| N1 | 0.00039% of reads to TAO vertices violated linearizability (abstract rounds to 0.0004%): 3,628 anomalous reads out of 937 million | Facebook production, 12-day trace, 20 to 31 August 2015, all requests to 1 in a million objects, over 2.7 billion requests in total. A lower bound: request times were widened by 35 ms (99.9th percentile clock skew) so only certain anomalies count. | S11, https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/240-lu.pdf |
| N2 | With no clock-skew allowance the vertex figure is 0.00066% | Same trace; the authors consider this closer to the true rate. | S11 |
| N3 | Edges: 0.00070% of reads violated linearizability, about 1 in 150,000 requests | Same trace. Edge writes are more frequent (1 in about 188 operations versus 1 in about 450 for vertices). | S11 |
| N4 | Read-after-write violations for vertices: 0.00006% within a cluster, 0.00017% within a region, 0.00036% globally (519, 1,558 and 3,399 reads) | Same trace. Percentages as labelled in the paper's Figure 8 text; the table columns were damaged in extraction, so re-check against the PDF. | S11 |
| N5 | About 1 in 1.8 million requests did not get per-cluster read-after-write consistency | Same trace; attributed to cache machine failures. | S11 |
| N6 | The "like" edge type produced about 60% of edge anomalies; the top ten types about 95% | Same trace. | S11 |
| N7 | At most 25.7% of vertex requests and 22.8% of edge requests were to objects that had both reads and writes in the trace (only those can show anomalies) | Same trace. | S11 |
| N8 | During a mid-2013 misconfiguration, cache invalidations went to the wrong machines; it affected the 15% of users served from one region | Facebook; the inconsistency-rate values are only in a figure and are not cited. | S11 |
| N9 | LinkedIn SSD profile, N=3, R=W=1: 97.4% chance of a consistent read immediately after commit, over 99.999% after 5 ms; 99.9% reached at 1.85 ms | Monte Carlo simulation over latency distributions fitted to production data supplied by LinkedIn (Voldemort); not a direct measurement of staleness. Published 2012. | S12, http://vldb.org/pvldb/vol5/p776_peterbailis_vldb2012.pdf |
| N10 | LinkedIn spinning-disk profile, N=3, R=W=1: 43.9% immediately after commit, 92.5% after 10 ms; 99.9% reached at 45.5 ms | Same method. | S12 |
| N11 | Yammer profile (Riak), R=W=1: 89.3% immediately; 99.9% only after 1,364 ms. With R=2, W=1 the 99.9% window is 202 ms and combined 99.9th-percentile read plus write latency is 81.1% (186.7 ms) lower than the fastest strict quorum, 230 ms versus 43.3 ms | Same method; fitted to latencies Yammer supplied. | S12 |
| N12 | Simulated wide-area case: 33% chance of a consistent read immediately after commit, poor until the 75 ms one-way delay has passed | Synthetic scenario built by the authors (75 ms added to remote messages). | S12 |
| N13 | Closed form, N=3, R=W=1, no anti-entropy: probability of reading within the last 3 versions 0.703, within 5 over 0.868, within 10 over 0.98 | Analytical model, not measurement. (The "within 2 versions" value lost its repeating-decimal mark in extraction and is not cited.) | S12 |
| N14 | 2012 defaults as reported: Cassandra N=3, R=W=1; Riak N=3, R=W=2 | Authors' survey of documentation and practitioner accounts in 2012. Current defaults not checked. | S12 |
| N15 | Cosmos DB: read and write latency "guaranteed to be less than 10 milliseconds at the 99th percentile" for all levels, except writes under strong consistency in multi-region accounts | Vendor statement on the docs page (last updated 2026-04-27). The SLA document itself was not opened. | S6, https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels |
| N16 | Cosmos DB strong consistency, more than one region: write latency at the 99th percentile equals two times the round-trip time between the two farthest regions, plus 10 ms | Vendor statement, same page. | S6 |
| N17 | Cosmos DB: strong consistency across regions more than 5,000 miles (8,000 km) apart is blocked by default | Same page. | S6 |
| N18 | Cosmos DB: strong and bounded-staleness reads use two replicas of four and cost twice the request units of session, consistent-prefix or eventual reads | Same page. | S6 |
| N19 | Cosmos DB bounded staleness minimums: 10 writes or 5 seconds for a single-region account; 100,000 writes or 300 seconds for multi-region | Same page. | S6 |
| N20 | Cosmos DB recovery point in a regional outage: 0 with strong; K and T with bounded staleness; under 15 minutes with session, consistent prefix or eventual | Same page, multi-region accounts. | S6 |
| N21 | DynamoDB: eventually consistent reads are half the cost of strongly consistent reads | Vendor docs, undated. The pricing page was not opened. | S7, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html |
| N22 | DynamoDB global tables, default mode: changes reach other Regions "typically within a second" | Vendor docs; "typically", not a bound. | S7 |
| N23 | Spanner: use a staleness of at least 10 seconds for stale reads to give a benefit; commit wait "typically takes a few milliseconds" | Vendor docs. | S10 https://cloud.google.com/spanner/docs/timestamp-bounds ; S9 https://cloud.google.com/spanner/docs/true-time-external-consistency |
| N24 | Zanzibar: checks whose token is more than 10 seconds old ("Safe") are about two orders of magnitude more frequent than fresher ones and are mostly served in-region; Safe check latency peaked at roughly 3, 11, 20 and 93 ms at the 50th, 95th, 99th and 99.9th percentiles | Google production, server-side, 7 days in December 2018; replication heartbeat interval 8 seconds. | S14, https://www.usenix.org/system/files/atc19-pang.pdf |
| N25 | Zanzibar scale: more than 2 trillion relation tuples, more than 10 million client queries per second; 95th-percentile latency under 10 ms | Paper's own summary, 2019. | S14 |
| N26 | A quorum-read option in Cassandra cost "a factor of four or more" in latency over weak reads | Abadi's report of a 2011 study by Rao, Shekita and Tata, which was not opened. Second-hand. | S3, https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf |
| N27 | About 80% of users of MongoDB's hosted service used the default write concern and 99.6% the default read concern | Jepsen's report of MongoDB's own user research, 2020. Second-hand. | S13, https://jepsen.io/analyses/mongodb-4.2.6 |
| N28 | S3: "well over 100 trillion objects", "tens of millions of requests every second" | Amazon, April 2021. Context for why "once in a billion" happens several times a day. | S15, https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html |
| N29 | Facebook sent a user's reads to the primary copy for 20 seconds after that user's write | As described by Brewer in 2012, citing a Facebook engineering note not opened here. | S4, https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/ |

### 3.2 Derived arithmetic (no source needed beyond the inputs)

- **N1 as a rate.** 3,628 / 937,000,000 is about 3.9 per million reads, or roughly 1 in 258,000.
  `[derived]`
- **Small rate, large count.** At an assumed 1 billion reads a day, 3.9 per million is about 3,900
  anomalous reads a day. The input volume is illustrative, not sourced. `[derived]`
- **Cosmos strong write latency (N16).** With an assumed 100 ms round trip between the farthest
  regions, the p99 write is about 2 x 100 + 10 = 210 ms, against under 10 ms at the weaker levels.
  The 100 ms is illustrative. `[derived]`
- **Read cost.** Doubling the request units for strong reads (N18) or halving the price for eventual
  reads (N21) are the same statement from two vendors: a strong read costs about twice an eventual
  one. `[derived]`
- **Quorum overlap.** N = 3: W = 2, R = 2 gives 4 > 3 (overlap, survives one node down for both
  reads and writes). W = 3, R = 1 gives 4 > 3 (fast reads, but one node down blocks all writes).
  W = 1, R = 1 gives 2 <= 3 (no overlap; a read may hit one of the two replicas the write has not
  reached). `[derived]` from the rule in S1 and S8.
- **Chance of a stale read with no propagation.** With N = 3, W = 1, R = 1 and no background
  propagation, a read picks the one updated replica with probability 1/3, so it is stale 2/3 of the
  time; being stale k times in a row (independent picks) is (2/3)^k, which gives 1 - (2/3)^3 = 0.703
  for "within 3 versions", matching N13. Real systems do propagate, which is why measured figures
  (N9 to N11) are far better. `[derived]`
- **Vogels's page-load rule.** If replication lag is under about 1 second (N22's "typically") and a
  user takes several seconds to load the next page, most users never notice. The rule fails for
  automated clients that read immediately after writing. `[derived]`

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **Is CAP still useful?** Brewer (S4) keeps it but calls "2 of 3" misleading. Abadi (S3) says it
   explains only the partition case and adds PACELC. Kleppmann (S5) asks for it to be retired and
   says PACELC is no "more enlightening". Microsoft's docs (S6) frame their levels with PACELC. The
   page can report all three positions; they agree on the substance (CAP applies only during a
   partition, and latency is the everyday trade-off).
2. **Does W + R > N give strong consistency?** Vogels (S1) says the overlap means one "can guarantee
   strong consistency". Cassandra's docs (S8) call it "this type of strong consistency". Abadi (S3)
   says quorum overlap alone does not meet the formal definition. Kleppmann (S5) says relying on it
   is "unwise" because of sloppy quorums and read repair. Safest wording: overlap guarantees a read
   sees the latest acknowledged write in normal operation; it is not a proof of linearizability.
3. **Per data or per reader?** The brief frames the decision per piece of data. Terry (S2) argues it
   depends as much on who reads. Brewer (S4) says per operation, data or user. These are compatible
   if the page phrases the question as "what does this read get used for".
4. **Is money always strong?** Folk wisdom says yes; Brewer's ATM example (S4) says banks choose
   availability and compensate. Spanner's docs (S9) use a banking example to argue for external
   consistency. Both can be true: balances shown to a user can be slightly old, while a decision to
   move money needs either a fresh read or a bounded, compensable risk.
5. **How rare are anomalies?** Lu et al. (S11) measure them as very rare at Facebook but explain
   that sensitive applications bypass the eventually consistent path. Bailis et al. (S12) predict
   tens of milliseconds typically but over a second in one profile. Lu et al. point out PBS is
   model-based and limited to Dynamo-style quorums. Neither supports "eventual is fine" as a general
   claim.
6. **What "session" includes.** Vogels (S1): read-your-writes for the session. Cosmos (S6):
   read-your-writes and write-follows-reads. Terry (S2) treats read-my-writes and monotonic reads as
   separate guarantees that can be combined. Kleppmann (S5) describes ZooKeeper's session guarantee
   as causal consistency. The page should name the specific properties, not just "session".
7. **Ordering of the middle rungs.** Cosmos (S6) presents a strict ladder (strong, bounded
   staleness, session, consistent prefix, eventual). Terry (S2) says the four middle guarantees are
   incomparable. A ladder is a useful teaching picture but is one vendor's packaging.
8. **Bounded staleness and availability.** Terry's table (S2) rates bounded staleness "poor" on
   availability. Cosmos (S6) implements it with local-majority writes and throttles writes when the
   bound is exceeded. Same idea, shown from two sides: a bound can only be kept by refusing work.
9. **Vendor claims of "no trade-off".** Amazon (S15) says S3 gained strong consistency with no
   performance or availability cost; Google (S9) says Spanner's performance is comparable to weaker
   systems. Abadi (S3) says the latency trade-off over a wide area cannot be avoided. Note that S3's
   change is within a region, where Abadi agrees the cost can be modest.
10. **Abadi's MongoDB label (PA/EC, 2012) versus Jepsen (S13, 2020),** which found default settings
    allowed stale and uncommitted reads. Classifications of products date quickly.
11. **Dated statements.** Terry (S2, 2011) describes S3 as offering only weak consistency and Azure
    Storage as strongly consistent; S3 has since changed (S15). Do not repeat 2011 product facts.

**Could not verify this session**

- The original definitions in Terry et al. 1994 (P1) and Gilbert and Lynch 2002 (P2). Used only as
  reported by S1, S2, S3, S5.
- The date S3 became strongly consistent (December 2020 from memory). S15 does not state it.
  `[unverified: memory]`
- Spanner's TrueTime uncertainty figures and commit-wait durations from the 2012 paper (P3).
  Not opened; no number cited. `[unverified: memory]`
- Current default consistency levels for Cassandra, Riak and MongoDB. N14 is 2012; S13 is version
  4.2.6. MongoDB is believed to have raised its default write concern to majority in a later
  release. `[unverified: memory]`
- DynamoDB transactional-read pricing and the exact read-capacity-unit arithmetic. Only the "half
  the cost" sentence was read.
- Whether Cosmos DB session consistency also guarantees monotonic reads. The page read lists
  read-your-writes and write-follows-reads only.
- The Rao, Shekita and Tata study behind N26 and the Wada et al. SimpleDB study that Abadi and Terry
  both cite were not opened.
- Any figure visible only in charts in S11, S12 and S14.
- One sentence on S6 ("Linearizability means serving requests concurrently") reads as an editing
  error on the vendor page; do not rely on it for a definition.

**What the paid books are believed to cover (model memory only, not opened)**

- B1 Kleppmann, DDIA: chapters on replication (read-your-writes, monotonic reads, consistent prefix
  reads as problems of replication lag) and on linearizability and CAP. S5 is the author's free
  statement of the CAP argument and mentions the book. `[unverified: memory]`
- B2 Petrov, Database Internals: a chapter on consistency models and tunable consistency.
  `[unverified: memory]`

Neither may be cited on the page as if read.

**Open questions for the writer and fact checker**

- The strongest "decide per data" evidence (S2) is a constructed example, not a measurement. The
  measured evidence (S11) is from one very large company. Say so.
- No source read gives a general latency price for a strong read within a single region. Cosmos and
  DynamoDB price it at about 2x in capacity, not in milliseconds.
- "Bounded staleness" means different things in Cosmos (a cap on cross-region lag enforced by
  throttling writes) and Spanner (a per-read choice of how old a snapshot may be). Keep them apart.

---

## 5. Further reading picks

1. **Doug Terry, "Replicated Data Consistency Explained Through Baseball"** (S2, 14 pages, about 25
   minutes). The best single explanation of the ladder in terms of what a reader observes, and of
   choosing per reader. Free.
   https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf
2. **Werner Vogels, "Eventually Consistent - Revisited"** (S1, about 3,300 words, 15 minutes). The
   vocabulary most documentation still uses, plus the N, W, R rule. Free.
   https://www.allthingsdistributed.com/2008/12/eventually_consistent.html
3. **Martin Kleppmann, "Please stop calling databases CP or AP"** (S5, 15 minutes). What CAP's
   definitions really are, with the clearest informal definition of linearizability. Free.
   https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html
4. **Daniel Abadi, "Consistency Tradeoffs in Modern Distributed Database System Design"** (S3, 6
   pages, 20 minutes). The source of PACELC and the argument that latency, not partitions, drives
   most consistency choices. Free author copy.
   https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf
5. **Azure Cosmos DB, "Consistency levels"** (S6, 15 minutes). A production system that documents
   five levels and the cost of each in latency, throughput and durability. Free.
   https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels
6. **Lu et al., "Existential Consistency"** (S11, 16 pages, 45 minutes; sections 1, 3.3, 3.4 and 5
   repay the time). The only large production measurement found of how often weak consistency shows.
   Free PDF.
   https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/240-lu.pdf

For senior readers who want the security angle: section 2.2 of the Zanzibar paper (S14) is two pages
on why a stale permission check is dangerous and how a freshness token fixes it.
https://www.usenix.org/system/files/atc19-pang.pdf
