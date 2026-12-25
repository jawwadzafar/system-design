# Research notes: "Do you need a lock, and can you trust it?" (written sources)

> **Corrections after the page's first fact check (2026-12-25).** Three statements in these
> notes were found wrong against the sources and are not used on the page. The lock service
> paper calls its sequence numbers simple to use and gives slow-changing protocols, not cost,
> as the reason for its lock-delay. One company's failed lock came from an old version of a
> client library; it was not written in-house. One cloud provider's report speaks of newer and
> older plans, not numbered ones. See `reviews/distributed-locks/fact-check-1.md`.

Researcher pass over written sources for step 35 of the path (slug `distributed-locks`), a decision
page: when several processes on different machines must not do the same thing at once, should a
team use a distributed lock, which kind, and what can the lock actually guarantee. Talks and
first-party accounts of things going wrong are in the companion file `talks-and-incidents.md`; its
IDs (T-rows, I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Web searches were used only to find
candidates; nothing is cited from a search digest. Where only part of a document was read the level
is `partial read` and the row says which part. Diagrams did not survive text extraction: nothing
that lives only in a picture is cited. This matters for W1, W6, W23, W24 and W25, whose figures
(timelines of two clients and a lock) were not seen; only what their prose says is used.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `antirez.com` (no robots file,
  not-found), `static.googleusercontent.com` (not-found), `zookeeper.apache.org`, `etcd.io`,
  `developer.hashicorp.com`, `www.postgresql.org`, `dev.mysql.com`, `kubernetes.io`, `jepsen.io`
  (one folder disallowed for everyone, not used), `hadoop.apache.org` (not-found),
  `curator.apache.org` (not-found), `sre.google`, `docs.hazelcast.com`, `hazelcast.com`,
  `docs.aws.amazon.com`, `aws.amazon.com` (the whole blog folder is disallowed only for an
  advertising crawler; for everyone else only blog tag listings and a few named folders are, none
  of them used), `www.infoq.com` (whole-site refusals name two unrelated crawlers only),
  `www.cl.cam.ac.uk`, `raw.githubusercontent.com` (not-found).
- `redis.io`: sets `Content-Signal: search=yes, ai-input=yes, ai-train=yes` and lists several AI
  clients with `Allow: /`. No refusal.
- `martin.kleppmann.com`: a preamble that explains content signals and then sets no value and no
  rule. Under the project's rule that is not a refusal.
- `builder.aws.com`: the Builders' Library address on `aws.amazon.com` redirects here. The request
  followed the redirect before this host's robots file had been read; the file was read
  immediately afterwards and allows everything except a profile folder, so the page (W15) is kept.
  The order of events is recorded here because it was the wrong order.
- `github.com` names AI clients but disallows only a few account and query paths for them. Nothing
  was fetched from it; one source file (W14) was read from `raw.githubusercontent.com`.
- Not requested, refusals recorded in earlier steps: `queue.acm.org`, `aphyr.com`, `medium.com`.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact checker
can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say lock, mutex, lease, session, leader, primary, master. These notes use
"lock" for the promise that one holder at a time may act, "lease" for a lock that expires by
itself after a time limit, "holder" for the process that believes it has the lock, and "fencing
token" for a number that only grows, handed out with each grant, which the protected resource
checks. Chubby calls its token a "sequencer". Spelling is British; product names and commands keep
their own spelling.

**What this page must not repeat or decide.** How consensus works (steps 20 and 37) and what the
consensus-backed stores cost to run: `research/agreement/` already covers Raft, Paxos, quorum
sizes, election timeouts and the Chubby, ZooKeeper, etcd and Consul operating notes; this file
uses those stores only as places a lock can live. Clocks in general (step 19,
`research/time-and-order/`): monotonic against wall-clock readings, drift and stepping are there;
here they appear only as the reason a lease can be wrong. Transactions across services (34),
idempotency in depth (33 for the published notes, 48 on the path), isolation levels inside one
database (`research/transactions/`).

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W27 (twenty-seven), plus T2 and I1 to I3 in the talks file. The gate is met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | How to do distributed locking | Martin Kleppmann | 8 Feb 2016, with an update note of 9 Feb 2016 | https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html | 1 (one side of the argument, in the author's own post) | `full text read` | The whole post, including the update note and the reference list. Its two figures were not seen. |
| W2 | Is Redlock safe? | Salvatore Sanfilippo ("antirez"), the algorithm's author | The page shows only a relative age; W1's update note dates the reply to 9 Feb 2016 | http://antirez.com/news/101 | 1 (the other side, in the author's own post) | `full text read` | The whole post. The comment thread is not served as text and was not read. |
| W3 | Redis documentation, "Distributed Locks with Redis" | Redis (the page's original text is Sanfilippo's specification) | page as served 2026-12-25, undated | https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/ | 1 | `full text read` | Every section from the introduction to "Analysis of Redlock". The list of client libraries was skimmed, not checked. |
| W4 | Redis documentation, `SET` command, "Patterns" section | Redis | undated | https://redis.io/docs/latest/commands/set/ | 1 | `partial read` | Only the "Patterns" note on using `SET ... NX EX` as a lock. Options, return values and history were not read. |
| W5 | The Chubby lock service for loosely-coupled distributed systems (OSDI '06) | Mike Burrows (Google) | 2006 | https://static.googleusercontent.com/media/research.google.com/en//archive/chubby-osdi06.pdf (the author's employer's copy) | 1 | `partial read` | The second half of section 2.1 (why a lock service, coarse against fine-grained locks), section 2.4 "Locks and sequencers" in full, the first half of 2.8 "Sessions and KeepAlives", section 4.1 "Use and behaviour" (the statistics table as text, the outage paragraph, the latency paragraph) and the first four items of 4.6 "Lessons learned". Sections 2.5 to 2.7, 2.9 to 3 and 4.2 to 4.5 were not read. Also `partial read` in `research/agreement/` (its W6), for other sections. |
| W6 | Jepsen: etcd 3.4.3 | Kyle Kingsbury (Jepsen); funded by the Cloud Native Computing Foundation per the abstract | 30 Jan 2020 | https://jepsen.io/analyses/etcd-3.4.3 | 1 (independent test report) | `partial read` | Abstract, section 2.4 (how locks were tested), section 3.2 "Locks Aren't Real" in full, the issue table rows on locks, the lock paragraphs of the discussion and section 4.1 "Recommendations". Sections on registers, watches and membership were not read. The figure showing one lock held twice was not seen. |
| W7 | etcd documentation, "etcd versus other key-value stores" | etcd project | docs for v3.6; footer date not captured | https://etcd.io/docs/v3.6/learning/why/ | 1 | `partial read` | The ZooKeeper comparison bullets, "Using etcd for distributed coordination" and "Notes on the usage of lock and lease" in full. The comparison table and the other product sections were not read. |
| W8 | etcd documentation, "KV API guarantees" | etcd project | docs for v3.6; footer "Last modified September 26, 2025" | https://etcd.io/docs/v3.6/learning/api_guarantees/ | 1 | `partial read` | "Lease APIs" and the definitions "Operation completed" and "Revision". The key-value and watch guarantee lists were not read here. |
| W9 | Consul documentation, "Sessions and distributed locks overview" | HashiCorp | page as served 2026-12-25, undated | https://developer.hashicorp.com/consul/docs/automate/session (the older address under `dynamic-app-config/sessions` redirects here on the same host) | 1 | `full text read` | The whole page body. Its one diagram was not seen. |
| W10 | Consul documentation, "Application leader election" | HashiCorp | undated | https://developer.hashicorp.com/consul/docs/automate/application-leader-election | 1 | `partial read` | The overview, the session creation notes (default has no expiry), the acquire step, the warning that nothing enforces the lock, and the list of who must watch the key. The command listings and API variants were not read. |
| W11 | PostgreSQL documentation, "Explicit Locking", section 13.3.5 "Advisory Locks"; and `SELECT`, "The Locking Clause" | PostgreSQL Global Development Group | "current" docs as served 2026-12-25 | https://www.postgresql.org/docs/current/explicit-locking.html ; https://www.postgresql.org/docs/current/sql-select.html | 1 | `full text read` of section 13.3.5; `partial read` of the `SELECT` page (the paragraph on `NOWAIT` and `SKIP LOCKED` only) | As stated. Table-level and row-level lock sections of the first page were not read. |
| W12 | MySQL 8.4 Reference Manual, "Locking Functions", the `GET_LOCK()` entry | Oracle | 8.4 manual as served 2026-12-25 | https://dev.mysql.com/doc/refman/8.4/en/locking-functions.html | 1 | `partial read` | The `GET_LOCK()` entry in full. The other functions on the page were not read. |
| W13 | Kubernetes documentation, "Leases" | Kubernetes project | page as served 2026-12-25 (mentions features alpha in v1.36 and v1.38) | https://kubernetes.io/docs/concepts/architecture/leases/ | 1 | `partial read` | From the top through "Leader election recovery". The API server identity and workload sections were not read. |
| W14 | `client-go`, `tools/leaderelection/leaderelection.go`: package comment and the comments on the configuration fields | Kubernetes authors | `master` branch as served 2026-12-25 | https://raw.githubusercontent.com/kubernetes/client-go/master/tools/leaderelection/leaderelection.go | 1 (the authors' own source file) | `partial read` | The package comment and the comments on `LeaseDuration`, `RenewDeadline` and `RetryPeriod`. The code was not analysed. The branch may be newer than any release. |
| W15 | Leader election in distributed systems (Amazon Builders' Library) | The page shows the author as "Marc", an AWS employee; no surname in the extracted text | Published 5 Dec 2019 | https://aws.amazon.com/builders-library/leader-election-in-distributed-systems/ (redirects to and is served by `builder.aws.com`) | 1 | `full text read` | The whole article. |
| W16 | Building Distributed Locks with the DynamoDB Lock Client (AWS Database Blog) | Alexander Patrikalakis, Sasha Slutsker (Amazon) | 15 Aug 2017 | https://aws.amazon.com/blogs/database/building-distributed-locks-with-the-dynamodb-lock-client/ | 1 | `partial read` | From the top to the start of the sample code: background, the worked example, the seven-step protocol. The sample code and what follows were not read. Two diagrams not seen. |
| W17 | Amazon DynamoDB Developer Guide, "Working with items", section "Conditional writes" | AWS | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html | 1 | `partial read` | The opening of "Conditional writes" and the paragraph on idempotent conditional writes. The worked CLI example was skimmed. |
| W18 | Amazon S3 User Guide, "How to prevent object overwrites with conditional writes" | AWS | undated | https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html | 1 | `partial read` | The introduction and the section on `If-None-Match`. The behaviour and scenario sections were not read. |
| W19 | Site Reliability Engineering, chapter 23 "Managing Critical State: Distributed Consensus for Reliability" | Laura Nolan, ed. Tim Harvey (Google; O'Reilly) | 2016 | https://sre.google/sre-book/managing-critical-state/ | 1 (free official book) | `partial read` | The three case studies, "Highly Available Processing Using Leader Election" and "Distributed Coordination and Locking Services". Also read by the `agreement` researcher (its W13) for other sections. |
| W20 | Apache Curator, "Tech Note 10" | Apache Curator project | undated | https://curator.apache.org/docs/tech-note-10/ | 1 | `full text read` | The whole note. The mailing-list thread it links was not opened. |
| W21 | ZooKeeper Recipes and Solutions, "Locks" | Apache ZooKeeper project | documentation for release 3.9.4 | https://zookeeper.apache.org/doc/r3.9.4/recipes.html | 1 | `partial read` | The "Locks" recipe and the start of "Shared Locks". The `current` address answered not-found; the versioned one was used. |
| W22 | Hadoop documentation, "HDFS High Availability Using the Quorum Journal Manager" | Apache Hadoop project | "stable" docs as served 2026-12-25 | https://hadoop.apache.org/docs/stable/hadoop-project-dist/hadoop-hdfs/HDFSHighAvailabilityWithQJM.html | 1 | `partial read` | Only the entry for `dfs.ha.fencing.methods` and its two shipped methods. |
| W23 | Hazelcast documentation, "FencedLock" | Hazelcast | docs for 5.7 (the `latest` address redirects to it) | https://docs.hazelcast.com/hazelcast/5.7/data-structures/fencedlock | 1 | `partial read` | The introduction, the warning about the default mode, "Fencing Tokens", and the first bullets of "Understanding Lock Behavior". The diagram was not seen. |
| W24 | Distributed Locks are Dead; Long Live Distributed Locks! (Hazelcast blog) | Ensar Basri Kahveci (Hazelcast) | 3 Apr 2019 | https://hazelcast.com/blog/long-live-distributed-locks/ | 1 (vendor's own account) | `partial read` | The summary bullets, the paragraph on the "check-then-act" mistake, the session section's opening, and the fencing section through the note that every external service must take part. Code samples and the Jepsen-testing section were not read. |
| W25 | Jepsen: Hazelcast 3.8.3 | Kyle Kingsbury (Jepsen); unpaid, per the abstract | 6 Oct 2017 | https://jepsen.io/analyses/hazelcast-3-8-3 | 1 | `partial read` | Abstract, section 3.1 "Locks", and the closing paragraph of the discussion on lock services. Other data structures were not read. |
| W26 | etcd documentation, "Performance" | etcd project | docs for v3.6; the benchmark table is for etcd 3.2.0 | https://etcd.io/docs/v3.6/op-guide/performance/ | 1 | `partial read` | "Understanding performance" and the write benchmark table with its hardware list. The read table was not read. |
| W27 | Implementing Durable Workflows on Postgres without an External Orchestrator (InfoQ article) | Raman Varma; reviewed by Renato Losio | 14 Sep 2026 | https://www.infoq.com/articles/durable-workflows-postgres/ | 2 | `partial read` | The key takeaways, the paragraph on `SKIP LOCKED`, and "Crash Recovery: Leases and a Sweeper" through the lease trade-off. The rest was not read. |
| X1 | Leases: An Efficient Fault-Tolerant Mechanism for Distributed File Cache Consistency (SOSP '89) | Cary Gray, David Cheriton | 1989 | publisher's library; no author-hosted copy was looked for | 1 | `model memory` | Not opened. Named by W1, W3 and W15 as the origin of the lease idea. Supports no claim. |
| X2 | Designing Data-Intensive Applications (1st ed., chapter 8; 2nd ed.) | Martin Kleppmann; with Chris Riccomini for the 2nd | 2017; 2026 | paid book | 2 | `model memory` | Not opened. W1 says its figures come from the book, and T1's slides cite the first edition's page 302 for the same two pictures. Supports no claim; W1 carries the argument. |
| X3 | ZooKeeper: Distributed Process Coordination | Flavio Junqueira, Benjamin Reed | 2013 | paid book | 2 | `model memory` | Not opened. W1 cites it for the HBase pause problem and for using ZooKeeper's transaction number as a token. Those two points rest on W1's word only. |
| X4 | Distributed Systems lecture notes (University of Cambridge, 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | 1 | text searched, nothing found | The PDF was downloaded and its text searched for "lease" and "fencing": no section treats either. Nothing is cited from it for this page. |
| X5 | etcd tutorial "How to create locks" | etcd project | - | a guessed address under `etcd.io/docs/v3.6/tutorials/` | 1 | `could not access` | Answered not-found. The page exists in the site's menu; its real address was not looked up. |
| X6 | Apache Kafka documentation (fencing of old producers and controllers by epoch) | Apache Kafka project | - | https://kafka.apache.org/documentation/ | 1 | `could not access` | The address served a page shell with no documentation text. Not pursued. Kafka's epoch fencing is `[unverified: memory]` and supports nothing. |
| X7 | The HBase issue and HBaseCon talk that W1 cites for a paused region server | HBase project | 2013 | not opened | 1 | `model memory` | Leads only. |
| X8 | etcd maintainers' companion post to W6 | etcd project | 2020 | not opened | 1 | not opened | W6 says it exists. A lead. |

---

## 2. Findings

### 2.1 What a distributed lock is, and the first question to ask

- **A lock across machines is a promise kept by a third party, not by the machines.** Several
  processes ask one service for the same name; the service says yes to one. Everything else on
  this page follows from the fact that the holder learns the answer through a network and acts on
  it some time later. W1 puts it bluntly: a lock in a distributed system is not like a mutex
  inside one program, because nodes and the network fail independently. `[verified: read in
  source]` (W1)
- **Two reasons to lock, and they need different strength.** W1 separates them by asking what
  happens if the lock fails. If the answer is "some work is done twice" (an email sent twice, a
  little more compute paid for), the lock is there for efficiency. If the answer is corrupted or
  lost data, it is there for correctness. `[verified: read in source]` (W1) The same split is used
  by the independent tester in W6, which advises etcd users to ask whether their locks exist for
  safety or only to limit concurrency most of the time, and by W3, which says a
  replication-and-failover setup is acceptable when occasional double-holding is tolerable.
  `[verified: read in source]` (W6, W3)
  - **Quote for checking** (W1): "you need to be very clear about which one of the two you are
    dealing with."
- **For efficiency, the cheapest lock is enough.** W1's advice for the efficiency case is one cache
  server, with a set-if-absent command and an expiry, and a comment in the code that the lock is
  approximate. `[verified: read in source]` (W1) W15 says the same of leader election at Amazon:
  where the work is idempotent, two leaders at once cost a little efficiency and a weaker election
  method is acceptable. `[verified: read in source]` (W15)
- **For correctness, the lock alone is never enough.** This is the finding that most sources
  converge on, from different sides: the lock service cannot stop a former holder from acting, so
  the resource being protected must refuse stale work itself. See 2.3 and 2.4. `[verified: read in
  source]` (W1, W5, W6, W7, W15, W23, W24, W25)
- **Why locks have a time limit at all.** A lock with no expiry is held for ever if its holder
  crashes. Both sides of the Redlock argument agree on this, and so does W19, which calls
  renewable leases with timeouts essential in practice. `[verified: read in source]` (W1, W2, W19)
  The time limit is what makes the lock a lease, and it is also what makes it unsafe: the service
  has to guess that a silent holder is dead, and a silent holder may only be slow. `[verified:
  read in source]` (W6, W9, W23)
  - **Quote for checking** (W9): "there is no perfect failure detector".

### 2.2 How two holders come to believe they hold the lock

Each of these is described in a source as a mechanism, and several were reproduced in tests.

- **The holder pauses.** A process takes the lock, stops for longer than the lease (a
  stop-the-world garbage collection, a page fault, a stopped process, a starved CPU), the lease
  expires, another process takes the lock, and the first one wakes and carries on. W1 gives this
  sequence and says a check of the expiry just before the write does not help, because the pause
  can fall between the check and the write. `[verified: read in source]` (W1) Curator's own note
  walks through the same thing for its ZooKeeper lock: with a three-second session timeout and a
  ten-second pause, two clients both believe they hold the lock for a short time. `[verified: read
  in source]` (W20) Hazelcast's documentation tells the same story about its own lock.
  `[verified: read in source]` (W23)
- **The holder's request is delayed in the network.** The holder sends its write while the lease
  is valid; the write arrives after the lease has gone and someone else holds it. W1 and W6 both
  make this point, and W6 adds that it defeats even a hypothetical perfect lock service, since the
  lock service does not sit between the holder and the resource. `[verified: read in source]` (W1,
  W6) Chubby's paper describes the same hazard as the reason its designers added sequence numbers:
  a holder issues a request, fails, another takes the lock and acts, and then the old request
  arrives. `[verified: read in source]` (W5 section 2.4)
- **Holder and service count time differently.** A lease is a duration measured twice: once by the
  service and once by the holder. etcd's documentation states the consequence: the server can
  revoke a lease while the client still claims it. `[verified: read in source]` (W7) Chubby
  requires that the server's clock advance no faster than a known factor relative to the client's,
  and has the client keep a deliberately conservative local timeout. `[verified: read in source]`
  (W5 section 2.8) The Kubernetes election library says it tolerates any difference in clock
  reading but not any difference in clock rate, and that the ratio of two settings fixes how much
  rate difference is tolerated. `[verified: read in source]` (W14) Consul's documentation tells
  clients to set conservative time limits and renew early to allow for network delay and clocks
  that run at different rates. `[verified: read in source]` (W9)
- **A clock jumps.** If expiry is judged by wall-clock time and that clock is stepped, a key can
  expire early or late. W1 says Redis used a wall-clock reading for expiry at the time, and builds
  a five-server example in which one server's clock jumps forward, its copy of the lock expires,
  and a second client gathers a majority. `[verified: read in source]` (W1) The Redis page today
  carries the same warning in its own words: expiry does not use a monotonic clock, so a
  wall-clock shift may let more than one process acquire the lock. `[verified: read in source]`
  (W3) What monotonic and wall-clock readings are is in `research/time-and-order/`.
- **The lock store loses the lock.** With one cache server and an asynchronous replica, the
  primary can grant the lock and crash before the replica hears of it; the promoted replica then
  grants it again. Redis's page gives this four-step race as the reason failover alone is not
  enough. `[verified: read in source]` (W3) With several independent servers and no disk sync, a
  server that restarts having forgotten a key can complete a second majority. `[verified: read in
  source]` (W3, W1)
- **The lock implementation has a bug.** W6 found that etcd, after a client had waited for a lock
  and lost its lease while waiting, told the client it held the lock without re-checking the
  lease. `[verified: read in source]` (W6) W25 found that Hazelcast 3.8.3's lock, with its
  majority protection on and no lease time set, was acquired by several clients at once as soon as
  a network partition began. `[verified: read in source]` (W25) An incident in the talks file (I3)
  is a hand-rolled cache-server lock whose race left locks unreleased.
- **It happens without any fault.** W6 reports two processes holding one etcd lock in healthy
  clusters with no injected faults, worst with lease times of one to three seconds. `[verified:
  read in source]` (W6) The numbers are in section 3.

### 2.3 Fencing tokens, and what the protected resource must do

- **The idea.** Each time the lock is granted, the service hands out a number larger than any it
  has handed out before. The holder sends that number with every request to the resource. The
  resource remembers the largest number it has seen and refuses anything smaller. A holder that
  was paused past its lease wakes up with an old number and is turned away. `[verified: read in
  source]` (W1) W6 states the rule the resource must follow: once it has accepted a token, every
  operation with a lower token must fail. `[verified: read in source]` (W6)
- **The resource does the work, not the lock.** W1 says the storage server must take an active
  part in checking tokens. `[verified: read in source]` (W1) W24 spells out what follows: the
  holder must pass the token to every external service before it does anything with side effects
  and include it in every request; each service must store the largest token it has seen; and
  every service involved must take part, or the scheme does not hold. `[verified: read in source]`
  (W24) etcd's documentation says the same in its own terms: to protect something outside etcd,
  that resource must itself offer version-number validation and consistent replicas; etcd's lock
  cannot protect it. `[verified: read in source]` (W7)
  - **Quote for checking** (W7): "The lock feature of etcd itself cannot be used for protecting
    external resources."
- **The idea is older than the name.** Chubby (2006) lets a holder ask for a "sequencer": a string
  naming the lock, its mode and its generation number. Servers that receive it are expected to
  check it, either against Chubby or against the newest one they have seen, and reject the request
  if it is stale. `[verified: read in source]` (W5 section 2.4) W6 and W7 both identify Chubby's
  sequencer with the fencing token. `[verified: read in source]` (W6, W7)
- **Which number to use, by store.** etcd: the revision of the lock key (W6, W7). Consul: the
  combination of key, a lock index that goes up on every acquisition, and the session, which the
  documentation itself calls a sequencer (W9). Hazelcast: the value its fenced lock returns, which
  goes up each time the lock passes from free to held (W23, W24). ZooKeeper: W1 says the
  transaction identifier or the node version can serve, citing a book that was not opened (X3).
  `[verified: read in source]` for the first three; for ZooKeeper only that W1 says so.
- **What fencing does not give.** It makes the work of successive holders contiguous instead of
  interleaved; it does not make a multi-step update atomic. A holder can still crash or lose the
  lock halfway through several writes. `[verified: read in source]` (W6) And a stale holder can
  still get a request in before the new holder has presented its higher token; W24 describes
  exactly that case and concludes that exclusion on the resource still holds provided holders
  present the token before acting. `[verified: read in source]` (W24)
- **When the resource cannot check a number.** Chubby's answer is a second, admittedly imperfect
  mechanism: if a lock is lost because its holder failed or became unreachable, nobody else may
  take it for a "lock-delay" the holder chose in advance, up to one minute. `[verified: read in
  source]` (W5) Consul copied it: a lock-delay between 0 and 60 seconds, 15 seconds by default,
  which the documentation says is not bulletproof. `[verified: read in source]` (W9) The purpose
  is to give a still-living old holder time to notice and stop. `[verified: read in source]` (W9)
- **Shutting the old holder down instead.** Older high-availability pairs "fence" by killing the
  other node (W19, I1). Hadoop's name-node failover combines both ideas: the shared journal accepts
  writes from only one name node, which is what prevents corruption, and administrators are still
  told to configure a fencing method (a script, or logging in and killing the process) because the
  old node could otherwise keep answering reads with stale data until its next write fails.
  `[verified: read in source]` (W22) W19 calls the kill-the-other-node method conceptually unsound
  when it is driven by heartbeat timeouts, because the kill command travels over the same failing
  network. `[verified: read in source]` (W19)

### 2.4 Where the lock lives

**(a) The database you already have.**

- *An advisory lock.* PostgreSQL offers locks whose meaning the application defines; the database
  does not enforce their use. A session-level one is held until released or until the session
  ends, and ignores transaction boundaries (it survives a rollback); a transaction-level one is
  released at the end of the transaction with no unlock call. `[verified: read in source]` (W11)
  The documentation says they are faster than a flag column, avoid table bloat, and are cleaned up
  by the server when the session ends. `[verified: read in source]` (W11) They live in a shared
  memory pool whose size depends on two settings; the documentation puts the ceiling at typically
  tens to hundreds of thousands of locks and warns that exhausting it stops the server granting
  any lock. `[verified: read in source]` (W11)
- *MySQL's named lock.* `GET_LOCK()` takes a name and a timeout; the lock is released explicitly or
  when the session ends, normally or not, and is not released by commit or rollback. Names are
  server-wide, so an unrelated client can take a name and block the co-operating ones, and waiters
  acquire in no defined order. It locks on one server only and is documented as unsuitable for the
  clustered engine. `[verified: read in source]` (W12)
- *What "released when the session ends" means for this page.* There is no time limit to tune and
  no expiry under a slow but connected holder: the lock lives exactly as long as the database
  connection. `[derived]` from W11 and W12. Neither page says what a holder that has lost its
  connection without noticing may still do to other systems; the general argument of 2.2 applies
  to anything outside that database. `[derived]` If the protected data is in the same database,
  the lock and the write can share one transaction and the question does not arise: W1's fallback
  advice for correctness is "a database with reasonable transactional guarantees". `[verified:
  read in source]` (W1)
- *A row as the lock.* `SELECT ... FOR UPDATE` with `SKIP LOCKED` skips rows another transaction
  has locked. PostgreSQL's documentation says this gives an inconsistent view and is not for
  general use, but suits several consumers reading a queue-like table. `[verified: read in
  source]` (W11) W27 builds a work queue this way and adds a lease column for crash recovery; see
  2.5 and 2.6. `[verified: read in source]` (W27)
- *A row with a condition.* The DynamoDB lock client stores one item per lock, written on the
  condition that no item exists; the holder renews by conditionally changing a version value, and
  a waiter that sees the same version after a full lease period concludes the holder is gone and
  takes over with its own conditional write. The authors say this works without relying on clocks
  agreeing across machines. `[verified: read in source]` (W16) W15 says leases kept in a single
  database are the most widely used leader-election method at Amazon. `[verified: read in source]`
  (W15)

**(b) One cache server.**

- The pattern: set a key only if it does not exist, with an expiry, to a random value unique to
  this attempt; release by deleting the key only if it still holds that value. The random value
  exists so that a holder that overran its expiry does not delete the next holder's lock.
  `[verified: read in source]` (W3) Releasing with a plain delete is the mistake the page warns
  against. `[verified: read in source]` (W3)
- What it promises: on one always-available instance, the page calls this safe; it also says this
  is a single point of failure and that adding a replica with failover breaks exclusion because
  replication is asynchronous. `[verified: read in source]` (W3)
- The exclusion it gives is limited to a window: the page says the guarantee lasts only for the
  validity time from the moment of acquisition. `[verified: read in source]` (W3)
- It has no number that grows, so by itself it cannot fence. `[derived]` from W1 (which makes this
  point about the multi-server algorithm) and W3 (random value only).

**(c) Several independent cache servers (the Redlock algorithm).** See 2.5 for the argument. The
algorithm in W3: read the time; try to set the key on all N servers (five in the examples) with a
short per-server timeout; read the time again; the lock is held only if a majority said yes and
the elapsed time is less than the validity time; the remaining validity is the original minus the
elapsed time; on failure, unlock everywhere. `[verified: read in source]` (W3)

**(d) A consensus-backed store.**

- *Chubby.* A lock service built on a replicated, consensus-backed core, deliberately for
  coarse-grained locks: held for hours or days, typically to elect a primary, not taken and
  released per transaction. `[verified: read in source]` (W5) Locks are advisory: holding one does
  not stop another client touching the thing it names. `[verified: read in source]` (W5) Holders
  keep a session alive with periodic calls; if the client's own timeout runs out it treats its
  session as in doubt and waits a grace period before giving up. `[verified: read in source]` (W5)
- *ZooKeeper.* The documented lock recipe: each contender creates an ephemeral, sequentially
  numbered node under the lock's node; the lowest number holds the lock; each other contender
  watches only the node just below its own, so a release wakes one waiter, not all. The recipe
  claims that at any snapshot in time no two clients think they hold the same lock. `[verified:
  read in source]` (W21) Curator, the most used client library for these recipes, contradicts that
  claim for the pause case in its own note (W20). The recipe text does not mention pauses or
  session expiry in the part read. `[verified: read in source]` (W20, W21)
  - **Quote for checking** (W21): "at any snapshot in time no two clients think they hold the same
    lock."
- *etcd.* Leases with a time limit kept alive by the client, a lock API built on them, and
  transactions that can test a key's revision. After W6, the documentation says outright that the
  lock API cannot serve as mutual exclusion by itself and is called a lock for historical reasons;
  the real exclusion for etcd's own keys comes from checking revision and lease in the write, and
  the lease only reduces how many writes are rejected. `[verified: read in source]` (W7)
  - **Quote for checking** (W7): "the lock APIs cannot be used as mutual exclusion mechanism by
    themselves."
- *Consul.* Sessions bound to a node and its health checks, optionally with a time limit; a key
  can be acquired by a session with a check-and-set style write. The documentation states the
  trade plainly: default sessions release the lock when a failure detector thinks the holder is
  dead, which keeps the system moving and gives up some safety; a session with no health checks
  never releases without an operator, which is safe and can stall. `[verified: read in source]`
  (W9) The time limit is a lower bound: Consul will not expire the session early but may expire it
  late. `[verified: read in source]` (W9) The lock is advisory, and can be released by someone
  other than the session's creator, on purpose, so an operator can step in. `[verified: read in
  source]` (W9, W10)
- *Hazelcast.* The current lock lives in a consensus-backed subsystem and returns a fencing token.
  The documentation warns that this subsystem runs by default in an "unsafe mode" with weaker
  guarantees until configured otherwise. `[verified: read in source]` (W23) The page opens by
  saying the guarded section is guaranteed to run on one thread in the whole cluster, and two
  paragraphs later says no lock service can guarantee exclusion in an asynchronous network.
  `[verified: read in source]` (W23) Both sentences are on the page; the second is the one the
  rest of the evidence supports.
- *What all four share.* The store's agreement protocol makes sure the store itself gives the lock
  to one session at a time. It cannot make sure the session's owner is still alive, awake and
  connected. `[derived]` from W5, W6, W7, W9, W20, W23.
- *Why use a lock service instead of running consensus in the application.* Chubby's paper argues
  that a lock service lets a client system make progress safely with fewer than a majority of its
  own members up, since the lock service supplies the electorate; and that developers find a lock
  interface familiar. `[verified: read in source]` (W5 section 2.1) W19 advises the reverse
  caution: locks are a low-level primitive to use with care, and most applications should use a
  higher-level system that provides distributed transactions. `[verified: read in source]` (W19)

### 2.5 The published argument over Redlock, from both sides

Stated from each author's own post. The fact checker should re-read both; this is the part of the
page most likely to be accused of unfairness.

**What Kleppmann argues (W1).**

1. Any lease-based lock, from any service, is unsafe for correctness unless the resource checks a
   fencing token, because of pauses and delays (2.2). Redlock produces no number that grows, only a
   random value, and he does not see how it could without something like consensus.
2. Separately, Redlock's safety depends on timing: that servers hold keys for about the right
   time, that network delay is small against the expiry, and that pauses are much shorter than the
   expiry. He gives two scenarios: a server clock jumping forward, and a client pausing while the
   servers' replies are in flight so that it reads them after the keys have expired.
3. Conclusion: for efficiency, five servers are needless cost and one server will do; for
   correctness, it is not safe enough. Use a consensus system, and fence. `[verified: read in
   source]` (W1)
   - **Quote for checking** (W1): "it is unnecessarily heavyweight and expensive for
     efficiency-optimization locks, but it is not sufficiently safe".

**What Sanfilippo replies (W2).**

1. On tokens: if the resource can reject stale writes, you hardly needed a strong lock; locks
   matter most where there is no other control over the resource. A store that accepts a write only
   when its token is the greatest seen is already a linearisable store, and could itself issue the
   numbers. A unique random value can do the same job through check-and-set: write the value to
   the resource first, then complete the change only if it is still there. And many locked actions
   are not writes to a transactional store at all.
2. On timing: the algorithm does not need clocks to agree on the time, only to run at roughly the
   same rate, which he considers a realistic assumption. Clock jumps come from administrators or
   from a time daemon stepping the clock, both avoidable. He agrees Redis should move to the
   monotonic clock interface and says he will do it.
3. On the pause scenario: the client reads the time before and after acquiring and discards the
   lock if too much time has passed, so a pause during acquisition is caught. A pause after that
   second reading is not caught, and he says that case is common to every lock with automatic
   release.
4. Disk sync is optional: delaying a crashed server's restart by more than the longest expiry
   gives the same protection, and lets the system handle very high lock rates.
5. Conclusion: he accepts the point about the monotonic clock and rejects the conclusion that
   Redlock should not be used where exclusion is needed. He asks for further expert review and a
   Jepsen test. `[verified: read in source]` (W2)
   - **Quote for checking** (W2): "I think Martin has a point about the monotonic API".

**Where they agree.** A lock must expire. A holder that overruns its expiry is a problem for every
lock with automatic release, not only this one. Wall-clock expiry is a weakness. `[verified: read
in source]` (W1, W2)

**Where they differ.** Whether bounded clock rate and bounded pauses are a fair assumption in
production; whether a lock that needs the resource's co-operation is still worth calling a lock;
whether a random value with check-and-set on the resource is as good as an ordered number.
`[derived]` from W1 and W2.

**Two things the notes can add without taking a side.**

- Sanfilippo's check-and-set proposal also needs the resource to compare a value on every write.
  Both positions therefore end with the resource doing a conditional write. `[derived]` from W1
  and W2. That is the alternative in 2.6.
- The pause "after step 3" that W2 concedes is the same pause W1's first argument is about.
  `[derived]`

**What happened afterwards, as far as was read.** Kleppmann's update note says he stands by his
conclusions. `[verified: read in source]` (W1) The Redis documentation still presents the
algorithm, still says it believes it safer than the single-instance approach, and now carries a
"Disclaimer about consistency" telling readers concerned with correctness to implement fencing
tokens, not to assume a lock is retained for as long as its holder is alive, and to note the
wall-clock expiry. It links both posts. `[verified: read in source]` (W3) Whether the monotonic
clock change was ever made was not checked; W3's present-tense warning suggests the expiry
mechanism still uses wall-clock time. `[derived]` No Jepsen analysis of Redlock was found or
looked for beyond the analyses index used in earlier steps.

- **Quote for checking** (W3): "You should implement fencing tokens."

**A wrinkle inside the vendor's own pages.** The `SET` command page still describes the
single-instance lock pattern as discouraged in favour of Redlock, which it says gives better
guarantees and tolerates faults. `[verified: read in source]` (W4) The dedicated page describes
the single-instance method as a viable solution where an occasional race is acceptable.
`[verified: read in source]` (W3) The two pages do not say quite the same thing.

### 2.6 Leader election is a lock

- W15 defines leader election as giving one process special powers, and says leases in a database
  are how Amazon most often does it. `[verified: read in source]` (W15) W19 calls the single-leader
  pattern a way of ensuring mutual exclusion at a coarse level. `[verified: read in source]` (W19)
  Chubby's usage figures show its locks being used mainly for exactly this: few clients hold locks,
  consistent with electing primaries and dividing data among replicas. `[verified: read in
  source]` (W5 section 4.1)
- **No election can promise exactly one leader.** W15 says it is not possible to guarantee exactly
  one; there is mostly one, and during failures there may be none or two. `[verified: read in
  source]` (W15) The Kubernetes election library says in its first comment that it does not
  guarantee only one client is acting as leader. `[verified: read in source]` (W14) The Kubernetes
  concept page says leases are used to ensure only one instance of a component runs at a time.
  `[verified: read in source]` (W13) The library comment is the more careful statement.
  - **Quote for checking** (W14): "does not guarantee that only one client is acting as a leader
    (a.k.a. fencing)."
  - **Quote for checking** (W15): "there can be either zero leaders or two leaders during
    failures."
- **What Amazon says it does about that.** Decide by asking what two leaders would do. Idempotent
  work tolerates two leaders. Where at most one is required, the old leader must be deposed before
  the new one is elected, which the article calls harder than it seems; and systems that use
  election for fault tolerance keep correctness by a separate mechanism, for instance having the
  underlying database stop two lease-holders from interfering. `[verified: read in source]` (W15)
- **Its practical rules for a lease holder.** Check the remaining lease time often, and especially
  before any operation with side effects beyond the leader itself; assume slow networks, timeouts,
  retries and pauses will eat the lease sooner than the code expects; do not renew the lease in a
  background thread, because the lease then stays alive when the working thread has died, and the
  work continues when the renewing thread has died; keep a log of who led when. `[verified: read in
  source]` (W15) Note that W16's sample configuration turns a background renewal thread on;
  the two Amazon sources differ on this. `[verified: read in source]` (W15, W16)
- **The costs of having a leader at all**, per W15: one point of failure, one point of scaling
  (growing beyond one leader means re-architecture), one point of trust with a large blast radius,
  and awkward partial deployments. It suggests shrinking the leader's scope by sharding, so each
  item has one leader and the system has many. `[verified: read in source]` (W15)
- **Losing the lease: exit or wait.** Kubernetes control-plane components have traditionally
  exited when they failed to renew. A newer optional mode keeps the controller manager running, has
  it stop writing, and lets it resume if renewal succeeds or exit if another instance takes the
  lease. `[verified: read in source]` (W13)

### 2.7 Alternatives that avoid the lock

- **A conditional write (compare-and-set).** Write only if the item is still as you read it, or
  only if it does not exist. DynamoDB documents both forms, and notes that a conditional write
  whose condition is on the attribute being changed can be retried safely after a lost reply.
  `[verified: read in source]` (W17) S3 documents headers that make a write succeed only if no
  object has that key, or only if the object's tag still matches. `[verified: read in source]`
  (W18) etcd and Consul expose the same thing (transactions testing a revision; check-and-set).
  `[verified: read in source]` (W7, W9) This is the fencing check moved into the write itself, and
  it is what both sides of 2.5 end up asking the resource to do. `[derived]`
- **Let the resource guarantee safety without any lock.** W6's recommendation: a shared resource
  guarded by a lock should be safe with the lock removed. `[verified: read in source]` (W6) W25
  suggests the test question: would the system be safe if the lock were omitted? `[verified: read
  in source]` (W25)
- **Make the operation idempotent.** Then two holders cost only duplicate work. W15 lists
  idempotent interfaces and optimistic locking among the patterns that make a single leader
  unnecessary, and W27 relies on idempotent checkpoints to make an aggressive lease safe.
  `[verified: read in source]` (W15, W27) Depth is in `research/idempotency/`.
- **A unique constraint.** No source read this session treats a unique index as a lock
  replacement in so many words. The DynamoDB and S3 "create only if absent" forms are the nearest
  documented equivalents (W17, W18). For a relational unique constraint used this way, see
  `research/idempotency/` (the deduplication-key material). `[unverified: memory]` for the claim
  as a general pattern.
- **One consumer per queue partition.** Not sourced this session: the Kafka documentation did not
  serve text (X6). `research/queues-and-logs/` holds what earlier steps verified about partition
  ownership. A queue-like table read with `SKIP LOCKED` is the in-database version (W11, W27).
- **A higher-level system.** W15 points to a workflow service for data processing and workflows;
  W19 points to distributed transactions; T1's slides list externalised state, dynamic sharding
  and fine-grained locking as alternatives to leader election. `[verified: read in source]` (W15,
  W19); T1 is `slides read`.

### 2.8 Costs

- **Every acquisition is a write that must be agreed.** In Chubby, lock operations are writes and
  carry the cost of a log update (numbers in section 3). `[verified: read in source]` (W5) etcd's
  floor is a network round trip between members plus a disk sync. `[verified: read in source]`
  (W26)
- **Fine-grained locking multiplies the load and the exposure.** Chubby's paper: with coarse locks
  the acquisition rate is only weakly tied to the clients' transaction rate, and a short lock
  service outage delays few clients; with fine-grained locks even brief unavailability stalls many
  clients, and the load on the lock service grows with the clients' combined transaction rate.
  `[verified: read in source]` (W5 section 2.1) Years in, the authors had still not needed to build
  a fine-grained lock server, because developers who optimised found coarse locking enough.
  `[verified: read in source]` (W5 section 4.6)
- **The lock service becomes something everything depends on.** Chubby's authors found developers
  treated it as always available; one system of hundreds of machines started recovery taking tens
  of minutes whenever Chubby elected a new master; and many applications chose to crash on a
  fail-over notification. `[verified: read in source]` (W5 section 4.6) Their response was to
  review how teams planned to use it, supply libraries that hide short outages, and use each
  outage review to reduce applications' sensitivity. `[verified: read in source]` (W5)
- **Waiting time after a holder dies.** Nobody can take over until the lease or session has
  expired, plus any lock-delay. A shorter limit recovers faster and produces more false expiries;
  W27 states the trade directly for a 30-second lease. `[verified: read in source]` (W27, W9, W14)
- **Short limits are measurably worse for exclusion.** W6's one-to-three-second leases failed
  fastest. `[verified: read in source]` (W6) Curator calls very low session timeouts risky.
  `[verified: read in source]` (W20)
- **Five servers for the multi-server cache algorithm**, with either a disk sync on every
  operation or a restart delay longer than the longest expiry, during which a majority crash makes
  every lock unavailable. `[verified: read in source]` (W3)
- **Extra work in the resource.** Fencing needs every protected service to store and compare a
  token. `[verified: read in source]` (W24) Chubby's authors note that adding sequence numbers to
  all the interactions of an existing system is costly, which is why they offered lock-delay as
  well. `[verified: read in source]` (W5)

### 2.9 Failure modes and defences, in one place

| What goes wrong | Mechanism | Defence the sources give | Rows |
|---|---|---|---|
| Two holders after a pause | Lease expires under a stopped holder | Fencing token checked by the resource; longer limits reduce frequency only | W1, W20, W23 |
| Stale write arrives late | Network delays the old holder's request | Fencing token; lock-delay where the resource cannot check | W1, W5, W6, W9 |
| Check-then-act | Holder checks "do I hold it?", then acts later | Put the check in the write (conditional write); do not trust a prior check | W1, W24, I2 |
| Lock lost on failover of the lock store | Asynchronous replica promoted without the key | A store that agrees before answering; or accept it for efficiency locks | W3 |
| Clock step expires a key early | Expiry judged by wall-clock time | Measure durations with a monotonic clock; do not step clocks | W1, W2, W3, W15 |
| Wrong holder releases | Overrun holder deletes the next holder's key | Release only if the stored value is yours | W3 |
| Lock never released | Holder crashes with no expiry; or a release bug | Expiry; sessions tied to liveness; operator can force release | W2, W9, W12, I3 |
| Renewal thread outlives the worker | Background heartbeat keeps a dead worker's lease alive | Renew from the working path | W15 |
| Lock service outage stalls everyone | Fine-grained use; clients that cannot ride out a fail-over | Coarse locks; grace periods; plan for short outages | W5, I2 |
| Both nodes shoot each other | Timeout-driven "kill the other node" over a failing network | Elect through a quorum; write gate at the shared store | W19, W22, I1 |

---

## 3. Numbers

Only numbers read in a source this session. Each carries its conditions.

| Number | Conditions | Source |
|---|---|---|
| About 18% of acknowledged updates lost | etcd 3.4.3, five-node cluster; an etcd lock guarding updates to an in-memory set; each update read the set and wrote it back about one second later; two-second lease limit; five concurrent processes; a process pause injected every five seconds. The report's word is "reliably induce". | W6, 30 Jan 2020 |
| Lease limits of 1, 2 and 3 seconds failed to give exclusion "after only a few minutes" | Same test suite, healthy clusters with no injected faults; pauses and partitions made it faster. No rate is given. | W6 |
| Session lease extension 12 s by default; client grace period 45 s by default | Chubby as described in 2006; an overloaded master may use longer extensions. | W5 section 2.8 |
| Lock-delay up to 1 minute | Chubby, 2006: the bound a client may request. | W5 section 2.4 |
| 61 outages in 700 cell-days; 52 under 30 s; most 15 s or less | Chubby, a sample of cells over a few weeks; a cell counted as up if it had a master willing to serve; maintenance shutdowns of a whole data centre excluded. The other nine: network maintenance 4, suspected connectivity 2, software 2, overload 1. | W5 section 4.1 |
| Data lost on 6 occasions in a few dozen cell-years | Chubby; 4 from database software errors, 2 from operator error. | W5 section 4.1 |
| Writes, which include lock operations, delayed a further 5 to 10 ms by the log update; reads under 1 ms in a local cell, 250 ms between antipodes | Chubby, measured at the client; writes could take tens of seconds if a recently failed client had cached the file. | W5 section 4.1 |
| Overload typically above 90,000 active sessions; lock acquisition 31 parts per million of calls; session keep-alives 93% | Chubby: one cell's snapshot over ten minutes at 1,000 to 2,000 calls a second; the paper says the numbers are typical. Read from a table extracted as text: re-check. | W5 section 4.1 |
| Fail-over duration 14 s; 22,000 direct clients; about 1,000 exclusive locks held | Same snapshot table. Column alignment was lost in extraction; the pairing of labels and values is my reading and must be re-checked against the PDF. | W5 section 4.1 |
| Lock-delay 0 to 60 s, default 15 s | Consul sessions, current documentation. | W9 |
| Lease duration 15 s, renew deadline 10 s, retry period 2 s | Defaults the comments attribute to "core clients" of the Kubernetes election library; `master` branch. | W14 |
| Lease 60 s with renew deadline 30 s tolerates one node's clock running twice as fast as another's | The library comment's own example of the ratio rule. | W14 |
| Default session timeout 60 s | Curator. The note's failing example uses 3 s with a 10 s pause. | W20 |
| Advisory lock ceiling "tens to hundreds of thousands" | PostgreSQL, depending on two configuration settings; a shared memory pool. | W11 |
| Lock name limit 64 characters | MySQL 8.4 `GET_LOCK()`. | W12 |
| Five servers, three needed; per-server timeout of roughly 5 to 50 ms against a 10 s validity | The Redlock page's own example values. | W3 |
| Example lock expiry 30,000 ms | The single-instance example command. An example, not a recommendation. | W3 |
| 583 writes a second at 1.6 ms average (one client); 44,341 a second at 22 ms average (1,000 clients, leader only) | etcd 3.2.0, three members with 8 virtual CPUs, 16 GB and SSD each on a public cloud, 8-byte keys and 256-byte values. Plain key writes, not lock acquisitions; a lock acquisition is at least one such write plus a lease. | W26 |
| Under 1 ms per request under light load; more than 30,000 requests a second under heavy load | etcd's general statement for a three-member cluster on common cloud machines. | W26 |
| Disk sync about 10 ms on a spinning disk, often under 1 ms on SSD; round trip about 50 ms within the United States, up to 400 ms between continents | etcd documentation's typical values. | W26 |
| Lease of 10 s with a 3 s heartbeat | The DynamoDB lock client's sample. A waiter concludes the holder is dead after seeing an unchanged version across a full lease period. | W16 |
| Lease of 30 s | The work-queue example in W27. | W27 |

Claims that look like numbers but are not measurements:

- W2 says the restart-delay option makes it "possible to process hundreds of thousands locks per
  second with a few Redis instances". No test, hardware or date is given. It is the author's
  claim, not a benchmark, and must not be presented as one.
- W1's "5 cents more" and "several minutes" pauses are illustrations; the second cites a source
  not opened.
- W1 says a network delay of about 90 seconds occurred in an incident at GitHub. The first-party
  report (I1 in the talks file) says traffic between access switches was blocked for roughly a
  minute and a half; the two agree.

Derived arithmetic (`[derived]`):

- W5: 61 outages in 700 cell-days is about one outage per 11.5 cell-days (700 / 61 ≈ 11.5). Nine
  of 61 (about 15%) lasted 30 seconds or more.
- W5: 31 parts per million of 1,000 to 2,000 calls a second is roughly 0.03 to 0.06 lock
  acquisitions a second for the whole cell, about two to four a minute. This is what "coarse"
  looked like in practice. It depends on the table reading flagged above.
- W9: with Consul's default lock-delay, a lock lost through session invalidation cannot be retaken
  for 15 seconds on top of however long the failure took to detect.
- W14: with the stated defaults, a standby waits a full 15 seconds without seeing a renewal before
  trying to take over; a leader that cannot renew gives up after 10 seconds. The 5-second gap is
  the margin for the old leader to stop first. The comment says the ratio of the two (1.5 here) is
  roughly the tolerated ratio of clock rates.

---

## 4. Disagreements and open questions

**Disagreements between sources.**

1. **Redlock: safe for correctness or not.** W1 says no; W2 says yes, given clocks that run at
   about the same rate; W3 (the vendor's current page) presents the algorithm and tells
   correctness-minded readers to fence anyway. Stated in 2.5.
2. **Is a fencing token realistic.** W1, W6, W23, W24 and W7 treat it as the fix. W2 argues that a
   resource able to check tokens makes the strong lock nearly redundant, and that many locked
   actions (calling an external interface, moving something physical) have nowhere to check a
   number. W5 half-agrees with W2 on practicality: sequence numbers are costly to add to existing
   systems, hence lock-delay. Neither side shows a way to fence an action on a system that will
   not check anything. That gap is real and the page should say so.
3. **"No two clients think they hold the same lock" (W21) against the client library's own note
   (W20).** The recipe's sentence is true of what the store has granted, not of what paused
   clients believe.
4. **"Guaranteed to be executed by only one thread in the entire cluster" (W23, first paragraph)
   against "no lock service can guarantee mutual exclusion" (W23, third paragraph).** Same page.
5. **"Ensure only one instance of a component is running" (W13) against "does not guarantee that
   only one client is acting as a leader" (W14).** Same project.
6. **Background renewal.** W15 advises against renewing a lease from a background thread; W16's
   sample for Amazon's own lock client enables one.
7. **Single cache server lock.** W4 calls the pattern discouraged in favour of Redlock; W3 calls it
   viable where an occasional race is acceptable; W1 recommends it for the efficiency case.
8. **Use a lock service, or something higher.** W5 argues for a lock service as the practical way
   to bring agreement to ordinary developers. W19, from the same company ten years later, says
   most applications should use a higher-level system. W15 says Amazon considers other options
   before leader election. T1's slides end on the same note.
9. **Does a quorum-backed lock give exclusion.** T2 (a practitioner talk, 2019) describes
   consensus as close to a required property for locking and praises etcd's locks. W6 (2020)
   found those locks held twice in healthy clusters. They are not in conflict once the two
   questions are separated: the store grants to one session; the session's owner may be gone.

**Could not verify.**

- Whether Redis's expiry now uses a monotonic clock in any release. W3's warning is in the present
  tense; no release note was read.
- Whether the etcd lease re-check found by W6 was fixed in a release, and which. W6 says a patch
  existed.
- Whether any independent test of Redlock exists. None was read.
- ZooKeeper's transaction identifier as a fencing token: W1 says so, citing a book not opened (X3).
- The HBase pause incident W1 mentions: its sources were not opened (X7).
- Kafka's epoch-based fencing and partition ownership: not read this session (X6).
- The surname of W15's author: the extracted page shows a first name only.
- The Chubby table values flagged in section 3.
- A relational unique constraint as a lock replacement: no source read this session says it.
- What a session-level database lock allows a disconnected-but-running holder to do elsewhere: no
  source addresses it; the statement in 2.4(a) is derived.

**Not found.**

- A measured comparison of lock acquisition latency across a database lock, a cache-server lock
  and a consensus-backed lock under the same conditions. The only measured lock-specific numbers
  are Chubby's (2006) and W6's failure rate.
- A first-party account of the multi-server cache algorithm failing in production.

---

## 5. Further reading picks

1. **Kleppmann, "How to do distributed locking" (W1).** About 4,000 words. The efficiency against
   correctness split and the fencing argument, with the clearest two-client walk-through.
2. **Sanfilippo, "Is Redlock safe?" (W2).** About 3,000 words. Read straight after W1; the
   strongest statement of the practical objection to fencing.
3. **Burrows, the Chubby paper (W5), sections 2.1, 2.4 and 4.6.** About six pages of the sixteen.
   Why a lock service, why coarse locks, sequencers, and what developers did wrong with it.
4. **Jepsen on etcd 3.4.3, section 3.2 (W6).** A few screens. The only measured account found of a
   consensus-backed lock being held twice, and the plainest recommendation.
5. **"Leader election in distributed systems", Amazon Builders' Library (W15).** About 2,000 words.
   Short, practical, and honest that two leaders will sometimes exist.
6. **Consul, "Sessions and distributed locks overview" (W9).** One page. The best vendor page for
   seeing the safety against liveness trade written as configuration choices.
