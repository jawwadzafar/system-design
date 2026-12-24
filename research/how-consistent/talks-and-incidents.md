# Talks, videos and incidents: "How fresh do reads need to be?"

Research notes for the page `how-consistent`. Scope: conference talks, videos and first-party
incident write-ups. Papers, documentation and articles are in `written-sources.md` in this folder.
Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I cannot play media. Every talk below was
  reached through an official transcript, the speaker's own written version, an index page, or not
  at all.
- Every page marked **raw** was downloaded and its extracted text read directly. No summarising
  tool's digest was used for any claim in this file. Two web searches were used only to find
  candidates; their result summaries are not evidence and nothing is cited from them.
- Video lengths are given only where a fetched page states them.
- Short quotes are under 25 words.
- Budget note: this file adds seven opened sources to the fifteen in `written-sources.md`. Talk
  coverage is thin: only two talks were read as transcript text, both in part.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`.

## 1. Source access log

| # | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How it was read |
|---|-------|------------------|--------------------|------|-----|--------|------|--------------|-----------------|
| T1 | Panel: The Promises and Perils of Eschewing Distributed Coordination | Cindy Sridharan (moderator), Colm MacCárthaigh (AWS), Armon Dadgar (HashiCorp), Peter Mattis (Cockroach Labs), Chenggang Wu (UC Berkeley), Sean T. Allen (Wallaroo Labs) | QCon (the page's related-content list names QCon New York 2019; the event name next to "Recorded at" was an image and did not extract), published on InfoQ | page dated 8 Aug 2019 | https://www.infoq.com/presentations/panel-perils-distributed-coordination/ | 46:34 (stated on page) | 2 | `partial read` | raw. Official InfoQ transcript. Read the opening, the section "Service Discovery Coordination and the Pros & Cons of Building Control Planes", the passage on presenting a synchronous API over asynchronous internals, and the start of "Interesting Consistency Bugs". The rest (about two thirds of the transcript) was only keyword-searched. Video not accessed. |
| T2 | Multi-Region Data Streaming with Redpanda | Michał Maślanka (Redpanda) | QCon, published on InfoQ (the page's related list names QCon London 2023; event not confirmed from the body text) | page dated 6 Mar 2024 | https://www.infoq.com/presentations/redpanda-raft/ | 41:44 (stated on page) | 2 | `partial read` | raw. Official InfoQ transcript. Read only the passage on consistency level versus latency lower bounds, synchronous versus asynchronous replication, and the two PACELC passages. Vendor talk about one product; the rest was not read. Video not accessed. |
| T3 | Replicated Data Consistency Explained Through Baseball (talk) | Doug Terry | Microsoft Research video, linked from the Azure Cosmos DB consistency docs | not confirmed | video URL not captured (the Cosmos DB docs page lists it under "More reading") | not stated | 1 | `could not access` (the video); the speaker's own written version was `full text read` | The written version is S2 in `written-sources.md` (MSR tech report, October 2011, all 14 pages read raw). The video itself was not located or opened; its existence rests on the link text on Microsoft's docs page. |
| T4 | Jepsen talk series: "Strangeloop 2014", "GOTO Chicago 2015", "dotScale Paris 2015", "Jepsen V Hangout 2016", "Jepsen VII - Scala Days 2017", "Jepsen IX - GOTO Chicago 2018", "Elle: Practical Serializability Verification", "Jepsen XVI - Systems Distributed 2024", "Jepsen XVII - ACID Jazz", "Jepsen XVIII - Serializable Mom", "Lessons From Testing Distributed Systems" | Kyle Kingsbury | various; index on jepsen.io | 2014 onward | https://jepsen.io/talks | not stated | 2 | `abstract only` | raw. Only the index page, which lists the titles above and a one-paragraph description. No individual talk page, video or transcript was opened. Titles confirmed; content not accessed. |
| T5 | Distributed Systems lecture series (University of Cambridge) | Martin Kleppmann | YouTube playlist, as recorded in `research/library-survey.md` | 2020 recordings | https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB | not confirmed | 2 (university course) | `model memory` | Not opened this session. Existence and URL are taken from the library survey, which confirmed them on Kleppmann's own post. Which lecture covers linearizability and eventual consistency is from memory. |
| I1 | October 21 post-incident analysis | Jason Warner | GitHub Blog | published 30 Oct 2018 (page also shows "Updated December 19, 2021") | https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | "14 minutes" read (stated on page) | 1 | `full text read` | raw. Whole post: background, timeline, next steps, conclusion. Three diagrams seen only as captions. |
| I2 | Billing Incident Post-Mortem: Breakdown, Analysis and Root Cause | Twilio (author name did not extract) | Twilio Blog | 23 Jul 2013 | https://www.twilio.com/en-us/blog/company/communications/billing-incident-post-mortem-breakdown-analysis-and-root-cause-html | not stated | 1 | `partial read` | raw. Read "Incident Summary and Impact", "Root Cause" and "What We're Doing About It" in full. The detailed timeline was only skimmed. |
| I3 | Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary | event 19 to 20 Oct 2025 | https://aws.amazon.com/message/101925/ | long | 1 | `partial read` | raw. Read the opening summary and the DynamoDB section (the DNS Planner and Enactor race). Did not read the EC2, NLB and other-services sections. |
| I4 | The Query Strikes Again | Slack Datastores team (author names not captured) | Slack Engineering | 15 Nov 2023 (incident 12 to 13 Oct 2022) | https://slack.engineering/the-query-strikes-again/ | "15 min read" (stated on page) | 1 | `partial read` | raw. Read only the background passage on replicas and replication lag. The incident narrative (an overload, not a stale-read incident) was not read. |
| I5 | Mid-2013 cache invalidation misrouting at Facebook | Lu et al. | section 5.2 of "Existential Consistency", SOSP '15 | 2015 (event mid-2013) | https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/240-lu.pdf | one paragraph | 1 | `partial read` | raw. This is S11 in `written-sources.md`; the incident paragraph was read in full. |
| I6 | Diving Deep on S3 Consistency | Werner Vogels | All Things Distributed | 20 Apr 2021 | https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html | 1,938 words (stated on page) | 1 | `full text read` | raw. S15 in `written-sources.md`. Not an incident report; listed because it is the first-party account of a long-running class of customer-visible stale reads and how it was removed. |

### Candidates discarded or not reached

| Candidate | Why it is not used |
|-----------|--------------------|
| A dev.to post titled as a "postmortem" of a Cloudflare Workers KV inconsistency | Surfaced by search. Not on Cloudflare's own site, so not first-party. Not opened. Discarded. |
| GitLab infrastructure issue 3235, "Database Replication Lag from 10.2.0-RC2-ee Deploy" (https://gitlab.com/gitlab-com/infrastructure/issues/3235) | Surfaced by search as a first-party issue about replicas serving stale or missing data. Not opened (budget). A lead only; supports no claim. |
| "Fear No More: Embrace Eventual Consistency", Sean Cribbs, InfoQ (https://www.infoq.com/presentations/Embrace-Eventual-Consistency/) | Surfaced by search. Not opened; whether a transcript exists is unknown. Not recommended. |
| Kleppmann, "Transactions: myths, surprises and opportunities" (Strange Loop 2015) | Recalled from memory only; not searched for or confirmed this session. Not recommended. |
| Educational channels (ByteByteGo, Hussein Nasser and similar) on CAP or consistency | None confirmed this session, so none is listed. |

## 2. What each accessed source teaches

### T1. InfoQ panel on avoiding coordination (partial transcript)

- Armon Dadgar's framing: much of the strong-versus-eventual trade-off is about user and operator
  experience, not technical necessity. His example is infrastructure tooling that creates a cloud
  resource, immediately asks the provider to describe it, and is told it does not exist; the
  practical answer given to users is to run the command again. `[verified: read in source]`
- He says service discovery does not need strong consistency in the abstract (DNS is his example of
  a very large eventually consistent system), but eventually consistent systems are hard to debug
  because "the state doesn't exist in one place". `[verified: read in source]`
- He also notes a system with a strongly consistent core is still eventually consistent as a whole
  once agents and DNS caches at the edge are counted. `[verified: read in source]` This supports a
  point for the page: the guarantee a user gets is that of the weakest hop on the read path.
  `[derived]`
- Colm MacCárthaigh (AWS): Amazon began as a promoter of eventual consistency; S3 gradually gained
  stronger guarantees, driven largely by usability, because retry-until-visible patterns are fine
  for distributed-systems specialists and "incomprehensible" to most developers.
  `[verified: read in source]`
- His counter-example: Route 53 was built with an API that lets a caller poll until a change is in
  sync and so treat it as synchronous; he says that years later almost nobody uses it.
  `[verified: read in source]` Reading: offering a strong option is not the same as people using it;
  defaults decide. `[derived]`
- Peter Mattis (Cockroach Labs): the database distributes schema changes internally in an
  eventually consistent way, and he considers it essential that this is hidden so the user-visible
  model stays strongly consistent. `[verified: read in source]`
- Dadgar, later in the panel, says their eventually consistent gossip layer has produced about ten
  times as many bugs as their Raft implementation, and harder ones. `[verified: read in source]`
  (single keyword-matched passage; surrounding context not read).

### T2. Redpanda multi-region talk (partial transcript)

- The speaker presents a table of consistency levels against lower bounds on latency expressed in
  terms of network delay: linearizability is bounded below by the network delay for both reads and
  writes; eventual consistency can be served without waiting for a network round trip.
  `[verified: read in source]` The table itself is a slide and was not seen; the origin of the
  bounds is not stated in the passage read.
- Synchronous cross-region replication makes write latency depend on network delay and gives a
  recovery point of zero; asynchronous replication keeps writes fast and accepts possible loss of
  recent data. `[verified: read in source]`
- He uses PACELC as the reasoning frame and describes the product as currently choosing consistency
  over availability across regions. `[verified: read in source]` Vendor statement about its own
  product; not independently checked.

### T3. Terry's baseball talk

- Only the written version was read; see section 2.2 and 2.3 of `written-sources.md`. Nothing is
  claimed about what the video adds.

### T4, T5

- Not accessed. No claims.

## 3. Real incidents

Each entry: what happened, the mechanism, the fix, and how it relates to the page. All first-party.

### I1. GitHub, 21 to 22 October 2018: users served data hours out of date

- **What happened.** Maintenance on network equipment cut the link between a US East Coast network
  hub and the primary East Coast data centre for 43 seconds. The result was 24 hours and 11 minutes
  of degraded service, during which GitHub showed "information that was out of date and
  inconsistent". `[verified: read in source]`
- **Mechanism.** The failover tool (Orchestrator), finding a quorum without the East Coast primary,
  promoted West Coast databases. The East Coast databases held a few seconds of writes that had not
  been replicated west; the West Coast then took writes for about 40 minutes. Each side now had
  writes the other lacked, so neither could simply follow the other. `[verified: read in source]`
- **The stale-read phase.** After primaries were re-established in the east (11:12 UTC on 22
  October), "dozens" of read replicas were still multiple hours behind. Because read load was spread
  across a large pool, each request "had a good chance" of landing on a replica hours stale, so
  users saw inconsistent data as they moved around the site. Replication lag was growing, not
  shrinking, at peak load until more replicas were added. `[verified: read in source]`
- **The choice made.** GitHub states it deliberately chose data integrity over availability and
  recovery time: it paused webhooks and Pages builds and kept the site degraded instead of risking
  user data. `[verified: read in source]`
- **Fix and follow-up.** Restore from backup, resynchronise, fail back; reconcile the unreplicated
  writes by hand (one of the busiest clusters had 954); stop Orchestrator promoting primaries
  across regions; invest in fault injection. `[verified: read in source]`
- **Why it matters here.** It shows both halves of the trade-off in one event: asynchronous
  cross-region replication (chosen for latency) left unreplicated writes at failover, and replicas
  serving reads with no lag limit turned a recovery into hours of stale pages.
  `[derived]`

### I2. Twilio, 18 July 2013: cards charged repeatedly because a balance read was wrong

- **What happened.** 1.4% of customers were affected. Payments did not show in balances, automatic
  recharges fired repeatedly, and some accounts were suspended. `[verified: read in source]`
- **Mechanism.** In-flight account balances lived in a Redis primary with replicas. A network blip
  made all replicas request a full resynchronisation at once, overloading the primary. Engineers
  restarted it; it came up with a wrong configuration, lost all balance data, and started as a
  read-only replica of itself. With every balance reading as zero and unwritable, each billable
  event triggered a recharge of the customer's card, and the new balance could not be recorded, so
  the next event triggered another. `[verified: read in source]`
- **Fix.** Billing was shut down; balances were restored from an independent ledger in a separate
  relational database. Twilio then added fail-safes so that if balances are missing or cannot be
  written, the system neither charges cards nor suspends accounts, and planned real-time
  validation against the second ledger. `[verified: read in source]`
- **How it relates, and its limit as an example.** This is a wrong read (an empty store answering
  "zero") driving an irreversible external action, more than a classic replica-lag stale read. It
  illustrates the page's test for money: what does the system do when the value it reads is wrong
  or cannot be confirmed. Twilio's own word for the design was that it "failed dangerously".
  `[verified: read in source]` for the quote; the classification is `[derived]`.

### I3. AWS DynamoDB, US-EAST-1, 19 to 20 October 2025: a freshness check that had itself gone stale

- **What happened.** The regional DynamoDB endpoint's DNS record was left empty. DynamoDB API errors
  ran from 11:48 PM PDT on 19 October to 2:40 AM on 20 October, with knock-on effects on other
  services lasting until 2:20 PM. `[verified: read in source]`
- **Mechanism.** Independent workers ("DNS Enactors") apply generated DNS plans. Each checks once,
  at the start, that its plan is newer than the one in place. One worker was unusually delayed; by
  the time it applied its plan, much newer plans existed and another worker had applied one. AWS
  writes that the delayed worker's check "was stale by this time", so the old plan overwrote the
  new. The other worker's clean-up then deleted that old plan as obsolete, removing all addresses
  for the endpoint and leaving a state the automation could not repair. `[verified: read in source]`
- **Fix.** Manual restoration; the automation was disabled worldwide pending a fix for the race and
  added protections against applying incorrect plans. `[verified: read in source]`
- **How it relates.** Not a database consistency level, but the same shape as the scorekeeper in
  Terry's paper: read a value, decide, then write, with the read no longer true by the time of the
  write. A check is only as fresh as the moment it was made. `[derived]`

### I4. Slack: an explicit staleness limit on replicas (context, not an incident about staleness)

- Slack's Datastores team states that replicas can lag significantly under high write load, giving
  stale reads; that the acceptable lag "is dependent on the application"; and that Slack takes a
  replica out of service once it is more than one hour behind. `[verified: read in source]`
- Used here only as a first-party example of an operational bound on staleness. The surrounding
  incident was not read.

### I5. Facebook, mid-2013: invalidations sent to the wrong machines

- A bad configuration in the system that routes requests to cache machines meant invalidations were
  delivered to the wrong machine, so cached data stayed stale. It affected the 15% of users served
  from one region. The consistency monitor showed which region had received the bad configuration.
  Users noticed only as content from other regions failing to appear. `[verified: read in source]`
- The authors say the most common root cause of consistency problems they see is human error,
  usually misconfiguration, and that their defence is limiting blast radius plus fast detection.
  `[verified: read in source]`

### I6. Amazon S3: years of occasional stale reads, removed by design

- Not a single incident. Amazon's account is that S3 would, "in extremely rare circumstances",
  return an older version of an object; customers running analytics pipelines built separate
  tracking systems (Netflix's s3mper, Hadoop's S3Guard) to catch those cases; S3 was then changed
  to be strongly consistent for all requests. `[verified: read in source]`
- Lesson for the page: a rare anomaly is still an engineering cost for every client that cannot
  tolerate it, and at large scale "once in a billion requests" is several times a day.
  `[verified: read in source]` for the scale remark; the lesson is `[derived]`.

## 4. Numbers

All read in raw source text this session. None came through a digest.

| # | Number | Context | Source |
|---|--------|---------|--------|
| TN1 | 43 seconds of lost connectivity led to 24 hours 11 minutes of degraded service | GitHub, 21 to 22 Oct 2018 | I1 |
| TN2 | West Coast cluster took writes for "nearly 40 minutes" before the decision to fail forward; elsewhere the post says "30+ minutes" of data | GitHub. The post uses both figures. | I1 |
| TN3 | 954 unreplicated writes on one of the busiest clusters | GitHub; "a few seconds" of writes per cluster. | I1 |
| TN4 | "Dozens" of read replicas "multiple hours" behind after primaries were restored | GitHub, from 11:12 UTC on 22 Oct 2018; no exact lag given. | I1 |
| TN5 | Over five million webhook events and 80 thousand Pages builds queued; about 200,000 webhook payloads dropped after outliving an internal TTL | GitHub. | I1 |
| TN6 | MySQL clusters from hundreds of gigabytes to nearly five terabytes, each with up to dozens of read replicas | GitHub's description of its setup in 2018. | I1 |
| TN7 | 1.4% of customers affected | Twilio, 18 Jul 2013. | I2 |
| TN8 | Network loss at 1:35 AM PDT; services failing by 2:39 AM; anomalous charging reported 3:28 AM; billing shut down 4:10 AM | Twilio. So erroneous charging ran for under about 90 minutes after the restart at 2:42 AM. The last clause is `[derived]`. | I2 |
| TN9 | DynamoDB errors 11:48 PM PDT 19 Oct to 2:40 AM 20 Oct 2025; whole event ended 2:20 PM | AWS. | I3 |
| TN10 | Replicas removed from service when more than one hour behind | Slack, as described in 2023. | I4 |
| TN11 | 15% of users served from the affected region | Facebook, mid-2013. | I5 |
| TN12 | S3: "well over 100 trillion objects", "tens of millions of requests every second" | Amazon, April 2021. | I6 |
| TN13 | About ten times as many bugs in an eventually consistent gossip layer as in a Raft implementation | One panelist's informal estimate about his own company's code, 2019. Not a measurement. | T1 |
| TN14 | Panel length 46:34; Redpanda talk length 41:44 | Stated on the InfoQ pages. | T1, T2 |

## 5. Watch or read next

None of the videos below was watched. Recommendations rest on the text that was read.

**Beginner friendly**

1. **Doug Terry, "Replicated Data Consistency Explained Through Baseball"**, the written version
   (14 pages, about 25 minutes): https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf .
   Read in full. A video of the talk is linked from Microsoft's Cosmos DB documentation; it was not
   located or watched, and no length is known.
2. **GitHub, "October 21 post-incident analysis"** (stated as a 14-minute read):
   https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ . Read in full. The
   most concrete account found of what hours-stale replicas look like to users and of choosing
   integrity over availability.
3. **Martin Kleppmann's Cambridge "Distributed Systems" lectures** (YouTube playlist, URL in the
   access log). Not accessed this session; existence is confirmed in the library survey. Listed as
   a watch option on the strength of that survey entry and the same author's written post (S5 in
   `written-sources.md`), not on anything seen in the videos.

**Senior**

4. **InfoQ panel, "The Promises and Perils of Eschewing Distributed Coordination"** (46:34, with
   official transcript): https://www.infoq.com/presentations/panel-perils-distributed-coordination/ .
   About a third of the transcript was read. Worth it for practitioners from AWS, HashiCorp and
   Cockroach Labs arguing that the case for strong consistency is mostly about what developers and
   operators can reason about.
5. **AWS, "Summary of the Amazon DynamoDB Service Disruption" (October 2025)**:
   https://aws.amazon.com/message/101925/ . The DynamoDB section was read. A precise description
   of a check-then-act race where the check went stale.
6. **Kyle Kingsbury's Jepsen talks** (index: https://jepsen.io/talks). Titles confirmed only; no
   talk was accessed. Listed because the written Jepsen analyses (S13 in `written-sources.md`) are
   the reference for testing vendors' consistency claims. The ledger must say "not watched,
   recommended on the strength of the written analyses".

## 6. Open items for the fact checker

- **T1 date puzzle.** The InfoQ page is dated 8 August 2019, yet a panelist says S3 added
  "read-after-write consistency and then strong consistency". S3's strong consistency is, from
  memory, a December 2020 announcement. Either the wording is loose, the transcript was edited, or
  my memory of the date is wrong. Re-read the passage and check the S3 date before quoting it.
  `[unverified: memory]` for the 2020 date.
- **T1 and T2 event names.** "QCon New York 2019" and "QCon London 2023" come from related-content
  lists on the pages, not from a clear "Recorded at" line (it rendered as an image). Confirm.
- **T2 latency-bounds table.** It is a slide I did not see; only the speaker's description was
  read. Do not cite specific bounds from it.
- **I1 figures.** "Nearly 40 minutes" and "30+ minutes" both appear; choose one with its context.
  The post has an "Updated December 19, 2021" stamp; what changed is unknown.
- **I2.** Author name and the full timeline were not captured. The claim that balances read as
  zero is from the "Root Cause" section; re-check wording before describing it as a "stale read",
  which it strictly is not.
- **I3.** Only the DynamoDB section was read. Times are PDT as given by AWS.
- **I4.** Only one background paragraph was read; do not describe the incident itself from these
  notes.
- **T3 video.** Existence rests on link text on Microsoft's docs page; find the URL and confirm
  before listing it as a watch option.
- **T4, T5.** Nothing accessed. Any description of their content on the page would be from memory.
- **Coverage gap.** No transcript of a talk dedicated to choosing consistency levels was found
  within budget. No first-party incident was found where a stale permission read caused a
  disclosure, or where a stale inventory read caused overselling; the page's examples for those
  cases rest on the Zanzibar paper's description of the problem and on Brewer's constructed
  examples (both in `written-sources.md`), not on incidents.
