# Research notes: "When do you need consensus, and what do you use for it?" (talks and incidents)

Researcher pass over conference talks and first-party incident reports for step 37 of the path
(slug `consensus`). Written sources are in the companion file `written-sources.md`; its IDs
(W-rows, R-rows, X-rows) are used here for cross-reference. Date of access for every URL:
2026-12-25.

**The honest limit.** Nothing was watched or listened to. No talk below is recorded as watched.
One talk was read through its official transcript, in part; two were confirmed by their pages
only.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text read directly (HTML through `w3m`), not
through a summarising tool. Three web searches were used to find candidates; their digests are
not evidence and nothing is cited from them. Pictures, charts and slide images did not survive
text extraction and are not described.

**Robots files.** Read for every host before fetching. `www.infoq.com` (whole-site refusals name
two unrelated crawlers only), `stripe.com`, `www.elastic.co`, `slack.engineering`,
`community.monzo.com` (disallows only account and administrative paths) and `sre.google` have no
rule against AI clients or the paths used. `fly.io` and `www.pagerduty.com` carry a content
signal saying yes to search, AI input and AI training. `status.openai.com` has no robots file
(the address answers not-found). No host used here refused. Not requested because earlier steps
recorded a refusal: `medium.com` (where one company's account of its ZooKeeper use lives),
`aphyr.com`, `netflixtechblog.com`. `www.hashicorp.com` answered its robots request with a bot
checkpoint and nothing was fetched from it (written notes, X1).

Tags: `[verified: read in source]`, `[verified earlier: <file>]` (verified by the researcher of
an earlier page, not re-opened by me), `[unverified: memory]`, `[derived]`. Quotations are **for
the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Tier | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|------|--------------|-----------------|
| T1 | "Kafka Needs No Keeper" | Colin McCabe (Confluent; Kafka committer) | QCon San Francisco 2019 (event per the QCon archive listing returned by a search; the InfoQ page shows "Recorded at" as an image); published on InfoQ 3 March 2020 | https://www.infoq.com/presentations/kafka-zookeeper/ | 43:52 (stated on the page) | 2 | `partial read` of the official transcript | Raw text of the InfoQ page. Read in full from the start through the section on controller initialisation (about the first 60% of the transcript: client evolution, security, broker communication, liveness, partitions, metadata inconsistency). The remainder (the Raft quorum design, deployment, roadmap, questions) was read only as passages found by search on quorum, Raft, deployment and failover. Slides not seen. |
| T2 | "Distributed Consensus: Making the Impossible Possible" | Heidi Howard (then a PhD student, University of Cambridge) | QCon London 2016; InfoQ page dated 28 June 2016 | https://www.infoq.com/presentations/distributed-consensus/ | 34:07 (stated on the page) | 2 | `abstract only` | Raw text of the InfoQ page: summary and biography. The page offers no transcript. |
| T3 | "Consensus: Why Can't We All Just Agree?" | Heidi Howard | QCon London 2018; InfoQ page dated 18 May 2018 | https://www.infoq.com/presentations/future-distributed-consensus/ | 39:20 (stated on the page) | 2 | `abstract only` | Raw text of the InfoQ page: summary and biography. No transcript on the page. |
| T4 | Panel: "The Promises and Perils of Eschewing Distributed Coordination" | Cindy Sridharan (moderator) with five panelists | QCon, published on InfoQ 2019 | see `research/how-consistent/talks-and-incidents.md` (its T1) | 46:34 (as recorded there) | 2 | reused: `partial read` by the `how-consistent` researcher | Not re-opened. One informal remark is pointed to in section 2. |
| T5 | Talks on Raft by Ousterhout and Ongaro; Kleppmann's lecture 6 | as logged | as logged | see `research/agreement/talks-and-incidents.md` (its T1 to T4) | as recorded there | 2 | reused | Not re-opened. They teach how the algorithm works, which is the block's subject, not this page's. |

### Incident reports (all first-party)

| ID | Title | Organisation | Incident date; published | URL | Tier | Access level | How it was read |
|----|-------|--------------|--------------------------|-----|------|--------------|-----------------|
| I1 | "Elastic Cloud Incident Report: February 4, 2019" | Elastic | 4 February 2019; published 4 March 2019 | https://www.elastic.co/blog/elastic-cloud-incident-report-feburary-4-2019 (the address spells the month that way) | 1 | `partial read` | Raw text. Read: the opening, "Background", the whole timeline, "Root Cause", "Resolution" and the first line of "Impact". The rest of "Impact" and the list of follow-up actions were not read. |
| I2 | "Root cause analysis: significantly elevated error rates on 2019-07-10" | Stripe (signed by its CTO) | 10 July 2019; published 12 July 2019 | https://stripe.com/rcas/2019-07-10 (redirects within the host to a regional path) | 1 | `partial read` | Raw text. Read: summary, both timelines, and the root-cause section through the first event and the start of the second. The remediation list was not read. |
| I3 | Post-mortem of the outage of 27 October 2017 (a post by the Head of Engineering in the company's community forum) | Monzo | 27 October 2017; posted 30 October 2017 | https://community.monzo.com/t/resolved-current-account-payments-may-fail-major-outage-27-10-2017/26296/95 | 1 | `partial read` | Raw text. Read: the component descriptions, the timeline entries from two weeks before through 15:31, the paragraph on the client bug, and the first two follow-up actions. Other posts in the thread were not read. |
| I4 | "A Foolish Consistency: Consul at Fly.io" | Fly.io (Thomas Ptacek) | not one incident: an account of running one global Consul cluster; published 29 March 2022 | https://fly.io/blog/a-foolish-consistency/ | 1 | `partial read` | Raw text. Read: the opening through "Consul at Fly.io", passages on the polling load and the local cache found by search, and the last three sections in full ("We Don't Want Raft", the DNS section, the conclusion). The middle of the post was not read in order. |
| I5 | "Slack's Incident on 2-22-22" | Slack | 22 February 2022; published 26 April 2022 | https://slack.engineering/slacks-incident-on-2-22-22/ | 1 | `partial read` | Raw text. Read: the opening, the description of the cache control plane and its use of Consul, the paragraph on the agent upgrade, and the section on scatter queries. The remediation section was not read. |
| I6 | Post-mortem of the outage of 11 December 2024 (published on the status page entry "API, ChatGPT & Sora Facing Issues") | OpenAI | 11 December 2024 | https://status.openai.com/incidents/ctrsv3lwd797 | 1 | `partial read` | Raw text. Read: introduction, impact, root cause, the testing paragraph, and passages on DNS and on regaining the control plane found by search. The prevention list was not read. |
| I7 | "Roblox Return to Service" (Consul); Cloudflare, "A Byzantine failure in the real world" (etcd); Grafana Labs, an etcd client outage; "The Global Chubby Planned Outage" | Roblox; Cloudflare; Grafana Labs; Google | 2021; 2020; as logged; as logged | see `research/agreement/talks-and-incidents.md` (its I1, I2, I3, I5) | 1 | reused: `partial read` or `full text read` as recorded there | Not re-opened. Summarised in section 3 from those notes. |
| I8 | Chubby's outage counts; Paxos Made Live's production failures | Google | 2006; 2007 | see `research/agreement/written-sources.md` (its W6 and W5, N16 and N17) | 1 | reused: `partial read` | Not re-opened. |
| I9 | The April 2011 event that motivated Physalia | Amazon Web Services | 21 April 2011; recounted in a 2020 paper | W24 in the written notes | 1 | `partial read` of the paper's section 1.1 | The public report of 2011 itself was not opened. |

### Failed fetches and discarded candidates

| ID | Candidate | Why it is not used |
|----|-----------|--------------------|
| F1 | Elastic, "Elastic Cloud Outage: Root Cause and Impact Analysis" (a ZooKeeper quorum loss, April 2016) | `could not access`. The address redirects to the blog's index page; the article was not served. Same result as the `agreement` researcher got. No archive was tried. What a search digest said about it is not used. |
| F2 | Elastic, "Elastic Cloud January 18, 2019 Incident Report" | `could not access`. The address redirects to the blog's index page. Not used. |
| F3 | PagerDuty, "The Discovery of Apache ZooKeeper's Poison Packet" (2015) | `could not access`. The address I tried answered not-found (404). The address was from memory and may simply be wrong; no other was tried. |
| F4 | An account of a company's ZooKeeper resilience work, on `medium.com` | Not requested: that host's refusal was recorded in an earlier step. |
| F5 | HashiCorp's recorded talks on Raft in Consul, Nomad and Vault | Not requested: see X1 in the written notes. |
| F6 | Two community write-ups of etcd disk-latency outages returned by a search (a wiki and a forum thread) | Discarded: not first-party company reports, and their authorship could not be confirmed. Not opened. |

---

## 2. What each accessed source teaches

### T1. "Kafka Needs No Keeper" (partial transcript)

- **Why a large system that used a coordination service for years decided to stop.** The
  speaker's opening framing: ZooKeeper served Kafka well, but it is a second system, "another
  thing people have to learn", another moving part. `[verified: read in source]`
- **The service was not a high-volume store.** Early Kafka kept consumer offsets in ZooKeeper;
  many consumers committing offsets bogged it down and interfered with what else it had to do,
  so offsets were moved into Kafka itself. `[verified: read in source]` This is criterion 2 and
  3 of W25 (few writes, little data), reported by a user.
  **Quote for checking:** "Zookeeper is not really a high bandwidth system" (T1).
- **Two systems means two views of the truth.** ZooKeeper held the metadata and elected one
  broker as controller, which pushed changes to the rest. A broker cut off from the controller
  but still holding its ZooKeeper session stays "in the cluster" while missing updates; brokers
  could end up with diverging metadata, and operators sometimes had to force a controller
  election by hand. `[verified: read in source]`
- **Failover cost grew with the data.** A new controller had to load all metadata from
  ZooKeeper, time proportional to the number of partitions, during which it could not elect
  partition leaders. `[verified: read in source]`
- **The replacement is embedded consensus, not another service.** The design keeps the metadata
  as a log replicated by a Raft quorum of controllers inside Kafka; the leader of the quorum is
  the active controller. The property the speaker singles out: the leader is chosen "by a
  majority of the nodes rather than being done by an external system". Three controllers,
  "maybe five". Asked why not use an outside Raft service, the answer was that managing logs is
  Kafka's own job. `[verified: read in source]` (passages found by search in the second half).
- **What does not change.** With three and two lost, or four split two and two, there is no
  quorum and the system is down until one returns, exactly as with ZooKeeper.
  `[verified: read in source]`
  **Quote for checking:** "If you can't form a quorum, then you must sacrifice availability" (T1).
- **Caution.** The talk is from 2019 and describes a plan. Nothing here says how the finished
  feature behaves; the Kafka documentation could not be read (X2).

### T2 and T3. Heidi Howard's two QCon talks (abstracts only)

- The pages confirm the talks exist, their lengths and their subjects: building resilient
  systems on unreliable parts and which algorithms suit which situations (T2); the history of
  the field from the impossibility result to recent generalisations (T3).
  `[verified: read in source]` for the summaries only. No claim on the page may rest on them.

### T4. Panel on avoiding coordination (reused)

- The `how-consistent` notes record one panelist's informal estimate that his company's
  eventually consistent gossip layer had about ten times as many bugs as its Raft
  implementation (their TN13). `[verified earlier:
  research/how-consistent/talks-and-incidents.md]` It is one person's remark about one code
  base, not a measurement; if used at all it must be worded that way. Its relevance here: doing
  without consensus is not automatically the simpler path.

---

## 3. Real incidents

Dates, durations and counts are as each report states them. Times are in the time zone the
report uses.

### I1. Elastic Cloud, 4 February 2019: a three-member ZooKeeper ensemble lost quorum during routine patching

- **Setup.** Each region's back end has a coordination layer holding system state and the
  location of every customer cluster, "implemented by a three-node Apache ZooKeeper ensemble",
  plus a layer of ZooKeeper observers that the routing proxies read from to spare the voting
  members. `[verified: read in source]`
- **What happened.** Engineers were replacing the ensemble's hosts with patched ones, a
  procedure that had already worked in 12 other regions. Between 02:25 and 02:45 UTC the first
  two members were replaced. At 02:45 the ensemble came under heavy load with many client
  connection failures and reconnects. At 02:50 it held a leader election; the log showed the
  leader "was overwhelmed by incoming connections and shut down", and the ensemble could not
  keep a quorum under the incoming load. `[verified: read in source]`
- **The loop.** Instability raised latency, which made more clients reconnect, which added
  load, including on the observer layer. `[verified: read in source]`
- **Recovery.** Restarts of internal services to shed connections; a first stable quorum at
  03:31; then host-level trouble during roll-forward and roll-back, including a container
  runtime bug that froze two ensemble hosts (05:48, identified 06:45). A stable quorum at 07:10
  came from "reducing client load" and cutting back the operators' own debugging on those
  hosts; traffic was reintroduced at 07:17. The proxies and observers then buckled under a
  flood of reconnections (a three-fold rise in requests); the observer layer was steadied by
  raising a ZooKeeper sync time limit; cluster access was restored at 09:28.
  `[verified: read in source]`
- **Impact.** Deployments in that region partly or wholly unavailable from 02:50 to 09:28 UTC;
  the coordination-layer failure touched "100% of customers" in the region; some dashboards
  stayed degraded until 18:44 for a separate reason. `[verified: read in source]`
- **The report's own cause statement.** Health metrics said the replaced hosts were fine when
  they were not; and "Due to dependencies of other platform components with the coordination
  layer, instability and loss of quorum in the coordination layer caused a major service
  disruption". `[verified: read in source]`
- **What it shows for this page.** (1) Three members during maintenance: with one being
  replaced there is no spare, the case W10 and W23 warn about. That link is mine. `[derived]`
  (2) Quorum was lost to load and reconnecting clients, not to dead machines, and came back
  only when clients were held off. (3) Everything that read the service fell with it.

### I2. Stripe, 10 July 2019: a database shard that could not elect a primary

- **What happened.** Two periods of severe degradation of the API: 16:35 to 17:02 UTC and 21:14
  to 22:47 UTC. "A substantial majority of API requests during these windows failed."
  `[verified: read in source]`
- **Mechanism, first period.** Three months earlier the database had been upgraded to a minor
  version with an undetected fault in its failover system, one that showed only when several
  nodes were stalled. Four days earlier two nodes in one shard stalled; they stopped reporting
  replication lag but still answered health checks. When that shard's primary failed at 16:35,
  the shard "was unable to elect a new primary", so it took no writes; applications writing to
  it timed out, which starved the API of compute and spread the failure. Restarting all nodes
  of the cluster forced an election; recovery at 17:02, 27 minutes after the start.
  `[verified: read in source]`
- **Mechanism, second period.** The team rolled the election protocol back to the earlier
  version; that version interacted badly with a recently added configuration setting, causing
  high CPU and a second, longer outage, ended by a configuration change and another restart.
  `[verified: read in source]`
- **What the report does not say.** It never names the database product or the protocol.
  Do not name either on the page. `[verified: read in source]` that no name appears in the
  parts read.
- **What it shows for this page.** Choosing "a database that runs consensus inside" does not
  remove the failure mode: an election can fail to complete (the report does not give the
  shard's size or say how many members were healthy), and the fix can itself cause an outage. It also shows that members which are stalled
  yet pass health checks are the dangerous kind. `[derived]` from the report's facts.

### I3. Monzo, 27 October 2017: a resize of the coordination cluster, and a client bug two weeks later

- **Setup.** Kubernetes runs the bank's services and stores its state in etcd; a routing proxy
  on every node learns where services are from Kubernetes. The report states what an etcd
  outage would mean: services "do continue running – they just can't be upgraded, or scaled up
  or down". `[verified: read in source]`
- **The change.** Two weeks before, the team upgraded etcd and grew the cluster from three
  members (one per zone) to nine (three per zone), so that it could lose a whole zone plus one
  more member. That went as planned with no downtime. `[verified: read in source]`
- **The outage.** On the day, the routing proxies had not received an update about newly
  started instances of one service. Restarting all several hundred proxies exposed a second,
  unrelated incompatibility (a parsing error on a service with no running instances), and for a
  period no service could reach any other. The second outage of the day lasted around an hour
  and a half. `[verified: read in source]`
- **The link to the coordination cluster.** Afterwards the team found "a bug in Kubernetes and
  the etcd client that can cause requests to timeout after cluster reconfiguration of the kind
  we performed the week prior"; those timeouts are why the proxy missed the update.
  `[verified: read in source]`
- **What it shows for this page.** The cluster itself never lost quorum and behaved correctly.
  The harm came through a *client* that handled a membership change badly, days later. Same
  family as the Grafana incident in the `agreement` notes and the jetcd finding (W20): the
  client library is part of the system. `[derived]` (The report says both "two weeks before"
  and "the week prior" for the resize; quote one and say which.)

### I4. Fly.io, 2022: one global Consul cluster, and the decision to stop needing it

- **Not an outage report.** A first-party account of operating one Consul cluster as the
  service catalogue for a platform spread across many regions. `[verified: read in source]`
- **What went wrong in operation.** Every server in the fleet ran an agent, and there were tens of
  thousands of long-polling queries; any update unblocked all of them and each returned a full
  refresh. A
  DNS server fed from Consul showed delays of "double-digit" seconds at times after instances
  started or stopped, during which requests were sent to hosts that no longer existed. The team
  built a local cache of Consul's state on every host to cope, and spent "the better part of 9
  months" on DNS performance. `[verified: read in source]`
- **The conclusion they drew.** The problem they had set themselves, a globally consistent map
  of what runs where, was not the real problem; routing that tolerates stale information was.
  Distance alone defeats the goal: an event on the far side of the world has, in their example,
  a 260 ms head start on any synchronisation. They moved load and health information off Consul
  to a gossiped feed of hints that is not consensus-based. `[verified: read in source]`
  **Quote for checking:** "What we needed were hints, not databases" (I4).
- **What they kept it for.** Deploying infrastructure configuration, and the name lookups that
  ordinary applications cannot treat as a moving target. They say they would use Consul again
  in new designs, but not as "the backing store for a global app platform".
  `[verified: read in source]`
- **What it shows for this page.** A worked example of option D (remove the need): data that
  tolerates being briefly wrong, and that changes faster than agreement can keep up with across
  distance, does not belong in a consensus store. It also illustrates W25's criteria on write
  rate and wide-area spread. `[derived]`

### I5. Slack, 22 February 2022: coupling a cache's membership to the coordination service's catalogue

- **What happened.** Just after 6 a.m. Pacific time many users could not connect. A database
  keyspace was overloaded by a query normally served from cache. `[verified: read in source]`
- **Mechanism.** A control plane watched Consul's service catalogue and, when a cache node left
  it, replaced that node with an empty spare. A rolling upgrade of the Consul *agent* on every
  host (a step covering 25% of the fleet, after two earlier 25% steps without trouble)
  restarted agents one by one; each restart deregistered its node from the catalogue for a
  moment; cache nodes were swapped for empty ones in sequence; the hit rate fell at peak load
  and the database behind the cache was overwhelmed. `[verified: read in source]`
- **What it does not show.** Consul's servers did not lose quorum or slow down; the report
  describes no fault in consensus. `[verified: read in source]` for the parts read.
- **What it shows for this page.** Membership taken from a coordination service is acted on by
  other systems. A brief, correct "this node left" during maintenance of the service's agents
  had a large effect downstream. Useful as a boundary case, in one sentence at most.
  `[derived]`

### I6. OpenAI, 11 December 2024: the control plane overloaded, and service discovery went with it

- **What happened.** All services were degraded or unavailable from 3:16 PM to 7:38 PM PST.
  `[verified: read in source]`
- **Mechanism.** A new telemetry service made every node in each cluster run expensive
  operations against the Kubernetes API whose cost grew with cluster size; in the largest
  clusters the API servers were overwhelmed and the control plane went down. The report's key
  sentence for this page: the data plane "can operate largely independently of the control
  plane, but DNS relies on the control plane". Cached name records hid the problem for about 20
  minutes while the rollout continued; then services could not find each other. Recovery needed
  access to the same overloaded control plane. `[verified: read in source]`
- **Caution.** The report does not mention etcd or consensus. It belongs here only as evidence
  for one design point: what the running system needs from its coordination layer minute by
  minute decides how far a coordination outage spreads. Do not describe it as a quorum loss.

### I7. Reused from the `agreement` notes (not re-opened)

- **Roblox, 28 to 31 October 2021 (Consul).** A 73-hour outage. A five-voter Consul cluster did
  not lose its members; it lost the ability to commit quickly (median key-value write time from
  under 300 ms to 2 seconds) because of contention in a newly enabled feature and a storage
  library's behaviour under load. Service discovery, scheduling and secrets all depended on that
  one cluster. Bigger machines did not help. `[verified earlier:
  research/agreement/talks-and-incidents.md]` (its I1, M1 to M4). For this page: the strongest
  example of "one coordination cluster for everything" and of slow being worse than dead.
- **Cloudflare, 2 November 2020 (etcd).** A three-member cluster with a half-working switch:
  one member could reach a follower but not the leader, elections kept tying, and the cluster
  was read-only for six minutes with a majority up the whole time. Two database clusters that
  used it to confirm their primary then failed over wrongly; the incident lasted six hours and
  33 minutes. `[verified earlier: research/agreement/talks-and-incidents.md]` (its I2, M5).
- **Grafana Labs (etcd client).** A new leader appeared about ten seconds after the old one's
  machine was terminated, but badly configured clients did not follow. `[verified earlier:
  research/agreement/talks-and-incidents.md]` (its I3, M6).
- **Google, planned Chubby outages.** Google takes its global lock service down on purpose when
  it has been too reliable, so that dependants that wrongly assume it is always up are found
  early. `[verified earlier: research/agreement/talks-and-incidents.md]` (its I5). For this
  page: the vendor's own defence against the blast radius problem.

### I8 and I9. Reused counts, and the event behind Physalia

- Chubby: 61 outages in 700 cell-days, 52 of them under 30 seconds; data lost six times in a
  few dozen cell-years, to database software errors and operator error. Paxos Made Live: two
  operational mistakes lost 15 hours and about 30 minutes of data. `[verified earlier:
  research/agreement/written-sources.md]` (its N16, N17). For this page: even the best-run
  consensus services fail briefly and often, and lose data through software and operators, not
  through the algorithm.
- On 21 April 2011 a mistaken network configuration change made 13% of the block-storage
  volumes in one availability zone unavailable; at the time the replication configuration lived
  in a control-plane database shared with API traffic. That event is what set the Physalia
  design goal of limiting blast radius (W24, 1.1). `[verified: read in source]` (the paper's
  account; the 2011 report was not opened).

---

## 4. Numbers

| # | Number | Context | Source, date |
|---|--------|---------|--------------|
| M1 | Three-member ZooKeeper ensemble; procedure had worked in 12 other regions | Elastic Cloud's coordination layer per region | I1, incident of 4 February 2019 |
| M2 | Quorum lost at 02:50 UTC; first stable quorum 03:31; lasting stable quorum 07:10; cluster access restored 09:28; some dashboards until 18:44 | Elastic's timeline | I1 |
| M3 | "100% of customers" in the region affected at the coordination layer; a three-fold increase in requests to the proxies during recovery | Elastic | I1 |
| M4 | API degraded 16:35 to 17:02 UTC and 21:14 to 22:47 UTC; first recovery 27 minutes after the start; fault introduced by an upgrade three months before; two nodes stalled four days before | Stripe | I2, incident of 10 July 2019 |
| M5 | etcd grown from 3 members to 9 (three per zone); outage of around 1½ hours | Monzo | I3, incident of 27 October 2017 |
| M6 | A 260 ms head start for a far-away event; "double-digit" seconds of delay in a Consul-fed DNS at times; about 9 months of work on that DNS | Fly.io's own description; not measurements with a method | I4, March 2022 |
| M7 | Consul agent upgrade steps of 25% of the fleet; the third step coincided with the outage | Slack | I5, incident of 22 February 2022 |
| M8 | All services affected 3:16 PM to 7:38 PM PST; cached name records masked the fault for about 20 minutes | OpenAI | I6, incident of 11 December 2024 |
| M9 | Talk lengths: 43:52 (T1), 34:07 (T2), 39:20 (T3) | Stated on the InfoQ pages | T1 to T3 |
| M10 | Three controllers, "maybe five" | The speaker's expectation for Kafka's embedded quorum, 2019, before the feature shipped | T1 |

Derived: Elastic's regional outage ran 6 hours 38 minutes (02:50 to 09:28), of which the
ensemble lacked a lasting quorum for 4 hours 20 minutes (02:50 to 07:10). `[derived]` Stripe's
second window was 93 minutes (21:14 to 22:47). `[derived]`

All numbers above were read in raw page text, none through a tool's digest.

---

## 5. Watch or read next

None of the talks below was watched. Lengths are as the InfoQ pages state them.

**Beginner friendly**

1. **Elastic, "Elastic Cloud Incident Report: February 4, 2019"** (I1). A written report, a
   few pages. The clearest first-party account read here of a small coordination ensemble
   losing quorum and what it took to get it back. `partial read`.
2. **Fly.io, "A Foolish Consistency: Consul at Fly.io"** (I4). A long, informal article (the
   page says 21 minutes). How a team came to decide that part of its data did not need
   agreement at all. `partial read`.
3. **Heidi Howard, "Distributed Consensus: Making the Impossible Possible"** (T2), 34:07. Listed
   on the strength of the InfoQ summary and the speaker's published research (read in part by
   the `agreement` researcher). `abstract only`: not watched, no transcript read.

**Senior**

4. **Colin McCabe, "Kafka Needs No Keeper"** (T1), 43:52, with an official transcript. Why a
   mature system moved from an outside coordination service to consensus embedded in itself.
   `partial read` of the transcript; describes a plan as of 2019.
5. **Roblox, "Return to Service"** (I7). A long written report. A coordination cluster that
   stayed up and still took a platform down for 73 hours. Read by the `agreement` researcher,
   not by me.

---

## 6. Open items for the fact checker

1. I1: every time in M2 and the phrase "three-node Apache ZooKeeper ensemble" against the
   report's "Background" and timeline. The follow-up actions were not read; the page must not
   say what Elastic changed afterwards.
2. I2: that the report names neither the database nor the protocol, and the wording "unable to
   elect a new primary". The claim that a majority of nodes was present is **not** in the
   report: it says two nodes were stalled and does not give the shard's size. If the page says
   anything about a majority here it is unsupported. My "what it shows" sentence in I2 should be
   read with that limit.
3. I3: the report says "two weeks before" in the timeline and "the week prior" in the closing
   paragraph for the etcd resize.
4. I5 and I6 are boundary cases. Neither describes a consensus fault. If the page uses them it
   must say so.
5. T1: the event (QCon San Francisco 2019) comes from a search result's listing of the QCon
   archive, not from text on the InfoQ page, where the event name is an image. The publication
   date (3 March 2020) and length are on the page.
6. T1's second half was read only as passages found by search. The quotations given come from
   passages I read in full sentences, but the surrounding argument was not read in order.
7. I7 and I8 are reused from the `agreement` folder and were not re-opened this session.
8. F3: the PagerDuty address was recalled from memory and answered not-found; the post may
   exist at another address. Nothing about its content is used.

---

## 7. Could not source

- **Elastic's April 2016 and January 2019 ZooKeeper incident reports** (F1, F2): the addresses
  now lead to the blog index.
- **A first-party report of an etcd cluster that lost quorum outright** (as opposed to stalling
  with a majority up, as at Cloudflare): not found on a permitting host.
- **A first-party report of a forced recovery from a minority, with what data was lost**: not
  found. The vendors' warnings (W15, W30, W3 in the written notes) are all there is.
- **A talk with an official transcript on operating etcd, ZooKeeper or Consul at scale**: not
  found in the time available. HashiCorp's own talks sit on a host that answered with a bot
  checkpoint.
- **Any talk on choosing between a database with consensus inside and a separate coordination
  service**: not found.
