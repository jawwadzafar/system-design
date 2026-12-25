# Talks, videos and incidents: "A queue or a log?"

Researcher pass over conference talks and first-party incident reports for the decision page
`queue-or-log` (step 39). Written sources are in `written-sources.md` in this folder (same
researcher, same session); its IDs (W1 to W33, X1 to X9, N1 to N35) are used here for
cross-reference. Date of access for every URL: 2026-12-25.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** The strongest level a talk can reach is
  `transcript read`; the one talk opened in this session reached `partial read` of its official
  transcript.
- Every page below was downloaded with a plain command-line client (default client name,
  redirects not followed automatically) and its text, converted with `w3m`, was read directly,
  not through a summarising tool. Web search digests were used only to find candidates and
  support no claim.
- Slides, charts and diagrams are images and were not seen.
- Robots files were read before fetching. No rule against AI clients or against the paths used:
  `www.infoq.com`, `www.honeycomb.io`, `www.usenix.org`, `dvla.github.io`, `status.circleci.com`
  (disallows only `/api/` and `/embed/`), `buttondown.com` (disallows `/emails/` and `/api/`),
  `monzo.com`, `www.atlassian.com`, `www.prequel.co`, `brandur.org`. No robots file (404):
  `status.axinom.com`. Refusals and failures are listed under "Candidates discarded or not
  reached".
- Several incidents below come from engineering articles logged in `written-sources.md`. They are
  placed here because they are first-party accounts of something going wrong; the access level is
  the one recorded there.
- Tags: `[verified: read in source]`, `[verified earlier: <file>]`, `[unverified: memory]`,
  `[derived]`, as in the written notes. Lines beginning **Quote for checking** are short extracts
  (under 25 words) for the fact checker, not for the page.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event or publisher | Year | URL | Length (if a fetched page states it) | Tier | Access level | How it was read |
|----|-------|---------|--------------------|------|-----|--------------------------------------|------|--------------|-----------------|
| T1 | From Zero to a Hundred Billion: Building Scalable Real-Time Event Processing at DoorDash | Allen Wang (DoorDash) | QCon Plus, November 2022; InfoQ page dated 9 Jun 2023 | 2022 | https://www.infoq.com/presentations/doordash-event-system/ | 48:54 | 2 | `partial read` | Raw text of these parts of the official InfoQ transcript: from the start through "Proxy Enhancements" and the first two paragraphs of "Event Processing with Flink"; in the questions and answers, the exchanges on retries and dead-letter queues, on SNS and SQS against Kafka, and on Pulsar. Not read: the stream-processing, warehouse, self-serve and "Beyond the Architecture" sections. Video not watched. Slides not seen. DoorDash's own sites refuse AI clients; this transcript is published by InfoQ, which permits, and is read for what it says itself. |
| T2 | Nonconformist Resilience: DB-backed Job Queues | John Mileham (Betterment) | QCon (the InfoQ page says "Recorded at" QCon and shows the date 12 Sep 2017; the city was seen only in a search listing) | 2017 | https://www.infoq.com/presentations/betterment-delayed-job/ | 43:30 | 2 | `abstract only` | The page's summary and speaker note. The page carries no transcript. |
| T3 | What Does "High Priority" Mean? The Secret to Happy Queues | Daniel Magliola (IndeedFlex) | SREcon23 Americas (USENIX) | 2023 | https://www.usenix.org/conference/srecon23americas/presentation/magliola | not stated on the part read | 2 | `abstract only` | The abstract on the USENIX page. No transcript found. |
| R1 | Tales of Kafka @Cloudflare: Lessons Learnt on the Way to 1 Trillion Messages | Matt Boyle, Andrea Medda (Cloudflare) | QCon London 2023 | 2023 | https://www.infoq.com/presentations/kafka-cloudflare/ | 32:21 | 2 | not re-opened; `transcript read` by the `queues-and-logs` researcher (its T1) | Reused from `research/queues-and-logs/talks-and-incidents.md`. |
| R2 | How to Build a Reliable Kafka Data Processing Pipeline, Focusing on Contention, Uptime and Latency | Lily Mara (OneSignal) | InfoQ, QCon New York 2023 | 2023 | https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/ | 49:33 | 2 | not re-opened; `partial read` by the `queues-and-logs` researcher (its T2) | Reused. |

