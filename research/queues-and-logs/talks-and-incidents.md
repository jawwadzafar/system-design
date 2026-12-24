# Talks, videos and incidents: "How do queues and logs work?"

Researcher pass over conference talks and first-party incident reports for the building-block page
`queues-and-logs` (step 18). Written sources are in `written-sources.md` in this folder (same
researcher, same session); its IDs (S1 to S21, X1 to X4) are used here for cross-reference. Date of
access for every URL: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** The strongest level reached for a talk is
  `transcript read`.
- Every page below was downloaded with a plain command-line client and its text (converted with
  `w3m`) was read directly, not through a summarising tool, unless the row says otherwise. Web
  search digests were used only to find candidates and support no claim.
- Slides and figures are images and were not seen. Where a speaker says "as you can see here",
  what was on the slide is unknown to me.
- Robots files were read before fetching: `www.infoq.com`, `slack.engineering` and
  `blog.cloudflare.com` have no rule against AI clients on the paths used (Cloudflare's file sets
  its content signals to yes). The DoorDash engineering sites returned 403 for the robots file
  itself; treated as a refusal, nothing fetched.
- Tags: `[verified: read in source]`, `[verified earlier: <file>]`, `[unverified: memory]`,
  `[derived]`, as in the written notes. Lines beginning **Quote for checking** are short extracts
  for the fact checker, not for the page.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length (if a fetched page states it) | Tier | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|--------------------------------------|------|--------------|-----------------|
