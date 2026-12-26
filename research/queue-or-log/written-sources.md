# Research notes: "A queue or a log?" (written sources)

Researcher pass over written sources for the decision page `queue-or-log` (step 39): official
documentation, vendor decision guides, first-party engineering articles and two practitioner
essays. Talks and first-party incident reports are in the companion file
`talks-and-incidents.md`; its IDs (T1 to T3, I1 to I8) are used here for cross-reference. Date of
access for every URL: 2026-12-25.

**The question.** When work or events must pass between parts of a system without the sender
waiting, should a team use a message queue, a log, a table in the database it already has, or
nothing, and what does each cost to run?

**How sources were read.** Each page was downloaded with a plain command-line client (its default
client name, redirects not followed automatically) and its text, converted with `w3m` or read as
Markdown source, was read directly, not through a summarising tool. Web searches were used only to
find candidates; nothing from a search digest is evidence. Where only part of a document was read
the level is `partial read` and the row says which part. Charts and diagrams did not survive text
extraction; nothing that appears only in a picture is cited. Where a figure's caption is text, and
a number is taken from the caption, the row says so. Downloads are in a new scratch subfolder,
`qol39`; no other scratch file was touched.

**Robots files and refusals.** The robots file of every host was read before anything else was
fetched from it.

- No rule against AI clients and no rule against the paths used: `www.postgresql.org`,
  `brandur.org`, `riverqueue.com` (not fetched further), `dagster.io`, `www.rudderstack.com`,
  `www.atlassian.com`, `www.infoq.com`, `learn.microsoft.com`, `www.confluent.io` (disallows PDF
  files, `/wp-content/` and paged blog listings; the article is none of these),
  `kafka.apache.org`, `aws.amazon.com`, `docs.aws.amazon.com`, `docs.cloud.google.com`,
  `monzo.com`, `www.honeycomb.io`, `guides.rubyonrails.org`, `www.prequel.co`,
  `shopify.engineering`, `dvla.github.io`.
- Content signals all set to yes: `planetscale.com`, `www.dbos.dev`.
- `dev.37signals.com`: the file carries the content-signals preamble as comments and sets no
  value for any use, and has no rule lines. Under the rule that a preamble which sets no value is
  not a refusal, the page was read (W5).
- No robots file (404): `www.morling.dev`, `dropbox.tech`, `raw.githubusercontent.com`.
- `www.rabbitmq.com`: pages under `/docs/` answered an earlier researcher with a script challenge
  (see `research/queues-and-logs/written-sources.md`). Not retried. The RabbitMQ team's own
  Markdown sources in `rabbitmq/rabbitmq-website`, branch `main`, were read instead (W17, W25),
  under the rule for authors' own repositories. **Caution carried forward**: `main` may describe a
  release newer than the one the site shows as current; statements beginning "Starting with
  RabbitMQ 4.3" or "4.4" are reported as the files give them. The earlier flag for the owner on
  this reading still stands.