### First-party incident reports and accounts

| ID | Title | Author | Publisher and date | Incident date | URL | Tier | Access level | How it was read |
|----|-------|--------|--------------------|---------------|-----|------|--------------|-----------------|
| I1 | Incident Report: Exercises, Cleanups, and Evacuations | Honeycomb (author not captured) | Honeycomb blog; page metadata gives 25 Feb 2026 | 5 Dec 2025, with recovery steps to 17 Dec 2025 | https://www.honeycomb.io/blog/incident-report-exercises-cleanups-and-evacuations | 1 | `partial read` | From the summary through the Monday recovery work on the damaged partition. Not read: the later recovery days, the analysis and the lessons sections. |
| I2 | Improving our dead-letter queues (page subtitle: lessons about dead letter retention limits and alarm configuration) | Tom Collins (DVLA) | DVLA engineering blog, 10 Mar 2023 | not dated in the post | https://dvla.github.io/posts/2023-03-improving-our-dead-letter-queues/ | 1 | `partial read` | From the top through the account of the loss, the recovery and the first alarm design. Not read: the later alarm designs and the closing. |
| I3 | Why we chose Kafka for the Trello socket architecture | Trello (Atlassian) | 29 Mar 2018 | the months before the post | as W31 | 1 | `partial read` (W31) | See W31. |
| I4 | SQL Maxis: Why We Ditched RabbitMQ And Replaced It With A Postgres Queue | Prequel | 11 Apr 2023 | not dated in the post | as W29 | 1 | `partial read` (W29) | See W29. |
| I5 | Postgres Job Queues & Failure By MVCC | Brandur Leach (Heroku) | personal site, 18 May 2015 | not dated in the post | as W3 | 2 | `partial read` (W3) | See W3. |
| I6 | How Apache Pulsar is Helping Iterable Scale its Customer Engagement Platform | Greg Methvin (Iterable) | InfoQ, 30 Nov 2020 | not dated | as W32 | 1 | `partial read` (W32) | See W32. |
| I7 | Delay in Job Start Time (incident report) | CircleCI | CircleCI status page; report posted 12 Sep 2022 | 19 Jul 2022 | https://status.circleci.com/incidents/khp3zkvprtp3 | 1 | `full text read` | The whole post-incident text on the status page. |
| I8 | Honeycomb Incident Report: Kafka Maintenance on May 4 and 7, 2026 | Honeycomb | Honeycomb blog; page metadata gives 19 Jun 2026 | 4 and 7 May 2026 | https://www.honeycomb.io/blog/honeycomb-incident-report-kafka-maintenance-on-may-4-7-2026 | 1 | `partial read` | The summary and the first section on what the maintenance was and how it was communicated. The rest not read. |
| R3 | Scaling Slack's Job Queue | Slack Engineering | 6 Dec 2017 | "about a year" before the post | https://slack.engineering/scaling-slacks-job-queue/ | 1 | not re-opened; `partial read` by the `queues-and-logs` researcher (its I1) | Reused. |
| R4 | Summary of the AWS Lambda Service Event in Northern Virginia (US-EAST-1) Region | AWS | post-event summary | 13 Jun 2023 | https://aws.amazon.com/message/061323/ | 1 | not re-opened; `full text read` by the `sync-or-async` researcher (its I1) | Reused; already on the published `sync-or-async` page. |

### Candidates discarded or not reached

- **LinkedIn, "Kafkaesque Days at LinkedIn" (parts 1 and 2).** The old address redirects to
  `www.linkedin.com`, which refuses AI clients by name. Redirect not followed. `could not access`.
- **DoorDash, written account of RabbitMQ and Celery outages and the move to Kafka; and the
  Kafka Summit talk of the same name.** DoorDash's sites refused an earlier researcher; not
  retried. The talk was seen only as a search-result title on a video host and a slide host
  (uploader not confirmed); not fetched. `could not access`. Supports no claim.
