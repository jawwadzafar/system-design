# Research notes: "Does order matter, and how do you keep it?" (written sources)

Researcher pass over written sources for step 36 of the path (slug `ordering`), a decision page:
when events or writes must be handled in order, how much ordering does a system need (none, per
key, total), where does the order come from, and what does each level cost. Talks and first-party
accounts of things going wrong are in the companion file `talks-and-incidents.md`; its IDs (T-rows,
I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, without following redirects automatically, and
its text (HTML through `w3m`, PDFs through `pdftotext`) was read directly, not through a
summarising tool. Nine web searches were used only to find candidates; nothing is cited from a
search digest. Where only part of a document was read the level is `partial read` and the row says
which part. Diagrams and charts did not survive text extraction: nothing that lives only in a
picture is cited.

**Robots files.** The robots file of every host was read before fetching from it, and each fetched
address was checked against the file's rules.

- No rule against AI clients and no rule against the paths used: `kafka.apache.org`,
  `docs.aws.amazon.com`, `aws.amazon.com`, `learn.microsoft.com`, `docs.github.com`,
  `pulsar.apache.org`, `docs.cloud.google.com`, `www.cl.cam.ac.uk`, `www.postgresql.org`,
  `www.usenix.org`, `arxiv.org`, `www.infoq.com`, `martinfowler.com`, `riak.com`, `martendb.io`,
  `event-driven.io`, `spike.sh`, `www.elastic.co` (it disallows the Markdown copies under `/docs/`;
  the HTML page was read), `jepsen.io` (it disallows one folder, `/llm/`, not used).
- Content signals that say yes to AI use: `docs.stripe.com`, `blog.cloudflare.com`.
- `particular.net` names AI clients in order to welcome them and disallows a few folders, none of
  them the blog.
- `shopify.dev` names AI clients but disallows only certain folders. Under the project's rule that
  refuses those folders only. The one page fetched there was outside them and turned out not to
  cover ordering (X4).
- `docs.wise.com` and `files.usenix.org` have no robots file (a not-found answer). The USENIX paper
  address redirects to `files.usenix.org`; that host was checked before the redirect was followed.
- **Refused, not read:** `debezium.io` (its robots file names AI clients and its content signal
  says no to AI training; X1). `www.figma.com` (names AI clients and disallows the whole site to
  them; X2).
- **Fetched before the rule was noticed, then deleted:** `nightlies.apache.org`, which hosts the
  Apache Flink documentation, disallows every path to every client except a short list of search
  engines. One Flink concepts page was fetched before the file was read closely. Its text was
  deleted and nothing from it is used (X3).
- Hosts ruled out by earlier researchers and not retried: `queue.acm.org`, `aphyr.com`,
  `medium.com` and the engineering blogs it serves (X5, X6, X7).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. "Per-key order" here means: all events that share a key (one account, one order, one
row) are handled in the order they were produced, with no promise between keys. Products call the
key a partition key (Kafka, Kinesis), a message group ID (SQS), an ordering key (Pub/Sub), a
session ID (Azure Service Bus) or a message key (Pulsar). "Total order" means one sequence that
every consumer sees the same way. Spelling is British; product names and settings keep their own
spelling.

**What this page must not repeat or decide.** How clocks, Lamport clocks and vector clocks work is
step 19 (`research/time-and-order/`); those notes already hold the mechanism of last-write-wins
loss and the hostile test that shows it. How queues and logs work, including the per-partition
guarantee itself, is step 23 (`research/queues-and-logs/`, section 2.5). Consensus and how total
order broadcast is built are steps 20 and 37. Queue or log as a choice is step 39, delivery
guarantees and duplicates step 40, idempotency step 48, stream processing windows step 47. They
appear below only where a source draws the boundary.

**What is new here compared with the earlier notes.** The producer-side settings that decide
whether a retry reorders a Kafka partition (W1); the full FIFO delivery rules and throughput quotas
of SQS (W4 to W6); the same-region rule, the hot-key warning and the one-outstanding-batch rule of
Pub/Sub ordering (W7); the difference between queuing order and processing order (W11); sequence
numbers that do not match commit order (W17 to W19); version checks at the receiver (W14 to W16);
commutative updates as the way to need no order (W20, W21); a measured single-writer figure (W23);
and a protocol that lost data because it carried no sequence number (W24).

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W27 (twenty-seven, two of them `full text read`), plus T1, T2 and I1 to I5 in the talks file.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Apache Kafka documentation, "Producer Configs" | Apache Kafka project | version 4.4; page last modified 22 Oct 2026 | https://kafka.apache.org/44/configuration/producer-configs/ | 1 | `partial read` | Three entries only: `retries`, `enable.idempotence`, `max.in.flight.requests.per.connection`. |
| W2 | Apache Kafka documentation, Kafka Streams "Core Concepts" | Apache Kafka project | 4.4; last modified 26 Oct 2026 | https://kafka.apache.org/44/streams/core-concepts/ | 1 | `partial read` | The paragraphs on aggregations and windowing (grace period), and the section "Out-of-Order Handling" down to the notes on joins. |
| W3 | Apache Kafka documentation, "Introduction" and "Design" | Apache Kafka project | 4.4; last modified 22 and 26 Oct 2026 | https://kafka.apache.org/44/getting-started/introduction/ ; https://kafka.apache.org/44/design/design/ | 1 | `partial read` | **Reused source** (`queues-and-logs` S2, S3), three new passages: the sentence on same-key events and partition order; the sentence on consumer groups giving "ordering and scalability"; the paragraph on a leader choosing the order in a replicated log. |
| W4 | Amazon SQS Developer Guide, "FIFO queue delivery logic" | Amazon Web Services | undated page, as served | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html | 1 | `full text read` | Whole page: sending, receiving, retrying, notes, the three scenarios. `queues-and-logs` read it in part (its S15). |
| W5 | Amazon SQS Developer Guide, "High throughput for FIFO queues" | Amazon Web Services | undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html | 1 | `partial read` | From the use cases through "Partitions and data distribution" and "Optimizing partition utilization". The opening paragraphs and the enabling steps were not read. |
| W6 | Amazon SQS Developer Guide, "Amazon SQS message quotas" | Amazon Web Services | undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html | 1 | `partial read` | The rows "Message group ID" and "Message throughput" (standard, FIFO, high-throughput FIFO, batching). |
| W7 | Google Cloud Pub/Sub documentation, "Order messages" | Google | page says last updated 2026-12-10 UTC | https://docs.cloud.google.com/pubsub/docs/ordering | 1 | `partial read` | **Reused source** (`queues-and-logs` S17), read further this time: the whole prose part from the introduction through "Enable message ordering". The console steps and code samples were not read. |
| W8 | Amazon Kinesis Data Streams API Reference, `PutRecord` and `PutRecords` | Amazon Web Services | undated | https://docs.aws.amazon.com/kinesis/latest/APIReference/API_PutRecord.html ; https://docs.aws.amazon.com/kinesis/latest/APIReference/API_PutRecords.html | 1 | `partial read` | The description paragraphs on ordering and sequence numbers, the `SequenceNumberForOrdering` parameter, and the per-shard limit sentences. |
| W9 | Amazon DynamoDB Developer Guide, "Change data capture for DynamoDB Streams" | Amazon Web Services | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Streams.html | 1 | `partial read` | The opening guarantees, and the section on shards from "A stream consists of stream records" through the paragraph on item-level ordering. |
| W10 | Amazon DynamoDB Developer Guide, "How global tables work" and "Multi-Region eventual consistency (MREC)" | Amazon Web Services | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html ; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/global-tables-mrec.html | 1 | `partial read` | First page: "Consistency modes" and "Choosing a consistency mode". Second page: the paragraphs on conflict resolution and on reads. |
| W11 | Azure Service Bus documentation, "Message sessions" | Microsoft | page says last updated 2026-10-30 | https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions | 1 | `partial read` | The FIFO pattern, session locks, the note on dead-lettered messages, and "Sequencing vs. sessions". The request-response pattern and the API notes were not read. |
| W12 | Azure Cosmos DB documentation, "Conflict types and resolution policies" | Microsoft | page says last updated 2026-04-27 | https://learn.microsoft.com/en-us/azure/cosmos-db/conflict-resolution-policies | 1 | `partial read` | The section "Conflict resolution policies" (last write wins and custom). |
| W13 | Apache Pulsar documentation, "Messaging" concepts | Apache Pulsar project | the "next" (unreleased) version of the docs | https://pulsar.apache.org/docs/next/concepts-messaging/ | 1 | `partial read` | The note on negative acknowledgements; the failover note; the Shared and Key_Shared subscription types including "Preserving order of message delivery by key"; the "Ordering guarantee" table for partitioned topics. The "next" docs may describe a release newer than the stable one. |
| W14 | Stripe documentation, "Receive Stripe events in your webhook endpoint", section "Event ordering" | Stripe | undated | https://docs.stripe.com/webhooks | 1 | `partial read` | The "Event ordering" section only. |
| W15 | Wise Platform documentation, "Event ordering" | Wise | undated | https://docs.wise.com/guides/developer/webhooks/event-ordering | 1 | `partial read` | From the top through "Timestamp precision". The table of fields by event type was not read. |
| W16 | Elasticsearch reference, "Optimistic concurrency control" | Elastic | undated, current docs | https://www.elastic.co/docs/reference/elasticsearch/rest-apis/optimistic-concurrency-control | 1 | `partial read` | The opening three paragraphs and the paragraph that introduces `if_seq_no` and `if_primary_term`. Examples skipped. |
| W17 | PostgreSQL documentation, `CREATE SEQUENCE`, Notes | PostgreSQL Global Development Group | "current" docs | https://www.postgresql.org/docs/current/sql-createsequence.html | 1 | `partial read` | **Reused source** (`choose-ids` W6). Re-opened for the two paragraphs on cached values being handed out "out of sequence" across sessions. |
| W18 | Marten documentation, "Asynchronous Projections" (the async daemon) | Marten project (JasperFx) | as served; sections marked for versions 9.23 and 10.0 | https://martendb.io/events/projections/async-daemon.html | 1 | `partial read` | The definition of the high water mark, the first three paragraphs of "Sequence Gaps and the High Water Mark", and the settings table rows for polling times and the stale threshold. A tool's own documentation of how it copes with the problem. |
| W19 | "How Postgres sequences issues can impact your messaging guarantees" | Oskar Dudycz | 2022 (28 Oct) | https://event-driven.io/en/ordering_in_postgres_outbox/ | 2 | `partial read` | From the start to the beginning of the first remedy. Its numbered pictures were not seen; the prose around them was. The remedies that follow were not read. |
| W20 | Distributed Systems lecture notes (University of Cambridge, 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (the author's department at the time) | 2 | `partial read` | **Reused source, new passages.** Read this session: section 4.2 "Delivery order in broadcast protocols" from the forms of broadcast to the hierarchy; section 4.3 from the FIFO algorithm through the two total-order approaches; in section 5.1, "timestamps and tombstones" and "concurrent writes"; section 5.3 from the downsides of state machine replication to the end. Step 19 used chapter 3 and step 20 used chapter 6. |
| W21 | "Keeping CALM: When Distributed Consistency is Easy" | Joseph M. Hellerstein, Peter Alvaro | 2019 (preprint, version 2; later in Communications of the ACM) | https://arxiv.org/pdf/1901.01930 (the authors' own deposit) | 1 | `partial read` | Sections 1.1 and the start of 1.2; the paragraphs around the statement of the theorem; the shopping-cart paragraphs. Roughly a quarter of the paper. The proof sketch and later sections were not read. |
| W22 | "Wormhole: Reliable Pub-Sub to Support Geo-replicated Internet Services" (NSDI '15) | Sharma and others (Facebook; one author at Cornell) | 2015 | https://www.usenix.org/system/files/conference/nsdi15/nsdi15-paper-sharma.pdf (USENIX open access; served from `files.usenix.org`) | 1 | `partial read` | Abstract; the list of requirements in the introduction; in section 3, the paragraph on one subscriber per shard and the reliable-delivery paragraph that states the ordering guarantee. Evaluation not read. |
| W23 | "The LMAX Architecture" | Martin Fowler | 2011 (12 Jul) | https://martinfowler.com/articles/lmax.html | 2 | `partial read` | The summary, the overview, the benchmark footnote, the paragraph on the replicator and leader node, "Queues and their lack of mechanical sympathy" in part, and the closing section. A practitioner's write-up of another team's system, based on their talks and conversations. |
| W24 | Jepsen analysis: Bufstream 0.1.0 | Kyle Kingsbury (Jepsen) | 2024 (12 Nov) | https://jepsen.io/analyses/bufstream-0.1.0 | 1 | `partial read` | The summary; the passage that reconstructs a torn transaction and the paragraphs after it; the Discussion paragraphs on the Kafka transaction protocol. The Bufstream-specific findings were not read. |
| W25 | Jepsen analysis: Redpanda 21.10.1 | Kyle Kingsbury (Jepsen) | 2022 (29 Apr) | https://jepsen.io/analyses/redpanda-21.10.1 | 1 | `partial read` | Background paragraphs on topics, partitions and offsets, on producer retries and idempotence, and on transaction ordering. Results sections not read. |
| W26 | "You don't need ordered delivery" | Dennis van der Stelt, David Boike (Particular Software) | 2019 (12 Mar) | https://particular.net/blog/you-dont-need-ordered-delivery | 2 | `full text read` | Whole article. Linked from W11. Written by the vendor of a messaging framework, whose feature it recommends. |
| W27 | GitHub documentation, "Best practices for using webhooks" | GitHub | undated | https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks | 1 | `partial read` | Headings and the sections on responding in time and redelivery. **It says nothing about delivery order**, so it supports only that absence. |
| X1 | Debezium documentation (order of change events, topics keyed by primary key) | Debezium project | n/a | debezium.io | 1 | `could not access` | Robots file names AI clients and its content signal says no to AI training. Not fetched. |
| X2 | "How Figma's multiplayer technology works" | Figma | 2019 | www.figma.com | 1 | `could not access` | Robots file disallows the site to AI clients by name. Not fetched. Nothing about its design is cited. |
| X3 | Apache Flink documentation, "Timely Stream Processing" | Apache Flink project | n/a | nightlies.apache.org | 1 | `could not access` | The host disallows all paths to all but named search engines. Fetched before that was noticed; text deleted; nothing used. W2 covers the same ground for Kafka Streams. |
| X4 | Shopify developer documentation on webhooks | Shopify | n/a | https://shopify.dev/docs/apps/build/webhooks/verify-deliveries (where a guessed address redirected) | 1 | `partial read`, nothing relevant | The page reached covers verifying deliveries, not ordering. A second guessed address redirected to the section's front page and was not followed. No statement about Shopify is made. |
| X5 | "Life beyond Distributed Transactions"; "Online Event Processing" | Pat Helland; Kleppmann, Beresford, Svingen | 2016; 2019 | queue.acm.org | 2 | `could not access` | Host answered 403 to earlier researchers; not retried. |
| X6 | "The trouble with timestamps" and the Jepsen posts on Cassandra and Riak | Kyle Kingsbury | 2013 | aphyr.com | 2 | `could not access` | Refused to an earlier researcher; not retried. |
| X7 | Engineering posts hosted on Medium (for example Netflix's on change data capture) | various | n/a | medium.com and blogs it serves | 1 | `could not access` | The platform disallows AI clients by name (ruling recorded in `choose-ids`). Not fetched. |
| X8 | Elasticsearch external versioning (`version_type=external`) | Elastic | n/a | an old guide address that redirects twice within `www.elastic.co` | 1 | `could not access` | The redirects were not chased to a page that states the rule. The claim that a caller can supply its own version number is therefore `[unverified: memory]`. |
| X9 | *Designing Data-Intensive Applications* (chapters on replication, on ordering guarantees and on stream processing) | Martin Kleppmann | 2017; 2nd ed. 2025 | https://dataintensive.net/ | 2 | `model memory` | Paid book. Not opened. Supports no claim. |
| X10 | "Clock Skew and Other Annoying Realities in Distributed Systems" (Cassandra Summit 2016 slides) | Donny Nadolny (PagerDuty) | 2016 | a slide-hosting site, uploaded by the conference organiser | 2 | not opened | Found by search. Not on the speaker's or employer's own site, so not fetched. |

---

## 2. Findings

### 2.1 What the question is, and why it has more than one answer

- **Order is not one property.** Kleppmann's notes separate what a group of receivers can be
  promised: messages from one sender arrive in the order that sender sent them (FIFO); messages
  arrive after everything that caused them (causal); every receiver sees one and the same sequence
  (total order). Each is strictly stronger than the one before. (W20, section 4.2)
  `[verified: read in source]`
  **Quote for checking:** "The precise delivery order is not defined, as long as it is the same on
  all nodes."
- **The stronger the order, the more a node has to wait.** With FIFO or causal delivery a node can
  act on its own message at once. With total order it cannot: it has to wait to learn where its
  message falls among everyone else's. And any receiver may have to hold a message back until an
  earlier one turns up. (W20, section 4.2) `[verified: read in source]`
- **Per-key order is what the products sell.** Kafka promises order within a partition and puts
  events with the same key in the same partition (W3). SQS FIFO promises strict order inside one
  message group and none between groups (W4). Pub/Sub promises order among messages with the same
  ordering key (W7). DynamoDB Streams promises order for changes to one item (W9). Facebook's
  internal pub-sub system promises order within a database shard and none between shards (W22).
  `[verified: read in source]`
  **Quote for checking (W4):** "Messages with different message group IDs may arrive or be
  processed out of order relative to one another."
  **Quote for checking (W22):** "There is no ordering guarantee between updates that belong to
  different shards."
- **Why per-key is usually enough.** The Wormhole authors' reason: updates to one entity (a page,
  a user) live on one shard, so order within the shard is order for the entity (W22). The
  Particular article says the same from the business side: where order matters at all, it matters
  for one order, one customer or one product. (W26) `[verified: read in source]`
  **Quote for checking (W26):** "it’s usually per order, per customer, or per product, not across
  the whole system"
- **The scope of "per key" is narrower than it looks.** DynamoDB Streams orders changes to one
  item (one primary key), and states that this is not the same as ordering a whole partition, since
  items that share a partition key can be spread over more than one partition (W9). Pub/Sub orders
  within a key only for messages published in the same region (W7). Kinesis sequence numbers are
  per shard, not per stream (W8). `[verified: read in source]`
  **Quote for checking (W9):** "not across an entire partition"
- **Some senders promise no order at all, and say so.** Stripe states that webhook events may not
  arrive in the order they were generated, and tells receivers not to depend on it. Wise says the
  same and gives the causes: retries, network conditions, internal processing. (W14, W15)
  `[verified: read in source]`
  **Quote for checking (W14):** "Stripe doesn’t guarantee the delivery of events in the order that
  they’re generated."
- **Some say nothing.** GitHub's best-practices page for webhooks covers response time and
  redelivery and makes no statement about order (W27). Silence is not a promise.
  `[verified: read in source]` for the absence; `[derived]` for the reading.

### 2.2 Where an order can come from

- **One writer.** The simplest total order is one node that decides it. Kleppmann: route every
  message through a leader, which hands them on in sequence; a database leader does exactly this
  when it commits transactions one after another and followers apply them in commit order (W20,
  sections 4.3 and 5.3). Kafka's design text makes the same point about a replicated log (W3).
  `[verified: read in source]`
  **Quote for checking (W3):** "the simplest and fastest is with a leader who chooses the ordering
  of values provided to it"
- **One writer, in practice.** Cloudflare's configuration store sends every write through one data
  centre, which stamps each change with a number one higher than the last; replicas apply them in
  that order and can tell at once if one is missing (I1 in the talks file). LMAX ran all the
  business logic of a trading exchange on one thread, with a leader node fixing the sequence of
  inputs for its followers (W23). `[verified: read in source]`
  **Quote for checking (W23):** "all trades, from all customers, in all markets - on a single
  thread"
- **One partition per key.** Split the stream by key; each partition has its own single order.
  This is the Kafka, SQS FIFO, Kinesis and Pulsar model (W3, W5, W8, W13). SQS hashes the message
  group ID to pick a partition (W5); Pulsar hashes the message key (W13).
  `[verified: read in source]`
- **A sequence from one database.** A database sequence gives distinct, increasing numbers, but
  the number is taken when the row is written, not when the transaction commits. Two transactions
  can therefore commit in the opposite order to their numbers, and a rolled-back transaction leaves
  a hole. (W19; W18 says the same of its own event store) PostgreSQL's own documentation adds that
  with a cache setting above one, different sessions hand numbers out of sequence. (W17)
  `[verified: read in source]`
  **Quote for checking (W19):** "They’re evaluated before the transaction commit."
  **Quote for checking (W17):** "the values might be generated out of sequence when all the
  sessions are considered"
- **A version or sequence number carried in the message.** The sender numbers the events for one
  entity; the receiver compares the number with what it has stored. Elasticsearch does this
  internally: the primary copy of a shard numbers every operation, and a replica refuses to let a
  lower number replace a higher one (W16). Wise publishes a sequence field on one event type for
  the same purpose (W15). The banking talk T1 describes stamping each event of an aggregate with a
  version. `[verified: read in source]`
  **Quote for checking (W16):** "an older version of a document never overwrites a newer version"
- **A timestamp, with the newest winning.** DynamoDB global tables in their default mode and
  Cosmos DB by default both settle concurrent writes to one item by keeping the one with the
  latest timestamp (W10, W12). DynamoDB applies it to the whole item, not field by field (W10).
  Cosmos DB lets the application name its own numeric property to compare instead of the system
  timestamp, and in a clash a delete always beats an insert or replace (W12). What clock error
  does to this rule is in `research/time-and-order/written-sources.md`, section 2.4, and is not
  repeated here. `[verified: read in source]`
  **Quote for checking (W10):** "Conflict resolution applies to the entire item, not to individual
  attributes."
- **Timestamps as an ordering field in events.** Wise tells receivers to order most event types by
  the time the business event happened, not the time the notification was sent, and notes that its
  older schema had one-second precision, too coarse to order events that come close together
  (W15). Stripe says the opposite about its own timestamp: it is in whole seconds, events can share
  one, and it should not be used to order events (W14). `[verified: read in source]`
- **A logical clock, only as far as needed.** A total order can also be made by stamping each
  message with a Lamport timestamp and delivering in timestamp order, but a receiver cannot
  deliver anything until it has heard from every node that nothing earlier is on its way, so one
  silent node stalls everyone (W20, section 4.3). This is the reason the page can say "a logical
  clock alone does not give you a usable total order" and point to steps 19 and 37.
  `[verified: read in source]`
  **Quote for checking:** "the crash of a single node can stop all other nodes from being able to
  deliver messages"
- **No order needed: make the operations commute.** If applying two updates in either order gives
  the same result, receivers may see them in any order and still agree. Kleppmann's table: total
  order needs only deterministic updates; weaker delivery needs updates that commute; the weakest
  needs them to commute, be idempotent and tolerate loss (W20, section 5.3). Hellerstein and
  Alvaro generalise it: a program whose output only ever grows as input arrives needs no
  coordination, and its result does not depend on arrival order; anything that can "change its
  mind" (a delete, a check that something is absent) is sensitive to order (W21).
  `[verified: read in source]`
  **Quote for checking (W21):** "their output depends only on the content of their input, not the
  order in which is arrives"

### 2.3 What each level costs

- **No order: the broker scales freely.** SQS describes its standard (unordered) queues as
  supporting a "nearly unlimited" number of calls per second (W6). `[verified: read in source]`
- **Per-key order: one key is served one message at a time.** In SQS FIFO, once a consumer has
  received messages of a group, no more of that group are handed out until those are deleted or
  their visibility timeout expires (W4). In Pub/Sub the subscriber's callback for a key does not
  run until the previous one for that key has finished, a pull subscriber may have only one batch
  outstanding per key and a push subscriber only one message (W7). In Azure Service Bus one
  receiver holds an exclusive lock on a whole session (W11). `[verified: read in source]`
  **Quote for checking (W7):** "Only one batch of messages can be outstanding for an ordering key
  at a time."
- **So throughput for one key is the handler's speed.** Pub/Sub states it: delivery for one key is
  limited "by the processing speed of your subscriber client", and a key that receives more than
  its handler can process builds a backlog, which the page calls a hot key (W7). The remedy both
  Pub/Sub and SQS give is the same: use more, finer keys (W5, W6, W7).
  `[verified: read in source]`
- **Published limits.** SQS FIFO without high-throughput mode: 300 calls a second per action per
  partition, 3,000 messages a second with batches of ten. With high-throughput mode the quota
  depends on the region, from 2,400 to 70,000 calls a second, and is reached only by spreading load
  over many message groups (W5, W6). Pub/Sub: 1 MB a second of publishing per ordering key (W7).
  See section 3. `[verified: read in source]`
- **Per-key order costs availability and latency too.** Pub/Sub says so directly: ordered delivery
  lowers publish availability and raises end-to-end latency, because failover has to be
  coordinated so that messages are written and read in the right order; and all messages for a key
  must be published in one region (W7). `[verified: read in source]`
  **Quote for checking:** "ordered delivery decreases publish availability and increases end-to-end
  message delivery latency"
- **One bad message blocks its key.** Pub/Sub: unacknowledged messages for a key can delay other
  keys as well, and a dead-letter topic used to unblock them may not preserve order (W7). Azure
  Service Bus: a dead-lettered message that is later put back loses its place among the session's
  messages (W11). `queues-and-logs` recorded the same warning for SQS. The choice is therefore
  between a blocked key and a broken order. `[verified: read in source]` for the two statements;
  `[derived]` for the last sentence.
- **Total order: one writer's capacity, and one writer's availability.** A leader that sequences
  everything is a single point of failure, and changing leader safely is the hard part (W20;
  that is consensus, step 37). A node cannot apply its own update until it comes back through the
  ordering (W20, section 5.3). In SQS the documented way to get strict order across everything is
  to give every message the same group ID, which means one message group and so one consumer at a
  time (W4). `[verified: read in source]`
- **How far one writer goes.** LMAX reported 6 million orders a second on one thread, in memory,
  on 2011 server hardware, and Fowler's reading is that a single thread is enough "as long as you
  need less than a few million TPS" for work that fits in memory and never waits on a remote call
  (W23). Cloudflare's single write path carried about 30 million writes a day (I1). These are
  existence proofs for "one writer is often enough", each under its own conditions.
  `[verified: read in source]`
- **Per-shard order at very large scale is possible.** Wormhole reports per-shard in-order delivery
  at over 35 GB a second, about 50 million messages a second across all deployments (W22, 2015).
  The order is cheap there because it is copied from each database shard's own transaction log.
  `[verified: read in source]` for the figures; `[derived]` for the last sentence.
- **Reordering at the receiver costs latency or completeness.** Kafka Streams: to handle
  out-of-order records in stateful operations an application has to wait longer and keep state
  while it waits; a window's grace period sets how long, and a record that arrives after it is
  dropped (W2). `[verified: read in source]`
  **Quote for checking:** "making trade-off decisions between latency, cost, and correctness"
- **Receiver-side sequencing costs scale as well.** The speaker in T1: a consumer that refuses
  version 2 of an entity until it has seen version 1 has rebuilt a queue inside the consumer, and
  it will scale less. (T1) `[verified: read in source]`

### 2.4 How order is lost even when the broker guarantees it

- **Producer retries.** With Kafka's idempotence switched off, retries on, and more than one
  request in flight, a failed first batch can be retried after a later batch has succeeded, and
  land behind it in the same partition. With idempotence on (the default), order is kept for up to
  five requests in flight, because the broker remembers at most five batches per producer. (W1)
  `[verified: read in source]`
  **Quote for checking:** "the records in the second batch may appear first"
  **Quote for checking:** "broker only retains at most 5 batches for each producer"
- **Batch APIs.** Kinesis `PutRecords` writes each record of a batch independently; one failure
  does not stop the rest, so the batch call does not keep order. For strict order the documentation
  says to write one record at a time to one shard and pass the previous record's sequence number
  with the next. (W8) `[verified: read in source]`
  **Quote for checking:** "PutRecords doesn't guarantee the ordering of records"
- **Several producers.** SQS FIFO orders messages of a group by arrival. If several producers or
  threads send to one group, the order is the order in which SQS received them, which need not be
  the order in which the events happened; the page advises a separate group per producer for
  strict order. (W4) `[verified: read in source]`
- **Parallel consumers.** Azure's page spells out the case: three messages, two consumers; the
  messages leave the queue in order and finish out of order. A sequence number fixes the order in
  which messages are queued and taken, not the order in which work on them completes. (W11)
  `[verified: read in source]`
  **Quote for checking:** "guarantees the queuing order and the extraction order of messages, but
  not the processing order"
- **Work handed off inside the consumer.** Pub/Sub keeps per-key order only if the message is
  fully handled inside the callback. If the callback passes the work to other threads, keeping the
  order becomes the application's job. (W7) `[verified: read in source]`
- **Negative acknowledgement and redelivery.** Pulsar: a negative acknowledgement on an ordered
  subscription can cause the failed message to be delivered out of its original place, and
  redelivery in a Key_Shared subscription carries no ordering guarantee (W13). Pub/Sub takes the
  other route: redelivering one message redelivers every later message of that key, so order is
  kept at the price of duplicates (W7). `[verified: read in source]`
- **Failover of the consumer.** Pulsar notes that during a switch of the active consumer, the old
  one may still be processing while the new one starts, which can produce duplicates or messages
  out of order (W13). `[verified: read in source]`
- **A subscription type that never promised it.** Pulsar's Shared subscription spreads messages
  over consumers and gives no ordering (W13). `[verified: read in source]`
  **Quote for checking:** "Shared subscriptions do not guarantee message ordering"
- **Retries and failed messages in general.** The Particular article's list: a failed message is
  retried later while newer ones carry on; competing consumers finish at different speeds; senders
  retry after timeouts. Its conclusion is that handlers should expect any order. (W26) T1 makes
  the same point about back-off. `[verified: read in source]`
- **Offset order is not timestamp order.** Inside one Kafka partition, a record with a later
  timestamp can sit at an earlier offset. Kafka Streams processes in offset order, so "in order"
  by the log may still be out of order by event time. (W2) `[verified: read in source]`
- **Offset order is not transaction order either.** Jepsen's reading of Kafka's design documents:
  writes from two transactions can interleave in a partition, and consumers receive them in offset
  order. The designers considered having consumers buffer and reorder into transaction order and
  decided against it, because so much of the API assumes offset order. (W25)
  `[verified: read in source]`
- **Sequence order is not commit order.** A poller that reads "rows with a number above the last
  one I saw" skips a row whose transaction took a lower number and committed later. W19 walks the
  case with three transactions; Marten's documentation describes its defence, a high water mark
  that will not advance past a hole while any transaction that could fill it is still running
  (W18). `[verified: read in source]`
  **Quote for checking (W18):** "because PostgreSQL sequences are non-transactional"
- **A protocol with no sequence number at all.** Jepsen found that Kafka's transaction protocol
  lets a client send requests over several connections to several nodes and carries nothing that
  orders them. A delayed commit message from an earlier transaction arrived during a later one and
  committed half of it. Jepsen saw this in Bufstream and in Kafka itself, with the official Java
  client as of version 3.8.0, and names the outcome a torn transaction. (W24)
  `[verified: read in source]`
  **Quote for checking:** "There is no sequence number to order requests from the same client."
  **Quote for checking:** "implicitly assumes ordered, reliable delivery where none exists"
  Conditions: a test with injected pauses and network faults, 2024; it shows the loss is possible,
  not how often it happens. Kafka's maintainers expected a protocol change (KIP-890) to address
  it; whether released versions now do was not checked.
- **A version check made once and then trusted.** In the AWS event of October 2025 a worker
  checked that its plan was newer than the one in place, was then delayed, and applied the plan
  after a newer one had already been applied (I3 in the talks file). The check and the write were
  not one step. `[verified: read in source]`

### 2.5 Defences

- **Choose the key so that everything that must be ordered shares it, and nothing else does.**
  Finer keys give more parallelism (W5, W7); a key that is too coarse becomes a hot key (W7); a
  key that is too fine splits events that needed ordering. The last clause is `[derived]`.
- **Keep the producer from reordering.** Kafka: leave idempotence on, or allow one request in
  flight (W1). Kinesis: single-record writes with the previous sequence number (W8). SQS FIFO: a
  retry with the same deduplication ID within the deduplication interval does not disturb order
  (W4). `[verified: read in source]`
- **Carry a version and compare it at the write.** The receiver stores the highest version it has
  applied for each entity and ignores anything lower (W15, W16). The comparison has to be part of
  the write itself, or a delay between check and write reopens the gap (I3). The speaker in T1
  adds that the producer then needs a uniqueness rule so that two concurrent writers cannot issue
  the same version. `[verified: read in source]` for each part; `[derived]` for joining them.
- **Decide what a gap means.** With contiguous numbers a receiver can detect a missing event:
  Cloudflare checks that each number is exactly one more than the last (I1). Wise warns that its
  sequence values are not contiguous, so a gap there proves nothing; only "higher is later" holds
  (W15). Database sequences leave gaps by design (W17, W18). `[verified: read in source]`
  **Quote for checking (W15):** "Values may not be contiguous and a gap between numbers does not
  indicate a missing event."
- **Buffer and wait, with a limit.** Hold an early event until its predecessor arrives (W20's FIFO
  algorithm; T1's inbox check), or keep a window open for a grace period and then close it (W2).
  Something must be decided for events later than the limit: drop, as Kafka Streams does, or
  handle separately. `[verified: read in source]`
- **Fetch current state instead of trusting the event.** Stripe's advice when an event arrives
  before the one it depends on: retrieve the missing objects through the API (W14).
  `[verified: read in source]`
- **Design the handler so that order does not matter.** The Particular article's example: a
  delivery needs both "paid" and "prepared"; the handler records whichever arrives and acts when
  both are present (W26). T1 calls the same idea implicit ordering: a payment to a beneficiary is
  refused until the beneficiary exists. In W21's terms the handler has been made monotonic.
  `[verified: read in source]`; the last sentence is `[derived]`.
- **Deletes need care.** Add and remove of the same item do not commute. Kleppmann's notes give
  the standard repair: never remove, write a marker that says "deleted" with a timestamp, so that
  a late add can be compared with it (W20, section 5.1). W21 names deletes as the non-monotonic
  step. Cosmos DB's rule that a delete always wins a clash is one fixed answer (W12).
  `[verified: read in source]`

---

## 3. Numbers

Only numbers read in a source this session. Each carries its conditions.

| # | Number | What it measures | Source, date, conditions |
|---|--------|------------------|--------------------------|
| N1 | 300 calls a second per API action, per partition | SQS FIFO queue, not in high-throughput mode | W6, page as served 2026-12-25. A service quota, not a measurement. |
| N2 | 3,000 messages a second | The same queue using batches of 10 (300 calls of 10) | W6, as N1. The page gives the arithmetic itself. |
| N3 | 70,000 calls a second (three largest regions); 19,000; 9,000; 4,500; 2,400 in "all other" regions | SQS FIFO in high-throughput mode, without batching, by region | W6, as N1. Ten times each with batching (700,000 down to 24,000 messages a second). Reached only by spreading load across message groups. |
| N4 | "nearly unlimited" | Calls a second on an SQS standard (unordered) queue | W6. The vendor's phrase; no figure is given. |
| N5 | 10 messages | Most messages one SQS receive call returns; a batch may hold several from one group | W4. |
| N6 | 1 MB a second | Pub/Sub publish throughput per ordering key | W7, last updated 2026-12-10. Already N12 in `queues-and-logs`. |
| N7 | 1 KB | Longest Pub/Sub ordering key | W7. |
| N8 | 5 | Most requests in flight for which Kafka's idempotent producer keeps order; also the default of the setting | W1, Kafka 4.4. The reason given: the broker keeps at most five batches per producer. |
| N9 | 2,147,483,647 | Default `retries` for the Kafka producer (retry until the delivery timeout) | W1, Kafka 4.4. |
| N10 | 1,000 records a second per shard | Kinesis write limit for one shard | W8. The two API pages disagree on the byte limit (see 4.1), so only the record count is listed. |
| N11 | 24 hours | How long DynamoDB Streams keeps a record | W9. |
| N12 | Up to 10 | Concurrent Lambda instances per DynamoDB stream shard (`ParallelizationFactor`) that still keep per-item order | W9. |
| N13 | 6 million orders a second on one thread | LMAX business logic processor benchmark | W23, 2011. Measured, per the footnote, on a 3 GHz dual-socket quad-core server with 32 GB of memory; all state in memory; no remote calls on the thread. Reported by Fowler from the LMAX team; not an independent measurement. |
| N14 | 20 million and 4 million slots | LMAX input and output ring buffer sizes | W23, 2011. |
| N15 | Over 35 GB a second; 50 million messages a second; 5 trillion messages a day; bursts to 200 GB a second | Wormhole across all deployments at Facebook, with per-shard ordering | W22 abstract, 2015. Production figures stated by the authors. |
| N16 | 250 ms, 1 second, 3 seconds | Marten's defaults: fast poll, slow poll, and how long a hole in the sequence must stay open before the daemon considers skipping it | W18, as served 2026-12-25. Defaults of one tool. |
| N17 | Second precision before schema 4.0.0; millisecond precision from 4.0.0 | Wise webhook timestamps | W15. |

Numbers from the talks file that the page may want alongside these: about 30 million writes and
2.5 trillion reads a day through Cloudflare's single-writer store (2020), and clocks up to 30
seconds apart in the Riak account (2013).

### Derived arithmetic

- 70,000 / 300 is about 233: the largest regional high-throughput FIFO quota is about 233 times
  the plain FIFO quota per partition. `[derived]` from N1 and N3. It compares quotas, not measured
  speed, and the larger figure needs many message groups.
- If one handler call takes 50 ms and one key is served one message at a time, that key gets
  1 / 0.05 = 20 messages a second however many consumers there are. `[derived]`; the 50 ms is an
  assumed input for illustration, the rule comes from W4 and W7.
- 30 million writes a day is 30,000,000 / 86,400, about 350 a second on average. `[derived]` from
  the Cloudflare figure; peaks are not stated.

---

## 4. Disagreements and open questions

### 4.1 Disagreements between sources

- **Should a receiver order events by timestamp?** Wise says yes for most of its event types,
  using the time the business event occurred (W15). Stripe says no for its own `created` field,
  which is in whole seconds (W14). They do not truly conflict: the answer depends on the
  precision of the field and on who set it. The page should not generalise from either.
- **Do you need ordered delivery at all?** W26 argues that business processes rarely do and that
  ordered delivery cannot coexist with error handling and scale-out. The Wormhole authors list
  in-order delivery as a requirement, because one missed or misordered update can leave a cache
  permanently wrong (W22). The two are about different things: W26 is about commands between
  services, W22 about replicating changes to stored data. The page can use both.
- **Is last-write-wins a reasonable default?** DynamoDB global tables and Cosmos DB ship it as the
  default (W10, W12). Riak's vendor wrote that its database "isn't exactly a genius" at resolving
  conflicts this way and advised keeping both versions (I2). Earlier notes record Kleppmann's
  "data loss" label. Vendor defaults and expert advice point in opposite directions.
- **Kinesis per-shard byte limit.** The `PutRecord` page says 10 MiB a second per shard; the
  `PutRecords` page says 1 MB a second (W8). Both say 1,000 records a second. Not resolved; the
  byte figure is left out.
- **Kafka and reordering by retries.** W1 says idempotence preserves order for up to five requests
  in flight. W24 shows that the transaction layer above it can still apply a delayed message in
  the wrong place. Both can be true: one is about records within a partition, the other about
  commit and abort messages.

### 4.2 Not verified, or weak

- Whether KIP-890 has shipped and closes the torn-transaction hole in current Kafka releases.
  W24 is from November 2024.
- Elasticsearch external versioning (X8): `[unverified: memory]`.
- That changing the number of partitions in a Kafka topic moves keys to different partitions and
  so breaks per-key order across the change: seen only in search digests this session.
  `[unverified: memory]`. `research/partitioning/` may hold a source.
- That Kafka gives total order only with a single partition: follows from W3 but no page read
  this session states it in those words. `[derived]`.
- W23's benchmark is second-hand (Fowler reporting the team's figure) and from 2011.
- W13 is the unreleased "next" version of the Pulsar documentation.
- W18 and W19 are about one tool and one author's worked example; the underlying fact (a sequence
  value is taken before commit and never returned) is also in the PostgreSQL documentation read
  for `choose-ids`.
- No source read this session gives a measured throughput comparison of ordered against unordered
  delivery on the same system. The figures in section 3 are quotas and single-system reports.

### 4.3 What the fact checker should re-check first

1. The three Kafka producer statements in 2.4 (W1), which are easy to state backwards.
2. The SQS quota figures by region (N3), which change.
3. The Pub/Sub statements on availability, region and outstanding batches (W7).
4. The DynamoDB Streams scope: per item, not per partition (W9).
5. The description of the torn transaction and its conditions (W24).
6. That W27 really makes no statement about order.

---

## 5. Further reading picks

1. **Google Cloud Pub/Sub, "Order messages".** About 10 minutes. The most candid vendor page on
   what per-key order costs: availability, latency, hot keys, redelivery. Read in part (W7).
2. **Amazon SQS, "FIFO queue delivery logic".** About 5 minutes. Short, exact rules for one
   product, including what retries do and do not disturb. Read in full (W4).
3. **Van der Stelt and Boike, "You don't need ordered delivery".** About 8 minutes. The case for
   designing handlers that accept any order, with one worked example. Read in full (W26). Vendor
   blog; it ends by recommending the vendor's feature.
4. **Kleppmann, lecture notes, sections 4.2, 4.3 and 5.3.** About 10 pages. The levels of order
   and what each demands of the update function. Read (W20).
5. **Hellerstein and Alvaro, "Keeping CALM".** About 10 pages. Why some programs need no order at
   all. Read in part (W21); senior.
6. **Jepsen, "Bufstream 0.1.0", the section on torn transactions and the discussion.** About 15
   minutes for those parts. What happens when a protocol assumes order it was never given. Read
   in part (W24); senior.

---

## 6. Could not source

- **A measured cost of ordering on one system** (the same broker, ordered and unordered, same
  hardware): none found. Only quotas (N1 to N4, N6).
- **Change data capture ordering from the tool's own documentation**: Debezium's site refuses
  (X1). Per-shard ordering of replicated changes rests on W22 and W9 instead.
- **A first-party account of a collaborative editor choosing last-write-wins on purpose**: the
  known one is on a site that refuses (X2).
- **Reordering windows and watermarks from Flink's documentation**: the host refuses (X3). Kafka
  Streams (W2) is the only stream processor cited; depth belongs to step 47 in any case.
- **Shopify's statement on webhook order**: not located (X4).
- **Helland's and Kleppmann's ACM Queue articles** on working without ordered, transactional
  messaging: host refuses (X5).
- **The book chapters** most often cited for this topic (X9): not opened.
- **Whether current Kafka releases fix the torn-transaction problem**: not checked.
