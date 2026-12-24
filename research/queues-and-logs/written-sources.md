# Research notes: "How do queues and logs work?" (written sources)

Researcher pass over written sources for the building-block page `queues-and-logs` (step 18): a
paper, official documentation, a first-party engineering article and one free book chapter. Talks
and first-party incident reports are in the companion file `talks-and-incidents.md`; its IDs (T1,
T2, I1 to I5) are used here for cross-reference. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain command-line client and its
text (converted with `w3m` or `pdftotext`, or read as Markdown source) was read directly, not
through a summarising tool. Web searches were used only to find candidates; nothing from a search
digest is evidence. Where only part of a document was read, the level is `partial read` and the row
says which part. Figures and diagrams did not survive text extraction; nothing that appears only in
a picture is cited. Downloads are in a new scratch subfolder, `qal18`; no other scratch file was
touched.

**Robots files and refusals.** The robots file of every site was read before fetching from it.

- `www.linkedin.com`: lists AI clients by name (several of Anthropic's among them) and disallows
  everything for them. **Refused.** Kreps's "The Log" is published by LinkedIn and its present
  address is under this host. The old address on `engineering.linkedin.com` (whose own robots file
  is empty) answers 404; one request for it was made and returned nothing. **Nothing of "The Log"
  was read.** See X1.
- `www.rabbitmq.com`: no robots file (404). The tutorial page on the AMQP 0-9-1 model was served
  normally (S13). Every page under `/docs/` answered 403 with a "Just a moment" script challenge.
  **Treated as a refusal; not retried, no other client tried.** The same documents are published by
  the RabbitMQ team as Markdown in their own repository, `rabbitmq/rabbitmq-website` on GitHub,
  which is the source the site is built from. Under the rule that an authors' own copy is a source
  in its own right, those files were read and are named as the copy read (S6 to S12). **Flagged for
  the owner**: if the owner reads the challenge on `/docs/` as covering the team's repository too,
  S6 to S12 must be dropped. Second caution: the files are from the `main` branch, folder `docs/`,
  which may describe a release newer than the one the site shows as current (the site's version
  menu, seen on S13, lists "Next" above 4.4). Statements beginning "Starting with RabbitMQ 4.3" are
  quoted as the files give them.
- `careersatdoordash.com` and `doordash.engineering`: the request for the robots file itself
  returned 403. Treated as a refusal. Nothing fetched. See X4.
- `notes.stephenholiday.com` (a third party's copy of the Kafka paper): 403, and not an author or
  employer copy in any case. Not used.
- `www.microsoft.com`: no AI rules; `/*wp-content/uploads/` is explicitly allowed. The Kafka paper
  was read from there (S1). Note for the ledger: the authors worked at LinkedIn, not Microsoft.
  This copy sits on Microsoft Research's site (the NetDB 2011 workshop, where the paper appeared,
  was run from there) and it is the copy the Apache Kafka project's own "Books and Papers" page
  links to. I read it as the venue's copy, pointed to by the authors' project. **Flagged for the
  owner** in case the owner reads it as a third-party copy.
- `sites.computer.org` (IEEE Data Engineering Bulletin, the publisher's free copy): no robots file
  (404). Read (S5).
- `redis.io`: names AI clients and allows them. `blog.cloudflare.com`: content signals all set to
  yes. `kafka.apache.org`, `docs.aws.amazon.com`, `aws.amazon.com`, `cloud.google.com` and
  `docs.cloud.google.com`, `sre.google`, `slack.engineering`, `www.infoq.com`,
  `www.enterpriseintegrationpatterns.com` (no robots file), `docs.nats.io` (no robots file),
  `raw.githubusercontent.com` (no robots file): no rule against AI clients and none of the paths
  used is disallowed.

One slip to record: the first batch of robots requests was sent with a client name that contained
the project's name. All later requests used the client's default name. No page content was fetched
under the first name.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <file>]`: verified by the researcher of a published page, recorded in that
  page's research folder, and not re-opened by me.
- `[unverified: memory]`: from model memory, not checked against a source.
- `[derived]`: my own arithmetic or logic.

Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker can
find the passage. They are not for the page.

Vocabulary note: the sources say producer or publisher; consumer, subscriber or receiver; queue,
topic, subscription, stream or log; offset or position; acknowledge, delete (SQS) or commit
(Kafka). These notes say "producer", "consumer" and "acknowledge" except when reporting a source's
own term. Kafka version numbers are shortened to two parts (0.11, 2.3, 4.4).

What the published page `sync-or-async` already says, so this page need not: when to make a call
asynchronous; that a queue smooths bursts but not sustained overload; that a backlog outlasts the
outage (AWS Lambda, 13 June 2023); that old work can be useless or dropped (GitHub, October 2018);
the drain arithmetic; and one paragraph on a message that can never be processed. This page
explains the mechanisms underneath those statements.

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S21 (twenty-one).

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL (the copy read) | Tier | Access level | What was actually read |
|----|-------|-----------|------|---------------------|------|--------------|------------------------|
| S1 | Kafka: a Distributed Messaging System for Log Processing | Jay Kreps, Neha Narkhede, Jun Rao (LinkedIn) | NetDB'11, 12 June 2011 | https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf (venue copy on Microsoft Research, linked from the Apache Kafka project's Books and Papers page) | 1 | partial read | Sections 1, 2, 3 (3.1 to 3.3), 5 and 6 in full; of section 4 (usage at LinkedIn) only the closing paragraph. Figures 1 to 5 seen only as their labels. |
| S2 | Apache Kafka documentation, "Design" | Apache Kafka project | version 4.4 docs, read 2026-12-24 | https://kafka.apache.org/44/design/design/ | 1 | partial read | Motivation; Persistence (with "Constant Time Suffices"); The Producer; The Consumer (push vs pull, consumer position, offline data load, static membership); Message Delivery Semantics; The Share Consumer; the first two paragraphs of Replication. Not read: Efficiency, Using Transactions, the rest of Replication, Log Compaction, Quotas. |
| S3 | Apache Kafka documentation, "Introduction" | Apache Kafka project | version 4.4 docs | https://kafka.apache.org/44/getting-started/introduction/ | 1 | partial read | "Main Concepts and Terminology" only. |
| S4 | Apache Kafka documentation, configuration reference (topic, broker, consumer) | Apache Kafka project | version 4.4 docs | https://kafka.apache.org/44/configuration/topic-configs/ , https://kafka.apache.org/44/configuration/broker-configs/ , https://kafka.apache.org/44/configuration/consumer-configs/ | 1 | partial read | Only these entries: `retention.ms`, `retention.bytes`, `cleanup.policy`; `log.retention.hours`, `offsets.retention.minutes`, `group.share.delivery.count.limit`; `max.poll.interval.ms`, `session.timeout.ms`, `auto.offset.reset`, `enable.auto.commit`, `auto.commit.interval.ms`, `max.poll.records`. |
| S5 | Kafka, Samza and the Unix Philosophy of Distributed Data | Martin Kleppmann, Jay Kreps | IEEE Data Engineering Bulletin, December 2015 | http://sites.computer.org/debull/A15dec/p4.pdf (publisher's free copy) | 1 | partial read | Abstract and start of the introduction; section 2 (Kafka: the log, offsets, replication) with 2.1 (performance and scalability, consumer groups); the passage of 4.2 on back-pressure; 4.4 (limitations). Not read: section 3 (Samza), 4.1, most of 4.2 and 4.3, section 5. |
| S6 | Consumer Acknowledgements and Publisher Confirms | RabbitMQ team | repository `main`, read 2026-12-24 | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/confirms.md (authors' repository; the site page `/docs/confirms` refused) | 1 | partial read | From the top to the start of "Negative Acknowledgments for Publishes": basics, delivery tags, acknowledgement modes, multiple acks, negative acks and requeueing, prefetch, throughput, automatic requeueing, double acking, the opening of publisher confirms. Code samples skipped. Not read: the rest of publisher confirms, latency, data safety and limitations sections. |
| S7 | Quorum Queues | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/quorum-queues/index.md (authors' repository; site page refused) | 1 | partial read | Overview; What is a Quorum; Length Limit; Dead Lettering (opening); Consumer Timeout (opening and "How It Works"); Poison Message Handling to "Configuring the Limit"; Fault Tolerance and Minimum Number of Members Online; Data Safety. The rest (about 80% of a long page) not read. |
| S8 | Dead Letter Exchanges | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/dlx.md (authors' repository; site page refused) | 1 | partial read | "What is a Dead Letter Exchange", "How Dead Lettering is Configured" (opening), first paragraph of "Safety". |
| S9 | Consumers | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/consumers.md (authors' repository; site page refused) | 1 | partial read | "Delivery Acknowledgement Timeout" (opening) and "Single Active Consumer" (opening) only. |
| S10 | Queues | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/queues.md (authors' repository) | 1 | partial read | "Message ordering" and "When messages can be reordered" only. |
| S11 | Queue Length Limit | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/maxlength/index.md (authors' repository) | 1 | partial read | Overview, Default Max Queue Length Limit Behaviour, Queue Overflow Behaviour. |
| S12 | Streams | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/streams.md (authors' repository) | 1 | partial read | "What is a Stream" and "Use Cases for Using Streams" only. |
| S13 | AMQP 0-9-1 Model Explained | RabbitMQ team | page read 2026-12-24 (site version menu shows 4.4 current) | https://www.rabbitmq.com/tutorials/amqp-concepts | 1 | partial read | Brokers and Their Role; AMQP 0-9-1 Model in Brief; "a Programmable Protocol"; Queues (opening); Consumers; Message Acknowledgements; Rejecting Messages; Negative Acknowledgements; Prefetching Messages; the paragraph on persistent messages. Not read: exchange types, bindings, connections, channels, virtual hosts. |
| S14 | Amazon SQS visibility timeout (SQS Developer Guide) | AWS | current docs, undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | 1 | partial read | Everything down to the second "Best practices" bullet (the 12-hour limit). The remaining best-practice bullets not read. One timeline figure not seen. |
| S15 | Amazon SQS standard queues; at-least-once delivery; FIFO queues; FIFO delivery logic; exactly-once processing (SQS Developer Guide) | AWS | current docs, undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues.html , `.../standard-queues-at-least-once-delivery.html` , `.../sqs-fifo-queues.html` , `.../FIFO-queues-understanding-logic.html` , `.../FIFO-queues-exactly-once-processing.html` | 1 | full text read (four short pages); partial read (FIFO delivery logic: "Sending messages" and "Receiving messages" items 1 and 2) | As stated. |
| S16 | Using dead-letter queues in Amazon SQS; Amazon SQS message quotas (SQS Developer Guide) | AWS | current docs, undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html , `.../quotas-messages.html` | 1 | full text read (dead-letter queues); partial read (quotas: the rows for message retention, throughput, delay, size and visibility timeout; table columns were scrambled by text extraction) | As stated. The dead-letter page is S7 of `research/sync-or-async/written-sources.md`; re-read here. |
| S17 | Google Cloud Pub/Sub documentation: Subscription overview; Subscription properties; Extend ack time with lease management; Order messages; Dead-letter topics | Google | each page says "Last updated 2026-12-10 UTC" | https://docs.cloud.google.com/pubsub/docs/subscription-overview , `.../subscription-properties` , `.../lease-management` , `.../ordering` , `.../dead-letter-topics` (the `cloud.google.com` addresses redirect here) | 1 | partial read | Overview: opening, Subscription workflow, Types, Default subscription properties. Properties: Message retention duration, Retain acknowledged messages, Expiration period (opening), Acknowledgment deadline. Lease management: opening and "Lease management configuration". Ordering: opening, "Overview of message ordering", "Considerations" down to "Hot key". Dead-letter topics: "How dead-letter topics work", "How maximum delivery attempts are calculated", first property. Code samples not read. |
| S18 | Avoiding insurmountable queue backlogs (Amazon Builders' Library) | Page byline shows "David", Sr. Principal Engineer at AWS (surname is model memory) | published and last modified 5 Dec 2019 | https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs (where https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/ now redirects) | 1 | partial read | This session: "The duplicitous nature of queues", "Queue-based systems", "Failures in asynchronous systems", "How we measure availability and latency", and from "Sending backpressure upstream" to "Plan for cross-host debugging". Not re-read: the multitenant backlog strategies in the middle. The sync-or-async researcher read the whole article (its S1). |
| S19 | Site Reliability Engineering, ch. 22 "Addressing Cascading Failures" | Book eds. Beyer, Jones, Petoff, Murphy (chapter author not re-checked) | 2016 | https://sre.google/sre-book/addressing-cascading-failures/ | 1 | partial read | "Queue Management" only (four paragraphs). The chapter "Handling Overload" was downloaded and searched for "queue"; it has no passage on queues and is not cited. |
| S20 | Redis Streams (data type documentation) | Redis | current docs, undated | https://redis.io/docs/latest/develop/data-types/streams/ | 1 | partial read | "Consumer groups" (opening and the five guarantees), "Recovering from permanent failures" (opening), "Claiming and the delivery counter", "Differences with Kafka (TM) partitions", "Capped Streams" (opening), "Persistence, replication and message safety". The page is very long; the tutorial parts were not read. |
| S21 | Competing Consumers; Point-to-Point Channel (Enterprise Integration Patterns site) | Gregor Hohpe, Bobby Woolf | book 2003; pages carry later Kafka examples | https://www.enterpriseintegrationpatterns.com/patterns/messaging/CompetingConsumers.html , https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html | 2 | partial read | The free excerpt of each: problem, solution statement, first paragraph, and on Competing Consumers the "Apache Kafka" example. The pages say the full pattern is only in the book. Guaranteed Delivery and Dead Letter Channel were downloaded; the first was not read, the second is S11 of the sync-or-async notes. |
| X1 | The Log: What every software engineer should know about real-time data's unifying abstraction | Jay Kreps | 2013 (year from memory) | LinkedIn Engineering blog | 1 | could not access | LinkedIn's robots file disallows AI clients by name. The old `engineering.linkedin.com` address returns 404. Nothing read. Supports no claim. |
| X2 | RabbitMQ documentation as served at `www.rabbitmq.com/docs/` (confirms, consumer-prefetch, dlx, quorum-queues, streams, consumers) | RabbitMQ team | - | https://www.rabbitmq.com/docs/confirms and siblings | 1 | could not access | 403 with a script challenge on every `/docs/` page. Not retried. The team's repository copies were read instead (S6 to S12). |
| X3 | NATS JetStream consumers | NATS authors | - | https://docs.nats.io/nats-concepts/jetstream/consumers | 1 | could not access | The address redirected to a tutorial page on pull consumers, which was downloaded and searched; the section on acknowledgement and redelivery is on another page that was not fetched. Nothing from NATS is used. |
| X4 | DoorDash engineering blog (an account of task-queue outages on RabbitMQ) | DoorDash | - | `careersatdoordash.com`, `doordash.engineering` | 1 | could not access | Robots requests returned 403. Nothing fetched. The post's content is model memory and supports no claim. |
| B1 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |
| B2 | Enterprise Integration Patterns (the book) | Hohpe, Woolf | 2003 | https://www.enterpriseintegrationpatterns.com/ | 2 | model memory | Not opened beyond the free excerpts in S21. |

Sources opened and read at least in part: 21 rows (S1 to S21), about 35 separate documents.

---

## 2. Findings

### 2.1 What a queue between two programs is, and what it buys

- A broker is a separate program that takes messages from producers and passes them to consumers;
  all three can be on different machines (S13). `[verified: read in source]`
- A queue accepts a message and keeps it until it is fully processed, through outages and failures
  of what sits behind it; instead of dropping work it re-drives it. Amazon states the trade in one
  sentence: more durability and availability, paid for with occasional extra latency from retries
  (S18). `[verified: read in source]`
  **Quote for checking**: "a queue increases a system's durability and availability, at the price
  of occasional increased latency due to retries"
- The sender need not wait for the receiver. Kafka's introduction: producers and consumers are
  decoupled and "producers never need to wait for consumers" (S3). `[verified: read in source]`
- The receiver can be away. Amazon's IoT example: a subscribed device may be offline when a message
  is published and expects to be caught up when it reconnects (S18). Kafka was designed so a
  consumer that loads data only periodically (a nightly batch) can still read everything (S2,
  "Offline Data Load"; S1 section 2). `[verified: read in source]`
- A burst is absorbed: the load-levelling argument is already sourced in the sync-or-async notes
  (its S3, Azure pattern) and is not re-read here. `[verified earlier:
  research/sync-or-async/written-sources.md]`

### 2.2 Design one: a broker's queue (hand out, wait for the acknowledgement, delete)

- The AMQP 0-9-1 model: producers publish to an exchange, the exchange copies the message into
  queues by rules called bindings, and the broker delivers from the queue to subscribed consumers
  or lets them fetch on demand (S13). `[verified: read in source]`
- A queue can have more than one consumer (S13). The pattern has a name: competing consumers. Any
  of them might get a given message; only one does (S21). `[verified: read in source]`
  **Quote for checking** (Point-to-Point Channel): "ensures that only one receiver consumes any
  given message"
- **The question an acknowledgement answers** is when the broker may remove a message. AMQP gives
  two modes: remove it as soon as it is sent (automatic), or only after the consumer sends an
  acknowledgement (explicit). In explicit mode the application chooses the moment: on receipt, or
  after fully processing (S13). `[verified: read in source]`
  **Quote for checking**: "a broker will only completely remove a message from a queue when it
  receives a notification for that message"
- Automatic acknowledgement is called "fire-and-forget" by RabbitMQ: a message is counted as
  delivered once written to the TCP socket, so if the connection closes before the consumer has
  it, the message is lost. RabbitMQ says this mode "should be considered unsafe" (S6).
  `[verified: read in source]`
- **Redelivery.** With manual acknowledgement, every delivery not yet acknowledged is put back on
  the queue when the consumer's channel or connection closes: connection loss, a crashed consumer
  process, a protocol error. It takes time to notice a dead client. A redelivered message is
  flagged, and may go to a different consumer than the first time (S6). `[verified: read in
  source]`
  **Quote for checking**: "consumers must be prepared to handle redeliveries and otherwise be
  implemented with idempotence in mind"
- A consumer can also refuse a message: reject it and ask the broker either to requeue it or to
  discard it (or dead-letter it if that is set up). If every consumer requeues the same message
  because of a passing condition, they form a requeue and redelivery loop that burns network and
  CPU (S6, S13). `[verified: read in source]`
- **Prefetch: how many unacknowledged messages a consumer may hold.** Deliveries are pushed and
  acknowledgements flow back asynchronously, so there is a sliding window of unacknowledged
  deliveries. The prefetch count caps that window; when it is reached the broker stops delivering
  on that channel until one is acknowledged. Zero means no limit (S6). This is the broker-queue
  form of back-pressure on the consumer side. `[verified: read in source]`
- **A timeout on the acknowledgement.** RabbitMQ quorum queues return messages to the queue if a
  consumer holds them unacknowledged past a timeout; the default is 30 minutes (S9, S7).
  `[verified: read in source]` (S7 says the feature is available as of RabbitMQ 4.3; see the
  caution about the `main` branch above.)
- **The same mechanism with a clock instead of a connection: the SQS visibility timeout.** SQS has
  no long-lived connection to watch. Receiving a message does not remove it; it hides it from other
  consumers for the visibility timeout. The consumer must delete it before the timeout expires. If
  it does not, the message becomes visible again and the same or another consumer can receive it
  (S14). `[verified: read in source]`
  **Quote for checking**: "it remains in the queue but becomes temporarily invisible to other
  consumers"
- A consumer doing long work extends the timeout as it goes (`ChangeMessageVisibility`), which SQS
  calls a heartbeat; setting it to 0 hands the message back at once (S14). `[verified: read in
  source]`
- **Pub/Sub's acknowledgement deadline is the same idea.** A delivered, not yet acknowledged
  message is "outstanding"; the subscriber has a limited time (the `ackDeadline`) to acknowledge,
  after which Pub/Sub tries to deliver it again. Client libraries extend the deadline automatically
  ("lease management") (S17). `[verified: read in source]`
- **The trade in choosing the timeout**, stated by Google: a low value makes duplicates more
  likely; a high value delays the redelivery of failed messages (S17). SQS says the same about a
  timeout set too high (S14). `[verified: read in source]`
  **Quote for checking** (S17): "A low value increases the likelihood of duplicates and a high
  value delays the redelivery of failed messages."
- **Why the broker's bookkeeping is heavy.** The Kafka authors' account of the broker-queue design:
  the broker must keep several states for every single message (locked so it is not handed out
  twice, then marked consumed so it can be removed), and must decide what to do with messages sent
  but never acknowledged (S2, "Consumer Position"). `[verified: read in source]`

### 2.3 Design two: a log (append, keep, each consumer remembers its place)

- A partition of a topic is a log: an append-only sequence of messages kept in files. A new message
  is appended at the end and gets an offset, a number that only grows within that partition (S1
  section 3.1; S5 section 2). `[verified: read in source]`
  **Quote for checking** (S1): "each message is addressed by its logical offset in the log"
- A consumer reads a partition in order, asking each time for "messages from offset N on". The
  whole of what it has consumed in that partition is one number: the offset of the next message
  (S2). `[verified: read in source]`
  **Quote for checking** (S2): "the position of a consumer in each partition is just a single
  integer, the offset of the next message to consume"
- Acknowledging an offset means "I have everything before this" (S1 section 3.1). There is no
  per-message acknowledgement in this design. `[verified: read in source]`
- **Who keeps the position.** In the 2011 paper the broker keeps no record of what each consumer
  has read; the consumer side does (then in ZooKeeper) (S1, "Stateless broker"). In current Kafka
  the position is stored as a message in an internal topic (S2, delivery semantics). The page
  should say "the consumer group's position is stored separately from the messages", not "the
  broker knows nothing". `[verified: read in source]`
- **Because nobody tells the broker a message is finished, it cannot delete on consumption.**
  Kafka deletes by age instead: a message is removed once it has been kept longer than a set period
  (S1). The current documentation: events "are not deleted after consumption"; a per-topic setting
  says how long to keep them (S3). `[verified: read in source]`
  **Quote for checking** (S1): "A message is automatically deleted if it has been retained in the
  broker longer than a certain period, typically 7 days."
- **Replay follows for free.** A consumer can move its position back and read again, for instance
  after fixing a bug in its own code (S1, S2). `[verified: read in source]`
  **Quote for checking** (S2): "This violates the common contract of a queue, but turns out to be
  an essential feature for many consumers."
- **Many independent readers.** Each consumer group keeps its own offsets, so several groups read
  the same topic at their own pace without affecting each other (S5; S1 section 3.2). In the
  broker-queue model the same effect needs one queue per subscriber (S12, "Large fan-outs").
  `[verified: read in source]`
- **Pull, not push.** The Kafka consumer asks for data; the broker does not push it. The stated
  reason is the slow consumer: a pushed consumer is overwhelmed when it is slower than production,
  a pulling consumer "simply falls behind and catches up when it can". A long poll avoids a busy
  loop when there is nothing to read (S2; S1 section 2). `[verified: read in source]`
- **Why a log can afford to keep everything.** The design argument in S2: sequential appends and
  reads on disk are fast and their cost does not grow with the amount stored, whereas per-message
  index structures get slower as data grows; so keeping a week of messages costs disk, not speed.
  `[verified: read in source]` (S2's disk figures are from the original design era and are not
  reused; see 3.)
- **The same vendor now ships both.** RabbitMQ's streams are an append-only log with
  "non-destructive consumer semantics", added because its queues delete on consumption and so
  cannot replay, and "can perform worse" with millions of messages waiting (S12). Kafka 4.x has
  "share groups": several consumers on one partition, records acknowledged one by one under a
  time-limited lock, delivery attempts counted (S2, "The Share Consumer"). The two designs are
  mechanisms, not products. This is for "Going deeper"; which to choose is the later decision page.
  `[verified: read in source]`
- **A third arrangement: per-message tracking on top of a log.** Redis Streams keeps the entries
  as a log, and for each consumer group keeps the list of entries delivered but not yet
  acknowledged, with their owner. There is no timeout by default: if a consumer dies for good, its
  pending entries stay assigned to it until another consumer explicitly claims them (S20).
  `[verified: read in source]`
  **Quote for checking**: "otherwise the server will leave the messages pending forever and
  assigned to the old consumer"

### 2.4 Why a message can arrive twice

- **The unavoidable gap.** The consumer does two things: the work, and telling the broker. They
  cannot happen at the same instant. If the consumer finishes the work and fails before the
  acknowledgement lands, the broker hands the message out again (S2, "Consumer Position").
  `[verified: read in source]`
  **Quote for checking**: "if the consumer processes the message but fails before it can send an
  acknowledgement then the message will be consumed twice"
- **The same gap in a log.** Process then save the position: a crash between the two means the next
  process re-reads messages already processed (at least once). Save the position then process: a
  crash between the two means those messages are never processed (at most once) (S2, "Message
  Delivery Semantics", the two numbered options). `[verified: read in source]`
- In a log, the unit that is repeated is everything after the last saved position, not one message
  (S1 section 3.3; S5 section 4.4). `[verified: read in source]`
  **Quote for checking** (S5): "any messages processed between the last checkpoint and the crash
  are processed twice"
- **A slow consumer looks like a dead one.** If processing outlasts the visibility timeout, SQS
  gives the message to a second consumer while the first is still working (S18, "Heartbeating
  long-running messages"; S14). In Kafka, a consumer that does not call `poll()` within
  `max.poll.interval.ms` is treated as failed and its partitions are given to another member (S4).
  `[verified: read in source]`
- **The broker itself can repeat.** SQS standard queues: a server holding a copy may be down when
  the delete arrives, so the copy survives and is delivered again (S15). Pub/Sub: a message may be
  redelivered even after its acknowledgement call returned success (S17). `[verified: read in
  source]`
  **Quote for checking** (S17): "although rare, any message can be redelivered at any time"
- **The producer side has the same gap.** A producer that gets a network error cannot tell whether
  the message was stored, and resending may store it twice (S2). RabbitMQ's publisher confirms and
  Kafka's producer acknowledgements exist so the producer knows when the broker has taken
  responsibility (S6, S2). `[verified: read in source]`
- All four vendors give the same instruction: make the consumer idempotent (S6, S15, S17, S2).
  How is the `idempotency` page's subject and, later, `delivery-guarantees`. `[verified: read in
  source]`
- What "exactly once" features do, in one line each, so the page does not overclaim: Kafka's
  idempotent producer (since 0.11) removes duplicates caused by producer resends using a producer
  id and sequence numbers; its transactions let "read, process, write back to Kafka" commit the
  output and the offset together; for other destinations the consumer must store its offset with
  its output (S2). SQS FIFO queues drop a resend of the same message within a 5-minute
  deduplication interval (S15). `[verified: read in source]`
  **Quote for checking** (S2): "Many systems claim to provide \"exactly-once\" delivery semantics,
  but it is important to read the fine print"

### 2.5 Ordering: why it survives only within one partition or one consumer

- A queue hands messages out in the order they went in, but RabbitMQ lists what breaks the
  effective order: priorities, and several active consumers on one queue, because any redelivery
  puts an older message behind newer ones already delivered (S10). `[verified: read in source]`
  **Quote for checking**: "the broker still dequeues in FIFO, but any redelivery can change order"
- Even without redelivery, two consumers working in parallel finish in their own time. Redis says
  it plainly: with one stream and N consumers, messages about the same item "may be consumed out
  of order", because one consumer may finish message 3 before another finishes message 4 (S20;
  wording there has the numbers the other way round, the point is the same). `[verified: read in
  source]`
- RabbitMQ's answer for strict order on a queue is a single active consumer: only one of the
  registered consumers receives messages; another takes over if it goes (S9). `[verified: read in
  source]`
- Kafka's guarantee is per partition: messages from one partition reach a consumer in order; there
  is no guarantee across partitions (S1 section 3.3; S5 4.4). `[verified: read in source]`
  **Quote for checking** (S1): "there is no guarantee on the ordering of messages coming from
  different partitions"
- The producer chooses the partition, usually by hashing a key, so everything for one key (one
  user, one order) lands in one partition and stays in order (S2 "Load balancing"; S3).
  `[verified: read in source]`
- **The same idea in the managed queues.** SQS FIFO: strict order within a message group id, none
  across groups; while a message of a group is in flight, later messages of that group are held
  back (S15, S14). Pub/Sub: order only among messages with the same ordering key, and only if the
  subscription enables it (S17). `[verified: read in source]`
- **What ordered delivery costs** (S17): redelivering one message redelivers every later message of
  that key, even acknowledged ones; one slow key holds its own later messages; and Google states
  that ordered delivery lowers publish availability and raises end-to-end latency. SQS warns that a
  dead-letter queue on a FIFO queue breaks the order (S16). `[verified: read in source]`
- Pub/Sub notes that an ordering key is not a partition: there are expected to be far more keys
  than partitions (S17). Useful for "Going deeper". `[verified: read in source]`

### 2.6 Consumer groups, and how partitions bound parallelism

- A consumer group is a set of consumers that share the work of a topic: each message goes to one
  member. Different groups each get everything (S1 section 3.2). `[verified: read in source]`
- **The design decision**: the partition is the smallest unit of parallelism. At any moment one
  partition is read by one consumer of the group. The paper gives the reason: letting several
  consumers share a partition would need locking and per-message state, which is exactly what the
  log design avoids (S1). `[verified: read in source]`
  **Quote for checking** (S1): "all messages from one partition are consumed only by a single
  consumer within each consumer group"
- **The bound**: a group cannot usefully have more working members than the topic has partitions
  (S5; S21's Kafka example states it as a trade-off). `[verified: read in source]`
  **Quote for checking** (S5): "the maximum number of processes in a consumer group equals the
  number of partitions of the topic being consumed"
- The paper's advice follows: create many more partitions than consumers ("over partitioning") so
  load can be spread evenly (S1). `[verified: read in source]`
- **Consumers do not really compete in a log.** The decision of who gets a message is made in
  advance by partition assignment, so an idle consumer cannot help a busy one whose partition is
  backed up (S21, Kafka example). In a broker queue, or in Redis consumer groups, a faster consumer
  simply takes more messages (S20). `[verified: read in source]`
- **Rebalance.** When a consumer joins or leaves, or brokers change, partitions are reassigned
  among the group; the new owner starts from the stored offset (S1 section 3.2 and Algorithm 1).
  Whatever the old owner processed after its last saved offset is processed again (S1 3.3).
  `[verified: read in source]`
- How a member is judged dead in current Kafka: no heartbeat within the session timeout, or no
  `poll()` within `max.poll.interval.ms`; either triggers a rebalance (S4). Static membership
  (since 2.3) lets a restarting member keep its identity so a deploy does not shuffle the whole
  group (S2). `[verified: read in source]`
- The share-group alternative lifts the bound: partitions may be assigned to several consumers and
  "the number of consumers in a share group can exceed the number of partitions", at the price of
  per-record locks and acknowledgements (S2). `[verified: read in source]`

### 2.7 When consumers are slower than producers

- **Two modes.** Amazon: with no backlog the system is fast; once arrivals exceed processing it
  flips into a mode where end-to-end delay keeps growing and takes a long time to work off (S18).
  `[verified: read in source]`
- **What to watch.** In a queue: depth, and better, the age of the oldest message, because the
  producer's own error rate and latency only reflect the queue service (S18). In a log: lag, the
  distance between the newest offset and the group's committed offset, per partition (T1, T2 in the
  talks file; the Kafka documentation pages read do not define lag). `[verified: read in source]`
  **Quote for checking** (S18): "we focus more on measuring the age of messages that are in the
  queue"
- Amazon separates the age of first attempts from the age of retries, so that retried messages do
  not hide a system-wide backlog (S18). `[verified: read in source]`
- **An unbounded buffer hides the problem; a bounded one pushes back.** Kafka chose not to push
  back on producers: the log on disk is the buffer, and a slow consumer does not slow anyone else,
  until it falls further behind than the retention period, at which point the messages it has not
  read are deleted (S5 section 4.2). `[verified: read in source]`
  **Quote for checking**: "Kafka topics deliberately do not provide backpressure"
- **Bounded queues.** RabbitMQ can cap a queue by message count or bytes. At the cap the default is
  to drop (or dead-letter) the oldest messages; the alternative, `reject-publish`, refuses new ones
  and tells a producer that uses confirms with a negative acknowledgement (S11). The cap counts
  ready messages, not those delivered and awaiting acknowledgement (S11). `[verified: read in
  source]`
- **Back-pressure upstream.** Amazon: when a workload builds a backlog its consumers cannot clear,
  many systems start rejecting work at the producer, for example by scaling an inbound throttle
  inversely to queue depth. It is not used everywhere: order processing accepts orders and lets the
  backlog build (S18). `[verified: read in source]`
- **Inside one server** the same rule applies to the request queue in front of a thread pool:
  queued requests use memory and add latency; the SRE book recommends a short queue relative to the
  pool for steady traffic so the server rejects early (S19). `[verified: read in source]`
- **A timeout turns slowness into extra load.** When overload pushes processing time past the
  visibility timeout, each message is handed to a second and third consumer while the first is
  still working (S18). `[verified: read in source]`
  **Quote for checking**: "it causes an already overloaded service to essentially fork-bomb itself"
- **In-flight limits.** A consumer that receives and never deletes inflates the count of in-flight
  messages; SQS standard queues stop returning messages at about 120,000 in flight (S14, S18).
  `[verified: read in source]`
- Recovery arithmetic (an hour of outage needs double capacity for an hour) is already on the
  sync-or-async page from the same source; do not repeat it. `[verified earlier:
  research/sync-or-async/written-sources.md]`

### 2.8 Messages that can never be processed

- The mechanism: a message that makes its consumer fail is never acknowledged, so it is
  redelivered, fails again, and so on. RabbitMQ calls these poison messages (S7). `[verified: read
  in source]`
- **Counting deliveries.** The broker counts attempts per message and, past a limit, moves the
  message aside. SQS: `maxReceiveCount` in a redrive policy, then the message goes to the
  dead-letter queue (S16). RabbitMQ quorum queues: a delivery limit, default 20 since RabbitMQ 4.0;
  past it the message is dead-lettered if a dead-letter exchange is configured and **dropped if
  not** (S7). Pub/Sub: maximum delivery attempts, default 5 (S17). `[verified: read in source]`
  **Quote for checking** (S7): "the message will be dropped (removed) or dead-lettered (if a DLX
  is configured)"
- A dead-letter queue is an ordinary queue (S8 says the exchange is a normal exchange; S16 says
  you create a queue first and then designate it). `[verified: read in source]`
- Other ways into a RabbitMQ dead-letter exchange: a consumer rejects without requeue; the message
  outlives its time-to-live; the queue is over its length limit (S8). `[verified: read in source]`
- **What the count is not.** Pub/Sub's count is approximate and can reset; a message may be
  delivered more times than the configured maximum (S17). In RabbitMQ since 4.3, requeues by
  `basic.nack` and acknowledgement timeouts do not count towards the limit; consumer crashes and
  `basic.reject` do (S7). With a prefetch above 1, innocent messages that were in flight alongside
  the poison one, and were requeued with it each time the consumer crashed, can be discarded too
  (S7). `[verified: read in source]`
- **In a log there is no per-message count.** A consumer that cannot process the message at its
  position cannot move past it without deciding to: it either stays stuck (lag grows on that
  partition and everything behind the message waits) or skips by committing past it, usually after
  writing the message to another topic itself. `[derived]` from S1 3.1 (an acknowledged offset
  covers everything before it) and S2. The Kafka pages read do not describe a built-in dead-letter
  queue for ordinary consumer groups; share groups count attempts (limit default 5) and let a
  consumer reject a record (S2, S4). `[verified: read in source]` for the share-group part.
- Redis says the same of its streams: use the delivery counter and move such a message to another
  stream yourself (S20). `[verified: read in source]`
- **Alarm on it.** Amazon alarms on any message in a dead-letter queue, because it means a bug; the
  benefit is that the messages can be reprocessed after the fix (S18). The rate of dead-lettered
  messages is a late signal and should not be the only one (S18). `[verified: read in source]`
- A dead-letter queue's retention: for SQS standard queues a message's age keeps counting from when
  it was first sent, so the dead-letter queue should keep messages longer than the source queue
  (S16). `[verified: read in source]`

### 2.9 Retention and replay in a log

- Retention is by time, by size, or both; by default in Kafka 4.4 by time only (S4). The
  documentation calls `retention.ms` "an SLA on how soon consumers must read their data" (S4).
  `[verified: read in source]`
- A second policy, compaction, keeps the latest message for each key indefinitely and discards
  older ones with the same key (S4 `cleanup.policy`; S5). One line for "Going deeper"; the
  compaction section of S2 was not read. `[verified: read in source]`
- **Falling off the end.** If a consumer's stored offset points at data that retention has already
  deleted, `auto.offset.reset` decides: jump to the earliest remaining message, to the latest, or
  fail (S4). Either jump silently skips messages. `[verified: read in source]` for the setting;
  "silently skips" is `[derived]`.
- The stored offsets themselves expire: after the retention period (default 10080 minutes, seven
  days) once a group has no members (S4). `[verified: read in source]`
- Replay in the managed queues: Pub/Sub can keep acknowledged messages for the retention period
  and let a subscription "seek back in time" (S17). SQS has no replay of deleted messages in the
  pages read. `[verified: read in source]` for Pub/Sub.
- Replay re-runs side effects. A consumer rewound to an old offset does again whatever it did the
  first time. `[derived]`; S5 4.4 supports it for the crash case.

### 2.10 Durability of the broker itself (one sentence on the page, pointing to replication)

- The 2011 Kafka had no replication: a failed broker made its unread messages unavailable, a
  destroyed disk lost them (S1 3.3). Today each partition is a replicated log with a leader and
  followers, and a message counts as committed once all in-sync replicas have it (S2).
  `[verified: read in source]`
- RabbitMQ quorum queues replicate a queue with Raft; a message confirmed to the producer survives
  as long as a majority of the queue's members is not permanently lost; three nodes tolerate one
  failure (S7). Messages not yet confirmed to the producer have no guarantee (S7). `[verified:
  read in source]`
- SQS stores a message in several availability zones before acknowledging the send (S15).
  `[verified: read in source]`
- A queue on a single machine has its own two switches in AMQP: the queue must be durable and the
  message must be published as persistent, or a restart loses it (S13). `[verified: read in
  source]`
- Redis Streams warns that its default replication is asynchronous, so a failover can lose
  entries and acknowledgement state (S20). `[verified: read in source]`
- Slack chose to wait only for the leader's acknowledgement when writing jobs to Kafka, accepting a
  small risk of lost jobs for lower latency (I1 in the talks file). `[verified: read in source]`

### 2.11 What a queue costs

- **Delay.** Every message waits at least for a consumer to pick it up; under backlog the wait is
  unbounded (S18). Kafka's producer batches by default design, trading a little latency for
  throughput (S2 "Asynchronous send"). `[verified: read in source]`
- **A new thing to run, and to be down.** The producer's availability becomes that of the queue
  service (S18). Slack's queue store filling up stopped every operation that enqueued (I1).
  `[verified: read in source]`
- **Failures the caller never sees.** After the enqueue succeeds the producer has been told "yes";
  a later failure shows up only as retries, a growing backlog, or a dead-lettered message. Hence
  Amazon's advice to measure on the consumer side and on message age (S18). `[verified: read in
  source]` for the measurements; the framing sentence is `[derived]`.
- **Duplicates and reordering as the normal case**, so every consumer needs idempotent handling
  (2.4, 2.5). `[verified: read in source]`
- **Harder debugging.** A request now spans hosts and time; Amazon propagates a request id inside
  queued messages (S18). `[verified: read in source]`
- **Broker state per message** in the queue design (2.2), and **parallelism fixed by partition
  count** in the log design (2.6). `[verified: read in source]`

---

## 3. Numbers

Every figure below is a documented default or limit, or a measurement with its conditions. None is
a benchmark the page should generalise from.

| # | Figure | What it measures | Source, date |
|---|--------|------------------|--------------|
| N1 | 30 seconds default; 0 seconds minimum; 12 hours maximum | SQS visibility timeout. The 12-hour maximum counts from first receipt and is not reset by extensions | S14, S16; AWS docs read 2026-12-24 |
| N2 | 4 days default; 60 seconds minimum; 1,209,600 seconds (14 days) maximum | SQS message retention | S16; read 2026-12-24 |
| N3 | about 120,000 | In-flight messages (received, not deleted) per SQS standard queue before `OverLimit` | S14; read 2026-12-24 |
| N4 | 300 transactions a second per API action per partition; 3,000 messages a second with batches of 10 | SQS FIFO queue outside high-throughput mode | S16; read 2026-12-24 |
| N5 | 5 minutes | SQS FIFO deduplication interval for a resent message | S15; read 2026-12-24 |
| N6 | up to 10 messages | One SQS receive call | S15 (FIFO delivery logic); read 2026-12-24 |
| N7 | 0 seconds default, 15 minutes maximum | SQS message delay | S16; read 2026-12-24 |
| N8 | 10 seconds default and minimum; 600 seconds maximum | Pub/Sub acknowledgement deadline of a subscription | S17 (subscription properties, last updated 2026-12-10) |
| N9 | up to an hour by default | How far Pub/Sub high-level client libraries extend a message's deadline | S17 (lease management, last updated 2026-12-10) |
| N10 | 7 days default; 10 minutes minimum; 31 days maximum | Pub/Sub subscription message retention | S17 (last updated 2026-12-10) |
| N11 | 5 default; 5 minimum; 100 maximum | Pub/Sub maximum delivery attempts before dead-lettering (approximate, per the page) | S17 (dead-letter topics, last updated 2026-12-10) |
| N12 | 1 MBps | Pub/Sub publish throughput per ordering key | S17 (ordering, last updated 2026-12-10) |
| N13 | 604800000 ms (7 days) | Kafka `retention.ms` default (topic); `log.retention.hours` default 168 | S4, Kafka 4.4 docs |
| N14 | -1 (no size limit) | Kafka `retention.bytes` default | S4, Kafka 4.4 docs |
| N15 | 300000 ms (5 minutes) | Kafka `max.poll.interval.ms` default: longest gap between polls before the member is considered failed | S4, Kafka 4.4 docs |
| N16 | 45000 ms (45 seconds) | Kafka `session.timeout.ms` default (classic protocol) | S4, Kafka 4.4 docs |
| N17 | true; 5000 ms (5 seconds) | Kafka `enable.auto.commit` default and `auto.commit.interval.ms` default | S4, Kafka 4.4 docs |
| N18 | 500 | Kafka `max.poll.records` default | S4, Kafka 4.4 docs |
| N19 | 10080 minutes | Kafka `offsets.retention.minutes` default | S4, Kafka 4.4 docs |
| N20 | 30 seconds; limit 5 (allowed 2 to 10) | Kafka share-group record lock duration default; `group.share.delivery.count.limit` default | S2, S4, Kafka 4.4 docs |
| N21 | "typically 7 days" | Kafka retention as described by its authors in 2011 | S1, June 2011 |
| N22 | "on the order of 10 ms" | A Kafka producer waiting for a message to be committed (all in-sync replicas) | S2, Kafka 4.4 docs; no hardware or date stated, treat as the authors' rough figure |
| N23 | 20 | RabbitMQ quorum queue delivery limit default, "Starting with RabbitMQ 4.0" | S7, repository `main` read 2026-12-24 |
| N24 | 30 minutes | RabbitMQ quorum queue delivery acknowledgement timeout default | S9, repository `main` read 2026-12-24 |
| N25 | 100 through 300 | RabbitMQ's suggested prefetch range for throughput without overwhelming consumers; quorum queues cap prefetch at 2,000 | S6, repository `main` read 2026-12-24 |
| N26 | a factor of 250 | Throughput loss RabbitMQ attributes to AMQP transactions compared with not using them, the stated reason publisher confirms exist. No conditions given | S6 |
| N27 | 3 nodes tolerate 1 failure; 5 tolerate 2; default quorum queue size 3 | RabbitMQ quorum queue fault tolerance | S7 |
| N28 | 50,000 and 400,000 messages a second (batch 1 and 50); 22,000 messages a second consumed | Kafka in the 2011 paper's test: one producer or one consumer, 10 million messages of 200 bytes, two machines with 8 cores of 2 GHz, 16 GB, 6 disks in RAID 10, a 1 Gb link, producer not waiting for acknowledgement, broker flushing asynchronously | S1, June 2011. Historical; compares with ActiveMQ 5.4 and RabbitMQ 2.4 of that year. Not a current comparison |
| N29 | 9 bytes against 144 bytes | Per-message overhead, Kafka against ActiveMQ, same test | S1, June 2011 |
| N30 | 10x queue, 100 ms per request, 1.1 seconds | SRE book's worked example: a full queue ten times the thread count makes a 100 ms request take 1.1 seconds | S19, 2016. An illustration, not a measurement |
| N31 | "approximately 100 topic-partitions per broker node"; retention "a week or longer" in many deployments | Common Kafka configuration as of the article | S5, December 2015 |

Not used on purpose: S2's disk figures (600 MB/sec sequential against 100 kB/sec random on six
7200 rpm SATA disks, "10 ms a pop" per seek). They describe spinning disks of the original design
era and carry no date on the page.

### Derived arithmetic

- At N8's default, a Pub/Sub consumer that takes 11 seconds on a message without extending the
  deadline has it sent again. `[derived]`
- N13 against N15: with defaults, a Kafka consumer may be silent for 5 minutes before its
  partitions move, and its unread messages survive 7 days. `[derived]`
- Auto-commit every 5 seconds (N17) means a crash can repeat up to about 5 seconds of already
  processed messages, more if processing lags the fetch. `[derived]`; the exact bound depends on
  the client and is not stated in the pages read.
- A backlog of B messages drains in B / (consume rate minus arrival rate). Already on the
  sync-or-async page; not to be repeated. `[derived]`

---

## 4. Disagreements, open questions, and what could not be verified

### 4.1 Disagreements between sources

- **Push or pull.** AMQP on RabbitMQ recommends push and calls polling "highly inefficient" (S13).
  Kafka argues for pull so a slow consumer falls behind instead of being flooded (S2, S1). They do
  not really conflict: RabbitMQ bounds its push with prefetch (S6), and Kafka's pull uses a long
  poll. The page can say both designs need a way for the consumer to limit what it holds.
- **Is back-pressure good?** Kleppmann and Kreps present its absence as a virtue of the log (S5).
  Amazon applies it deliberately in some systems and not in others (S18). The SRE book prefers
  short queues and early rejection (S19). Hebert's "Queues Don't Fix Overload" (sync-or-async S12)
  argues for it. This is a real open argument and belongs in "Going deeper".
- **"Exactly once".** SQS FIFO advertises "exactly-once processing" (S15) while the same guide's
  visibility-timeout page says FIFO delivery can still repeat within the at-least-once model (S14).
  Kafka's own documentation warns that such claims need the fine print (S2). Pub/Sub offers an
  "exactly-once delivery" option (S17, not read further). The page should say duplicates are the
  default and leave the feature comparison to `delivery-guarantees`.
- **Where the Kafka position lives.** The 2011 paper says the consumer keeps it (in ZooKeeper);
  today it is in an internal Kafka topic (S2). The paper's phrase "stateless broker" is no longer
  literally true.
- **Does requeueing preserve position?** RabbitMQ says a requeued message goes back to its original
  position "if possible", otherwise nearer the head (S6); SQS says that after 3 receives a message
  under a redrive policy with `maxReceiveCount` above 3 is moved to the back (S16). Vendors differ;
  the page should not state one rule.

### 4.2 Not verified, or weak

- "The Log" (X1) could not be read. Anything the page wants to say in Kreps's framing (the log as
  the unifying abstraction, logs and tables) must rest on S1, S2 and S5, where Kreps is an author,
  or be cut. Do not quote "The Log".
- Lag is not defined in the Kafka documentation pages I read. Its definition rests on T1 (a talk
  transcript) and I2 (Cloudflare's post). A fact checker may want the Kafka operations page on
  consumer lag, which I did not open.
- "Kafka has no built-in dead-letter queue for ordinary consumer groups" is an absence I did not
  establish by reading the whole documentation. Say only what S2 states about share groups, and
  that the pages read describe no such feature.
- The RabbitMQ files are the `main` branch (see the caution at the top). N23 to N25 and every
  "since 4.3" statement should be re-checked against the released version if the site becomes
  reachable.
- N22 (10 ms) and N26 (factor of 250) carry no measurement conditions in their sources.
- SQS and Pub/Sub pages are undated or carry only a "last updated" date; defaults can change.
- S19's chapter author was not re-checked.
- Nothing here comes from "Designing Data-Intensive Applications" or the "Enterprise Integration
  Patterns" book; both are `model memory` and support no claim.

### 4.3 What the fact checker should re-check first

1. The robots reading for the Kafka paper's host and the decision to read RabbitMQ's repository
   copies (top of this file).
2. N1, N8, N13, N15, N23, N24: the defaults most likely to appear on the page.
3. The three "arrives twice" quotes in 2.4 (S2, S17, S5).
4. The ordering statements in 2.5 for SQS FIFO and Pub/Sub, which are easy to overstate.
5. The poison-message claim that a quorum queue drops a message past its limit when no dead-letter
   exchange is set (S7).

---

## 5. Further reading picks

1. **Kreps, Narkhede, Rao, "Kafka: a Distributed Messaging System for Log Processing" (2011).**
   7 pages. The original argument for the log design, with the reasons for each choice (offsets,
   pull, partitions as the unit of parallelism). Sections 3.1 to 3.3 are the core. Read at
   `partial read` (all but most of section 4).
2. **Apache Kafka documentation, "Design": "The Consumer" and "Message Delivery Semantics".** About
   15 minutes for those two sections. The clearest first-party account of why acknowledgement
   creates duplicates and how a position replaces per-message state. Read in part.
3. **RabbitMQ, "Consumer Acknowledgements and Publisher Confirms".** About 20 minutes. The
   broker-queue side: acknowledgement modes, requeueing, prefetch. Read in part, from the team's
   repository copy.
4. **Amazon Builders' Library, "Avoiding insurmountable queue backlogs" (2019).** About 20
   minutes. What to measure and what to do when consumers fall behind. Already a pick on the
   sync-or-async page; keep only if the page leans on it again.
5. **Kleppmann and Kreps, "Kafka, Samza and the Unix Philosophy of Distributed Data" (2015).** 12
   pages, free from the publisher. Section 2 is a compact, later description of the log by one of
   its authors; 4.2 has the back-pressure argument. Read in part. Stands in for "The Log", which
   could not be accessed.
6. **Google Cloud Pub/Sub, "Order messages".** About 10 minutes. The most candid vendor page on
   what ordered delivery costs. Read in part.

---

## 6. Could not source

- **Jay Kreps, "The Log" (LinkedIn Engineering).** LinkedIn's robots file refuses AI clients; the
  old address is gone. Not read. No claim rests on it.
- **RabbitMQ documentation at its own site.** Refused under `/docs/`; the team's repository copies
  were read instead and are named as such. Owner to confirm this reading of the rule.
- **A definition of consumer lag from Kafka's own documentation.** Not found in the pages read.
- **NATS JetStream** acknowledgement and redelivery: the page reached was the wrong one; nothing
  used. Redis Streams supplied the distinct mechanism instead.
- **DoorDash's account of RabbitMQ task-queue outages.** Site refused.
- **Any measured figure for how often duplicates occur** in SQS, Pub/Sub, RabbitMQ or Kafka. The
  sources say "on rare occasions" or "although rare" and give no rate. The page must not give one.
- **A current, like-for-like throughput comparison of a queue broker and a log.** Only the 2011
  paper's test (N28), which is historical and by one side.
- **Paid books**: "Designing Data-Intensive Applications" and "Enterprise Integration Patterns"
  are `model memory`. No claim rests on them.