- **Uber, "Building Reliable Reprocessing and Dead Letter Queues with Kafka".** HTTP 406.
  `could not access`.
- **Amplitude, status-page post-mortem said by a search digest to describe queued data lost to a
  short retention setting.** The status site now serves an empty application shell to a plain
  client (no robots file, no incident text). `could not access`; the digest's claim is
  `secondary summary` and supports nothing.
- **CircleCI's 2015 outage write-up and later blog post-mortems on `circleci.com`.** Content
  signal says no to AI training. Not fetched. (I7 is on the separate status-page host.)
- **Axinom, "RabbitMQ service degradation", April 2025**
  (https://status.axinom.com/incidents/5kjfr7dltb1f). Read in part. A plugin's configuration in
  the cluster became corrupted and the fix was to move definitions and messages to a new cluster.
  It affected only newly created environments and says little about the choice this page makes.
  Not used.
- **Buttondown, public post-mortem "external events backlog", March 2025**
  (https://buttondown.com/blog/incident-0016). Read. The backlog was in a mail server's own
  database of pending messages, not in a queue or log product. Not used.
- **Wix (Natan Silnitsky), talks on Kafka across many services.** Found only on a slide host and
  a podcast page; no official transcript located. Not fetched. Not recommended.
- **Shopify, "How Shopify Is Scaling Up Its Redis Message Queues".** Seen only as a slide-host
  listing. Not fetched.
- **InfoQ, "Compiling Workflows into Databases" (DBOS).** Seen in a search listing as a talk
  with transcript. Not fetched: a vendor talk, and W7 already covers the vendor's claims.

---

## 2. What each accessed source teaches

### T1. Wang, DoorDash's event system (transcript, part)

- **Why they chose a log.** Their older pipelines each carried one kind of event over mixed
  transports and several queueing systems, which made latency, cost and bottlenecks hard to
  control. The replacement puts Kafka in the middle so that producers are separated from
  consumers and any team can attach its own processing to the same events. (Sections "Real Time
  Events Use Case at DoorDash" and "Introducing Iguazu") `[verified: read in source]`
- **Scale and loss tolerance, stated together.** Hundreds of billions of events a day; these are
  analytical events, for which the speaker says loss under 0.1 percent is typically acceptable.
  ("Introducing Iguazu"; "Simplify and Optimize Event Producing") `[verified: read in source]`
  The page must not present the throughput without the tolerance.
- **Batching is what makes the log cheap.** Broker load follows the rate of produce requests, not
  the rate of events, so they batch through a proxy and accept a small delay. ("Leveraging Kafka
  REST Proxy") `[verified: read in source]`
- **A plain consumer's limits**, as the speaker lists them: where to commit the position, where
  to keep state, and parallelism capped by the partition count. ("Event Processing with Flink")
  `[verified: read in source]`
- **Bad messages on a log.** Asked how failed events are handled, the speaker's answer is a
  dead-letter topic that the application reads again, with limits on attempts and duration.
  (Questions and answers) `[verified: read in source]`
- **Queue or log, in the speaker's words.** He describes the notification-and-queue pairing as
  point-to-point messaging and Kafka as built for streaming: consumption and commits are by
  batch, not by message, and separate consumers of one topic do not affect each other. The
  session host adds, from his own use, that a consumer joining late on the notification-and-queue
  pairing gets no history. (Questions and answers) `[verified: read in source]`
  **Quote for checking**: "Data fanout is a very good use case of Kafka."
- **Why not a system that does both.** They stayed with Kafka over Pulsar for simpler operation;
  the speaker's view is that supporting both models adds layers to run. (Questions and answers)
  `[verified: read in source]` This is one team's 2022 opinion; Iterable (W32) chose the other
  way.

### T2. Mileham, database-backed job queues at Betterment (abstract only)

- The summary says the talk presents Betterment's use of a database-backed job queue for three
  things: enqueueing in the same transaction as the data, safe retry with exponential backoff,
  and a storage model that makes monitoring against a time target simple.
  `[verified: read in source]` for the summary only. Nothing else from the talk is known to me
  and it supports no claim beyond "a financial company gave a talk in favour of the jobs table".

### T3. Magliola, queues named by latency (abstract only)

- The abstract's claim: urgent jobs running late is a common, recurring problem, and the remedy
  the talk offers is to manage queues by the latency they must meet. `[verified: read in source]`
  for the abstract only. A lead for the page's defences section (queues per latency class, in
  line with RabbitMQ's own advice in W25 to use separate queues instead of priorities
  `[derived]`); supports no claim on its own.

### R1 and R2 (reused, not re-opened)

- Cloudflare adopted Kafka so that a new consumer could listen without producers knowing; they
  later found that more partitions and more consumers did not help one pipeline keep up, and
  that batch consumption did. `[verified earlier: research/queues-and-logs/talks-and-incidents.md]`
- OneSignal: updates for one row are processed in order, so a flood for one row stalled its
  share of a partition while the rest of the consumer was idle.
  `[verified earlier: research/queues-and-logs/talks-and-incidents.md]` (that file marks the full
  mechanism as partly derived).

---

## 3. Real incidents

### I1. Honeycomb, 5 December 2025: brokers removed, partitions left without a leader

- **What happened.** A major outage in Honeycomb's EU region. For multiple hours all event
  ingestion endpoints were down; most of the remaining time was a degraded mode affecting one
  data type; the last recovery steps ran until 17 December 2025. (Summary)
  `[verified: read in source]`
- **Mechanism.** After a planned disaster-recovery exercise, a clean-up step in the runbook
  deliberately destroyed Kafka brokers. The step had gone fine in pre-production. In production
  it left multiple topic partitions with no leader at all. Three things were damaged: the topics
  carrying ingested events (some partitions irreversibly), the topics some consumer groups used
  to record their positions, and metadata topics used by Kafka and by the vendor's add-ons for
  tiered storage. (Paragraphs after the summary) `[verified: read in source]`
- **Why the damage spread.** Their query engine relies on Kafka's offsets to know what it has
  processed. When every broker holding a partition is lost, the election that follows can roll
  offsets back, which breaks the engine's ingestion for that partition. The ingest service,
  buffering events for the broken partitions, ran out of memory and went into a crash loop; it
  recovered when those partitions were marked read-only for producers. (Same section)
  `[verified: read in source]`
- **Extent.** Roughly a third of partitions were affected; one had complete data loss, which the
  report puts at roughly 2.5 percent of the cluster. `[verified: read in source]`
- **A second failure during recovery: disk.** Broker disks were filling; they reduced local
  retention, intending tiered storage to hold the rest. Next morning usage had not improved:
  they estimated 5 percent of disk lost per hour with 30 percent free, set a rule to stop all
  ingestion at 95 percent used, and did stop it at about 7 a.m. Pacific with 5.07 percent free.
  Turning tiered storage off freed the space at once, and ingestion was reopened.
  `[verified: read in source]`
- **A consumer that had silently stopped.** Repairing two broken internal topics (one of them
  the consumer-offsets topic) made the service that evaluates objectives report about 18 hours
  of late data: it had been unable to see new data and nothing had flagged it.
  `[verified: read in source]`
- **What the part read does not give.** The exact hours of the ingestion outage, and the
  report's own conclusions.
- **Why it matters for this page.** A self-run log is a cluster with its own leader elections,
  internal topics and disk; an operation on brokers took down everything that wrote to it, and
  consumers' saved positions were part of what broke. `[derived]`

### I2. DVLA (date not given; post of March 2023): a dead-letter queue's own retention deleted the messages

- **What happened.** More than 20 messages the team calls critical landed on an SQS dead-letter
  queue. An alert reached a person quickly. The person did not take the right action. The
  messages stayed for 14 days, reached the service's maximum retention and were deleted. The loss
  was discovered several weeks later. (The bulleted timeline) `[verified: read in source]`
- **Mechanism.** The handler called an outside API; when it was unavailable, messages went to
  the dead-letter queue. SQS keeps any message, on a dead-letter queue as on any other, for at
  most 14 days. The alarm fired when the queue first went above zero and did not fire again
  while it stayed above zero, even though messages arrived in several phases.
  `[verified: read in source]`
- **Recovery.** They rebuilt the lost messages by checking every source record from the period
  against the target system. The post says this was luck: without a source record the messages
  would have been gone. `[verified: read in source]`
- **Fix.** Alarms that repeat while messages remain (the later designs were not read).
- **Why it matters for this page.** A dead-letter queue is a queue, with a queue's retention; a
  parked message is on a clock. It is the queue-side twin of a log's retention expiring unread
  data. `[derived]`
  **Quote for checking**: "the messages hit the maximum retention limit and were deleted"

### I3. Trello, before March 2018: a broker cluster that failed on network interruptions

- **What happened.** In the month before they switched, Trello had 4 outages caused by RabbitMQ.
  (W31, results) `[verified: read in source]`
- **Mechanism, as they describe it.** A single instance failure or a network interruption could
  bring down a whole cluster, with outcomes ranging from split-brain to complete failure;
  recovery usually meant resetting the cluster, which forced them to drop every websocket and
  make clients reconnect. Separately, each websocket process made its own transient queue and a
  binding per subscription; when many sockets dropped at once, the flood of binding changes made
  the cluster unresponsive. (W31, "the problems") `[verified: read in source]`
- **Fix.** Moved the fan-out to Kafka. They also considered a notification service with queues,
  a managed stream and Redis streams and record why each was rejected. No Kafka outage in the
  first period after the switch, which they give as "over a month". `[verified: read in source]`
- **Caution.** This is RabbitMQ as it was in 2017 and 2018, used for fan-out with thousands of
  short-lived queues, which is closer to a log's job than a queue's. Do not generalise to
  current versions or to job queues. `[derived]`

### I4. Prequel (date not given; post of April 2023): prefetch held jobs behind hour-long work

- **What happened.** A customer reported transfers delayed by up to a few hours, some cancelled
  as stale. The queue showed no large backlog and workers looked healthy. (W29)
  `[verified: read in source]`
- **Mechanism.** Each RabbitMQ consumer fetched the next message while working on the current
  one. Their jobs can run for hours, so a prefetched job waited that long on a busy worker while
  other workers were free. They found no setting that stopped it: a prefetch count of 1 still
  held one, and 0 meant no limit. (W29) `[verified: read in source]`
- **Fix.** Replaced the broker with a single PostgreSQL table and row locks; half a day of work.
- **Caution.** The post says they may have been "holding it wrong", and it does not say which
  RabbitMQ version. `[verified: read in source]` Their reading of the prefetch setting was not
  checked against RabbitMQ's documentation.
- **Why it matters.** Shows a queue broker's default tuned for many short messages meeting a
  workload of few long ones; and a team at "thousands of jobs every day" for whom a table was
  enough. `[derived]`

### I5. Heroku (date not given; post of May 2015): one long transaction stalls a jobs table

- **What happened.** The job queue grew to 10,000 jobs and kept growing; internal components
  stopped receiving updates. Workers looked healthy. After close to an hour the cause was found:
  a transaction another team had left open, for analytics, on a database follower. Ending it
  cleared the backlog at once. (W3, opening) `[verified: read in source]`
- **Mechanism.** See `written-sources.md` 2.2: dead rows that cannot be vacuumed while an old
  transaction is open, and a claim query that must walk past them.
- **Fix and lessons, per the author.** A supervisor that ends long transactions; statement
  timeouts; not sharing the database across team boundaries. A changed claim query roughly
  doubled the time the queue survived in their test and did not remove the fault. (W3, "Lessons
  learnt" and the paragraph after the patched-version charts) `[verified: read in source]`
- **Follow-up.** Heroku did not replace the database queue. (W4) `[verified: read in source]`
- **Caution.** The opening of W3 tells the event in the second person, as a scene ("your job
  queue has spiked"), and the article then says the problem was first noticed in production. The
  figures in "What happened" are from that scene. Present it as the author's account of the
  fault, not as a dated incident record.

### I6. Iterable (before November 2020): expiring delays trigger the broker's flow control

- **What happened.** At high load their RabbitMQ brokers frequently slowed publishers, causing
  delays and request failures elsewhere. (W32, limitations) `[verified: read in source]`
- **Mechanism.** They used message time-to-live for retries and for deliberate delays. When many
  expired together the broker tried to deliver them all at once, ran short of memory, and
  applied flow control to ordinary producers. `[verified: read in source]`
- **Outcome.** Moved the work queues to Pulsar over about six months. `[verified: read in source]`
- **Why it matters.** Delay built from time-to-live is a second queue in disguise, and its
  release is a burst. `[derived]`

### I7. CircleCI, 19 July 2022: job starts tied to a loaded database (weak fit)

- **What happened.** From 20:02 to 21:47 UTC customers saw job starts delayed by up to 10
  minutes; a smaller number had jobs stuck as queued or started. `[verified: read in source]`
- **Mechanism.** A database cluster showed rising read load from about 18:55, traced to an
  unusually high volume of requests from one API endpoint; by 20:12 connection pools were
  saturated. Services with hung connections were restarted at 21:15 and processing was normal
  by 21:25. `[verified: read in source]`
- **Fix planned.** Decouple job execution from that database; tighten rate limits between
  services. `[verified: read in source]`
- **Use with care.** The report does not say the queue itself was a database table. It supports
  only the narrower point that work dispatch sharing a database with other traffic inherits that
  traffic's bad days.

### I8. Honeycomb, 4 and 7 May 2026: replacing a self-run log needed planned downtime

- Honeycomb replaced what it calls its decade-old Kafka cluster in what it describes as its only
  scheduled maintenance with major planned downtime in five years. Events were still accepted;
  recent data could not be queried for about 25 minutes in the EU and roughly an hour and a half
  in the US; nothing was lost. The report is mainly about how the maintenance was communicated.
  `[verified: read in source]`
- **Use.** A cost-of-ownership data point for a self-run log, not a failure of one.

### Reused without re-opening

- **Slack (R3).** A job queue held in memory filled when workers slowed; with no free memory
  jobs could be neither added nor removed; the fix put Kafka in front as a durable buffer.
  `[verified earlier: research/queues-and-logs/talks-and-incidents.md]`
- **AWS Lambda, 13 June 2023 (R4).** A backlog that outlasted the fault. Already on the
  published `sync-or-async` page; do not repeat it here.
  `[verified earlier: research/sync-or-async/talks-and-incidents.md]`

### What was looked for and not found

- A first-party report in which a **log's retention expired data before a lagging consumer read
  it**. One lead (Amplitude) could not be opened. I2 is the nearest verified case and is on a
  queue. Honeycomb's reduced retention in I1 was a deliberate recovery step, not a loss.
- A first-party, dated report of a **poison message blocking a partition** with duration and
  impact. Monzo (W30) and Bilal (W12) describe the mechanism as routine; OneSignal (R2) is a
  talk with illustrative figures.
- A dated post-incident report from a **managed queue or log service's customer** showing the
  managed service itself as the cause.

---

## 4. Numbers

| Number | What it is | Source and date |
|--------|------------|-----------------|
| hundreds of billions of events a day; delivery rate of four nines | DoorDash's event system at the time of the talk, for analytical events | T1, "Introducing Iguazu", QCon Plus Nov 2022 |
| under 0.1 percent; under 0.001 percent | Loss DoorDash calls typically acceptable for analytical events; loss they report from producing without waiting for the broker's acknowledgement, with retries in the proxy | T1, "Simplify and Optimize Event Producing" and "Proxy Enhancements" |
| from a day to a few minutes | End-to-end latency to the warehouse, old pipelines against new | T1, "Introducing Iguazu" |
| multiple hours; 5 Dec to 17 Dec 2025 | Honeycomb EU: ingestion endpoints down; span to the last recovery step | I1, summary |
| roughly a third; one partition, roughly 2.5 percent of the cluster | Honeycomb: partitions affected; complete data loss | I1 |
| 5 percent of disk an hour with 30 percent free; stop rule at 95 percent used; ingestion stopped with 5.07 percent free; about 18 hours of late data | Honeycomb: broker disk during recovery; the stalled consumer discovered | I1 |
| 20 or more messages; 14 days; several weeks | DVLA: messages lost; SQS maximum retention; delay before the loss was noticed | I2, post of 10 Mar 2023 |
| 4 outages in a month | Trello, RabbitMQ, the month before the switch | I3 (W31), Mar 2018 |
| up to a few hours | Prequel: delay of jobs held by a busy worker's prefetch | I4 (W29), Apr 2023 |
| 10,000 jobs and growing; close to an hour to find | Heroku's jobs table during the fault | I5 (W3, opening), May 2015 |
| about six months | Iterable's migration of marketing sends from RabbitMQ to Pulsar | I6 (W32), Nov 2020 |
| 20:02 to 21:47 UTC; up to 10 minutes | CircleCI: public incident window; delay in job starts | I7, incident of 19 Jul 2022 |
| about 25 minutes; roughly an hour and a half | Honeycomb: recent data not queryable while the Kafka cluster was replaced, EU and US | I8, May 2026 |

No number in this table was seen only in a tool's digest. `[derived]`: at 5 percent an hour from
30 percent free, the 95-percent-used line is five hours away, which matches the report's own "five
hours"; and 20:02 to 21:47 is 1 hour 45 minutes.

---

## 5. Watch or read next

None of the talks below was watched. Each recommendation rests on the text named.

**Beginner friendly**

- **I2, DVLA, "Improving our dead-letter queues"** (the page says 10 minutes; read in part). A
  short, plain account of losing messages from a dead-letter queue and what they changed. Good
  first reading on why parked messages need an owner.
- **T3, Magliola, "What Does 'High Priority' Mean? The Secret to Happy Queues"** (SREcon23
  Americas; length not captured; **abstract only**). Recommended on the abstract alone, which
  promises a practical way to organise job queues by how late a job may be. The ledger must say
  abstract only.

**Senior**

- **I1, Honeycomb, "Incident Report: Exercises, Cleanups, and Evacuations"** (long; read in
  part). What running your own log cluster can cost on a bad week, in the operator's words.
- **R1, Boyle and Medda, "Tales of Kafka @Cloudflare"** (32:21; transcript read by an earlier
  researcher, not by me). Why a company adopts a log, and what it then had to build around it.
- **T1, Wang, DoorDash's event system** (48:54; transcript read in part). Mostly about stream
  processing, which is step 47's subject; worth it here for the questions at the end on a
  notification-and-queue pairing against a log.

---

## 6. Open items for the fact checker

1. T1 was read in part. The quotation and the opinions attributed to the speaker come from the
   questions and answers; one remark (late consumers get no history) is the session host's, not
   the speaker's. Keep the attribution.
2. I1: the publication date is from page metadata, not from visible text. The length of the
   ingestion outage is "multiple hours" in the summary; do not state a figure. The analysis
   sections were not read, so the report's own stated causes may differ in emphasis from my
   summary of the narrative.
3. I2: the post does not date the incident. "20+" is the post's own form.
4. I3 and I6 describe RabbitMQ in 2018 and 2020 or earlier. Any use must carry the year.
5. I4: Prequel's reading of the prefetch setting is theirs; it was not checked against RabbitMQ
   documentation for their version.
6. I7 is a weak fit; drop it if the page has no need of it.
7. T2 and T3 are `abstract only` and support no claim.

---

## 7. Could not source

- Any talk with an official transcript whose main subject is choosing between a queue, a log and
  a jobs table. The transcripts found are on neighbouring subjects.
- LinkedIn's, Uber's and DoorDash's first-party accounts (refusals and errors, listed above).
- A dated first-party report of retention expiring unread data on a log, or of a poison message
  stalling a partition, with duration and impact.