- **Refused or failed; nothing read, nothing cited:**
  - `www.linkedin.com`: refuses AI clients by name (earlier ruling). The old address of
    "Kafkaesque Days at LinkedIn" on `engineering.linkedin.com` answers with a redirect to
    `www.linkedin.com`; the redirect was seen before any body was read and was not followed (X1).
  - `circleci.com`: content signal says no to AI training. Not read (X2).
  - `segment.com` redirects to `www.twilio.com`, whose content signal says no to AI training. Not
    read (X3).
  - `medium.com` and blogs it serves (earlier ruling): Checkr's Kafka migration article and Lyft's
    engineering blog (whose robots request redirected to `medium.com`). Not read (X4).
  - DoorDash engineering sites: refused an earlier researcher. Not retried (X5).
  - `blog.x.com` (Twitter's Kafka adoption story): robots file permits; the page answered 403.
    Not retried (X6).
  - `techcommunity.microsoft.com`: robots file permits; the page answered 403 (X7).
  - `www.uber.com` ("Building Reliable Reprocessing and Dead Letter Queues with Kafka"): robots
    file permits the path; the page answered 406. Not retried (X8).
  - `www.enterprisedb.com`: the address tried for the 2ndQuadrant article on `SKIP LOCKED`
    answered 404 (X9).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <file>]`: verified by the researcher of an earlier step, recorded in that
  step's research folder, and not re-opened by me.
- `[unverified: memory]`: from model memory, not checked against a source.
- `[derived]`: my own arithmetic or logic.

Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker can
find the passage. They are not for the page.

Vocabulary note: these notes say "queue" for a broker that hands a message to one consumer and
removes it once acknowledged, "log" for an append-only store that keeps messages for a retention
period and lets each reader keep its own position, and "jobs table" for a table in the
application's own database that workers poll. Sources say stream, topic, subscription, task queue
or job queue; their own term is kept when reporting them.

**What earlier pages already carry, so this page need not.** `sync-or-async` (step 38, published):
when to make a call asynchronous, that a queue smooths bursts but not sustained overload, that a
backlog outlasts an outage, the drain arithmetic. `queues-and-logs` (step 18, published):
acknowledgement, visibility timeout, offsets, partitions, consumer groups, rebalancing, lag,
dead-letter queues, retention, and the default numbers of SQS, Pub/Sub, Kafka and RabbitMQ (its
N1 to N31). `ordering` (step 36): order within a partition or group. `cross-service-transactions`
(step 34): the outbox, including Brandur Leach's staged job drain. This file adds the comparison
between the four choices and what each costs to run; it does not repeat those mechanisms.

**Gate check.** Tier 1 or tier 2 sources at `full text read` or `partial read`: W1 to W33
(thirty-three). The gate is met.

---

## 1. Source access log

| ID | Title | Author | Year | URL | Tier | Access level | What was actually read |
|----|-------|--------|------|-----|------|--------------|------------------------|
| W1 | PostgreSQL documentation, `SELECT`, "The Locking Clause" | PostgreSQL Global Development Group | "current" docs; the page title says version 19 | https://www.postgresql.org/docs/current/sql-select.html | 1 | `partial read` | The synopsis line for the locking clause; the whole of "The Locking Clause" down to the paragraph on `LIMIT`; the compatibility note on `NOWAIT` and `SKIP LOCKED`. The rest of the page not read. |
| W2 | PostgreSQL documentation, `NOTIFY` | PostgreSQL Global Development Group | "current" docs, version 19 | https://www.postgresql.org/docs/current/sql-notify.html | 1 | `partial read` | Description, Parameters, and the first paragraph of Notes. Examples and compatibility not read. |
| W3 | Postgres Job Queues & Failure By MVCC | Brandur Leach (then at Heroku, per W4) | 18 May 2015 | https://brandur.org/postgres-queues | 2 (practitioner's own account of a production fault; personal site) | `partial read` | Opening; "Why put a job queue in Postgres?"; "Building a test bench"; "Slow lock time"; "Locking algorithms"; "Dead tuples"; "Postgres MVCC"; start of "Descending the B-tree"; "Lock jitter"; "Lock multiple jobs"; "Batch jobs to Redis"; "Lessons learnt"; "Summary". Not read: the end of "Descending the B-tree" and the start of "Predicate specificity". Charts not seen; three figures are taken from chart captions, which are text, and are marked. |
| W4 | River: a Fast, Robust Job Queue for Go + Postgres | Brandur Leach | 20 Nov 2023 | https://brandur.org/river | 2 | `full text read` | Whole article. Diagrams not seen. |
| W5 | Introducing Solid Queue | Rosa Gutiérrez (37signals) | 18 Dec 2023 | https://dev.37signals.com/introducing-solid-queue/ | 1 (first-party) | `full text read` | Whole article. |
| W6 | Keeping a Postgres queue healthy | Simeon Griggs (PlanetScale) | 10 Apr 2026 | https://planetscale.com/blog/keeping-a-postgres-queue-healthy | 1 (vendor; the second half promotes a product feature) | `partial read` | From the top through "Dead tuples under the hood"; "When autovacuum sucks"; "Tools at our disposal"; "Recreating the problem" and "Attempts to fix it" including the results table. Not read closely: the product sections and the final results. |
| W7 | Making Postgres Queues Scale (the page's title; a search listing showed it as "Postgres Queues Actually Scale") | DBOS, Inc. (author not captured) | 2 Jun 2026 | https://www.dbos.dev/blog/making-postgres-queues-scale | 1 (vendor describing its own product) | `partial read` | All prose paragraphs. Code listings not read. No hardware or test conditions are given anywhere in the prose. |
| W8 | Postgres vs Kafka for Event Queues (the page's title; the address says "skip Kafka, use Postgres message queue") | Dagster Labs (author not captured) | 4 Oct 2022 | https://dagster.io/blog/skip-kafka-use-postgres-message-queue | 1 (first-party) | `partial read` | Most prose: the framing, "Don't choose the right tool for the job", the measuring procedure, "Scaling the database: archiving and rate limiting", the availability paragraph, and the list of problems. Short lines and image captions skipped. |
| W9 | Kafka Vs. PostgreSQL: Key Differences (the page's title; the address says "implementing our queueing system using PostgreSQL") | RudderStack (author not captured) | 23 Sep 2020 | https://www.rudderstack.com/blog/kafka-vs-postgresql-implementing-our-queueing-system-using-postgresql/ | 1 (first-party) | `partial read` | The design sections (batching, segments, compaction, the status queue, tables per block). The opening, which gives the reasons for not using Kafka, was not captured by my read and is not cited. Diagrams not seen. |
| W10 | Lessons from scaling PostgreSQL queues to 100K events | RudderStack (author not captured) | 26 May 2026 | https://www.rudderstack.com/blog/scaling-postgres-queue/ | 1 (first-party) | `partial read` | Opening; the recap of the queue's structure; indexing; index-only scans; the loose index scan workaround. By keyword: the passages on bloat, compaction, `DROP TABLE` and the autovacuum settings table. |
| W11 | "You Don't Need Kafka, Just Use Postgres" Considered Harmful | Gunnar Morling (personal site; employer not stated on the part read) | 3 Nov 2025 | https://www.morling.dev/blog/you-dont-need-kafka-just-use-postgres-considered-harmful/ | 2 | `partial read` | Whole argument from the top to the paragraph on change data capture and the outbox; the last few lines not read. |
| W12 | Beyond Trends: A Practical Guide to Choosing the Right Message Broker | Nehme Bilal (writes of "the main message brokers we use at EarnIn") | 19 Mar 2025 | https://www.infoq.com/articles/choosing-message-broker/ | 2 | `partial read` | Key takeaways; introduction; the sections on standard SQS and FIFO SQS; by keyword, the Kafka passages on replay, poison pills and autoscaling, the comparison table rows on those three, and the conclusions for the command and event-carried-state patterns. |
| W13 | Choose between Azure Event Grid, Event Hubs, and Service Bus | Microsoft | page says last updated 2026-06-12 | https://learn.microsoft.com/en-us/azure/service-bus-messaging/compare-messaging-services | 1 (vendor guidance) | `partial read` | The whole page as text, including the four comparison tables; long table cells were cut by my display, so only the rows quoted in 2.4 are relied on. |
| W14 | Storage queues and Service Bus queues - compared and contrasted | Microsoft | page says last updated 2026-02-05 | https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-azure-and-service-bus-queues-compared-contrasted | 1 (vendor guidance) | `partial read` | Introduction and "Technology selection considerations". The feature tables not read. |
| W15 | How we designed Dropbox ATF: an async task framework | Arun Sai Krishnan (Dropbox) | 11 Nov 2020 | https://dropbox.tech/infrastructure/asynchronous-task-scheduling-at-dropbox | 1 (first-party) | `partial read` | Opening and the scale figures; features; system guarantees; lambda requirements; architecture (frontend, task store, store consumer, queue, controller, executor, heartbeat and status controller); data model; the first steps of the task lifecycle. Not read: the rest of the lifecycle, the failure handling and the closing sections. Diagram not seen. |
| W16 | Benchmarking Apache Kafka, Apache Pulsar, and RabbitMQ: Which is the Fastest? | Alok Nikhil, Vinoth Chandar (Confluent, the company that sells Kafka) | 21 Aug 2020 | https://www.confluent.io/blog/kafka-fastest-messaging-system/ | 1 (vendor benchmark; treat as one party's test) | `partial read` | Summary and its results table (text, not an image); the passages on durability settings and `fsync`; the test bed; the throughput test set-up; the RabbitMQ throughput paragraph; the latency test set-up and result paragraph. Charts not seen. |
| W17 | RabbitMQ vs. Apache Kafka | RabbitMQ team | repository `main`, read 2026-12-25 | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/compare/kafka.md (authors' repository; the site's `/docs/` pages refused an earlier researcher) | 1 (vendor comparing itself with a rival; the page says so) | `partial read` | Introduction; "The line that used to divide them"; "RabbitMQ messages are independent items of work"; "The RabbitMQ per-message toolkit"; "What Kafka share groups do and do not change"; "Performance"; "Operational considerations"; "What Kafka does that RabbitMQ does not"; the use-case table and the sentence after it. Not read: the data-model sections, durability, routing, protocols, security, runtime, monitoring, the myths list. |
| W18 | Apache Kafka documentation, "Design", section "The Share Consumer" | Apache Kafka project | version 4.4; page last modified 26 Oct 2026 | https://kafka.apache.org/44/design/design/ | 1 | `partial read` | The whole of "The Share Consumer" and the first three paragraphs of "Replication". Other sections were read by earlier researchers and are not re-cited. |
| W19 | Amazon SQS FAQs | AWS | undated, as served | https://aws.amazon.com/sqs/faqs/ | 1 | `partial read` | The four answers on how SQS differs from SNS, from Amazon MQ and from Kinesis, and the two answers on ordering and delivery between them. |
| W20 | Amazon Kinesis Data Streams FAQs | AWS | undated, as served | https://aws.amazon.com/kinesis/data-streams/faqs/ | 1 | `partial read` | "How does Kinesis Data Streams differ from Amazon SQS?"; "When should I use Kinesis Data Streams, and when should I use Amazon SQS?"; the answer defining a queue in Kinesis Data Streams; the answer on enhanced fan-out. |
| W21 | Amazon SQS pricing; Amazon MSK pricing | AWS | undated, as served | https://aws.amazon.com/sqs/pricing/ ; https://aws.amazon.com/msk/pricing/ | 1 | `partial read` | SQS: the free-tier paragraph and the rows on what counts as a request. MSK: the paragraphs stating what is billed for Standard and Express brokers. **The price tables themselves did not appear in the fetched text; no price is cited.** |
| W22 | Choose Pub/Sub or Cloud Managed Service for Apache Kafka | Google | page says last updated 2026-12-10 UTC | https://docs.cloud.google.com/pubsub/docs/choose-pubsub-kafka | 1 (vendor guidance) | `full text read` | Whole page including the feature table. |
| W23 | Choosing Pub/Sub or Cloud Tasks | Google | page says last updated 2026-12-10 UTC | https://docs.cloud.google.com/pubsub/docs/choosing-pubsub-or-cloud-tasks | 1 (vendor guidance) | `full text read` | Whole page including the feature table. |
| W24 | Amazon MSK Developer Guide, "Best practices for Standard brokers" | AWS | undated, as served | https://docs.aws.amazon.com/msk/latest/developerguide/bestpractices.html | 1 | `partial read` | Partition counts per broker (table and the paragraphs after it); right-sizing; the high-availability bullets; the CPU paragraph and scaling options 1 and 2; "Monitor disk space" and "Adjust data retention parameters" by keyword. Not read: the remaining sections. |
| W25 | Priority Support in Queues | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/priority.md (authors' repository) | 1 | `partial read` | "What is a Priority Queue"; "Before Adopting Priority Queues: Consider the Alternatives"; "Low Message Priority and the Resource Starvation Problem"; "Maximum Number of Priorities and Resource Usage"; the first paragraphs of "How Priority Queues Work with Consumers". |
| W26 | RabbitMQ Delayed Message Plugin, README | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-delayed-message-exchange/main/README.md | 1 | `partial read` | The notice at the top; "Why?"; "Message Delivery Delay in Quorum Queues"; "Consider the Limitations"; "The Basics"; "Intended Use Cases"; "Limitations". |
| W27 | Taskbroker, README | Sentry | repository `main` | https://raw.githubusercontent.com/getsentry/taskbroker/main/README.md | 1 (first-party) | `partial read` | The description and "High level overview" only. The diagram is Mermaid source in the file and was read as text. |
| W28 | Ruby on Rails Guides, "Active Job Basics" | Rails project | as served (the guides site's default version) | https://guides.rubyonrails.org/active_job_basics.html | 1 | `partial read` | Section 6 opening ("Default Backend: Solid Queue"), 6.1.1 ("Development Environment") and 6.6 ("Transactional Integrity on Jobs") with the start of 6.6.1. |
| W29 | SQL Maxis: Why We Ditched RabbitMQ And Replaced It With A Postgres Queue | Prequel (author not captured) | 11 Apr 2023 | https://www.prequel.co/blog/sql-maxis-why-we-ditched-rabbitmq-and-replaced-it-with-a-postgres-queue/ | 1 (first-party) | `partial read` | All prose paragraphs from the top to the closing section. Code and diagram not read. |
| W30 | How we built a queue on top of Kafka | Constantijn (Monzo; surname not on the part read) | 25 Jan 2024 | https://monzo.com/blog/how-we-built-a-queue-on-top-of-kafka | 1 (first-party) | `partial read` | From the top through dead-lettering, the retry topic, concurrent processing within a partition, the "max runaway" limit and the two stated wins. Not read: the consumer interface examples and the closing. Diagrams not seen; their captions were read. |
| W31 | Why we chose Kafka for the Trello socket architecture | Trello (Atlassian; author not captured) | page shows 29 Mar 2018 | https://www.atlassian.com/blog/how-we-build/why-we-chose-kafka (the older address redirects here on the same host) | 1 (first-party) | `partial read` | Opening; the RabbitMQ set-up and sharding; "the problems"; the comparison table of alternatives and its footnotes; the results section (memory, CPU, outages, cost). Not read: the Kafka client comparison and the new architecture's detail. Charts not seen. |
| W32 | How Apache Pulsar is Helping Iterable Scale its Customer Engagement Platform | Greg Methvin (the page's author note; he writes as Iterable's engineer) | 30 Nov 2020 | https://www.infoq.com/articles/pulsar-customer-engagement-platform/ | 1 (first-party account on InfoQ) | `partial read` | Key takeaways; the streaming-versus-queueing explanation; why RabbitMQ; RabbitMQ's limitations at their scale; why Pulsar; the first paragraph on the migration; by keyword, the passages giving the migration's length. Not read: the detail of the Pulsar implementation and its problems. |
| W33 | High Availability by Offloading Work Into the Background | Kerstin Puschke (Shopify) | date not captured | https://shopify.engineering/high-availability-background-jobs | 1 (first-party) | `partial read` | From the top to the sentence on how many jobs Shopify queues. The rest not read. |
| X1 | Kafkaesque Days at LinkedIn, Part 1 | LinkedIn Engineering | 2016 (from the address) | `engineering.linkedin.com`, redirecting to `www.linkedin.com` | 1 | `could not access` | Redirect to a host that refuses AI clients; not followed. Nothing read. |
| X2 | CircleCI blog post-mortems | CircleCI | - | `circleci.com` | 1 | `could not access` | Content signal says no to AI training. Not fetched. (The status-page host is separate and permits; see `talks-and-incidents.md`.) |
| X3 | Centrifuge: a reliable system for delivering billions of events per day | Segment | 2018 (from memory) | `segment.com`, redirecting to `www.twilio.com` | 1 | `could not access` | Target host's content signal says no to AI training. Not fetched. Recalled only from memory; supports no claim. |
| X4 | "A Kafka Epic" (Checkr); Lyft engineering posts | Checkr; Lyft | - | `medium.com` and blogs it serves | 1 | `could not access` | Platform refuses AI clients by name (earlier ruling). Not fetched. |
| X5 | DoorDash's account of leaving RabbitMQ and Celery for Kafka | DoorDash | 2020 (from memory) | DoorDash engineering sites | 1 | `could not access` | Refused an earlier researcher; not retried. Seen only as search-result titles. Supports no claim. A different DoorDash source, a talk transcript on InfoQ, was read (T1). |
| X6 | Twitter's Kafka adoption story | Twitter Engineering | 2018 (from the address) | https://blog.x.com/engineering/en_us/topics/insights/2018/twitters-kafka-adoption-story | 1 | `could not access` | HTTP 403. Not retried. |
| X7 | Potential consequences of using Postgres as a job queue | Microsoft (Azure Database for PostgreSQL blog) | - | `techcommunity.microsoft.com` | 1 | `could not access` | HTTP 403. Seen only in a search digest. |
| X8 | Building Reliable Reprocessing and Dead Letter Queues with Kafka | Uber Engineering | 2018 (from memory) | https://www.uber.com/blog/reliable-reprocessing/ | 1 | `could not access` | HTTP 406. Not retried. The retry-topic design it is known for is cited from Monzo (W30) instead. |
| X9 | What is SELECT SKIP LOCKED for in PostgreSQL 9.5? | Craig Ringer (2ndQuadrant; from memory) | 2016 (from memory) | an address guessed on `www.enterprisedb.com` | 2 | `could not access` | HTTP 404; the old 2ndQuadrant host redirects to the EnterpriseDB home page. |
| B1 | Designing Data-Intensive Applications (chapter on stream processing: message brokers compared with logs) | Martin Kleppmann | 2017; 2nd ed. later | https://dataintensive.net/ | 2 | `model memory` | Not opened. Paid. Supports no claim. |
| B2 | Enterprise Integration Patterns | Gregor Hohpe, Bobby Woolf | 2003 | https://www.enterpriseintegrationpatterns.com/ | 2 | `model memory` | Not opened beyond the free pattern pages an earlier researcher read (`queues-and-logs`, S21). |
| B3 | Kafka: The Definitive Guide | Shapira, Palino, Sivaram, Petty | 2021 | see `research/library-survey.md` | 2 | `model memory` | Not opened. Supports no claim. |

---

## 2. Findings

### 2.1 The first question: is anything needed between the two parts at all?

- The smallest step away from a direct call is a job run later inside the same process. Rails
  ships one, and its guide states the price plainly: the jobs live in memory, so a crash or a
  machine reset loses every job not yet run, which the guide calls acceptable for non-critical
  jobs in development. (W28, 6.1.1) `[verified: read in source]`
  **Quote for checking**: "if the process crashes or the machine is reset, then all outstanding
  jobs are lost"
- Shopify's description of why work is moved out of the request at all: a task that need not
  finish before the response is a candidate, and the caller gives up an immediate answer about
  whether it succeeded. (W33, opening sections) `[verified: read in source]` This is the ground of
  step 38 and is noted only as the boundary.
- Google's guide separates two things that both look like "a queue". A task service is for
  *explicit invocation*: the sender names the endpoint that must run the work and keeps control of
  timing. A publish and subscribe service is for *implicit invocation*: the sender does not know
  who receives. (W23, opening) `[verified: read in source]` The same split, in Microsoft's words,
  is between a *message* (the sender expects the receiver to do something with it) and an *event*
  (a notification with no expectation about handling). (W13, "Event" and "Message" definitions)
  `[verified: read in source]`
- This gives the page its first fork: **work** addressed to one handler (a job, a command) or
  **facts** that several unknown readers may want (events). Most of what follows maps onto it.
  `[derived]` from W23, W13, W12 and W20.

### 2.2 A jobs table in the database the team already has

**Why teams choose it.**

- A job written in the same transaction as the data it concerns is committed or rolled back with
  it, and stays invisible to workers until the commit. (W3, "Why put a job queue in Postgres?";
  W4, opening list; W28, 6.6) `[verified: read in source]`
- The three failures this removes when the queue is a separate store: the job runs before its
  data is committed; the job survives a rollback and can never succeed; the process dies between
  the commit and the enqueue and the job is lost. (W4, the list under "Consider")
  `[verified: read in source]` The outbox (step 34) is the other remedy for the same three.
- One system to run instead of two. Brandur Leach describes running a "single dependency stack"
  and not needing expertise in a rarely touched system (W4, "Single dependency stacks"); 37signals
  give simpler operation and easier debugging as the main benefit seen "after a few weeks" (W5,
  final paragraph); Prequel say application state stopped being spread over two systems and that
  they already had the tooling (W29, upsides paragraphs); Dagster's stated rule is to prefer a
  tool already in use unless it is the wrong one. (W8, "Don't choose the right tool for the job")
  `[verified: read in source]`
- 37signals needed seven separate libraries to run jobs on Redis with Resque in Basecamp and HEY;
  that count is their own. (W5, second paragraph) `[verified: read in source]`

**How it is done safely.**

- PostgreSQL's row lock with `SKIP LOCKED` makes a worker pass over rows another worker has
  already locked instead of waiting. The manual says this gives an inconsistent view and is not
  for general use, and names the one use it is for. (W1, "The Locking Clause")
  `[verified: read in source]`
  **Quote for checking**: "can be used to avoid lock contention with multiple consumers accessing
  a queue-like table"
- The option arrived in PostgreSQL 9.5 (W4, "Improvements in Postgres") and in MySQL 8 (W5, third
  paragraph). `[verified: read in source]` Both are the authors' statements, not checked against
  release notes.
- Without it, every worker sees the same oldest rows and most fail to claim one. DBOS puts the
  ceiling of that naive approach at about 100 workflows a second. (W7, second and fourth
  paragraphs) `[verified: read in source]` Vendor's figure, no conditions given.
- The worker's transaction must be short: an open transaction holds back clean-up (see below).
  (W6, after the claim query) `[verified: read in source]`
- Waking workers without polling: `NOTIFY` delivers only when the sending transaction commits, so
  it can be issued in the same transaction as the insert. (W2, Description; W4, "Work in a
  transaction has other benefits too") `[verified: read in source]` Its limits: the payload must
  be under 8000 bytes in the default configuration, and the notification queue is 8 GB in a
  standard installation and fails commits when full. (W2, Parameters and Notes)
  `[verified: read in source]` Morling says `LISTEN/NOTIFY` is known for heavy lock contention
  (W11, "Low latency" bullet) `[verified: read in source]` as his statement; no measurement given.
- Keep the table that workers poll small. Solid Queue moves jobs that are running, scheduled for
  later, failed or blocked into separate tables. (W5, paragraph after the `SKIP LOCKED` line)
  RudderStack caps each dataset at 100,000 rows and, when a whole dataset is done, removes it with
  what "often" amounts to a `DROP TABLE` instead of deleting rows. (W10, structure recap and
  "Evolving compaction") `[verified: read in source]`
- Index for the claim query only. DBOS made the dequeue index a partial index kept only for rows
  still waiting, so a row leaves the index when it is claimed. (W7, index paragraphs)
  `[verified: read in source]`

**What it handles badly: dead rows.**

- PostgreSQL does not remove a deleted row at once; it marks it and a later vacuum removes it once
  no open transaction could still see it. A queue table deletes nearly every row it ever holds, so
  it makes dead rows faster than any other table. (W3, "Postgres MVCC"; W6, "Cleaning up dead
  tuples is the problem") `[verified: read in source]`
- One long transaction anywhere on the same database stops that clean-up for every table. Workers
  then walk past dead index entries to find a live job; each claim gets slower; once claims are
  slower than arrivals the queue grows without limit. (W3, "Slow lock time", "Dead tuples" and
  "Descending the B-tree"; W6, "When autovacuum sucks") `[verified: read in source]`
- It need not be one long transaction: several overlapping shorter ones keep the horizon pinned
  just as well. (W6, the example of three 40-second queries staggered 20 seconds apart)
  `[verified: read in source]`
- Heroku's case is recorded as incident I5 in `talks-and-incidents.md`.
- Newer PostgreSQL versions soften it and do not remove it. PlanetScale re-ran the 2015 test on
  PostgreSQL 18: the queue stayed near empty for the period in which the original collapsed, but
  dead rows still grew in a straight line. (W6, "Recreating the problem")
  `[verified: read in source]`
  **Quote for checking**: "Modern Postgres has lifted the floor but not removed the ceiling."
- Switching the claim from Que's recursive query to `SKIP LOCKED` with batches did not change how
  the queue degraded under a long transaction. (W6, "Attempts to fix it", sentence after the
  table) `[verified: read in source]` So `SKIP LOCKED` cures contention between workers, not
  bloat. `[derived]`
- Defences the sources name: kill or time out long transactions (`statement_timeout`,
  `idle_in_transaction_session_timeout`, and from PostgreSQL 17 `transaction_timeout`) (W3,
  "Lessons learnt"; W6, "Tools at our disposal"); do not share the database with other teams'
  queries (W3, "Lessons learnt"); rebuild indexes (`REINDEX CONCURRENTLY`, PostgreSQL 12) (W4);
  more aggressive autovacuum settings (W10, settings table). `[verified: read in source]`
- Brandur Leach's 2015 conclusion, in his words "at least partly correct", was that PostgreSQL is
  not a good fit for a job queue; his 2023 article says he understated the benefits and that
  Heroku never replaced its database queue. (W3, "Lessons learnt"; W4, opening and the paragraph
  beginning "Despite our operational trouble") `[verified: read in source]` The same author, eight
  years apart, on both sides: useful for the page's "it depends" paragraph.

**What it handles badly: the rest.**

- All writes go to one primary; a queue on it scales by buying a larger machine. (W11, "Fault
  tolerance" bullet and the paragraph on growth) `[verified: read in source]` Dagster did exactly
  that before launch and took about 20 minutes of planned downtime to do it. (W8, problems list)
  `[verified: read in source]`
- Growth without bound unless old rows are moved out: Dagster built an archiver that moves rows
  older than two weeks to object storage. (W8, "archiving and rate limiting")
  `[verified: read in source]`
- The queue competes with the application's own queries for the same machine. (W6, "Performance
  alone is not the problem") `[verified: read in source]` CircleCI's 2022 incident (I7) is an
  example of job starts depending on a database loaded by something else.
- A table is not a log. Morling's argument: a jobs table is a reasonable job queue, but replay,
  consumer groups, connectors and schema tooling would each have to be rebuilt to use PostgreSQL
  as an event stream. (W11, the bulleted list and the paragraph after it)
  `[verified: read in source]` He also advises against building the table yourself and names an
  existing extension. (W11, "So where does all that leave us?") `[verified: read in source]`
- Depending on same-transaction enqueue ties the application to the queue living in the same
  database. Rails 8 puts Solid Queue in a separate database by default for that reason and
  recommends enqueueing after commit instead. (W28, 6.6 and 6.6.1) `[verified: read in source]`
  **Quote for checking**: "that behavior silently disappears"

### 2.3 A queue broker

**What it gives.** Mechanisms are step 18's; listed here only as the features that decide the
choice.

- The broker tracks each message on its own: acknowledged or not, how many times delivered, when
  it may next be delivered. That is what lets one message be retried, delayed, expired, given
  priority or set aside without touching its neighbours. (W17, "RabbitMQ messages are independent
  items of work" and "The RabbitMQ per-message toolkit"; W20, the SQS bullets; W32,
  streaming-versus-queueing) `[verified: read in source]`
- Consumers can be added or removed freely, because no consumer owns a share of the data. AWS
  gives "add more readers until the backlog is cleared" as a reason to pick SQS, and notes a
  stream needs enough shards provisioned ahead of time. (W20, "When should I use") Bilal makes the
  same point about autoscaling on queue depth. (W12, SQS section) `[verified: read in source]`
- A failing message is isolated. On SQS FIFO a poison message blocks only its own message group.
  (W12, "Poison Pills Isolation") `[verified: read in source]`
- Disk use follows the backlog: an acknowledged message is deleted. (W17, "Disk that tracks your
  backlog") `[verified: read in source]`
- Delay: SQS allows up to 15 minutes per message. (W19; W20) RabbitMQ's delayed-message plugin is
  no longer maintained by the RabbitMQ team, kept delayed messages on a single node, and was
  described by its authors as unsuitable for hundreds of thousands or millions of delayed
  messages or for delays of more than "a day or two"; its README says quorum queues support
  delivery delay natively starting with RabbitMQ 4.4. (W26, top notice, "Intended Use Cases",
  "Limitations") `[verified: read in source]`
- Priority: RabbitMQ supports it but its own guide says to consider alternatives first, because
  priority delivery is harder to reason about, and recommends a low single-digit number of levels.
  From RabbitMQ 4.3, as the file gives it, quorum queues use strict priority, so a steady flow of
  high-priority messages can hold back low-priority ones indefinitely; the guide's answer is a
  separate queue per class. (W25, "Consider the Alternatives", "Resource Starvation", "Resource
  Usage") `[verified: read in source]` W17 states "32 strict priority levels" for quorum queues.
  `[verified: read in source]`

**What it handles badly.**

- No replay and no late joiners. Once acknowledged, the message is gone. (W12, takeaways and
  table row "Replay"; W32, limitations) `[verified: read in source]` Iterable name the practical
  cost: nothing left to inspect when debugging. (W32, second limitation)
  `[verified: read in source]`
- More than one kind of reader needs a second mechanism: on AWS, a topic service fanning out to
  one queue per reader. (W12, "Pub-Sub Support"; W19, SNS answer) `[verified: read in source]` A
  reader added later gets no history (T1, Q&A, said by the session host).
- Prefetch can hold a message hostage. Prequel's RabbitMQ consumers each took the next message
  while working on the current one; with jobs lasting hours, the prefetched job waited that long
  while other workers sat free. See I4. (W29) `[verified: read in source]`
- Broker limits met in production, each from a first-party account: flow control that blocked
  publishers when many time-to-live values expired together; no robust replication at the time,
  making the broker a single point of failure for message state; trouble above 10,000 queues
  (Iterable, W32); cluster failure on network partitions and under storms of queue and binding
  creation (Trello, W31; see I3). `[verified: read in source]` Both accounts are of RabbitMQ
  versions from 2018 to 2020 or earlier, before quorum queues were the norm; do not present them
  as today's behaviour. `[derived]`
- Messages left unhandled are eventually deleted by the queue's own retention. See I2 (DVLA).

### 2.4 A log

**What it gives.**

- Many independent readers of the same data, each at its own position, including readers added
  later. AWS's rule: use the stream when more than one consuming application needs the same data,
  when it also feeds a data lake, or when records with the same key must be processed in sequence;
  use the queue when no other consumer needs the data. (W19, Kinesis answer, last paragraph; W20,
  both answers) `[verified: read in source]`
- Replay by moving the position back, within retention. (W12, "Replay Capability"; W11, "Log
  semantics") `[verified: read in source]` Retention ceilings as the vendors state them: Kinesis
  up to 365 days (W19); Pub/Sub 31 days against "indefinite" for managed Kafka (W22, table).
  `[verified: read in source]`
- Cloudflare's stated reason for adopting Kafka was that a new consumer could listen without the
  producing services knowing. `[verified earlier: research/queues-and-logs/talks-and-incidents.md]`
- Microsoft's table marks the split the same way: the streaming service offers per-partition
  order and capture or replay but no dead-lettering, no transactions and no duplicate detection;
  the queue service is the reverse on each. (W13, messaging features table rows "Ordering",
  "Transactions", "Duplicate detection", "Dead-lettering", "Capture / replay")
  `[verified: read in source]`
- Ecosystem: connectors and stream processors that treat Kafka as the default source and sink;
  key-based compaction; tiered storage. RabbitMQ's own team lists these as things Kafka does and
  RabbitMQ does not. (W17, "What Kafka does that RabbitMQ does not"; W11, "Connectors")
  `[verified: read in source]`

**What it handles badly: work items.**

- One message that cannot be processed stops everything behind it in its partition, because the
  position can only move forward past it. (W12, "Handling Poison Pills"; W30, dead-lettering
  section; W32, streaming-versus-queueing) `[verified: read in source]`
  **Quote for checking** (W30): "it's only a matter of time before a partition contains a poison
  pill"
- Retrying one message later means republishing it to another topic, which the application must
  then manage. (W32; W30, retry topic) `[verified: read in source]`
- Parallelism is capped by the partition count, so consumers cannot simply be scaled with the
  backlog, and too few partitions leaves a standing backlog. (W12, "Autoscaling Limitations";
  W30, "Processing a partition concurrently"; T1, on a plain consumer)
  `[verified: read in source]`
- No per-message delay, priority or expiry. (W17, share groups list and use-case table)
  `[verified: read in source]` W17 is RabbitMQ's statement about a rival; Kafka's own design text
  (W18) lists what share groups do and is silent on these, which is consistent with it but is not
  a confirmation. `[derived]`
- Disk follows retention, not backlog: finished work stays on disk until retention removes it.
  (W17, "Disk that tracks your backlog"; W24, "Adjust data retention parameters")
  `[verified: read in source]`
  **Quote for checking** (W24): "Consuming messages doesn't remove them from the log."
- Iterable kept Kafka for ingestion, where order and throughput mattered, and judged it unfit for
  their work queues. (W32, paragraph beginning "When we started evaluating Pulsar")
  `[verified: read in source]`

**Building queue behaviour on a log, as teams actually did.**

- Monzo wrapped Kafka in a client library because they wanted Kafka's durability with
  per-message handling. It adds a dead-letter topic per consumer group and topic, a retry topic,
  concurrent processing inside a partition with a tracker that commits only up to the lowest
  unfinished message, and a cap on how far work may run ahead of the committed position. They
  gave up ordering to get this, saying very few of their uses need it. (W30)
  `[verified: read in source]`
- Sentry's task system consumes task messages from Kafka into a small local database so that
  tasks can be acknowledged one by one and run out of order; the stated aim is to avoid
  head-of-line blocking. (W27, "High level overview") `[verified: read in source]`
- Slack put Kafka in front of its Redis job queue as a durable buffer.
  `[verified earlier: research/queues-and-logs/talks-and-incidents.md]`
- Dropbox built its task framework from a store of tasks plus SQS queues, one queue per pair of
  task type and priority, with a poller moving due tasks from the store to the queues. (W15,
  architecture) `[verified: read in source]` Priorities and scheduling are done by the layers
  around the queue, not by the queue. `[derived]`

**The line is blurring from both sides.** Each of these is a vendor's or project's own statement.

- Kafka's design documentation says some messaging workloads do not fit consumer groups, and
  describes share groups: several consumers on one partition, more consumers than partitions,
  records acknowledged one at a time, delivery attempts counted, and a lock on each delivered
  record that lasts 30 seconds by default. (W18, "The Share Consumer")
  `[verified: read in source]`
- RabbitMQ's comparison says share groups were production-ready as of Kafka 4.2 and dates that to
  2026, and lists what they leave unchanged: acknowledging does not delete; no per-message delay,
  priority or expiry; no dead-letter routing; and one unfinished message can still stall a
  partition once the in-flight span reaches its cap, 2000 offsets by default. (W17, "The line
  that used to divide them" and "What Kafka share groups do and do not change")
  `[verified: read in source]` The 4.2 date and the 2000 default are **RabbitMQ's account of
  Kafka**, not read in Kafka's own documentation; W18 names the setting that limits acquired
  records but the part read gives no default.
- RabbitMQ has had a log type, streams, since version 3.9, which W17 dates to 2021. (W17, same
  section) `[verified: read in source]`
- AWS now offers a queue as a way of consuming a Kinesis stream: a queue consumer receives the
  stream's records with per-record acknowledgement, redelivery after a visibility timeout and
  dead-letter handling, while stream consumers read the same records in order. The FAQ says these
  queues are "powered by Amazon SQS" and that SQS itself is still the choice for FIFO queues,
  message delay or the SQS API. (W20, both comparison answers and the definition of a queue)
  `[verified: read in source]`
- Pub/Sub is positioned by Google as joining Kafka-style scale with per-message tracking,
  built-in dead-letter topics and out-of-order processing, so that one bad message does not stall
  a pipeline. (W22, "Choose Pub/Sub if") `[verified: read in source]`
- Pulsar is described by Iterable as supporting both kinds of consumption on one topic. (W32,
  takeaways) `[verified: read in source]`
- RabbitMQ's own summary: the old advice was good and is "out of date on both sides". (W17)
  `[verified: read in source]` The page should therefore frame the choice by the *behaviour
  needed* (per-message handling against replay and many readers), not by product name.
  `[derived]`

### 2.5 Managed service or self-run, and the duties each leaves

- **Fully managed queue (SQS) or serverless publish and subscribe (Pub/Sub).** No capacity to
  size; publishers and subscribers scale independently. (W22, "Operational simplicity of
  Pub/Sub"; W19, Amazon MQ answer) `[verified: read in source]` Duties left: alarms on backlog
  age and on the dead-letter queue, and acting before retention deletes what waits there (I2).
- **Managed Kafka.** The vendor runs machines, storage and upgrades; the team still chooses
  cluster size, partition counts and replication. Google says so directly (W22, "Operational
  simplicity" and the "Automatic capacity" table row). AWS's guide lists the team's side: keep
  partitions per broker under a stated limit per broker size; replication factor at least 3; a
  minimum in-sync replica count of at most the replication factor minus one; broker CPU under
  60 percent so a rolling update or a broker failure can be absorbed; an alarm at 85 percent disk
  use; retention settings; deleting unused consumer groups. (W24) `[verified: read in source]`
  **Quote for checking** (W22): "Too many partitions can waste resources. Too few partitions can
  overload the brokers"
- **Self-run broker or log.** Everything above plus the machines. First-party evidence of what
  that means: Honeycomb's hours-long ingestion outage began with removing brokers during clean-up
  after a planned exercise (I1); replacing their "decade-old" Kafka cluster took the only
  scheduled maintenance with major planned downtime in five years (I8); Trello's RabbitMQ
  clusters failed four times in a month (I3). `[verified: read in source]`
- **Jobs table.** No new system, but the duties move into the database: watching for long
  transactions, vacuum health, index bloat, table growth, and isolating the queue's load from the
  application's. (W3, W6, W8, W10) `[verified: read in source]`
- Portability is the stated reason to accept managed Kafka's extra work: the same interface on
  every cloud and on premises. (W22, "Portability") `[verified: read in source]`
- AWS's advice for a new application is the simple queue and topic services; its hosted
  traditional broker is recommended for moving an existing application without rewriting its
  messaging code. (W19, Amazon MQ answer) `[verified: read in source]`

### 2.6 What drives the cost

- **Queue as a service: priced per request.** SQS counts each API call, with every 64 KB of
  payload billed as one request, so a 1 MiB call is billed as 16; the first 1 million requests a
  month are free. (W21, SQS free tier and "Size of payloads") `[verified: read in source]` Cost
  therefore follows message count and size, and is near zero when idle. `[derived]`
- **Managed log: priced for capacity.** MSK bills broker instances by the hour, storage by the
  gigabyte-month, optional provisioned storage throughput, and ordinary data transfer in and out;
  replication traffic between brokers is not charged. (W21, MSK) Google states the contrast in
  one table row: Pub/Sub is pay-for-use; managed Kafka is pay-for-capacity for compute.
  (W22, "Cost model") `[verified: read in source]` Cost therefore follows cluster size and
  retention, and is paid whether or not messages flow. `[derived]`
- **Retention is a cost lever on a log and not on a queue.** (W17, W24; 2.4 above.) A queue
  consumer on Kinesis is billed per gigabyte it receives. (W19) `[verified: read in source]`
- **Jobs table: priced as database headroom.** The costs reported are a larger instance (W8), and
  engineering time on indexes and vacuum (W10). `[verified: read in source]`
- **People.** RabbitMQ's page closes its table by saying an unneeded Kafka is "a second
  distributed system to staff, secure and upgrade". (W17) Dagster list the standing costs of any
  new infrastructure. (W8) `[verified: read in source]`
- One before-and-after cost figure was found: Trello report a 5x reduction moving from RabbitMQ
  to Kafka, attributed to instance types and counts. (W31, results) `[verified: read in source]`
  It reflects their fan-out workload and their RabbitMQ topology, not a general ratio.
- **No current list price was read.** The price tables on the AWS pages are loaded separately and
  were not in the fetched text. The page should state cost drivers, not prices.

### 2.7 How the guides themselves put the choice

Compact restatement for the writer, each line from a vendor's or practitioner's own guidance.

- SQS when no other consumer needs the data, for buffering, decoupling and background jobs;
  Kinesis when several applications need the same data or order within a key matters. (W19, W20)
- Service Bus for "high-value" messages with transactions, dead-lettering and ordered sessions;
  Event Hubs for telemetry streams with per-partition order and replay. (W13)
- Pub/Sub for unpredictable load and per-message tracking; managed Kafka for steady traffic,
  high-throughput ordering per key, an event log as source of truth, or portability. (W22)
- Cloud Tasks when the sender must control when and where one handler runs (scheduled delivery,
  rate limits, deduplication on creation, one handler per message); Pub/Sub when many subscribers
  may listen. (W23)
- Bilal: a stream for replicating state between services in batches; a queue for commands and
  notifications that need autoscaling and poison-message isolation; and produce once to a stream,
  letting each consumer read it directly or through a queue. (W12, takeaways)
- RabbitMQ's table: queue for jobs, priorities, delays and request and reply; either for event
  streaming with replay; Kafka for cheap long retention and a keyed changelog. (W17)
- Morling: PostgreSQL for a job queue if it fits, through an existing library; Kafka for event
  streaming at any volume; the two joined by change data capture or the outbox. (W11)

All `[verified: read in source]`. Five of the seven are vendors describing their own products.

---

## 3. Numbers

Every number carries the section it was read in and its conditions. None is a benchmark of this
project's own.

| ID | Number | What it measures and under what conditions | Source |
|----|--------|--------------------------------------------|--------|
| N1 | roughly 18 million jobs a day, about a third on Solid Queue | All background jobs in HEY, and the share already moved, at the time of writing | W5, first paragraph, 18 Dec 2023 |
| N2 | around 5.6 million jobs a day; around 1,300 polling queries a second; average query time 110 µs; 0.02 rows examined per query | Solid Queue in HEY on MySQL, production, as reported by its author | W5, paragraph beginning "This allows", 18 Dec 2023 |
| N3 | "~10k trivial jobs a second" | River on the author's laptop (he names the model); he calls benchmarks misleading and offers this as a rough figure only | W4, "With performance in mind", 20 Nov 2023 |
| N4 | about 100; about 1,000; about 8,000; over 30,000 workflows a second | DBOS queues on PostgreSQL: the ceiling without locking clauses; where serialisation failures dominated at the higher isolation level; where CPU from indexes and vacuum became the limit; the result after all changes, "across thousands of servers" | W7, 2 Jun 2026. Vendor figures. **No hardware, instance size, payload or duration stated.** |
| N5 | 100,000 events a second | What RudderStack say their PostgreSQL-backed queues scaled to "over the past six years" | W10, opening, 26 May 2026. No hardware or topology on the part read. |
| N6 | 100,000 rows | Cap on each dataset (a pair of tables) in RudderStack's queue | W10, structure recap |
| N7 | every 30 minutes; at least two blocks at least 80 percent processed | RudderStack's original compaction schedule and trigger | W9, compaction section, 23 Sep 2020 |
| N8 | roughly 50 jobs a second; lock time normally under 0.01 s rising to 0.1 s and above | Heroku's reproduction of the long-transaction fault with Que on PostgreSQL 9.4 (version from W4) | W3, opening and "Slow lock time", May 2015 |
| N9 | 15x; 60k jobs one hour in; 30k with the patched locking query; approaching 100,000 dead rows | Same test. "15x" is in body text and a caption; the 60k and 30k are **from chart captions only**; "approaching ... 100,000" is body text | W3, "Slow lock time", "Dead tuples", "Predicate specificity" captions |
| N10 | about 15 minutes | Time from the fault appearing to an unrecoverable queue, same test | W3, opening; repeated in W6 |
| N11 | baseline lock time 2 to 3 ms and 1.3 to 3.0 ms; worst spike 84.5 ms at 33k dead tuples and 180 ms at 24k dead tuples | PlanetScale's re-run on PostgreSQL 18: Que's recursive query against `SKIP LOCKED` with batches; 8 workers, 50 jobs a second, 10 ms of work per job, a long transaction starting after 45 seconds, on a cluster of the size the vendor calls PS-5 | W6, "Attempts to fix it" table, 10 Apr 2026 |
| N12 | 8000 bytes; 8 GB | Largest `NOTIFY` payload in the default configuration; size of the notification queue in a standard installation | W2, Parameters and Notes, PostgreSQL 19 docs |
| N13 | 1 minute | Usual default of `autovacuum_naptime`; RudderStack run 20 s | W6, "Cleaning up dead tuples"; W10 settings table |
| N14 | 2 weeks; about 20 minutes; 1 to 2 weeks | Dagster: age at which log rows are archived; planned downtime to enlarge the database instance; work needed to meet their load objective on PostgreSQL | W8, 4 Oct 2022 |
| N15 | thousands of jobs a day; half a day; minus 580 lines | Prequel: queue volume; time to replace RabbitMQ with a PostgreSQL table; net change in code | W29, 11 Apr 2023 |
| N16 | 10,000 tasks a second design target; 9,000 scheduled a second in production; 28 teams; 95 percent of tasks start within five seconds of their scheduled time; 99.9 percent availability for accepting tasks | Dropbox's task framework: goal, usage at the time of writing, and stated guarantees | W15, opening and "System guarantees", 11 Nov 2020 |
| N17 | tens of thousands of jobs a second | Shopify's background job enqueue rate, no date or conditions on the part read | W33 |
| N18 | over 400 services; upwards of 2,500 topics | Use of Monzo's queue-on-Kafka library at the time of writing | W30, first paragraph, 25 Jan 2024 |
| N19 | 15 instances; 16 shards; 4 outages in the month before the switch; memory down about 33 percent; CPU about 2x; cost down 5x | Trello's RabbitMQ estate for websocket updates, and the changes reported after moving to Kafka (which machines the memory and CPU figures describe: see 4.3) | W31, set-up and results, Mar 2018 |
| N20 | 300 messages a second against a need of 2,000 or more | Why Trello ruled out SNS with FIFO SQS in December 2017 | W31, comparison table footnote 5. The FIFO limit has since changed (see `ordering`, N1 to N3). |
| N21 | more than 10,000 queues; about six months | Iterable: queue count at which RabbitMQ showed performance trouble; length of the migration of marketing sends to Pulsar | W32, limitations and migration, 30 Nov 2020 |
| N22 | peak throughput 605, 305 and 38 MB/s; p99 latency 5 ms and 25 ms at 200 MB/s, and 1 ms at 30 MB/s | Kafka, Pulsar and RabbitMQ with mirrored classic queues, in Confluent's test: three brokers on storage-optimised cloud instances (8 virtual cores, 64 GB memory, two NVMe drives each), 1 KB messages, 100 partitions (RabbitMQ: 24 queues), four producers and four consumers; Kafka at default flush settings; RabbitMQ with replication on and **persistence off** | W16, summary table and test sections, 21 Aug 2020. Run by Kafka's vendor. RabbitMQ's mirrored classic queues have since been superseded; `[unverified: memory]` for the supersession. |
| N23 | above 30,000 messages a second | Rate at which RabbitMQ hit CPU limits in the same test | W16, latency section |
| N24 | on the order of 80,000 and 100,000 messages a second; several million a second; above 4 million and above 17 million | RabbitMQ's own figures: one quorum queue (replicating and syncing each message); one classic queue; one stream read with well-filled chunks; one stream and five streams end to end with sub-entry batching | W17, "Performance". Vendor figures; the conditions are in linked posts that were **not read**. |
| N25 | 30 seconds | Default lock on a record delivered to a Kafka share consumer | W18, Kafka 4.4 |
| N26 | 2000 offsets | Default cap on a share group's in-flight span per partition, per RabbitMQ's account | W17. Not confirmed in Kafka's own docs on the part read. |
| N27 | up to 15 minutes; up to 365 days; 20 and 50 | SQS per-message delay; Kinesis retention; registered-consumer limit per stream on the two on-demand modes | W19, W20, as served 2026-12-25 |
| N28 | 64 KB per billed request; 1 MiB billed as 16; 1 to 10 messages per request; 1 million free requests a month | SQS billing units | W21, as served 2026-12-25 |
| N29 | 31 days against indefinite; 1 MBps per ordering key; latency on the order of 100 ms against on the order of 10 ms | Pub/Sub against Google's managed Kafka: retention, ordered throughput, typical end-to-end latency | W22 feature table, last updated 2026-12-10. **Column assignment of the two latency cells should be re-checked on the rendered page** (see 4.3). |
| N30 | 500 a second per queue; 31 days; 1 MB against 10 MB; 1,000 queues per project per region against 10,000 subscriptions per project | Cloud Tasks against Pub/Sub: maximum delivery rate (Pub/Sub has no stated ceiling), retention, maximum message size, object counts | W23 feature table, last updated 2026-12-10 |
| N31 | 300; 1,000; 2,000; 4,000 | Recommended maximum partitions (leader and follower replicas) per MSK Standard broker, smallest to largest broker sizes | W24 table |
| N32 | 60 percent; 85 percent; 3; 10 to 15 minutes per broker | MSK guidance: CPU ceiling, disk alarm level, minimum replication factor, typical duration of a broker size change | W24 |
| N33 | 80 GB; 64 KB | Azure: queue size above which Storage queues are advised over Service Bus queues; Storage queue message limit | W14, selection considerations |
| N34 | low single digit; 32 | RabbitMQ: recommended number of priority levels; strict priority levels on quorum queues | W25; W17 |
| N35 | a day or two | Longest delay the delayed-message plugin was designed for | W26, "Intended Use Cases" |

### Derived arithmetic

All `[derived]`; inputs from the table above.

- N2: 5.6 million jobs a day is about 65 jobs a second on average (5,600,000 / 86,400). N1: 18
  million a day is about 208 a second on average. Averages hide peaks; the source gives no peak.
- N2: 1,300 polls a second against about 65 jobs a second is about 20 polls per job, which is why
  the "0.02 rows examined per query" figure matters: most polls find nothing and must be cheap.
- N16: 9,000 tasks a second is about 778 million a day (9,000 x 86,400).
- N8 and N11: both bloat tests run at 50 jobs a second, about 4.3 million jobs a day, so the
  fault appears at a rate well below what Solid Queue reports handling; rate alone is not the
  trigger, the long transaction is.
- N28: a queue billed per request costs nothing at rest; a log billed per broker-hour costs the
  same at rest as under load. No prices were read, so no break-even is computed.

---

## 4. Disagreements, open questions, and what could not be verified

### 4.1 Disagreements between sources

- **Is a database a sound place for a queue?** Brandur Leach in 2015: "at least partly" not (W3).
  The same author in 2023: yes, with care (W4). 37signals, Dagster, Prequel, RudderStack: yes,
  and they run it (W5, W8, W29, W10). PlanetScale: yes, but the 2015 fault still exists in
  PostgreSQL 18 (W6). Morling: yes for jobs, no as a replacement for a log (W11). These are
  compatible once the workload is named: a job queue beside the data it concerns, on a database
  whose other transactions are kept short.
- **Throughput of a jobs table.** N3 (about 10,000 a second, one laptop), N4 (over 30,000 a
  second, vendor, no conditions), N5 (100,000 events a second, batched design with tables
  dropped whole) and N2 (65 a second average in production) are not comparable: different units
  (jobs, workflows, events), different designs, and only N2 and N5 are production figures. The
  page should not rank them.
- **How fast is RabbitMQ?** Confluent measured 38 MB/s on mirrored classic queues with
  persistence off (N22). RabbitMQ states about 80,000 messages a second on one quorum queue with
  every message synced (N24); at the 1 KB message size of Confluent's test that would be about
  80 MB/s on one queue `[derived]`, but RabbitMQ's message size is not stated on the part read.
  Different years, queue types and testers, each a vendor. RabbitMQ's own warning applies to
  both: a benchmark that tunes one side compares tuning effort (W17, "Performance").
- **Can a log do a queue's job now?** Kafka's documentation presents share groups as the answer
  for messaging workloads (W18). RabbitMQ says they close "a real gap" but leave delay, priority,
  expiry, dead-letter routing and deletion on acknowledgement missing (W17). Morling, writing in
  November 2025, said the feature was not yet ready for production use (W11). W17 says it was
  ready as of 4.2. The dates are consistent with each other; the remaining gaps are RabbitMQ's
  list and should be attributed.
- **Does Kafka suit autoscaled consumers?** Bilal says no, because of partitions (W12). Monzo
  scale within a partition by adding concurrency in their own library (W30). Both hold: the
  second is extra machinery the team wrote.

### 4.2 Not verified, or weak

- The release in which Kafka share groups became production-ready, and the default of the
  in-flight cap (N26): from RabbitMQ's page only.
- The versions in which `SKIP LOCKED` arrived (PostgreSQL 9.5, MySQL 8): authors' statements in
  W4 and W5, not checked against release notes.
- RabbitMQ features said to start with 4.3 or 4.4 (strict priority on quorum queues, native
  delivery delay, delayed retry, message deferral): read in the repository's `main` branch, which
  may be ahead of the released documentation.
- Gunnar Morling's employer at the time of W11: not stated on the part read. `[unverified:
  memory]` suggests a streaming vendor; the page should not rely on his independence.
- Whether RabbitMQ's mirrored classic queues, the type Confluent tested, still exist in current
  releases: `[unverified: memory]` that they were removed in the 4.x series.
- The reasons RudderStack chose PostgreSQL over Kafka: the opening of W9 was not captured.
- DBOS's figures (N4): no conditions.
- Any list price.

### 4.3 What the fact checker should re-check first

1. W22's feature table, row "End-to-end latency": my text conversion put "on the order of 100
   milliseconds" under Pub/Sub and "on the order of 10 milliseconds for well-behaved subscribers"
   under managed Kafka. "Subscribers" is Pub/Sub vocabulary, so the cells may be the other way
   round on the rendered page. Do not use N29's latency pair until checked.
2. W3's 60k and 30k figures are caption text; confirm they match the body before any use.
3. W5: the two volumes are different things (18 million is all of HEY's jobs; 5.6 million is
   what Solid Queue ran). Do not merge them.
4. W31: "4 outages" is for the month before the switch; "5x" is cost. Which machines the
   33 percent memory and 2x CPU figures describe was not established on the part read (the chart
   was not seen; the next paragraph discusses socket servers). Establish that before use.
5. W17 is RabbitMQ on Kafka. Every claim about Kafka taken from it must say so on the page or be
   confirmed in W18.
6. W16 is Confluent on RabbitMQ and Pulsar, 2020, with RabbitMQ persistence off. State all three
   conditions with any figure.
7. W20's statement that queues in Kinesis are "powered by Amazon SQS": recent wording on a living
   page; re-read before publishing.

---

## 5. Further reading picks

1. **W17, RabbitMQ team, "RabbitMQ vs. Apache Kafka"** (long; about an hour). The most detailed
   current comparison of the two models, written by one side and open about it. Best single
   source for what per-message handling means.
2. **W30, Monzo, "How we built a queue on top of Kafka"** (about 15 minutes). What it takes to get
   queue behaviour from a log, by the people who did it.
3. **W3 and W4 together, Brandur Leach** (about 25 minutes and 10 minutes). The failure of a jobs
   table and, eight years later, the same author's case for one.
4. **W5, 37signals, "Introducing Solid Queue"** (5 minutes). A production jobs table with real
   numbers, and the design choices that keep the polled table small.
5. **W20, AWS, the two SQS-or-Kinesis answers** (5 minutes). The shortest official statement of
   the decision rule.
6. **W11, Gunnar Morling** (15 minutes). The counterweight to "just use Postgres": what a log
   gives that a table does not.

---

## 6. Could not source

- A first-party account of a team that moved **from a log back to a queue or a table** with
  numbers. Iterable (W32) moved work queues off RabbitMQ to Pulsar and kept Kafka for ingestion;
  Segment's Centrifuge article, recalled as such a case, is on a host that refuses (X3).
- DoorDash's and Uber's written accounts (X5, X8), and LinkedIn's Kafka operations articles (X1).
- A measured comparison of the three choices by a party that sells none of them.
- Current prices for any managed service.
- An independent throughput ceiling for `SKIP LOCKED` queues with stated hardware.
- The paid books (B1 to B3): `model memory` only; they support nothing here.

## Run log: the page's SQL on PostgreSQL 16.15, 2026-12-26

Our own run, throwaway local container, not a source. `jobs` table with the partial index on
`(id) WHERE state = 'waiting'`, 200,000 `failed` rows and one waiting row, vacuumed: the claim
used the partial index (execution 0.16 ms). The sweep and the requeue of `failed` rows ran.
`VACUUM (VERBOSE) jobs` after deleting 1,000 rows while another repeatable-read transaction was
open: "0 removed, 1000 remain, 1000 are dead but not yet removable"; run again after it ended:
"1000 removed, 0 remain, 0 are dead but not yet removable". Two concurrent claims were run on the
first draft and by staff review 1, not in this run.