| T1 | Tales of Kafka @Cloudflare: Lessons Learnt on the Way to 1 Trillion Messages | Matt Boyle, Andrea Medda (Cloudflare) | QCon London 2023; InfoQ page dated 8 Nov 2023 | 2023 | https://www.infoq.com/presentations/kafka-cloudflare/ | 32:21 | 2 | transcript read | Raw text of the full official InfoQ transcript, from "One trillion is" to the end of "What's Next?". The page shows no Q&A. Video not watched. Slides not seen. |
| T2 | How to Build a Reliable Kafka Data Processing Pipeline, Focusing on Contention, Uptime and Latency | Lily Mara (OneSignal) | InfoQ page dated 2 Jan 2024; topic tag "QCon New York 2023" | 2023 | https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/ | 49:33 | 2 | partial read | Raw text of these passages of the official transcript only: the definition of lag; "Apache Kafka" and "Kafka Partition"; the commit problem and the commit buffer; "Model Concession" (at-least-once); the per-row sub-queues; the lag incident and its diagnosis up to the discovery of the single row. Not read: the opening on the synchronous system, the shift of partitioning strategy, the resolution of the incident, Q&A. Video not watched. |
| I1 | Scaling Slack's Job Queue | Saroj Yadav, Matthew Smillie, Mike Demmer, Tyler Johnson | Slack Engineering blog, 6 Dec 2017 (page says updated 25 Jun 2020) | incident "about a year" before the post | https://slack.engineering/scaling-slacks-job-queue/ | page says "14 min read" | 1 | partial read | Opening, the incident paragraph, "Initial Job Queue System Architecture", "Architectural Problems", "Incremental Change or Full Rewrite?", "Enqueuing Jobs to Kafka" (design points 1 to 3), and by keyword the passages on the relay's use of offsets and on the Kafka cluster's configuration. Not read closely: the relay design, testing and rollout sections. Diagrams not seen. |
| I2 | Intelligent, automatic restarts for unhealthy Kafka consumers | Chris Shepherd, Andrea Medda | Cloudflare blog, 24 Jan 2023 (date from the page's metadata) | 2023 | https://blog.cloudflare.com/intelligent-automatic-restarts-for-unhealthy-kafka-consumers/ | page says "9 minute read" | 1 | partial read | From the top through "Problems" and the first paragraph of "Solution". The code and the closing sections not read. Diagrams not seen. |
| I3 | Summary of the AWS Lambda Service Event in Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary | event 13 Jun 2023 | https://aws.amazon.com/message/061323/ | n/a | 1 | not re-opened; `full text read` by the sync-or-async researcher (its I1) | Reused from `research/sync-or-async/talks-and-incidents.md`. |
| I4 | Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region | AWS | AWS post-event summary | event 25 Nov 2020 | https://aws.amazon.com/message/11201/ | n/a | 1 | not re-opened; `partial read` by the sync-or-async researcher (its I2) | Reused. |
| I5 | October 21 post-incident analysis | GitHub | GitHub Blog, 30 Oct 2018 | event 21 to 22 Oct 2018 | https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | page says "14 minutes" | 1 | not re-opened; `partial read` by the sync-or-async researcher (its I3) | Reused. |

### Candidates discarded or not reached

- **DoorDash, an account of RabbitMQ task-queue outages and the move to Kafka.** Site refused
  (robots request returned 403). `could not access`. Recalled only from memory; supports no claim.
- **"Kafka: A Modern Distributed System" (InfoQ presentation,
  https://www.infoq.com/presentations/kafka-controller-zookeeper/).** Seen only in a search digest
  (`secondary summary`); speaker and event not confirmed by me. Not fetched; cited nowhere.
- **Kreps, "I Heart Logs" (Strange Loop 2013) and any talk version of "The Log".** Not searched
  for beyond the written article, which could not be accessed (X1). Existence of the talk is model
  memory. Not listed as a pick.
- **PagerDuty's post on Kafka consumer health checks**, which I2 credits as its inspiration. I2
  links to it; it was not fetched.
- **Third-party posts describing a poison message halting a consumer group, or a rebalance loop.**
  A web search returned only personal blogs, vendor guides and a paywalled story. None is a
  first-party incident report by a named organisation; none was opened; none is cited.
- **Slack, "Slack's Outage on January 4th 2021".** Not about queues; not fetched this session.

---

## 2. What each accessed source teaches

### T1. Boyle and Medda, "Tales of Kafka @Cloudflare" (transcript)

- Their plain description of the parts: a cluster of brokers; topics split into partitions, which
  is how the system scales across machines; partitions replicated, at Cloudflare with a minimum
  replication factor of three; producers write, consumers read. `[verified: read in source]`
- **Why they adopted it**: to loosen coupling between teams. A new consumer (their audit log
  system) can listen to messages from several services without those services knowing it exists.
  `[verified: read in source]`
- **A cost the page should carry: messages nobody can process.** With no agreed message format,
  producers sent messages consumers could not read (a JSON blob missing expected keys). They moved
  to a strict schema and one message type per topic. `[verified: read in source]`
  **Quote for checking**: "It led to strong coupling and lots of unprocessable messages."
- **Lag, defined by practitioners**: the delay between a message being produced to a partition and
  being consumed; they set objectives on it. `[verified: read in source]`
- **Two offsets**: the current (latest) offset of a partition and the offset the consumer last
  committed. Equal means nothing new has arrived; committed not advancing while the latest does
  means the consumer is stuck. `[verified: read in source]`
- **Connected is not the same as consuming.** A health check that only asks "can I reach the
  broker" passes for a consumer that is alive but stuck; they changed the check to compare offsets
  between runs. `[verified: read in source]`
- **A backlog they could not see into**: a new consumer pushing audit logs to storage fell behind
  and breached its objective; they had no measurements inside the consumer to tell whether reading,
  transforming or writing was slow, and added metrics and tracing during the incident.
  `[verified: read in source]`
- **More partitions and more consumers did not help** their email pipeline keep up; consuming in
  batches did. `[verified: read in source]` No before-and-after measurement is given beyond the
  figures in section 4.

### T2. Mara, "How to Build a Reliable Kafka Data Processing Pipeline" (transcript, part)

- **What the queue bought them**: with requests written to Kafka first, a spike only makes more
  messages wait; the database behind sees a rate with a known upper bound. `[verified: read in
  source]`
- **The new thing to measure**: the number of messages waiting, which they call lag. Lag is per
  partition, and in practice one partition or a group of them lags, not all evenly. `[verified:
  read in source]`
- **The log, said for a newcomer**: consuming does not remove the message; what changes is a
  pointer. Committing advances the pointer. Several consumers can each read every message.
  `[verified: read in source]`
  **Quote for checking**: "the messages don't actually get deleted from Kafka's data structures"
- **Why a single position makes concurrent processing dangerous.** If a consumer works on messages
  0 to 3 at once and finishes 0 and 3 first, committing 3 tells Kafka that 1 and 2 are done as
  well; a crash then loses them. Their fix: an in-memory "commit buffer" that only commits the
  longest finished run from the front. `[verified: read in source]`
  **Quote for checking**: "it only stores the greatest message that has been committed"
- **The concession**: this is at-least-once; the same message will be read more than once and the
  system must be designed for it. They stored the Kafka offset in the database row and compared it
  on write. `[verified: read in source]`
  **Quote for checking**: "It will happen. You need to design your system to account for this
  possibility."
- **Order within a key inside one partition**: to process a partition concurrently without
  reordering updates to the same row, they hash the row id to one of several in-memory queues, each
  with a single processor. `[verified: read in source]`
- **Lag feeds on itself**: under lag their consumers asked Kafka for too many messages, ran out of
  memory and fell over, which raised the lag. The fix was a cap on messages held in memory, after
  which the consumer stops asking. `[verified: read in source]` This is a bounded buffer on the
  consumer side.

### I2. Cloudflare, "Intelligent, automatic restarts for unhealthy Kafka consumers" (article, part)

- A first-party restatement of the model for a general reader: a topic is an ordered log, each
  message has an increasing offset, messages are not deleted on reading, consumers with different
  ids each read everything and can replay. `[verified: read in source]`
- Committing an offset is how a consumer reports that it has processed up to a message.
  `[verified: read in source]`
- **Lag** as they use it: how far behind the newest message the consumer is. A service that is
  not committing offsets while messages arrive is in a bad state and accumulates lag.
  `[verified: read in source]`
- **Rebalance, and a way it goes wrong**: when a consumer joins or leaves, partitions are
  reassigned and each consumer is told to stop. In their client library, a consumer that did not
  acknowledge this waited forever on a partition it no longer owned. `[verified: read in source]`
  See incident I2 in section 3.

---

## 3. Real incidents

### I1. Slack, about a year before December 2017: a backlog fills the queue's own store

- **What happened.** A significant production outage caused by the job queue. `[verified: read in
  source]`
- **Mechanism.** Contention in the database layer slowed job execution. Jobs were enqueued faster
  than they were finished, so the queue (kept in Redis, in memory) grew until Redis reached its
  configured memory limit. With no free memory, new jobs could not be enqueued, so every Slack
  operation that depended on the job queue failed. `[verified: read in source]`
- **Why it did not recover on its own.** Dequeuing a job also needed a little free memory (to move
  the job to an in-flight list). So even after the database problem was fixed the queue stayed
  locked up. `[verified: read in source]`
  **Quote for checking**: "the job queue remained locked up and required extensive manual
  intervention to recover"
- **Fix.** Kafka was placed in front of Redis as a durable buffer, with a relay that moves jobs
  from Kafka to Redis and advances its offset only after the write to Redis succeeds.
  `[verified: read in source]`
- **What the post does not give.** The date, the duration and any count of lost or delayed jobs.
  "About a year ago" from a post dated 6 December 2017 is all it says. Do not state a year more
  precise than that, and do not state a duration.
- **Why it matters for this page.** It shows a queue with a hard bound nobody had chosen: memory.
  At the bound the producers failed (the caller did see the failure, at last), and the design
  needed room in the store to remove work from it. It also shows a team using a log as the buffer
  in front of a queue. `[derived]`

### I2. Cloudflare, before January 2023: a health check and a rebalance restart each other

- **What happened.** After rolling out a health check that restarts a consumer whose committed
  offset has stopped moving, Cloudflare saw cascading failures: one replica reported unhealthy,
  then the others. `[verified: read in source]`
- **Mechanism.** Each replica remembered, in memory, the last committed offset per partition. A
  rebalance moved partitions between replicas. A replica that had lost a partition still held its
  old entry, saw no change in it, and declared itself unhealthy. Its restart triggered another
  rebalance, which did the same to other replicas. `[verified: read in source]`
  **Quote for checking**: "would in-turn trigger another rebalancing in Kafka causing other
  replicas to face the same issue"
- **Fix.** Rebuild the in-memory map on each rebalance so a replica tracks only the partitions it
  currently owns. `[verified: read in source]`
- **What the post does not give.** A date for the incidents, a duration or an impact figure. It is
  an engineering article, not a dated post-incident report.
- **Why it matters for this page.** A rebalance changes who owns what, so anything a consumer
  remembers about "its" partitions is wrong afterwards; and restarts cause rebalances, so a remedy
  that restarts consumers can feed the problem. `[derived]`
- The same post describes the earlier fault the check was built for: after a rebalance, a consumer
  that missed the instruction waited indefinitely on a partition it no longer owned, a deadlock
  cleared only by a manual restart. `[verified: read in source]`

### OneSignal (from talk T2, not a written incident report): one key stalls a partition

- **What happened.** Intermittent pages for high lag on a Kafka topic, with consumer CPU low and
  database connections idle. `[verified: read in source]`
- **Mechanism as far as read.** Almost all updates on the affected consumer came from one customer
  and, within that, one row. Because updates to one row are processed one at a time to keep their
  order (see T2), a flood for a single row occupied its single processor while the rest of the
  consumer did almost nothing. `[verified: read in source]` for the observations; the causal
  sentence joins two passages and the part of the talk that resolves the incident was **not read**,
  so treat the full mechanism as `[derived]`.
- **Figures.** See section 4. All are the speaker's round illustrations ("maybe 500 updates per
  second") under a made-up customer name.
- **Use.** A lead for "ordering has a price: one hot key blocks what is behind it". It is a talk,
  not a first-party written report; do not present it as a dated incident.

### Reused from `sync-or-async` without re-opening

These three are on the published page already. Cite them here only if this page needs the
mechanism again, and do not retell them.

- **I3, AWS Lambda, 13 June 2023.** Synchronous invocations recovered by 1:45 PM PDT; Lambda then
  worked through the backlog of asynchronous events until 3:37 PM PDT. `[verified earlier:
  research/sync-or-async/talks-and-incidents.md]`
- **I4, Amazon Kinesis, 25 November 2020.** A local buffer meant to make a call best-effort filled
  during a long outage; servers blocked on it, or ran short of memory. `[verified earlier:
  research/sync-or-async/talks-and-incidents.md]`
- **I5, GitHub, 21 to 22 October 2018.** Over five million webhook events and 80 thousand Pages
  builds were queued when processing resumed; about 200,000 webhook payloads had outlived an
  internal time-to-live and were dropped. `[verified earlier:
  research/sync-or-async/talks-and-incidents.md]`

### What was looked for and not found

A first-party, dated incident report in which **a poison message**, **a redelivery storm after a
visibility timeout**, or **a consumer-group rebalance loop** is named as the cause, with figures.
None was found among sites that could be read. The mechanisms are documented by the vendors (S7,
S14, S18 in the written notes) and Amazon says it has seen the timeout case, but without a dated
event. The page should describe these as mechanisms and not claim an incident.

---

## 4. Numbers

| # | Figure | What it measures | Source, date | Read how |
|---|--------|------------------|--------------|----------|
| T-N1 | over 1.4 billion jobs on the busiest days; peak 33,000 a second | Slack's job queue throughput | I1, post dated 6 Dec 2017 | source text |
| T-N2 | 16 brokers; 32 partitions per topic; replication factor 3; retention 2 days | Slack's Kafka cluster for the job queue (a 0.10 release, on i3.2xlarge machines) | I1, 6 Dec 2017 | source text |
| T-N3 | "a few milliseconds to (in some cases) several minutes" | Range of Slack job execution times | I1, 6 Dec 2017 | source text |
| T-N4 | one trillion messages in under 6 years | Inter-service messages through Cloudflare's Kafka, as the speaker states | T1, QCon London 2023 | transcript text |
| T-N5 | average 250 messages a second, spikes of 500 | Cloudflare's audit-log pipeline after the fix | T1, 2023 | transcript text |
| T-N6 | spikes of 40 a second that the consumer could not keep up with; later over 10,000 messages cleared "in a matter of seconds" | Cloudflare's email pipeline before and after batch consuming. The first figure is what overwhelmed an expensive per-message operation | T1, 2023 | transcript text; loosely stated by the speaker |
| T-N7 | 10 minutes | Expiry of the one-time-password emails that made the lag matter | T1, 2023 | transcript text |
| T-N8 | "hundreds" of partitions on some topics | Cloudflare | I2, 24 Jan 2023 | source text |
| T-N9 | about 500 updates a second from one customer against 30 for the next largest | OneSignal lag incident | T2, 2023 | transcript text; the speaker says "maybe", an illustration |
| T-N10 | 11:49 AM, 1:45 PM, 3:37 PM PDT; 801 seconds | AWS Lambda event times and peak EventBridge delivery latency | I3, 13 Jun 2023 | not re-read; from the sync-or-async notes |
| T-N11 | over five million webhook events; 80 thousand Pages builds; about 200,000 payloads dropped; 24 hours 11 minutes | GitHub incident | I5, Oct 2018 | not re-read; from the sync-or-async notes |

No number in this file was read only through a tool's digest.

---

## 5. Watch or read next

None of these was watched. Lengths are those the fetched pages state.

**Beginner friendly**

1. **Lily Mara, "How to Build a Reliable Kafka Data Processing Pipeline" (InfoQ, 49:33, with
   transcript).** Explains lag, the moving pointer, partitions and why committing out of order
   loses messages, from a real system, in plain language. Access: `partial read` of the
   transcript.
2. **Cloudflare, "Intelligent, automatic restarts for unhealthy Kafka consumers" (article, 9
   minute read).** A short first-party account of offsets, lag and rebalancing, and of a remedy
   that made things worse before it made them better. Access: `partial read`.

**Senior**

3. **Boyle and Medda, "Tales of Kafka @Cloudflare" (QCon London 2023, InfoQ, 32:21, with
   transcript).** What goes wrong once many teams share a log: unreadable messages, invisible lag,
   stuck consumers. Access: `transcript read`.
4. **Slack, "Scaling Slack's Job Queue" (article, 14 min read).** A queue that locked itself up
   when full, and the choice to put a log in front of it instead of replacing it. Access:
   `partial read`.

---

## 6. Open items for the fact checker

1. T2 is a `partial read`. The OneSignal incident's resolution was not read; the page must not
   state its cause beyond what section 3 marks as verified.
2. T2's event: the InfoQ page tags it "QCon New York 2023" and dates the page 2 Jan 2024. I did not
   find the words "Recorded at" followed by an event name in the extracted text. Confirm the event
   before naming it.
3. I1: the post gives no date for the outage beyond "about a year ago". Confirm that the page says
   no more than that.
4. I2: the publication date (24 Jan 2023) comes from the page's embedded metadata, not from
   visible text. The incidents it describes are undated.
5. T-N6: the speaker's figures are loose; if used, quote them as the speaker's.
6. I3 to I5 were not re-opened. Their figures are the sync-or-async researcher's.
7. Lag is defined here by practitioners (T1, T2, I2) and in two slightly different ways: a time
   delay (T1, I2) and a count of waiting messages (T2). The page should say which it means.

---

## 7. Could not source

- A first-party, dated incident report caused by a poison message.
- A first-party, dated incident report caused by redelivery after a visibility timeout or
  acknowledgement deadline.
- A first-party, dated incident report of a consumer-group rebalance loop with duration and impact.
  (I2 describes the mechanism at Cloudflare but gives no date or figures.)
- DoorDash's RabbitMQ account: site refused.
- Any talk by Jay Kreps on the log: not confirmed, not accessed.
- The date, duration and impact of the Slack job queue outage: the post does not state them.
