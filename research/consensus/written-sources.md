# Research notes: "When do you need consensus, and what do you use for it?" (written sources)

Researcher pass over written sources for step 37 of the path (slug `consensus`, a decision page):
official documentation, papers, independent test reports and one free official book chapter.
Talks and first-party incident reports are in the companion file `talks-and-incidents.md`; its IDs
(T-rows, I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Three web searches were used only
to find talk and incident candidates; nothing is cited from a search digest. Where only part of a
document was read the level is `partial read` and the row says which part. Several long
documentation pages were read by searching the extracted text for terms and reading the matching
paragraphs; those rows say "passages found by search". Figures, charts and diagrams did not
survive text extraction and nothing that lives only in a picture is cited (this matters for the
Physalia paper's availability and latency figures and for every architecture diagram).

**Robots files.** The robots file of every host was read before fetching from it, with one class
of exception recorded below.

- No robots file (the address answers not-found): `raw.githubusercontent.com`, `cwiki.apache.org`.
- A file with no rule against AI clients and no rule against the paths used: `etcd.io` (one line,
  no rules), `zookeeper.apache.org`, `developer.hashicorp.com`, `kubernetes.io`, `jepsen.io`
  (disallows one folder, not requested), `sre.google`, `www.usenix.org` (asks for a crawl delay of
  10 seconds; one file fetched), `cse.buffalo.edu`, `patroni.readthedocs.io`, `cloud.google.com`,
  `www.mongodb.com` (disallows some documentation sub-folders, none requested), `stripe.com`,
  `www.elastic.co`, `www.infoq.com`.
- A file that names AI clients and allows them, or carries a content signal saying yes to search,
  AI input and AI training: `clickhouse.com`, `www.cockroachlabs.com` (names AI clients with
  `Allow: /` and disallows only administrative, tag and search folders, none requested),
  `docs.cockroachlabs.com`, `fly.io`, `www.pagerduty.com`.
- `github.com`: the file names AI clients in a block that disallows many folders. Under the
  project's ruling that refuses those folders only. Nothing was fetched from `github.com` itself;
  two README files were read from `raw.githubusercontent.com`, which has no robots file.
- **Redirects followed before the serving host's robots file was read.** Four requests were
  redirected to another host by the command-line client: `patroni.readthedocs.io` to
  `patroni.github.io`, `www.usenix.org` to `files.usenix.org`, `www.cockroachlabs.com/docs` to
  `docs.cockroachlabs.com`, and `cloud.google.com` to `docs.cloud.google.com`. The robots file of
  each serving host was read immediately afterwards and before any of the text was read: the
  first two have none (not-found), the third allows everything with a yes to AI training, the
  fourth has no rule against AI clients or the path. No refusal, so the text was kept. This is
  the wrong order and is recorded as such.
- **Refused or not served.** `www.hashicorp.com` answered the robots request with a bot
  checkpoint (status 429): nothing was fetched from it (X1). Hosts not requested because earlier
  steps recorded their refusal: `aphyr.com`, `medium.com`, `queue.acm.org`, `netflixtechblog.com`.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <file>]`: verified by the researcher of an earlier page and recorded in that
  page's research folder; not re-opened by me. The fact checker should treat it as that folder's
  claim.
- `[unverified: memory]`: from model memory, not checked.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact checker
can find the passage. They are **for checking, not for the page**.

Vocabulary: the sources say server, node, replica, member, voter, ensemble, cluster, quorum. These
notes say "member" and "group" and keep "quorum" where a source uses it; a quorum here is a
majority unless stated. "Coordination service" means ZooKeeper, etcd or Consul run as their own
small group beside the system that uses them.

**What this page must not repeat.** The building block `agreement` (step 20, published) already
teaches what consensus promises, why a majority, how Raft works, the impossibility result and the
size table for 1 to 9 members. Its research notes (`research/agreement/`) hold the verified
passages for all of that; rows reused from it are marked R. `distributed-locks` (35) owns locks,
leases and fencing; `ordering` (36) owns order; `how-consistent` (32) owns consistency levels and
the CAP discussion; `cross-service-transactions` (34) owns atomic commit across services;
`multi-region` (54) owns the choice of a second region. This file adds the decision: when the
need is real, what to use, and what it costs to run.

**A numbering note for the orchestrator.** The brief calls consistency levels "38, published".
In `content/topic-map.json` as read today the consistency page is `how-consistent`, step 32
(published), and step 38 is `sync-or-async`. There is no separate CAP step in the map: CAP is
treated inside step 32 (its research rows S3 to S5), and `multi-region` is step 54.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W34 (thirty-four), six of them at `full text read` (W1, W2, W3, W5, W6, W27). The gate of three is
met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | etcd documentation, "System limits" | etcd project | docs for v3.6; footer "Last modified April 20, 2023" | https://etcd.io/docs/v3.6/dev-guide/limit/ | 1 | `full text read` | The whole page (two short sections). |
| W2 | etcd documentation, "Runtime reconfiguration" | etcd project | docs for v3.6 | https://etcd.io/docs/v3.6/op-guide/runtime-configuration/ | 1 | `full text read` | The whole page, including the error cases and the strict reconfiguration check. Example commands carry sample addresses, not reproduced here. |
| W3 | etcd documentation, "Design of runtime reconfiguration" | etcd project | docs for v3.6; footer "Last modified February 28, 2022" | https://etcd.io/docs/v3.6/op-guide/runtime-reconf-design/ | 1 | `full text read` | The whole page. |
| W4 | etcd documentation, "Disaster recovery" | etcd project | docs for v3.6; footer "Last modified April 3, 2026" | https://etcd.io/docs/v3.6/op-guide/recovery/ | 1 | `partial read` | All the prose; the command listings were filtered out and not read. |
| W5 | etcd documentation, "Performance" | etcd project | docs for v3.6; footer "Last modified April 17, 2023"; the benchmark is of etcd 3.2.0 | https://etcd.io/docs/v3.6/op-guide/performance/ | 1 | `full text read` | The whole page, with both benchmark tables read as text. (`distributed-locks` read part of it as its W26.) |
| W6 | etcd documentation, "Hardware recommendations" | etcd project | docs for v3.6; footer "Last modified December 5, 2024" | https://etcd.io/docs/v3.6/op-guide/hardware/ | 1 | `full text read` | The whole page, including the four example sizes. (`agreement` read only the disk section, as part of its W11.) |
| W7 | etcd documentation, "etcd learner design" | Gyuho Lee, Joe Betz (etcd project) | docs for v3.6 | https://etcd.io/docs/v3.6/learning/design-learner/ | 1 | `partial read` | "Background" in full (the three numbered challenges and their sub-cases), "Raft Learner" and the first three paragraphs of "Features in v3.4". The rest (further features, future work) was not read. The page's eleven figures were not seen. |
| W8 | etcd documentation, "etcd versus other key-value stores" | etcd project | docs for v3.6; footer "Last modified July 10, 2026" | https://etcd.io/docs/v3.6/learning/why/ | 1 | `partial read` | Passages found by search: the opening description, four rows of the comparison table, the ZooKeeper, Consul and NewSQL paragraphs, "Using etcd for metadata", "Using etcd for distributed coordination", and the notes on locks and leases. The use-case list was not read. (`distributed-locks` read the lock notes as its W7.) |
| W9 | etcd documentation, "Maintenance" | etcd project | docs for v3.6 | https://etcd.io/docs/v3.6/op-guide/maintenance/ | 1 | `partial read` | The opening paragraph and passages found by search on quota, alarm, compaction and defragmentation. |
| W10 | ZooKeeper Administrator's Guide | Apache ZooKeeper project | documentation for release 3.9.4 | https://zookeeper.apache.org/doc/r3.9.4/zookeeperAdmin.html | 1 | `partial read` | Read this session, beyond what `agreement` read (its W8): "Designing a ZooKeeper Deployment" in full (both assumptions, "Cross Machine Requirements", "Single Machine Requirements"), the entries for `jute.maxbuffer`, `snapCount` and `globalOutstandingLimit`, the start of "Maintenance", and "Things to Avoid" in full. The rest of this long page was not read. A newer 3.10.0 tree exists and was not opened. |
| W11 | ZooKeeper Observers guide | Apache ZooKeeper project | release 3.9.4 | https://zookeeper.apache.org/doc/r3.9.4/zookeeperObservers.html | 1 | `partial read` | The opening section only. |
| W12 | ZooKeeper Dynamic Reconfiguration | Apache ZooKeeper project | release 3.9.4 | https://zookeeper.apache.org/doc/r3.9.4/zookeeperReconfig.html | 1 | `partial read` | The overview paragraphs and passages found by search on majority, quorum, data loss and standalone mode. The step-by-step sections were not read. |
| W13 | ZooKeeper overview ("ZooKeeper: A Distributed Coordination Service for Distributed Applications") | Apache ZooKeeper project | release 3.9.4 | https://zookeeper.apache.org/doc/r3.9.4/zookeeperOver.html | 1 | `partial read` | Five sentences found by search: in-memory data, the read-to-write ratio, the size of stored items. |
| W14 | Consul tutorial, "Consul reference architecture" | HashiCorp | page as served 2026-12-25; says it applies to Consul 1.8 and above | https://developer.hashicorp.com/consul/tutorials/production-deploy/reference-architecture (redirects within the host to `.../production-vms/reference-architecture`) | 1 | `partial read` | "Recommended Architecture", "Hardware sizing for Consul servers", "Hardware sizing considerations", "Network latency and bandwidth", the first two paragraphs of "Scaling considerations", the read-replica and redundancy-zone paragraphs, and the glossary entries for availability zone and region. The port tables and Kubernetes network-policy sections were skimmed, not used. |
| W15 | Consul tutorial, "Disaster recovery for Consul clusters" | HashiCorp | page as served 2026-12-25; asks for Consul 1.18.1 or later | https://developer.hashicorp.com/consul/tutorials/operate-consul/recovery-outage | 1 | `partial read` | The introduction, the section naming the two kinds of outage, the paragraphs on keeping and on losing quorum, and the opening of the manual recovery section. The command walk-through was not read. |
| W16 | Consul documentation, "Server resource requirements reference" | HashiCorp | page as served 2026-12-25 | https://developer.hashicorp.com/consul/docs/reference/architecture/server | 1 | `partial read` | Introduction, hardware table, "Raft performance tuning defaults" with both timing tables, and the first three recommendations. The memory and connection-limit sections after that were not read. |
| W17 | Kubernetes documentation, "Operating etcd clusters for Kubernetes" | Kubernetes project | page as served 2026-12-25 | https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/ | 1 | `partial read` | The prerequisites list, "Resource requirements", the single-node and multi-node paragraphs, the opening of the backup section and "Scaling out etcd clusters". The command examples and restore steps were not read. |
| W18 | Kubernetes documentation, "Options for Highly Available Topology" and "Considerations for large clusters" | Kubernetes project | pages as served 2026-12-25 | https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/ha-topology/ ; https://kubernetes.io/docs/setup/best-practices/cluster-large/ | 1 | `partial read` | First page: both topology descriptions. Second: only the "etcd storage" paragraph. |
| W19 | Jepsen: etcd 3.4.3 | Kyle Kingsbury (Jepsen) | 30 January 2020 | https://jepsen.io/analyses/etcd-3.4.3 | 1 | `partial read` | Abstract, section 1 (background and the consistency documentation), section 2 (test design), 3.1, the opening of 3.2, and section 4 with 4.1 (discussion, recommendations). The body of 3.2 and 3.3 was not re-read (`distributed-locks` read it as its W6). |
| W20 | Jepsen: jetcd 0.8.2 | Kyle Kingsbury (Jepsen) | 8 August 2024 | https://jepsen.io/analyses/jetcd-0.8.2 | 1 | `partial read` | Abstract, background, test design, 3.1, 3.2 and the opening of 3.3. The discussion section was not read. |
| W21 | Jepsen: NATS 2.12.1 | Kyle Kingsbury (Jepsen) | 8 December 2025 | https://jepsen.io/analyses/nats-2.12.1 | 1 | `partial read` | Abstract, passages of 3.4 on the flush policy found by search, and section 4 with 4.1 (discussion). Sections 1, 2, 3.1 to 3.3 and 3.5 were not read. |
| W22 | Jepsen: Redis-Raft 1b3fbf6 | Kyle Kingsbury (Jepsen) | 23 June 2020 | https://jepsen.io/analyses/redis-raft-1b3fbf6 | 1 | `partial read` | Abstract and section 4 with 4.1 (discussion, future work). The individual findings were not read. |
| W23 | Site Reliability Engineering, chapter 23 "Managing Critical State: Distributed Consensus for Reliability" | Laura Nolan, ed. Tim Harvey (Google; O'Reilly) | 2016 book; free official copy | https://sre.google/sre-book/managing-critical-state/ | 1 | `partial read` | Read this session, beyond what `agreement` (its W13) and `distributed-locks` (its W19) read: the recommendation that opens the chapter, the CAP paragraphs, "Motivating the Use of Consensus" with all three case studies, and "Deploying Distributed Consensus-Based Systems" in full ("Number of Replicas", "Location of Replicas", "Capacity and Load Balancing", "Quorum composition"), then "Monitoring Distributed Consensus Systems". Figures not seen. Still not read: the Multi-Paxos message flow, read scaling, quorum leases, Fast Paxos. |
| W24 | Millions of Tiny Databases (NSDI '20) | Marc Brooker, Tao Chen, Fan Ping (Amazon Web Services) | February 2020 | https://www.usenix.org/system/files/nsdi20-paper-brooker.pdf (USENIX open access; served from the USENIX file host) | 1 | `partial read` | Abstract, the first page of the introduction, 1.1 (as far as the two-column text could be followed), 1.2, the opening of 2 and all of 2.1, the system-model paragraph, the opening of 3, 3.1, 3.4, 3.5, the opening of 4, and 5.1. Not read: 2.2 to 2.5, 3.2, 3.3, most of 4, 5.2, related work. No figure seen. |
| W25 | Consensus in the Cloud: Paxos Systems Demystified (technical report 2016-02; later at ICCCN 2016) | Ailidani Ailijiang, Aleksey Charapko, Murat Demirbas (University at Buffalo) | 2016 | https://cse.buffalo.edu/tech-reports/2016-02.pdf (the authors' department) | 1 | `partial read` | Abstract, introduction, 3.3 (the six criteria), all of section 4 (use patterns), 5.4 and the first paragraph of 6. Not read: section 2 (protocols), 3.1, 3.2, 5.1 to 5.3, the tables and the figure. |
| W26 | Patroni documentation: "DCS Failsafe Mode", "Introduction", "FAQ" | Patroni project | "latest" tree as served 2026-12-25 | https://patroni.readthedocs.io/en/latest/dcs_failsafe_mode.html ; .../README.html ; .../faq.html (all redirect to the project's own pages host) | 1 | `partial read` | Failsafe page: "The problem", "Reasons for the current implementation", "DCS Failsafe Mode" and the implementation list; its own F.A.Q. was not read. Introduction: the paragraph on cluster size and the line on requirements for the coordination store. FAQ: three answers found by search. |
| W27 | `etcd-io/raft` README | etcd project | `main` branch as served 2026-12-25 | https://raw.githubusercontent.com/etcd-io/raft/main/README.md | 1 | `full text read` | The whole file. The branch may be ahead of any release. |
| W28 | `hashicorp/raft` README | HashiCorp | `main` branch as served 2026-12-25 | https://raw.githubusercontent.com/hashicorp/raft/main/README.md | 1 | `partial read` | Passages found by search: storage back ends, the protocol summary and the paragraph on a two-member group. |
| W29 | Vault documentation, "Integrated storage" (internals) | HashiCorp | page as served 2026-12-25 | https://developer.hashicorp.com/vault/docs/internals/integrated-storage | 1 | `partial read` | Passages found by search: the performance sentence, the glossary entries, the "Quorum" section and the timing-multiplier paragraph. |
| W30 | ClickHouse documentation, "ClickHouse Keeper" | ClickHouse | page as served 2026-12-25 | https://clickhouse.com/docs/guides/sre/keeper/clickhouse-keeper (redirects within the host) | 1 | `partial read` | The opening description, the note on `force_sync`, and the first half of "Recovering after losing quorum". The settings table (most of the page) was not read. |
| W31 | CockroachDB documentation, "Replication Layer"; and the blog post "Scaling Raft" | Cockroach Labs; post by Ben Darnell | docs "stable" as served 2026-12-25; post dated 12 June 2015 | https://www.cockroachlabs.com/docs/stable/architecture/replication-layer (served from the documentation host) ; https://www.cockroachlabs.com/blog/scaling-raft/ | 1 | `partial read` (docs), `full text read` (post) | Docs: passages found by search on quorum, replication factor, Raft, non-voting replicas and the leaseholder. Post: the whole short text; its pictures not seen. |
| W32 | Spanner documentation, "Replication" | Google Cloud | "Last updated 2026-12-17 UTC" | https://cloud.google.com/spanner/docs/replication | 1 | `partial read` | Passages found by search on Paxos, voting, leaders, witness and read-only replicas. |
| W33 | MongoDB manual, "Replica Set Elections" and "Replica Set Deployment Architectures" | MongoDB | manual as served 2026-12-25 | https://www.mongodb.com/docs/manual/core/replica-set-elections/ ; https://www.mongodb.com/docs/manual/core/replica-set-architectures/ | 1 | `partial read` | Passages found by search: election triggers and timing, network partition behaviour, voting-member limits, odd numbers, arbiters, the definition of fault tolerance. |
| W34 | KIP-500: Replace ZooKeeper with a Self-Managed Metadata Quorum | Apache Kafka project (proposal by Colin McCabe) | page as served 2026-12-25 | https://cwiki.apache.org/confluence/display/KAFKA/KIP-500%3A+Replace+ZooKeeper+with+a+Self-Managed+Metadata+Quorum | 1 | `partial read` | The "Motivation" section in full. Architecture and migration sections not read. |
| R1 | Paxos Made Live: An Engineering Perspective | Chandra, Griesemer, Redstone (Google) | 2007 | as logged in `research/agreement/written-sources.md` (its W5) | 1 | reused: `partial read` by the `agreement` researcher | Not re-opened. Used for the first-party account of what building Paxos took. |
| R2 | The Chubby lock service (OSDI '06) | Mike Burrows (Google) | 2006 | as logged in `research/agreement/written-sources.md` (its W6) | 1 | reused: `partial read` | Not re-opened. Used for "a service, not a library" and the outage counts. |
| R3 | etcd documentation: FAQ, Tuning, Failure modes | etcd project | v3.6 | as logged in `research/agreement/written-sources.md` (its W9, W10, W11) | 1 | reused: `full text read` (FAQ, Tuning), `partial read` (Failure modes) | Not re-opened. Used for the size table, the seven-member advice, timeouts, disk thresholds, behaviour on leader and majority failure. |
| R4 | Consul documentation, "Consensus" | HashiCorp | as served 2026-12-24 | as logged in `research/agreement/written-sources.md` (its W12) | 1 | reused: `full text read` | Not re-opened. Used for "3 or 5 servers" and manual recovery after quorum loss. |
| R5 | The Raft paper (extended version) | Ongaro, Ousterhout | 2014 | as logged in `research/agreement/written-sources.md` (its W1) | 1 | reused: `partial read` | Not re-opened. |
| R6 | Consensus on Transaction Commit | Gray, Lamport | 2004 | as logged in `research/agreement/written-sources.md` (its W14) | 1 | reused: `partial read` | Not re-opened. Only for the boundary with atomic commit. |
| R7 | Spanner: Google's Globally-Distributed Database (OSDI '12) | Corbett and others | 2012 | as logged in `research/cross-service-transactions/written-sources.md` (its W3) | 1 | reused: `partial read` | Not re-opened. Only as a pointer for two-phase commit across Paxos groups. |
| X1 | HashiCorp's own site (blog posts and recorded talks on Raft and Consul) | HashiCorp | various | `www.hashicorp.com` | 1 | `could not access` | The robots request was answered with a bot checkpoint page (status 429). Nothing was requested after that. Supports no claim. HashiCorp's documentation host is a different host and permits (W14 to W16, W29). |
| X2 | Apache Kafka documentation (KRaft operation and sizing) | Apache Kafka project | current | https://kafka.apache.org/documentation/ | 1 | `could not access` | The address served a short shell page with no documentation text (about 1,600 characters after extraction), at two addresses. Not pursued. KIP-500 (W34) and a talk transcript (T1 in the talks file) carry the Kafka points. |
| X3 | Jepsen's older posts on ZooKeeper, etcd and Consul (2013 to 2014) | Kyle Kingsbury | 2013, 2014 | on `aphyr.com` | 1 | `could not access` | Not requested: an earlier step recorded that host's robots refusal. What W19 says about the 2014 etcd result is cited from W19. |
| X4 | Consensus: Bridging Theory and Practice (PhD dissertation) | Diego Ongaro | 2014 | named in W7 and W27 | 1 | `model memory` | Not opened. W7 and W27 cite its section on learners and its chapter on membership changes; those citations are theirs. Supports no claim. |
| X5 | Designing Data-Intensive Applications (chapter on consistency and consensus); Database Internals (part II); ZooKeeper: Distributed Process Coordination | Kleppmann; Petrov; Junqueira and Reed | 2017; 2019; 2013 | paid books | 2 | `model memory` | Nothing opened. Support no claim. |
| X6 | The Raft project's own list of implementations, and the report of a bug in single-member membership changes | Raft project; Diego Ongaro | 2015 | not fetched | 1 | `model memory` | Not opened. See "Could not source". |

---

## 2. Findings

### 2.1 What consensus is for on this page (one paragraph of recall, then the decision)

1. **The recall, all from the published block.** Consensus lets a group of machines decide one
   value, in practice one ordered log, so that no two members ever disagree about a decided
   entry, as long as a majority is up and can talk; without a majority it stops and does not
   answer wrongly. `[verified earlier: research/agreement/written-sources.md]` (its items 1, 8,
   45). The page should link there and not re-teach it.
2. **The problems that reduce to it.** The SRE chapter's list: choosing a leader, group
   membership, "all kinds of distributed locking and leasing", reliable queuing, and "any kind of
   critical shared state that must be viewed consistently across a group of processes" (W23,
   after case study 3). `[verified: read in source]` Ailijiang and others sort production uses
   into nine categories: server replication, log replication, synchronisation (locks), barrier
   orchestration, service discovery, group membership, leader election, metadata management and
   queues (W25, section 4 and 5.4). `[verified: read in source]` Atomic commit across
   participants is a related but different problem: it needs every participant, and can be made
   fault tolerant by running consensus underneath (R6). `[verified earlier:
   research/agreement/written-sources.md]`
3. **The plain recommendation of the SRE chapter.** Whenever a design shows leader election,
   critical shared state or distributed locking, use a consensus system that has been formally
   proven and thoroughly tested; informal approaches lead to outages and to data inconsistencies
   that are hard to repair (W23, opening). `[verified: read in source]`
   **Quote for checking:** "Informal approaches to solving this problem can lead to outages" (W23).

### 2.2 When the need is real: three worked failures from the SRE chapter

4. **Two file servers and a "shoot the other node" rule.** A pair of servers watch each other by
   heartbeat; on losing contact, each tells the other to shut down and takes over. On a slow or
   lossy network both time out: the result is both active for the same data, or both down. The
   chapter's diagnosis: this is leader election attempted with simple timeouts, and that "cannot
   be solved correctly by using heartbeats" (W23, case study 1). `[verified: read in source]`
5. **A failover that waits for a person.** A sharded database with one primary and one
   synchronous secondary per shard, and an outside checker that promotes the secondary. When the
   primary cannot tell whether its secondary is healthy it stops and pages a human. No data is
   lost, but availability suffers and people are the bottleneck exactly when a wider problem has
   them busy (W23, case study 2). `[verified: read in source]`
6. **Membership by gossip.** Nodes find each other by gossip and elect a leader; a partition
   lets each side elect its own and accept writes and deletions: two leaders and corrupted data.
   A consistent view of who is in the group is itself a consensus problem (W23, case study 3).
   `[verified: read in source]`
7. **The test these share.** In each case two machines can each act on a belief the other does
   not share (I am the leader; the other is dead; these are the members), and acting on both
   beliefs is harmful and cannot be merged afterwards. That is my summary of the three cases.
   `[derived]`

### 2.3 When it is not needed

8. **Six criteria for proper use of a coordination service** (W25, 3.3; the authors say breaking
   one calls for a closer look, not automatic disqualification): keep it out of the
   performance-critical path; keep writes to it infrequent; keep the data in it small; use it
   only if the application "should really require strong consistency"; do not spread it over a
   wide-area network; and check that its interface fits the job. `[verified: read in source]`
   **Quote for checking:** "Paxos system should not be in the performance critical path of the application" (W25).
9. **Work that tolerates disagreement for a while does not need it.** The same paper names
   adopting a consensus system where its consistency is not required as an error in itself: all
   writes are put in one order, which costs performance and "must be avoided unless it is
   necessary" (W25, 3.3, criterion 4). `[verified: read in source]` A first-party example is in
   the talks file (I4): Fly.io stopped putting load and health information through Consul because
   stale hints were good enough and consensus was slower than the events it described.
10. **Bulk data does not go through it; only the metadata about the data does.** The paper's
    account of two misuses: a graph system that pushed tens of gigabytes of aggregate values
    through ZooKeeper and had to bypass it; and queues built on ZooKeeper, which put the service
    on the path of every message. Its counter-examples are BookKeeper and Kafka, which (as of
    2016) used ZooKeeper only for the metadata of replication and replicated the data themselves
    (W25, section 4). `[verified: read in source]` The SRE chapter makes the same split from the
    other side: a leader-election service is lightly loaded and its speed barely matters if a
    consensus operation takes a fraction of the leader's lease (W23, "Location of Replicas").
    `[verified: read in source]`
11. **What one database already settles.** If every competing writer already talks to one
    database, a transaction, a unique constraint or a conditional write there decides the
    winner, and no separate consensus system is involved. `[verified earlier:
    research/distributed-locks/written-sources.md]` (its rows on PostgreSQL advisory locks and
    conditional writes); the consensus sources read here do not say this themselves. Whether
    that database stays available when its primary fails is then the question of 2.4 option A.
    `[derived]`
12. **A caution on "not needed".** etcd's comparison page: coordination primitives can in theory
    be built on any strongly consistent store, but the algorithms are subtle and it is easy to
    write a lock that appears to work (W8). `[verified: read in source]` So "avoid the need"
    means removing the requirement (accept staleness, make the work idempotent, give each item
    one owner), not re-implementing agreement informally. The second half is my reading.
    `[derived]`

### 2.4 The practical choice

**Option A: a database that already runs consensus inside.**

13. CockroachDB splits data into ranges, each replicated by its own Raft group; a change commits
    when a quorum of that range's replicas agree; three members is the minimum, and failures
    tolerated are (replication factor − 1)/2 (W31, docs). `[verified: read in source]` It builds
    on the etcd project's Raft library and did not write its own: "Implementing and testing a
    consensus algorithm is a daunting task" (W31, post, 2015). `[verified: read in source]`
14. Spanner replicates each split with Paxos; voting replicas vote on every write and a majority
    of voting replicas must agree to commit; read-only replicas do not vote, so their location
    "never contributes to write latency"; a witness replica votes but cannot lead or serve reads
    (W32). `[verified: read in source]`
15. MongoDB replica sets elect a primary by majority of voting members; a primary that can see
    only a minority steps down; without a primary the set takes no writes (W33).
    `[verified: read in source]`
16. etcd's own page says when to prefer such a database over etcd: more than a few gigabytes of
    data, or a need for full SQL; and when not to: these databases make poor coordination
    services because of latency from waiting on clocks and from coordinating across replication
    groups (W8). `[verified: read in source]` This is a vendor comparing itself with others.
17. What this option gives the team: the consensus is operated by whoever operates the database
    (the vendor, for a managed service), and the application sees transactions. What it does not
    remove: the group size, placement and majority rules of 2.5 still apply to that database.
    `[derived]`

**Option B: a coordination service beside the system.**

18. Why a service and not a library, in Chubby's argument: a client using a lock service can make
    progress safely with as little as one of its own members up, because the service supplies the
    voters; and it suits programs that were not written as replicated state machines (R2).
    `[verified earlier: research/agreement/written-sources.md]` (its item 59).
19. Patroni is a current example of the pattern: PostgreSQL nodes are "decoupled" from the
    members of the store, so a two-node database cluster is fine, while the store itself "has to
    run with 3 or 5 nodes"; one store can serve hundreds or thousands of database clusters (W26,
    introduction). Its FAQ states the trade: a separate store bloats the architecture and makes
    two primaries less likely (W26, FAQ). `[verified: read in source]`
20. What the three services say they are for. ZooKeeper: coordination data (status,
    configuration, location), items "in the byte to kilobyte range", kept in memory, fastest when
    reads outnumber writes about 10 to 1 (W13). etcd: metadata, for systems that "will never
    tolerate split-brain operation and are willing to sacrifice availability to achieve this
    end" (W8). Consul: its server group holds the catalogue of services, sessions, access rules
    and a key-value store on a Raft log (W14). `[verified: read in source]`
21. How etcd compares itself with the other two (a vendor's view, undated claims): it recommends
    itself over ZooKeeper for new applications; says Consul's key-value store, as of Consul 1.0,
    does not scale as well for millions of keys; and says to choose Consul, Kubernetes or
    SmartStack for end-to-end service discovery (W8). `[verified: read in source]` Do not repeat
    the Consul scaling remark as current fact: it names a version from 2017 `[unverified:
    memory]` for the year.
22. The cost the Kafka project gave for leaving this option: a second distributed system to
    learn, configure, secure and deploy; state held in two places that can disagree (the
    controller's memory and ZooKeeper), sometimes fixed only by restarting the controller (W34,
    Motivation). `[verified: read in source]`

**Option C: embed a library.**

23. The etcd project's Raft library "only implements the Raft algorithm; both network and disk
    IO are left to the user": the embedding program must write its own transport and its own
    durable storage, persist entries and state in a stated order before sending messages, apply
    committed entries, and drive a timer (W27). `[verified: read in source]` Its README lists
    etcd, Kubernetes, Docker Swarm, CockroachDB, TiDB/TiKV and Dgraph among users (W27).
    `[verified: read in source]`
    **Quote for checking:** "both network and disk IO are left to the user" (W27).
24. Systems that moved from option B to option C. Kafka: metadata "should be stored in Kafka
    itself" in a self-managed quorum (W34; and T1 in the talks file for why). ClickHouse Keeper:
    a ZooKeeper-compatible service built on a Raft implementation, shipped inside the ClickHouse
    server package (W30). Vault: an integrated Raft storage option whose page says performance
    is "bound by disk I/O and network latency" (W29). `[verified: read in source]`
25. Embedding a correct library does not make the product correct. Jepsen's test of an
    unreleased Raft module for Redis found twenty-one issues, among them stale reads, loss of
    committed updates and, in the first build, "total data loss on any failover"; all but one
    were fixed in later builds (W22). Jepsen's NATS test found committed writes lost because the
    default was to flush to disk every two minutes while acknowledging at once (W21). The
    official Java client for etcd silently re-sent transactions that may already have run,
    producing lost updates in a test where the only fault was a crashed process; the report says
    the issues had been open for two and a half years (W20). `[verified: read in source]`
    The lesson in my words: the hard parts are the edges around the algorithm (durability,
    retries, membership), which is also what R1 reports. `[derived]`

**Option D: remove the need.** See 2.3, and the talks file (I4).

**Never writing your own.**

26. Paxos Made Live: a page of pseudo-code became several thousand lines of C++; the failures
    met in production were mostly outside the algorithm (R1). `[verified earlier:
    research/agreement/written-sources.md]` (its item 48 and N17).
27. Physalia's authors (AWS) say they wrote in the spirit of that paper about "the details,
    choices and tradeoffs that are required to put a consensus system into production" (W24,
    1.2). They needed a simulation harness, the Jepsen tool and TLA+ specifications to gain
    confidence (W24, section 4; only its opening and the headings were read). After release, a
    deployment bug rolled a few nodes back to old code that silently skipped a condition it did
    not understand, and state diverged in the cells they belonged to; their first lesson is that
    being liberal in what you accept does not apply to replicated state machines (W24, 5.1).
    `[verified: read in source]`
28. The etcd project on its own membership commands: runtime reconfiguration is "one of the
    hardest and most error prone features in a distributed system" (W3). `[verified: read in
    source]`
29. The SRE chapter: use only algorithms proven correct and implementations "tested
    extensively"; ad hoc heartbeats and gossip "will always have reliability problems in
    practice" (W23). `[verified: read in source]`

### 2.5 What it costs in operation

**How many members, and why odd.**

30. The arithmetic and the 1-to-9 table are verified in the `agreement` notes (its items 13 to
    15 and N1): three survive one failure, five survive two, an even size adds a machine without
    adding a tolerated failure. `[verified earlier: research/agreement/written-sources.md]`
    ZooKeeper's guide restates it as N/2 failures for odd N and N/2 − 1 for even N, using integer
    division (W10). `[verified: read in source]`
31. **Three or five.** ZooKeeper: three is usually enough; five gives "maximum reliability during
    maintenance", because with three, taking one down for maintenance leaves no room for a
    failure (W10). The SRE chapter argues the same way to five (W23, "Number of Replicas").
    Kubernetes: a five-member etcd is "recommended in production", and "strongly recommended"
    as a static size "at any officially supported scale" (W17). Consul: five servers across
    three availability zones, which survives two members or one whole zone (W14). Patroni: 3 or
    5 (W26). MongoDB: three members is the standard production deployment, at most 7 voting
    members out of 50 (W33). `[verified: read in source]`
32. **A sixth member can lower availability.** With five, two of five (40%) may be down; with
    six, two of six (33%). And placing two members in one data centre means losing that site
    takes both spares (W23, "Capacity and Load Balancing"). `[verified: read in source]`
33. **More members slow writes; non-voting members do not.** ZooKeeper: "as we add more voting
    members, the write performance drops", hence observers, which receive the data and do not
    vote (W11). etcd: shrinking the group makes each write commit sooner, at the cost of
    resilience (W2). CockroachDB, Spanner, Consul Enterprise and etcd all have a non-voting kind
    of member for reads or for joining safely (W31, W32, W14, W2). `[verified: read in source]`
34. **Do not autoscale it.** Kubernetes: "A general rule is not to scale out or in etcd
    clusters. Do not configure any auto scaling groups for etcd clusters"; scaling out raises
    availability by trading away performance and adds no capacity (W17). `[verified: read in
    source]`
35. **Independent failures are an assumption to be earned.** ZooKeeper's guide names its two
    assumptions: only a minority fails, and machines work correctly, including clocks and
    storage that "perform consistently"; members sharing a switch or power circuit can fail
    together (W10). Physalia's paper is built on the observation that correlated failures, bad
    deployments and overload, not single machines, are what take such systems down, and that
    overload is special for consensus because every decision needs more than half the members:
    "overload can take out more than half of all nodes" (W24, 3.4 and 3.5). `[verified: read in
    source]`

**Latency per write.**

36. etcd states the floor: the minimum time for a request is the network round trip between
    members plus the time to force the data to disk (W5). `[verified: read in source]`
    **Quote for checking:** "plus the time fdatasync requires to commit the data to permanent storage" (W5).
    Its magnitudes: a round trip within a data centre of up to several hundred microseconds,
    about 50 ms within the United States, up to 400 ms between continents; a forced write of
    about 10 ms on a spinning disk and often under 1 ms on SSD (W5). Vendor's working figures,
    no method given. `[verified: read in source]`
37. Only a majority must answer, so the slowest minority does not set the pace, but the slowest
    member of the fastest majority does; when members differ a lot in speed, every failure
    forces a slow one into the quorum and the whole group slows (W23, "Number of Replicas").
    `[verified: read in source]`
38. **Distance.** Operations get slower as round-trip time between members grows; a group
    spanning North America and Europe always pays an Atlantic round trip from one side; a member
    placed between two regions becomes a linchpin whose loss changes latency sharply (the
    chapter's example: about 50% longer) (W23, "Location of Replicas", "Quorum composition").
    etcd: keep members in one data centre when possible; if another failure domain is needed,
    choose a near one (W6). Consul: one cluster "would not be spread across multiple regions due
    to network latency issues" (W14). Ailijiang and others: not over a wide-area network (W25).
    `[verified: read in source]` Spanner and CockroachDB do span regions, by using many small
    groups, non-voting replicas and leader placement (W31, W32); the price in commit latency is
    recorded in the `how-consistent` and `cross-service-transactions` notes, not re-read here.
39. **It may not be worth surviving a failure your clients do not survive.** If all clients sit
    in one failure domain, spreading the group wider buys nothing: the clients are down too
    (W23, "Location of Replicas"). `[verified: read in source]`

**Throughput and data size.**

40. etcd's published benchmark (three members, cloud machines of 8 virtual CPUs, 16 GB memory
    and SSD, etcd 3.2.0): one client writing to the leader, 583 writes a second at 1.6 ms
    average; 1,000 clients on 100 connections, about 44,000 writes a second at 22 ms average;
    linearizable reads about 141,600 a second at 5.5 ms against 185,800 at 2.2 ms for reads that
    may be stale (W5). The page also says "more than 30,000 requests per second under heavy
    load" and under a millisecond at light load (W5). `[verified: read in source]` The version
    is from 2017 `[unverified: memory]` for the year; keys of 8 bytes and values of 256 bytes.
41. etcd limits: a request of at most 1.5 MiB by default; storage quota 2 GiB by default, 8 GiB
    the suggested maximum, with a start-up warning above it (W1). When the quota is exceeded a
    cluster-wide alarm puts etcd into a limited maintenance mode; history must be compacted and
    space reclaimed by defragmenting one member at a time (W9). `[verified: read in source]`
42. ZooKeeper limits: one stored item is at most just under 1 MB by default (`jute.maxbuffer`,
    1,048,575 bytes), and the setting must match on all servers and clients (W10); the whole
    data tree is held in memory (W13). `[verified: read in source]` etcd's comparison table
    gives "maximum reliable database size" as several gigabytes for etcd, hundreds of megabytes
    (sometimes several gigabytes) for ZooKeeper, hundreds of megabytes for Consul, and terabytes
    and more for the SQL databases with consensus inside (W8). A vendor's table, no method.
    `[verified: read in source]`
43. Consul: recommended maximum of 5,000 client agents in one data centre, fewer under heavy
    reads or writes; servers "I/O bound for writes" because the log store syncs to disk on every
    append, and "CPU bound for reads" (W14, W16). `[verified: read in source]`
44. etcd's sizing examples run from a small cluster (under 100 clients, under 200 requests a
    second, at most 100 MB) to an extra-large one (over 1,500 clients, over 10,000 requests a
    second, over 1 GB), matched to Kubernetes clusters of 50 to 3,000 nodes (W6).
    `[verified: read in source]`

**Disk and forced writes.**

45. etcd: "Fast disks are the most critical factor"; a majority must write every request to
    disk; slow writes can make heartbeats time out and trigger an election; about 50 sequential
    writes a second is the floor and 500 the recommendation under heavy load; cloud providers
    publish concurrent figures that can be ten times the sequential ones (W6). ZooKeeper: the
    transaction log "must be on a dedicated device" (a partition is not enough), sharing it "can
    cause multi-second delays"; and never swap (W10). Consul: a sync on every log append; avoid
    burstable machine types (W14, W16). Kubernetes: run etcd on dedicated machines; any resource
    starvation can cause heartbeat timeouts and instability (W17). `[verified: read in source]`
46. Skipping the forced write trades the guarantee away. NATS acknowledged before flushing and
    lost acknowledged data under simulated power loss (W21); ClickHouse Keeper's page warns that
    with its sync setting off "a power failure affecting a majority of nodes" can lose
    acknowledged writes (W30). Jepsen notes most consensus systems' correctness "hinges" on each
    member's own durability (W22). `[verified: read in source]`

**Leader stability and timeouts.**

47. Consul ships with timing scaled by 5 (heartbeat and election timeouts of 5,000 ms, leader
    lease 2,500 ms), tuned for very small machines, and recommends a scale of 1 in production
    (1,000 ms, 1,000 ms, 500 ms); a short setting detects failure sooner but on slow networks or
    starved CPUs causes "constant leadership churn and associated unavailability" (W16).
    `[verified: read in source]` etcd's defaults and rules are in the `agreement` notes (its N6,
    N7). MongoDB: heartbeats every 2 seconds, a member unreachable after 10 seconds, and a new
    primary within a median of about 12 seconds with default settings, during which no writes
    are accepted (W33). `[verified: read in source]`
48. What to watch, per the SRE chapter: members up and healthy, members that lag, whether a
    leader exists, the count of leader changes (too many means the leader is flapping), whether
    the transaction number advances, and time spent on durable logging (W23, monitoring).
    `[verified: read in source]`

**Losing the majority, and getting it back.**

49. With no majority the group takes no writes; this is by design (`agreement` notes, item 45).
    Short of that, etcd recovers on its own from temporary failures such as reboots (W4).
    `[verified: read in source]`
50. **Permanent loss is a restore, not a repair.** etcd: a cluster that permanently loses more
    than (N − 1)/2 members "disastrously fails"; recovery is to build a *new* cluster from a
    snapshot or an old data directory. The project chose not to support force-removing dead
    members, because that bypasses the consensus commit and can leave two diverged clusters with
    one identity. It tells operators to prepare for this before going to production and to take
    snapshots regularly (W3, W4). `[verified: read in source]`
    **Quote for checking:** "we decided not to support this method since it bypasses the normal consensus committing phase, which is unsafe" (W3).
51. **A restore moves clients back in time.** After restoring, clients can see etcd's revision
    counter go backwards by hundreds or thousands, which breaks caches that follow changes
    (Kubernetes controllers are the named case); etcd offers a revision bump on restore for this
    (W4). `[verified: read in source]`
52. **Consul and ClickHouse Keeper do offer a forced recovery from one surviving member**, and
    both warn about it. Consul: a manual peers file; "most likely involves data loss" of
    whatever had not reached the survivor (W15). Keeper: a recovery mode to be used "only as
    your last resort", after making sure the failed members can never reconnect, choosing the
    most up-to-date survivor (W30). The SRE chapter explains why data loss is always possible:
    a decision may have been seen only by the missing members (W23). `[verified: read in source]`
53. **Back up anyway.** Even a well-spread group shares two failure domains: the software and
    its operators (W23, "Location of Replicas"). Kubernetes: all cluster state is in etcd; back
    it up periodically and encrypt the snapshots (W17). `[verified: read in source]`

**Membership changes.**

54. A change of members is itself a write that needs a majority, so it cannot be used to escape
    a lost majority (W2, W30). `[verified: read in source]`
55. etcd's rules: one member at a time; to replace an unhealthy member, remove first and then
    add, because adding first raises the quorum while a member is already missing; add new
    members as non-voting learners and promote them once caught up; a mistyped address on an
    added member can cost the quorum with no way back, which a default-on check now refuses
    (W2, W7). Worked case: three members with one already unreachable, then a fourth added: the
    quorum becomes three with only two reachable (W7, 2.4). `[verified: read in source]`
56. Two-member groups are a trap: the majority of two is two, so removing one can leave the
    group unable to finish the removal (W2, W27, W28, W29). `[verified: read in source]`
57. A new member starts empty and pulls everything from the leader, which can overload the
    leader's network and delay its heartbeats (W7, challenge 1). Disk bandwidth sets how fast a
    replaced member catches up: etcd gives 10 MB/s for 100 MB in 15 seconds (W6).
    `[verified: read in source]`
58. ZooKeeper before 3.5.0 changed membership by rolling restarts, "error-prone" and a cause of
    "data loss and inconsistency in production"; from 3.5.0 it reconfigures while running (W12).
    `[verified: read in source]`

**What the dependants do when the service is unavailable.**

59. This decides the blast radius, and it is a property of the *client*. Patroni by default
    demotes a PostgreSQL primary to read-only the moment it cannot renew its leader key, because
    from one node "it is impossible to distinguish" a partition from the store being down, and
    it assumes the worse; an optional failsafe mode lets the primary continue only if it can
    reach every other member directly (W26). `[verified: read in source]`
    **Quote for checking:** "Patroni assumes the worst case - network partitioning" (W26).
60. Kubernetes by contrast keeps running workloads when its store is unreachable but cannot
    change anything: recorded in a first-party incident report (talks file, I3), not in the
    documentation pages read here.
61. Physalia's answer is structural: one small seven-member group per key, placed near the
    clients that need that key, so a failure or a bad deployment reaches few clients; the
    authors weigh this against a single group, which is simpler ("simplicity improves
    availability") but has a larger blast radius (W24, 2.1 and 3.1). `[verified: read in source]`

### 2.6 Independent test results

62. **etcd 3.4.3** (Jepsen, January 2020; five-member clusters; faults: partitions including
    majority/minority and overlapping-majority shapes, crashes and pauses, leader-targeted
    failures, clock skew up to hundreds of seconds, random membership changes): key-value
    reads, writes and multi-key transactions showed "nothing but strict-serializable
    consistency"; watches delivered every change in order; locks did not give mutual exclusion,
    made worse by a bug; documentation made several wrong claims that were then corrected (W19).
    `[verified: read in source]` The report's standing caveat: tests can show bugs, not their
    absence (W19).
63. **etcd 0.4.1** (2014): returned stale reads by default, because any leader answered reads
    locally without checking for a newer leader; later versions made linearizable reads the
    default (W19, background). `[verified: read in source]` (the 2014 post itself is X3, not
    read).
64. **jetcd 0.8.2** (August 2024; only fault: killed processes): see item 25 (W20).
65. **NATS JetStream 2.12.1** (December 2025; three- and five-member clusters): no loss under
    plain partitions, pauses or process crashes; loss of committed writes and lasting split
    state under file corruption on a minority and under simulated power loss, tied to the lazy
    flush default; an earlier version could forget a stream after process crashes, fixed in
    2.10.23 (W21). `[verified: read in source]`
66. **Redis-Raft** (June 2020, unreleased development builds): see item 25 (W22).
67. No current Jepsen analysis of ZooKeeper or Consul was found: the analyses list
    (jepsen.io/analyses, read as text 2026-12-25, entries from 2016 on) was searched for both
    names and shows neither. `[verified: read in source]` Older posts on both exist on the
    author's own site `[unverified: memory]` and were not read (X3). The page must not claim
    either product "passed" or "failed" an independent test.

---

## 3. Numbers

Every number has its source row, version or date, and conditions. None was read from a chart.

| # | Number | What it measures, and under what conditions | Source |
|---|--------|---------------------------------------------|--------|
| N1 | Request size limit 1.5 MiB; storage quota 2 GiB by default, 8 GiB suggested maximum | etcd v3.6 defaults; both configurable | W1 |
| N2 | Minimum request time = round trip between members + time to force data to disk; round trips: several hundred microseconds in a data centre, about 50 ms within the United States, up to 400 ms between continents; forced write about 10 ms on spinning disk, often under 1 ms on SSD | etcd v3.6 performance page; stated as typical, no measurement method | W5 |
| N3 | 583 writes/s at 1.6 ms average (1 client, 1 connection, leader); 44,341 writes/s at 22 ms (1,000 clients, 100 connections, leader); 50,104 writes/s at 20 ms (same, all members) | etcd 3.2.0, three members on cloud machines with 8 virtual CPUs, 16 GB memory, 50 GB SSD; 8-byte keys, 256-byte values; 10,000 and 100,000 keys | W5 |
| N4 | Reads: 141,578/s at 5.5 ms linearizable; 185,758/s at 2.2 ms serializable (may be stale); single client 1,353/s at 0.7 ms and 2,909/s at 0.3 ms | Same benchmark, 1,000 clients on 100 connections; then 1 client | W5 |
| N5 | "less than one millisecond under light load"; "more than 30,000 requests per second under heavy load" | Same page, prose summary for a three-member cluster on common cloud machines | W5 |
| N6 | Disk: about 50 sequential writes/s required, 500 recommended for heavy load; published concurrent figures "can be 10x greater" than sequential; 10 MB/s recovers 100 MB in 15 s, 100 MB/s recovers 1 GB in 15 s | etcd v3.6 hardware page; guidance | W6 |
| N7 | Sizing examples: small (<100 clients, <200 requests/s, ≤100 MB; a 50-node Kubernetes cluster) up to extra-large (>1,500 clients, >10,000 requests/s, >1 GB; 3,000 nodes); typical memory 8 GB, 2 to 4 cores; heavy 16 to 64 GB, 8 to 16 cores | etcd v3.6 hardware page | W6 |
| N8 | One stored item at most 1,048,575 bytes by default (just under 1 MB); snapshot after 100,000 transactions by default; reads to writes about 10:1; items "in the byte to kilobyte range" | ZooKeeper 3.9.4 admin guide and overview | W10, W13 |
| N9 | "Maximum reliable database size": etcd several gigabytes; ZooKeeper hundreds of megabytes, sometimes several gigabytes; Consul hundreds of megabytes; SQL databases with consensus inside terabytes and more | etcd's own comparison table, v3.6 docs; no method; a vendor about competitors | W8 |
| N10 | Consul servers: 5 across three availability zones; minimum 8 to 16 cores, 32 to 64 GB memory, 7,500+ disk operations/s; gossip round trip under 50 ms on average and under 100 ms at the 99th percentile; at most 5,000 client agents per data centre | Consul reference architecture, as served 2026-12-25 (Consul 1.8 and above) | W14, W16 |
| N11 | Consul timing: default scale 5 gives heartbeat and election timeouts of 5,000 ms and leader lease of 2,500 ms; recommended production scale 1 gives 1,000 ms, 1,000 ms, 500 ms | Consul server requirements page; defaults were tuned on very small cloud machines | W16 |
| N12 | Kubernetes: five-member etcd "recommended in production"; minimum recommended etcd versions 3.4.29+ and 3.5.11+ | Kubernetes etcd operations page as served 2026-12-25 | W17 |
| N13 | MongoDB: up to 50 members, at most 7 voting; heartbeat every 2 s; unreachable after 10 s; median time to a new primary "should not typically exceed 12 seconds" with defaults | MongoDB manual as served 2026-12-25; vendor expectation, not a measurement | W33 |
| N14 | Five members: 2 of 5 (40%) may be down; six members: 2 of 6 (33%) | SRE book chapter 23, 2016 | W23 |
| N15 | Physalia: 7 members per group; in over 60 availability zones; reads under 10 ms at the 99th percentile, writes "typically" under 50 ms; thousands of requests per second per zone-scale deployment | AWS, paper of February 2020; latencies stated in prose for "one large-scale cluster"; the chart was not seen | W24 |
| N16 | 21 April 2011: 13% of the volumes in one availability zone became unavailable | AWS, as recounted in W24 section 1.1; the motivating incident for Physalia | W24 |
| N17 | Jepsen etcd 3.4.3: five-member clusters; clock skew "up to hundreds of seconds" | Test conditions, October 2019 to January 2020 | W19 |
| N18 | Redis-Raft: 21 issues in development builds; NATS: flush every two minutes by default; jetcd: issues open two and a half years | Jepsen, June 2020; December 2025 (NATS 2.12.1); August 2024 | W22, W21, W20 |
| N19 | etcd restore: a revision bump of 1,000,000,000 covers a week-old snapshot at under 1,500 writes/s | etcd v3.6 disaster recovery page; the vendor's own arithmetic | W4 |
| N20 | Patroni: the coordination store "has to run with 3 or 5 nodes" | Patroni introduction, latest tree | W26 |

Numbers already verified in the `agreement` notes and usable here by reference (its rows): the
1-to-9 size table (N1), etcd default heartbeat 100 ms and election timeout 1,000 ms (N6), etcd
disk thresholds (N9), "no more than seven" members (N11), Chubby's 61 outages in 700 cell-days
(N16), Paxos Made Live's operational losses (N17), the SRE chapter's working magnitudes (N18).

### Derived arithmetic

- From N2: a three-member group in one data centre on SSD has a floor of roughly 1 ms per write
  (several hundred microseconds plus under 1 ms); the same group with its nearest majority
  across the United States has a floor near 50 ms, and across continents up to 400 ms.
  `[derived]` from W5's magnitudes. A floor, not a prediction: N3 shows 22 ms average under
  1,000 concurrent clients inside one cloud region.
- From N3: at 1.6 ms per write, one client issuing writes one after another gets about 625 a
  second (1,000 / 1.6), close to the 583 measured. `[derived]` The 44,000 figure comes from
  batching many clients' writes into each round, which W5 says etcd does.
- From N14: floor((n − 1)/2)/n is 33% for 3, 25% for 4, 40% for 5, 33% for 6, 43% for 7.
  `[derived]`; 5 and 6 match W23.
- From N19: 1,500 writes/s × 604,800 s in a week = 907,200,000, under one billion. `[derived]`,
  confirming the vendor's arithmetic.
- From N11: Consul's default failure detection is five times slower than its recommended
  production setting (5,000 ms against 1,000 ms). `[derived]`

---

## 4. Disagreements, open questions, and what could not be verified

### 4.1 Disagreements between sources

1. **Three or five.** Kubernetes says five for production at any scale (W17); MongoDB calls
   three the standard (W33); ZooKeeper says three is usually enough and five for maintenance
   safety (W10); the SRE chapter argues for five (W23); Consul's architecture page says five,
   its consensus page 3 or 5 (W14, R4). They agree on the reasoning (maintenance plus one
   failure) and differ on the default. The page can state the reasoning and let the reader pick.
2. **Can a group span regions?** Consul and etcd say keep it in one data centre or region (W14,
   W6); Ailijiang and others list wide-area spread as improper use (W25); Spanner and
   CockroachDB are built to span regions (W31, W32). Not a contradiction: the first group are
   single-group coordination services, the second shard into many groups and add non-voting
   replicas. The page should say which kind it is talking about.
3. **Service or library.** Chubby's paper argues for a service (R2); the Kafka project argues
   its way out of one (W34, T1). Both give reasons that depend on what the client system is:
   Kafka already manages replicated logs; most applications do not.
4. **Forced recovery from a minority.** etcd refuses to support it (W3); Consul and ClickHouse
   Keeper document it with warnings (W15, W30). The page should not say "recovery is always
   from a backup" or "you can always force a survivor": it depends on the product.
5. **etcd's request-rate claims.** "More than 30,000 requests per second" (N5) and the
   benchmark's 44,000 to 50,000 writes a second (N3) are both on one page, for an old version,
   with tiny values. The hardware page's sizing tiers stop at "over 10,000 requests a second"
   (N7). Quote one with its conditions.
6. **Odd sizes.** MongoDB allows a vote-only arbiter to make an even set odd (W33); the other
   sources simply say use an odd number. An arbiter holds no data, so it helps elections and
   not durability: that last clause is `[derived]`.

### 4.2 Not verified, or weak

- **A measured cost of adding consensus to a write path**, same system with and without: not
  found. N2 is a stated floor, N3 a vendor benchmark of an old version.
- **Vendor limits for Consul's key-value store** (value size, total size): not found on the
  pages read. `[unverified: memory]` that a per-value limit exists.
- **ZooKeeper throughput figures**: the ZooKeeper paper's graphs were not seen by the
  `agreement` researcher and no documentation page read here gives a number.
- **Kafka's KRaft operating guidance** (how many controllers, sizing): the documentation site
  did not serve text (X2). Only the proposal and a 2019 talk were read; both predate the
  finished feature.
- **Which products embed which library today**: W27's user list is the etcd project's own and
  undated beyond "As of 2016" for its usage claim. ClickHouse Keeper's page names its Raft
  implementation; Vault's page names its storage engine. Nothing was checked against the
  products' source.
- **Version drift**: etcd pages are the v3.6 tree (v3.7 and v3.8 trees exist); ZooKeeper 3.9.4
  (3.10.0 exists); Consul, Kubernetes, MongoDB, Patroni and ClickHouse pages are undated "as
  served"; the two README files are development branches.
- **The Physalia paper's two-column text** did not extract cleanly in section 1.1; the quoted
  passage from the 2011 public report inside it was not followed and is not used beyond N16.
- **The 2014 Jepsen posts** on etcd, Consul and ZooKeeper (X3) were not read; item 63 rests on
  W19's own summary of the etcd one.

### 4.3 What the fact checker should re-check first

1. Item 36 and N2 against W5's second paragraph (the floor and each magnitude).
2. N3 and N4 against W5's two tables, including the hardware and the etcd version.
3. Item 50 against W3 ("Permanent loss of quorum requires new cluster") and W4's opening.
4. Item 55 against W7 section 2.4 and W2's strict reconfiguration paragraph.
5. Item 59 against W26's failsafe page, first two sections.
6. Item 8 (the six criteria) against W25 section 3.3, and that the page keeps the authors'
   caveat that breaking one is not automatic disqualification.
7. Item 31: each product's recommended size against its own row (W10, W14, W17, W26, W33).
8. Items 62 and 65: versions, dates and fault conditions against W19 and W21.
9. N10 and N11 against W14 and W16, noting the 50 ms and 100 ms figures are stated for gossip
   traffic between all agents, not for the Raft servers alone.

---

## 5. Further reading picks

1. **SRE book, chapter 23, "Managing Critical State"** (W23). Free online, long; the sections
   "Motivating the Use of Consensus" and "Deploying Distributed Consensus-Based Systems" are
   about a quarter of it. The best single text for this page's decision: three failures of
   doing without, then how many members and where. `partial read`.
2. **Ailijiang, Charapko and Demirbas, "Consensus in the Cloud: Paxos Systems Demystified"**
   (W25). About 10 pages. Six criteria for when a coordination service is the right tool, and a
   survey of how real systems use one. Readable without the protocol section. `partial read`.
3. **Brooker, Chen and Ping, "Millions of Tiny Databases"** (W24). 14 pages. A first-party
   account of building and running a consensus-based store where blast radius, not the
   algorithm, was the design problem. Senior. `partial read`.
4. **etcd documentation: "Design of runtime reconfiguration" and "Disaster recovery"** (W3,
   W4). Two short pages. What losing a majority really means and why the project will not let
   you force your way out. `full text read` and `partial read`.
5. **Jepsen, "etcd 3.4.3"** (W19). A long report; the abstract and discussion take ten minutes.
   What an independent test of a mature coordination service found right and wrong.
   `partial read`.
6. **KIP-500, "Motivation"** (W34). One page. Why one large project stopped running a
   coordination service beside itself. `partial read`.

---

## 6. Could not source

- **HashiCorp's own posts and talks on Raft, Consul and its Raft library** (X1): the host
  answered with a bot checkpoint. Not read.
- **Apache Kafka's documentation on running KRaft** (X2): not served as text.
- **Jepsen's 2013 to 2014 posts on ZooKeeper, Consul and etcd** (X3): host refused in an earlier
  step; not requested.
- **Ongaro's dissertation** (X4) and **the 2015 report of a safety bug in single-member
  membership changes** (X6): not opened. The dissertation is cited by W7 and W27. The bug report
  would have been a strong "even the authors got it wrong" example; it is `model memory` only
  and must not appear on the page.
- **A first-party account of implementing Raft from scratch in a shipping product, with what it
  cost** (other than R1 for Paxos and W24 for Physalia): not found on a permitting host. W31's
  post says only that Cockroach Labs chose not to; W22 shows what an early implementation
  looked like under test.
- **Measured failover times for a coordination service in production**: as in the `agreement`
  notes, only defaults, a laboratory figure and one incident's figure exist. MongoDB's 12
  seconds (N13) is a vendor expectation for a database, not a coordination service.
- **Any documented throughput or data-size limit for Spanner's or CockroachDB's individual
  consensus groups**: not looked for; out of scope here.
- **Paid books** (X5): `model memory` only; support no claim.
