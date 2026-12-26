# Research notes: "What does 'delivered' mean? Choosing delivery guarantees" (written sources)

Researcher pass over written sources for step 40 of the path (slug `delivery-guarantees`), a
decision page. Talks and first-party incident reports are in the companion file
`talks-and-incidents.md`; its IDs (T-rows, I-rows) are used here for cross-reference. Date of
access for every URL: 2026-12-25.

**The question.** When a message is sent between parts of a system, what can be promised about how
many times it arrives and is acted on, which promise should a team choose, and what must the team
itself build to make it true?

**What this file adds to earlier steps.** Earlier notes already hold: how acknowledgements,
visibility timeouts and dead-letter queues work (`research/queues-and-logs/`, its S6, S8, S14 to
S17), the idempotent producer's mechanism, SQS FIFO deduplication and what an idempotency key is
(`research/idempotency/`, its S11 to S18), ordering (`research/ordering/`), and the outbox
(`research/cross-service-transactions/`). Those are pointed to, not repeated. New here: the three
guarantees as the vendors and the literature define them; the argument for why the network cannot
promise exactly once; a map of where a message is lost or duplicated; what each system's default
settings give, from version 4.4 of the Kafka documentation and the current cloud documentation;
where "exactly-once processing" stops; what each level costs; and independent test results.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, without following redirects automatically, and
its text (HTML through `w3m`, PDFs through `pdftotext`, Markdown as source) was read directly, not
through a summarising tool. Eight web searches were used only to find candidates; nothing is cited
from a search digest. Where only part of a document was read the level is `partial read` and the
row says which part. Diagrams and charts did not survive text extraction: nothing that lives only
in a picture is cited. Downloads went to a new scratch subfolder, `dg40`; no other scratch file was
touched.

**Robots files.** The robots file of every host was read before anything else was fetched from it.

- No rule against AI clients and no rule against the paths used: `kafka.apache.org` (one line,
  no rules), `docs.aws.amazon.com`, `docs.cloud.google.com`, `cloud.google.com`,
  `status.cloud.google.com`, `learn.microsoft.com`, `bravenewgeek.com`, `www.confluent.io`
  (disallows PDF files, `/wp-content/` and paged blog listings; the two articles are none of
  these), `web.mit.edu` (disallows some folders; the paper's folder is not one), `www.cl.cam.ac.uk`,
  `newrelic.com`, `docs.github.com`, `docs.oasis-open.org` (only comments and sitemap lines),
  `www.infoq.com`, `buttondown.com` (disallows `/emails/` and `/api/`).
- `jepsen.io`: one rule for all clients, disallowing `/llm/`. The analyses are under `/analyses/`.
- Content signals all set to yes: `docs.stripe.com`, `developers.cloudflare.com`,
  `blog.cloudflare.com`.
- No robots file (a not-found answer, or the home page served in its place): `flink.apache.org`,
  `brooker.co.za`, `cwiki.apache.org`, `raw.githubusercontent.com`, `docs.nats.io`,
  `www.sourcelair.com`.
- `www.rabbitmq.com`: pages under `/docs/` answered an earlier researcher with a script challenge.
  Not retried. The RabbitMQ team's own Markdown sources in `rabbitmq/rabbitmq-website`, branch
  `main`, were read instead (W9, W10), under the rule for authors' own repositories. **Caution
  carried forward**: `main` may describe a release newer than the one the site shows as current.
- **Refused or failed; nothing read, nothing cited** (rows X1 to X8):
  `nightlies.apache.org` (Apache Flink's documentation: the file disallows every path to every
  client but a short list of search engines); `aphyr.com` (refused an earlier researcher; not
  retried); `medium.com` (earlier ruling); `segment.com`, which redirects to `www.twilio.com`,
  whose content signal says no to AI training (earlier ruling); `queue.acm.org` (answered 403 to
  earlier researchers; not retried); `www.uber.com` (answered 406 to an earlier researcher; not
  retried); `www.linkedin.com` (earlier ruling).

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Each claim names the
section it came from. "Must", "should" and "can" are recorded as the source uses them. Quotations
are **for the fact checker, not for the page**; each is under 25 words.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Apache Kafka documentation, "Design" | Apache Kafka project | version 4.4 | https://kafka.apache.org/44/design/design/ | 1 | `partial read` | Two sections in full: "Message Delivery Semantics" and "Using Transactions". The first paragraphs of "The Share Consumer". Nothing else (the replication section was not re-read). |
| W2 | Apache Kafka documentation, "Producer Configs" | Apache Kafka project | 4.4; page footer says last modified 22 Oct 2026 | https://kafka.apache.org/44/configuration/producer-configs/ | 1 | `partial read` | Seven entries: `acks`, `enable.idempotence`, `retries`, `delivery.timeout.ms`, `transaction.timeout.ms`, `transaction.two.phase.commit.enable`, `transactional.id`. |
| W3 | Apache Kafka documentation, "Consumer Configs" and "Topic Configs" | Apache Kafka project | 4.4 | https://kafka.apache.org/44/configuration/consumer-configs/ , https://kafka.apache.org/44/configuration/topic-configs/ | 1 | `partial read` | Consumer: `enable.auto.commit`, `auto.commit.interval.ms`, `isolation.level` (first two paragraphs), `max.poll.interval.ms` (description, not the default). Topic: `min.insync.replicas`, `unclean.leader.election.enable`. |
| W4 | Apache Kafka documentation, Kafka Streams "Configuring a Streams Application" | Apache Kafka project | 4.4 | https://kafka.apache.org/44/streams/developer-guide/config-streams/ | 1 | `partial read` | The `processing.guarantee` entry only (four paragraphs). |
| W5 | Pub/Sub documentation, "Exactly-once delivery" | Google Cloud | page says last updated 10 Dec 2026 | https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery | 1 | `partial read` | All prose from the top to "Regional considerations", then "Monitor", "Quotas", "Exactly-once delivery and ordered subscriptions", "Exactly-once delivery and push subscriptions" and "Things to know". Not read: the steps for creating a subscription and every code sample. |
| W6 | Pub/Sub documentation, "Troubleshoot pull subscriptions", section "Dealing with duplicates"; "Subscription overview" (one sentence) | Google Cloud | current docs | https://docs.cloud.google.com/pubsub/docs/pull-troubleshooting , https://docs.cloud.google.com/pubsub/docs/subscription-overview | 1 | `partial read` | "Dealing with duplicates" from its heading to "Downstream deduplication". In the overview, only the sentence giving the default guarantee. |
| W7 | Amazon SQS Developer Guide: "Amazon SQS at-least-once delivery"; "Exactly-once processing in Amazon SQS"; "Amazon SQS visibility timeout" | AWS | current docs, undated | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html , https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html , https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html | 1 | `full text read` | All three pages (the first two are a few sentences each). The one diagram on the third was not seen. |
| W8 | AWS Lambda Developer Guide: "How Lambda processes records from stream and queue-based event sources"; "Handling errors for an SQS event source"; "How Lambda handles errors and retries with asynchronous invocation". Amazon EventBridge User Guide, "How EventBridge retries delivering events". Kinesis Data Streams Developer Guide, "Handle duplicate records" | AWS | current docs, undated | https://docs.aws.amazon.com/lambda/latest/dg/invocation-eventsourcemapping.html , https://docs.aws.amazon.com/lambda/latest/dg/services-sqs-errorhandling.html , https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html , https://docs.aws.amazon.com/eventbridge/latest/userguide/eb-rule-retry-policy.html , https://docs.aws.amazon.com/streams/latest/dev/kinesis-record-processor-duplicates.html | 1 | `partial read` (first, second and fifth); `full text read` (third and fourth, both short) | First: the warning box only. Second: "Backoff strategy for failed invocations" only. Fifth: from the top through the consumer-retry example and the first sentences of "Being resilient to consumer retries". |
| W9 | Reliability Guide | RabbitMQ team | repository `main`, read 2026-12-25 | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/reliability.md (authors' repository; the site refused an earlier researcher) | 1 | `partial read` | From "Overview" through "Federation and Shovel" and the first paragraph of "Monitoring and Health Checks". The remainder was not read. |
| W10 | Consumer Acknowledgements and Publisher Confirms | RabbitMQ team | repository `main` | https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/confirms.md (authors' repository) | 1 | `partial read` | "Consumer Acknowledgement Modes and Data Safety Considerations"; then from "Consumer Acknowledgement Modes, Prefetch and Throughput" through "Publisher Confirms and Guaranteed Delivery". An earlier researcher read other parts (`research/queues-and-logs/`, S6). |
| W11 | Azure Service Bus documentation: "Message transfers, locks, and settlement"; "Duplicate detection"; "Overview of Service Bus dead-letter queues" | Microsoft | pages say last updated 6 Oct 2026, 13 Oct 2026 and 22 Jul 2026 | https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-transfers-locks-settlement , https://learn.microsoft.com/en-us/azure/service-bus-messaging/duplicate-detection , https://learn.microsoft.com/en-us/azure/service-bus-messaging/service-bus-dead-letter-queues | 1 | `partial read` (first and third); `full text read` (second) | First: from the top through the first paragraph of "Renew locks". Third: the "Maximum delivery count" paragraph only. |
| W12 | End-to-End Arguments in System Design | J. H. Saltzer, D. P. Reed, D. D. Clark | 1981 conference version; ACM Transactions on Computer Systems 2(4), November 1984 | https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf (the first author's own page at his institution) | 1 | `partial read` | Abstract; the sections "Delivery guarantees" and "Duplicate message suppression" in full. The careful file transfer example and the rest were not read. |
| W13 | Distributed Systems lecture notes | Martin Kleppmann, University of Cambridge | 2021/22 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | 2 | `partial read` | Section 2.1 "The two generals problem" (with its two slides) and, in the replication lecture, the passage and slides on retries, deduplication and idempotence (slides 89 to 91 as numbered in the notes). Earlier steps read other sections. |
| W14 | You Cannot Have Exactly-Once Delivery | Tyler Treat | 25 Mar 2015 | https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/ | 2 | `full text read` | The whole essay. Reader comments below it were not read. |
| W15 | Exactly-Once Delivery May Not Be What You Want | Marc Brooker (an AWS engineer writing on his own site; the page says the opinions are his own) | 15 Nov 2014 (from the address) | https://brooker.co.za/blog/2014/11/15/exactly-once/ | 2 | `full text read` | The whole post. |
| W16 | Exactly-once Semantics Are Possible: Here's How Apache Kafka Does It | Neha Narkhede (Confluent) | 30 Jun 2017; page says last updated March 2025 | https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/ | 1 (vendor, self-reported numbers) | `partial read` | The list of four sources of non-determinism, the sentence defining exactly-once for stream processing, and the section "The Good News: Kafka Is Still Fast!". The idempotency researcher read other parts (its S17). |
| W17 | Transactions in Apache Kafka | Apurva Mehta, Jason Gustafson (Confluent) | 17 Nov 2017 | https://www.confluent.io/blog/transactions-apache-kafka/ | 1 (vendor, self-reported numbers) | `partial read` | The definition of exactly-once processing and the three ways it is lost; "Performance of the transactional producer"; "Performance of the transactional consumer"; the closing paragraph on side effects. The API walk-through and the passage on choosing a transactional ID were not read here (Jepsen quotes the latter, W21). |
| W18 | KIP-447: Producer scalability for exactly once semantics | Apache Kafka project | Kafka 2.5 era (date not captured) | https://cwiki.apache.org/confluence/spaces/KAFKA/pages/103093950/KIP-447+Producer+scalability+for+exactly+once+semantics | 1 | `partial read` | "Motivation", first paragraphs only. |
| W19 | An Overview of End-to-End Exactly-Once Processing in Apache Flink (with Apache Kafka, too!) | Piotr Nowojski, Mike Winters (Apache Flink project blog) | 28 Feb 2018 | https://flink.apache.org/2018/02/28/an-overview-of-end-to-end-exactly-once-processing-in-apache-flink-with-apache-kafka-too/ | 1 | `partial read` | From the top through the four-method file sink example and the paragraph after it. Figures not seen; the wrap-up was not read. |
| W20 | After Lambda: Exactly-once processing in Google Cloud Dataflow, Part 1 | Reuven Lax (Google) | 11 May 2017 | https://cloud.google.com/blog/products/data-analytics/after-lambda-exactly-once-processing-in-google-cloud-dataflow-part-1 | 1 | `partial read` | "Accuracy vs. completeness", "Side effects", and "Ensuring exactly-once in shuffle" down to the description of the deduplication catalogue. Parts 2 and 3 were not opened. |
| W21 | Jepsen analysis: Redpanda 21.10.1 | Kyle Kingsbury | 29 Apr 2022 | https://jepsen.io/analyses/redpanda-21.10.1 | 1 (independent test; the vendor paid for it, as the report's summary states for this series; see row) | `partial read` | Background paragraphs on client settings; the passage on transactional IDs; sections 3.1, 3.2 and 3.6 (opening paragraphs); the rebalance paragraph of 3.10; the results table; section 4 "Discussion" and the start of 4.1. The funding statement was not re-read this session: check before repeating who paid. |
| W22 | Jepsen analysis: NATS 2.12.1 | Kyle Kingsbury | 8 Dec 2025 | https://jepsen.io/analyses/nats-2.12.1 | 1 (independent test; the summary says it was done without compensation) | `partial read` | Summary; sections 1 to 3.5; the results table; section 4 and 4.1. Footnotes and the end of 4.2 were not read. Plots not seen. |
| W23 | Jepsen analysis: Bufstream 0.1.0 | Kyle Kingsbury | 12 Nov 2024; update note dated 13 Nov 2024 | https://jepsen.io/analyses/bufstream-0.1.0 | 1 (independent test, funded by the vendor per its summary) | `partial read` | Summary; section 1 "Updates"; 2.1 "Client Safety" (first four paragraphs); the list of open questions and the paragraph after it in section 6.2. The ordering researcher read 5.4 (its W24). |
| W24 | Navigating Kafka's auto-commit: avoiding duplication and data loss | Evan Nelson (New Relic) | page says last updated 25 Jan 2024; original date not shown | https://newrelic.com/blog/observability/kafka-consumer-config-auto-commit-data-loss | 1 (first-party engineering article; a page note says views are the author's) | `partial read` | From "Committed offsets" through "Moving forward". The two introductory sections were skimmed only. |
| W25 | Cloudflare Queues documentation, "Delivery guarantees" | Cloudflare | page says last updated 21 Apr 2026 | https://developers.cloudflare.com/queues/reference/delivery-guarantees/ | 1 | `full text read` | The whole page (five short paragraphs). |
| W26 | MQTT Version 5.0, OASIS Standard | OASIS (edited by Andrew Banks, Ed Briggs, Ken Borgendale, Rahul Gupta per my memory; editors not re-read) | 7 Mar 2019 | https://docs.oasis-open.org/mqtt/mqtt/v5.0/os/mqtt-v5.0-os.html | 1 | `partial read` | Sections 4.3.1 and 4.3.2 in full; the opening and the sender's rules of 4.3.3. The receiver's rules of 4.3.3 and section 4.4 were not read. |
| W27 | Stripe documentation, "Receive Stripe events in your webhook endpoint"; GitHub documentation, "Handling failed webhook deliveries" and "Best practices for using webhooks" | Stripe; GitHub | current docs | https://docs.stripe.com/webhooks , https://docs.github.com/en/webhooks/using-webhooks/handling-failed-webhook-deliveries , https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks | 1 | `partial read` | Stripe: the paragraph on automatic retries and "Handle duplicate events". GitHub: the opening and "About webhook delivery failures" of the first page; "Respond within 10 seconds", "Redeliver missed deliveries" and "Use the X-GitHub-Delivery header" of the second. |
| W28 | NATS documentation, "JetStream" concepts | NATS authors | current docs | https://docs.nats.io/concepts/jetstream (the older address redirects here on the same host) | 1 | `partial read` | Two sentences only: the one contrasting core NATS with JetStream and the one on redelivery after a missed acknowledgement. |
| X1 | Apache Flink documentation (fault tolerance guarantees of sources and sinks) | Apache Flink project | n/a | nightlies.apache.org | 1 | `could not access` | The host's robots file disallows all paths to all but named search engines. Not fetched. The project's blog post W19, on a different host with no robots file, was read. |
| X2 | Jepsen posts on RabbitMQ and Kafka (2013 to 2014) | Kyle Kingsbury | 2013 to 2014 | aphyr.com | 2 | `could not access` | Refused to an earlier researcher; not retried. |
| X3 | "Exactly-once Support in Apache Kafka" | Jay Kreps | 2017 | medium.com | 1 | `could not access` | Host not read under the earlier ruling. |
| X4 | "Delivering billions of messages exactly once" | Segment | 2017 | segment.com | 1 | `could not access` | Redirects to a host whose content signal says no to AI training (earlier ruling). Not read. |
| X5 | "Idempotence Is Not a Medical Condition"; "Life beyond Distributed Transactions" (ACM Queue) | Pat Helland | 2012; 2016 | queue.acm.org | 1 | `could not access` | The host answered 403 to earlier researchers. Not retried. |
| X6 | "Building Reliable Reprocessing and Dead Letter Queues with Kafka" | Uber | 2018 | www.uber.com | 1 | `could not access` | Answered 406 to an earlier researcher. Not retried. |
| X7 | "Kafkaesque Days at LinkedIn, Part 1" (offset resets and lost messages) | LinkedIn | 2016 | engineering.linkedin.com | 1 | `could not access` | Redirects to a host that refuses AI clients by name (earlier ruling). Not read. |
| X8 | Confluent documentation on offset management (the passage Jepsen quotes on auto-commit) | Confluent | n/a | docs.confluent.io | 1 | not opened | The host permits; the page was not fetched for lack of time. The passage is known only as quoted in W23. |
| B1 | *Designing Data-Intensive Applications* (stream processing chapter: fault tolerance, "exactly-once" as "effectively-once") | Martin Kleppmann | 2017 | n/a | 2 | `model memory` | Not opened. Supports no claim. |
| B2 | *Enterprise Integration Patterns* ("Guaranteed Delivery", "Idempotent Receiver", "Dead Letter Channel") | Gregor Hohpe, Bobby Woolf | 2003 | n/a | 2 | `model memory` | Not opened. Supports no claim. |
| B3 | *Kafka: The Definitive Guide*, 2nd ed. (chapters on reliable delivery and exactly-once) | Shapira, Palino, Sivaram, Petty | 2021 | n/a | 2 | `model memory` | Not opened. Supports no claim. |
| B4 | "Notes on Data Base Operating Systems" (the origin of the two generals problem, as W13 cites it) | Jim Gray | 1978 | n/a | 1 | `model memory` | Not opened. Known only through W13's citation. |

**Gate.** Tier 1 or tier 2 at `full text read` or `partial read`: W1 to W28. At `full text read`:
W7, W14, W15, W25, parts of W8 and W11. The gate (three) is met.

---

## 2. Findings

### 2.1 What the three guarantees are, and who defines them

- **The three names, in one vendor's words.** Kafka's design page lists them as at most once
  (messages may be lost, never redelivered), at least once (never lost, may be redelivered) and
  exactly once (each message processed once and only once). (W1, "Message Delivery Semantics")
  `[verified: read in source]`
- **A protocol standard uses the same three names for the wire.** MQTT 5.0 calls its three quality
  of service levels "At most once delivery" (QoS 0), "At least once delivery" (QoS 1) and "Exactly
  once delivery" (QoS 2). At QoS 0 the receiver sends no response and the sender does not retry;
  the message arrives once or not at all. At QoS 1 the sender must treat the message as
  unacknowledged until it gets the acknowledgement packet. QoS 2 is described as for use when
  neither loss nor duplication is acceptable, with "an increased overhead", and uses a two-step
  acknowledgement. (W26, sections 4.3.1 to 4.3.3) `[verified: read in source]` This is a promise
  between one client and one server about one hop, not about the application acting once.
  `[derived]`
- **The guarantee splits into two problems.** Kafka's page says it breaks down into the durability
  guarantee for publishing and the guarantee when consuming. (W1) `[verified: read in source]`
- **Delivery and processing are different things.** Brooker's point: a queue could hand each
  message to exactly one consumer exactly once, and if that consumer fails the task is lost, so
  the system does each task at most once. What builders want is a side effect that happens once
  per message, which he calls exactly-once processing. (W15) `[verified: read in source]`
- **The 1981 form of the same point.** Saltzer, Reed and Clark: knowing that a message reached the
  target host is not what the application wants; it wants to know whether the target acted on it,
  because anything can go wrong between delivery and the action. The acknowledgement worth having
  is one the target application itself originates. (W12, "Delivery guarantees")
  `[verified: read in source]`
  **Quote for checking** (W12): "What the application wants to know is whether or not the target
  host acted on the message"
- **RabbitMQ ties the guarantee to whether acknowledgements are used.** Using acknowledgements
  "guarantees" at-least-once delivery; without them loss is possible during publish and consume
  and "only" at-most-once is guaranteed. (W9, "Acknowledgements and Confirms")
  `[verified: read in source]`

### 2.2 Why delivery exactly once cannot be promised, and the substitute

- **The sender cannot tell a lost message from a lost acknowledgement.** Kafka: a producer that
  gets a network error cannot be sure whether it happened before or after the message was
  committed. (W1) Kinesis says the same of a timed-out `PutRecord`. (W8, "Producer retries")
  RabbitMQ: the broker may have sent a confirm that never reached the producer. (W9, "Data Safety
  on the Publisher Side") Dataflow's author: a failure status generally means the call may or may
  not have succeeded; the only status a sender can trust is success. (W20, "Ensuring exactly-once
  in shuffle") `[verified: read in source]`
- **The two generals problem is the formal version.** Two parties who can only exchange messages
  that may be lost cannot reach certainty about each other's state by any finite number of
  messages; each acknowledgement shifts the doubt to the other side. (W13, section 2.1, citing
  Gray 1978) `[verified: read in source]` W13's worked example is a shop and a payment service; it
  notes the real case is solvable because a payment can be refunded and the shop can ask the
  payment service for the status once the connection returns. (W13) `[verified: read in source]`
- **Treat's essay states the conclusion flatly** and gives the two generals problem (and the FLP
  result) as the reason: within a distributed system "you cannot have exactly-once message
  delivery". He allows that at-least-once is itself only practical under the assumption that
  network partitions end. (W14) `[verified: read in source]`
- **The choice is where the acknowledgement goes relative to the work.** Acknowledge before
  processing and a crash loses the message (at most once). Acknowledge after processing and a
  crash between the work and the acknowledgement, or a lost acknowledgement, causes redelivery
  (at least once). (W14; W1 gives the same two orderings for a consumer saving its position)
  `[verified: read in source]`
- **The substitute: at-least-once delivery plus a receiver that makes repeats harmless.**
  Kleppmann's slide defines the three retry behaviours and writes exactly-once as "retry +
  idempotence or deduplication"; the update may be applied several times but the effect is as if
  once. (W13, slide 90) Treat: exactly-once is achieved in practice "by faking it", through
  idempotent messages or deduplication. (W14) Brooker: unique identifiers checked at the point of
  the side effect. (W15) `[verified: read in source]`
- **Idempotence alone has a limit.** W13's slide 91: a retried "add" that arrives after another
  client's "remove" re-adds the element, so an operation that is idempotent on its own is not
  safe to retry when other updates interleave. (W13) `[verified: read in source]` The idempotency
  page (step 48) covers how to build the receiver; this page only needs the boundary. `[derived]`
- **Deduplication needs durable state.** In a crash-recovery model, deduplicating requests
  requires storing them, or metadata about them, in stable storage so duplicates are detected
  after a crash. (W13, text before slide 90) `[verified: read in source]`
- **Why suppression in the lower layer is not enough (end-to-end argument).** Even if the network
  suppresses its own duplicates, the application may originate duplicates in its own failure and
  retry procedures; those look like different messages to the network, so only the application
  can suppress them. If the application needs the mechanism anyway, it can also catch the
  network's duplicates. The paper says the same reasoning applies to omitted messages.
  (W12, "Duplicate message suppression") `[verified: read in source]`
- **A dissent on the word "impossible".** Narkhede's article title asserts exactly-once semantics
  are possible, and means it within a stated scope (2.5). (W16) Treat's essay says any queue
  claiming exactly-once is lying or does not understand distributed systems. (W14)
  `[verified: read in source]` The two are compatible once "delivery" and "processing within one
  system" are separated; see 4.1.

### 2.3 Where in the path a message is lost or duplicated

Each row is a place, what goes wrong there, and which way it fails. All `[verified: read in
source]` unless marked.

| Place | What happens | Result | Source |
|---|---|---|---|
| Producer, no acknowledgement requested | Kafka `acks=0`: the producer does not wait; no guarantee the server received the record, and `retries` has no effect | Loss | W2, `acks` |
| Producer, leader-only acknowledgement | Kafka `acks=1`: the leader fails right after acknowledging and before followers copy the record | Loss | W2, `acks` |
| Producer, fire-and-forget send | Service Bus: starting an asynchronous send and never retrieving its outcome prevents the application from detecting send errors; the docs say applications "should never" do it | Loss, unnoticed | W11, "Settling send operations" |
| Producer retry after a lost acknowledgement | The first send succeeded; the resend is stored again | Duplicate | W1; W8 (Kinesis); W9 |
| Producer restarts and resends | A restarted application believes the earlier send did not happen | Duplicate | W11, "Duplicate detection" |
| Broker acknowledges before data is on disk | RabbitMQ without publisher confirms: a node that fails before writing a persistent message to disk loses it. NATS JetStream 2.12.1 by default flushes to disk every two minutes but acknowledges at once (test finding) | Loss | W10, "Publisher Confirms and Guaranteed Delivery"; W22, 3.4 |
| Broker keeps redundant copies | SQS standard: a server holding a copy is unavailable when the message is deleted, so that copy can be received again | Duplicate | W7, at-least-once page |
| Consumer acknowledges before the work | Kafka consumer saves its position, then crashes before finishing; RabbitMQ automatic acknowledgement mode; Service Bus Receive-and-Delete | Loss | W1; W10, "Acknowledgement Modes"; W11, "ReceiveAndDelete" |
| Consumer acknowledges after the work | Crash, or a lost acknowledgement, between the work and the acknowledgement | Duplicate | W1; W14; W8 (Kinesis example) |
| Work outlasts the visibility timeout or lock | SQS: the message becomes visible again and another consumer can take it. Pub/Sub: an expired acknowledgement deadline causes redelivery. Service Bus: the lock expires and the message is redelivered | Duplicate, possibly concurrent | W7, visibility timeout page; W6; W11 |
| Consumer group changes | Kinesis: record processors restart from the last checkpoint when a worker dies, workers are added or removed, shards are merged or split, or the application is deployed. Kafka: partitions are reassigned if `poll()` is not called within `max.poll.interval.ms` | Duplicate | W8, "Consumer retries"; W3 |
| Consumer is overwhelmed | Pub/Sub: a subscriber that cannot acknowledge in time gets redeliveries, which add to its backlog; the page describes expiring duplicates generating new duplicates | Duplicate, compounding | W6, "Expired acknowledgment deadlines" |
| Retries run out with no dead-letter queue | Lambda asynchronous invocation "discards" an event that expires or fails all attempts; EventBridge says the event "is dropped" after retries are exhausted | Loss | W8 (third and fourth pages) |
| Sender never retries | GitHub does not automatically redeliver failed webhook deliveries; a delivery fails if the server is down or takes longer than 10 seconds | Loss unless the receiver asks again | W27 |
| Upstream of the broker | Pub/Sub: the publisher's own logic sends a message twice; the service treats them as distinct messages with different IDs | Duplicate the broker cannot see | W6; W5, "Things to know" |

Notes on the table:

- **Kafka's two consumer orderings, as the docs give them.** Read, save position, process: a
  crash after saving and before the output is saved means the next process starts past
  unprocessed messages, "at-most-once". Read, process, save position: a crash before saving means
  the next process repeats some, "at-least-once". (W1) `[verified: read in source]`
- **Kinesis says which side produces more duplicates.** Duplicates from producer retries are
  "usually low" compared with those from consumer retries. (W8, "Producer retries")
  `[verified: read in source]` No number is given.
- **SQS does not promise single delivery even inside the visibility timeout.** The page says that,
  because of the at-least-once model, there is no absolute guarantee a message will not be
  delivered more than once during the visibility timeout. (W7, "Understanding visibility timeout
  in standard and FIFO queues") `[verified: read in source]`
- **A lock can be lost for reasons the consumer does not control.** Service Bus lists a service
  update, an operating system update, a change to the entity's properties while the lock is held,
  and the client losing its connection. (W11, "Important" box) `[verified: read in source]`
- **RabbitMQ's redelivered flag is a hint with one firm side.** If the flag is not set, the
  message is guaranteed not to have been seen before; if set, the consumer "may" have seen it.
  The guide says a consumer can therefore deduplicate only flagged messages if deduplication is
  expensive. (W9, "Data Safety on the Consumer Side") `[verified: read in source]`
- **Lambda's asynchronous queue can lose and duplicate without any error.** The page says a
  function can receive the same event more than once because the queue is eventually consistent,
  and that if the function cannot keep up, events "might also be deleted from the queue without
  being sent to the function". (W8, third page) `[verified: read in source]`
- **A dropped event after a failed retry policy is at-most-once in effect.** `[derived]` from the
  Lambda and EventBridge rows: a service that advertises at-least-once with bounded retries
  becomes lossy at the bound unless a dead-letter queue is configured. Both pages say to configure
  one. (W8) `[verified: read in source]`

### 2.4 What the settings of the common systems actually promise

**Apache Kafka (documentation for version 4.4).**

- Defaults on the producer: `acks=all`; `enable.idempotence=true`; `retries=2147483647`;
  `delivery.timeout.ms=120000` (2 minutes). (W2) `[verified: read in source]`
- `acks=all` means the leader waits for the full set of in-sync replicas; the record will not be
  lost while at least one in-sync replica remains alive. The docs call it the strongest available
  guarantee. (W2, `acks`) `[verified: read in source]`
- `min.insync.replicas` sets how many in-sync replicas a write with `acks=all` needs; if fewer
  remain the producer gets an exception. The page's "typical scenario" is replication factor 3,
  `min.insync.replicas` 2, `acks=all`. (W3) `[verified: read in source]`
- `unclean.leader.election.enable` defaults to false; the entry says enabling it "may result in
  data loss". (W3) `[verified: read in source]`
- The idempotent producer: when on, "exactly one copy of each message is written in the stream";
  it requires `acks=all`, `retries` above 0 and at most 5 in-flight requests per connection. It is
  on by default if no conflicting setting is given, and is silently off if a conflicting setting
  is given without enabling it explicitly. (W2, `enable.idempotence`) `[verified: read in
  source]` The last clause is a trap worth a sentence on the page: setting `acks=1` for speed
  turns idempotence off without an error. `[derived]` from W2's two notes.
- A delivery timeout bounds retries: the producer reports failure after `delivery.timeout.ms`
  even though `retries` is effectively unlimited. (W2) `[verified: read in source]` What the
  application does with that failure (resend, drop, park) is its own decision and its own source
  of loss or duplicates. `[derived]`
- Defaults on the consumer: `enable.auto.commit=true`, every 5000 ms; `isolation.level` is
  `read_uncommitted`. (W3) `[verified: read in source]`
- The stated default guarantee: Kafka "guarantees at-least-once delivery by default" and lets the
  user get at-most-once by disabling producer retries and committing offsets before processing a
  batch. (W1, end of "Message Delivery Semantics") `[verified: read in source]` Jepsen disputes
  the "by default" (4.1).
- Transactions: the producer can write to several partitions atomically and, in the same
  transaction, record the consumer's position, which is what gives exactly-once for
  read-process-write on Kafka topics. Only the producer is transactional. The docs say the
  consumer configuration "must" include `isolation.level=read_committed` and
  `enable.auto.commit=false`, and the producer "must" set `transactional.id`. It is "advisable"
  to use one producer instance per consumer instance. (W1, "Using Transactions")
  `[verified: read in source]`
- After an abort the consumer does not rewind by itself: the application "must" reset the
  consumer's position to reprocess the records of the aborted transaction. (W1, "Using
  Transactions") `[verified: read in source]`
- Without a `transactional.id` the producer is limited to idempotent delivery; with one, the
  guarantee spans producer sessions. By default transactions require a cluster of at least three
  brokers. (W2, `transactional.id`) `[verified: read in source]`
- Kafka Streams: `processing.guarantee` defaults to `at_least_once`; `exactly_once_v2` requires
  brokers at 2.5 or newer. With exactly-once on, the default `commit.interval.ms` becomes 100 ms
  and the transaction timeout 10 seconds. The entry says a replication factor below 3
  "effectively voids" the guarantee and strongly recommends 3 with `min.insync.replicas=2` on all
  topics involved. (W4) `[verified: read in source]`
- Why the older scheme needed a producer per input partition and what version 2 changed:
  KIP-447's motivation says each transactional ID had to map to a consistent set of input
  partitions, the simplest way was a separate producer per input partition, and that did not
  scale. (W18, "Motivation") `[verified: read in source]`
- Share groups (queue-style consumption) count delivery attempts and hold each record under a
  lock that defaults to 30 seconds; a record can be acknowledged, released, rejected or renewed.
  (W1, "The Share Consumer") `[verified: read in source]` Earlier notes cover this
  (`research/queue-or-log/`, W18).

**Amazon SQS.**

- Standard queues: at-least-once. The page tells the reader to design applications to be
  idempotent. (W7) `[verified: read in source]`
- FIFO queues: "exactly-once processing" is defined on the page as: a `SendMessage` retried
  within the 5-minute deduplication interval introduces no duplicate into the queue. The
  deduplication ID is either supplied or a SHA-256 hash of the body. (W7)
  `[verified: read in source]` The page says nothing about the consumer side; a FIFO message
  whose visibility timeout expires is delivered again. `[derived]` from W7's two pages; the
  idempotency notes (its S14) reached the same reading.
- Visibility timeout: default 30 seconds; maximum 12 hours from first receipt, and extending does
  not reset that limit. The page suggests a heartbeat that extends the timeout while work
  continues. (W7, "Best practices") `[verified: read in source]`
- Lambda reading from SQS, Kinesis or Kafka: event source mappings process each event at least
  once and duplicates can occur; AWS "strongly" recommends idempotent function code. (W8, first
  page) `[verified: read in source]`

**Google Cloud Pub/Sub.**

- Default: at-least-once delivery with no ordering guarantee, on all subscription types. (W6,
  overview) `[verified: read in source]`
- The exactly-once delivery option promises: the subscriber can tell whether an acknowledgement
  succeeded; no redelivery after a successful acknowledgement; no redelivery while the message is
  outstanding (until the deadline expires or it is acknowledged). (W5, opening list)
  `[verified: read in source]`
- What it still requires of the subscriber: acknowledge within the deadline, keep information on
  processing progress until the acknowledgement succeeds, and use it to avoid duplicate work when
  an acknowledgement fails. (W5) `[verified: read in source]`
- Its limits, all from W5 `[verified: read in source]`:
  - pull subscriptions only (including streaming pull); push and export subscriptions are not
    supported, because with push the client cannot learn whether its response was received;
  - "within a cloud region": subscribers spread over several regions can get duplicates even with
    the option on; publishers may be in any region;
  - redelivery after a negative acknowledgement or an expired deadline still happens and is
    "considered valid";
  - publish-side duplicates still arrive: retried publishes by the client give copies with
    different message IDs, and the service's own repeated publishes give copies with the same ID
    ("Things to know");
  - a seek to a timestamp or snapshot redelivers even with the option on (W6);
  - an acknowledgement sent with an expired acknowledgement ID fails rather than silently
    succeeding;
  - the subscription's default acknowledgement deadline becomes 60 seconds if none is given;
  - a client library used without the acknowledgement-with-response interface can get "silent"
    redeliveries when an acknowledgement fails.
- The page's own definition of the difference: a redelivery follows a negative acknowledgement or
  an expired deadline; a duplicate is a message re-sent after a successful acknowledgement or
  before the deadline expires. Only the second is prevented. (W5, "Redelivery versus duplicate")
  `[verified: read in source]` The idempotency notes recorded this (its S18); the limits list
  above is new.

**RabbitMQ (documentation source, branch `main`).**

- Consumer side: with manual acknowledgements, an unacknowledged delivery is requeued
  automatically when its channel or connection closes; consumers "must be prepared" for
  redeliveries. With automatic acknowledgement the message counts as delivered as soon as it is
  written to the socket, and the guide says this mode "should be considered unsafe". (W10)
  `[verified: read in source]`
- Publisher side: publisher confirms. For a persistent message routed to a durable queue the
  confirm is sent after the message is persisted to disk; for quorum queues, after a quorum of
  replicas has accepted it. A producer recovering from a connection failure "should" retransmit
  unconfirmed messages, which can duplicate, so consumers "will need to" deduplicate or be
  idempotent. (W10, "When Will Published Messages Be Confirmed"; W9, "Data Safety on the Publisher
  Side") `[verified: read in source]`
- The reliability guide's recommendation is idempotent consumers "rather than" explicit
  deduplication. (W9, "Data Safety on the Consumer Side") `[verified: read in source]`
- No exactly-once mode is described in either guide read. `[verified: read in source]` for the
  parts read; the guides were not read whole.

**Azure Service Bus.**

- Two receive modes. Receive-and-Delete: the message is settled when sent; if the transfer fails
  it is lost; the page calls it reasonable for data of low value or short life. Peek-Lock: the
  receiver settles explicitly; default lock duration 1 minute; an unsettled message is
  redelivered. (W11, first page) `[verified: read in source]`
- If the final `Complete` call fails, the application decides whether to keep its work and ignore
  the message on redelivery or discard the work and redo it. The page says the sender "can and
  should" set a unique message ID for this. (W11) `[verified: read in source]`
- Duplicate detection (standard and premium tiers, not basic): the queue remembers message IDs for
  a window, default 10 minutes, minimum 20 seconds, maximum 7 days, and drops a later send with
  the same ID while reporting success. Only the ID is compared. (W11, second page)
  `[verified: read in source]`

**Others read briefly.**

- Cloudflare Queues: at-least-once by default; "in rare occasions" more than once; the page
  recommends a unique ID used as a database primary key or as an idempotency key passed to a
  downstream API. (W25) `[verified: read in source]`
- NATS: core NATS is at-most-once and never replayed; JetStream adds persistence and
  at-least-once. (W28) `[verified: read in source]`
- Webhooks as a delivery channel: Stripe retries for up to three days in live mode and says
  endpoints "might occasionally" receive the same event more than once; GitHub does not retry
  automatically, and a redelivery carries the same delivery ID header as the original. (W27)
  `[verified: read in source]` So two well-known webhook senders sit on opposite sides: one
  at-least-once, one at-most-once unless the receiver asks. `[derived]`

### 2.5 What "exactly-once processing" inside one stream system covers, and where it stops

- **Kafka's definition.** For an application that consumes A and produces B = F(A), A is
  considered consumed if and only if B is successfully produced. (W17) Streams version: processing
  of an input record is complete if and only if state is updated and output records are produced.
  (W16) `[verified: read in source]`
- **Three ways a plain at-least-once pipeline breaks it**: duplicate writes from producer
  retries; reprocessing after a crash between writing B and marking A consumed; and "zombie"
  instances, where a replaced instance is still running and both write. (W17)
  `[verified: read in source]`
- **Where it stops, in Kafka's own words.** The design page: exactly-once for other destination
  systems "generally requires cooperation with such systems". (W1) The transactions article: if
  the processing has side effects on other storage systems, the transaction APIs "are not
  sufficient". (W17, closing section) `[verified: read in source]`
- **The offered way out for an external store** is to keep the consumer's offset in the same
  place as the output, so both update together or neither does; the page says this is simpler
  than a two-phase commit, which many output systems do not support. (W1)
  `[verified: read in source]`
- **Flink's version.** Checkpoints give exactly-once for state inside a Flink application. To
  extend it to a sink, the external system "must" support transactions that fit a two-phase
  commit tied to the checkpoint: writes between two checkpoints go in one transaction,
  pre-committed when the checkpoint starts and committed when it completes. After a successful
  pre-commit the commit must eventually succeed or data is lost. (W19)
  `[verified: read in source]`
- **The cost Flink names.** Output becomes visible only at commit, so the scheme "increases the
  latency in the visibility of the output data" (said of the file sink example). (W19)
  `[verified: read in source]`
- **Dataflow's version, and its plain statement about side effects.** Inside the pipeline a
  record is never dropped or duplicated; the mechanism between stages is retry until acknowledged
  plus a unique identifier per record checked against a stored catalogue. User code may run more
  than once on the same record, even at the same time on several workers; only one run's output
  is kept. Side effects outside the pipeline "might be executed more than once", and the author
  calls this "usually unavoidable" because there is no way to commit the pipeline's processing
  atomically with the external effect. (W20, "Side effects") `[verified: read in source]`
- **Exactly-once is about accuracy, not completeness.** Dataflow drops records that arrive later
  than the configured lateness limit; those are "explicitly dropped" while everything in time is
  processed once. (W20, "Accuracy vs. completeness") `[verified: read in source]` Windows and
  lateness belong to step 47.
- **Non-determinism is the hidden assumption.** Narkhede lists a lookup in an external database
  as making the processor non-deterministic across re-runs. (W16) Lax says Dataflow checkpoints
  each transform's output so that a retry replays the stored output and does not re-run the user
  code. (W20) `[verified: read in source]`
- **Plain reading for the page.** Inside one system that controls both the input position and the
  output, exactly-once means "the recorded output and the recorded position move together". The
  moment a step sends an e-mail, charges a card or calls another service, that step is
  at-least-once again and needs an idempotency key (step 48) or an outbox (step 34). `[derived]`
  from W1, W17, W19, W20.

### 2.6 What each level costs

- **The general shape.** Stronger guarantees need more acknowledgements and round trips, or state
  to remember what was delivered, which raises latency and lowers throughput. (W25)
  `[verified: read in source]`
- **At-most-once is the cheapest.** RabbitMQ: automatic acknowledgement gives the best possible
  delivery rate. (W10, "Prefetch and Throughput") Service Bus: Receive-and-Delete does not slow
  the receiver by waiting for settlement. (W11) `[verified: read in source]`
- **Waiting for a durable acknowledgement.** Kafka: waiting for the message to be committed "can
  take on the order of 10 ms". (W1) RabbitMQ: a confirm for a persistent message can take "a few
  hundred milliseconds" under constant load because the store writes to disk in batches; the
  guide strongly advises handling confirms asynchronously or in batches. (W10, "Ack Latency")
  `[verified: read in source]`
- **Awaiting each send one at a time multiplies round trips.** Service Bus's worked example: 10
  sends awaited in sequence, at 70 ms round trip plus 10 ms to store, take at least 8 seconds
  (the page's figure); started together they "might stay well under one second".
  (W11, "Settling send operations") `[verified: read in source]` By the page's own inputs ten
  sequential sends come to 0.8 seconds, not 8: see 4.2.
- **Transactions instead of confirms.** RabbitMQ: AMQP transactions around each publish decrease
  throughput "by a factor of 250"; confirms were introduced as the remedy. (W10, "Publisher
  Confirms") `[verified: read in source]` No conditions or version are given for the figure.
- **Kafka idempotence and transactions (vendor's own measurements, 2017, first release).**
  Idempotence: "negligible" effect on producer throughput. Transactions with 1 KB messages
  committed every 100 ms: producer throughput 3% below an at-least-once, in-order producer and
  20% below a producer with `acks=1` and five in-flight requests. Kafka Streams with exactly-once:
  15% to 30% lower throughput at a 100 ms commit interval (15% at 1 KB messages, 30% at 100
  bytes); none at a 30-second interval for messages of 1 KB or more. (W16, "The Good News")
  `[verified: read in source]`
- **The trade inside those numbers.** Transaction overhead does not depend on the number of
  messages, so larger transactions cost less per message; but a `read_committed` consumer does
  not see a message until its transaction commits, so a longer interval adds end-to-end delay.
  Smaller messages or shorter intervals degrade throughput more. The `read_committed` consumer
  itself shows no throughput loss. (W17) `[verified: read in source]`
- **A user's contrary measurement.** New Relic's author reports that in their testing Kafka
  0.11's transactional production took "up to 10 - 100 milliseconds per message", more latency
  than they could afford. (W24) `[verified: read in source]` No test set-up is given.
- **Pub/Sub exactly-once delivery.** "Significantly higher" publish-to-subscribe latency than
  regular subscriptions (no figure). Combined with ordering, client throughput is limited to "an
  order of thousands of messages per second". Extra regional quotas apply. (W5)
  `[verified: read in source]`
- **Broker-side deduplication.** Service Bus: enabling duplicate detection and the size of its
  window "directly impact" throughput, since every recorded ID must be matched; keep the window
  as small as possible for high-throughput entities. (W11) `[verified: read in source]`
- **Syncing to disk before acknowledging.** NATS's configuration documentation, as quoted in the
  Jepsen report, says forcing a sync after each message slows throughput "to a few hundred
  msg/s". (W22, 3.4; the NATS page itself was not opened) `[verified: read in source]` for the
  quotation as Jepsen gives it.
- **MQTT's levels in packets.** QoS 0 is one packet with no response. QoS 1 adds an
  acknowledgement packet. QoS 2 has the sender wait for a received packet, send a release packet
  and wait for a completion packet. (W26) `[verified: read in source]` That is 1, 2 and 4 packets
  per message. `[derived]`

### 2.7 Dead-letter queues and poison messages, as far as this decision needs

- **Why at-least-once needs an exit.** A message that fails every time is redelivered every time.
  SQS: a dead-letter queue captures such messages, "preventing them from repeatedly circulating".
  (W7, "Best practices") `[verified: read in source]`
- **Service Bus** moves a message to the dead-letter queue when its delivery count exceeds the
  maximum, default 10; this cannot be disabled, only set high. A lock lost through no fault of
  the consumer does not increment the count. (W11) `[verified: read in source]`
- **A side effect of closing a receiver early**: the settlement never reaches the service, the
  lock expires, the message is redelivered, and repeated redelivery sends a good message to the
  dead-letter queue. (W11, note in "PeekLock") `[verified: read in source]`
- **RabbitMQ**: a consumer can reject without requeue and the server "might be configured" to
  dead-letter the message. (W9, "Unprocessable Deliveries") Quorum queues count requeues towards
  a delivery limit. (W10) `[verified: read in source]`
- **Without one, the retry bound is a loss bound.** See the Lambda and EventBridge rows in 2.3.
- Defaults for redrive counts and how dead-letter queues work are in
  `research/queues-and-logs/` (S8, S16, and its N11, N20, N23) and are not repeated.

### 2.8 Independent test results

- **NATS JetStream 2.12.1 (Jepsen, December 2025; not paid for).** JetStream promises
  at-least-once: acknowledged messages should not be lost. Test: producers publish unique values
  to one stream with a target replication factor of five on three- or five-node clusters, under
  process pauses, crashes, partitions, packet loss, file corruption on a minority of nodes and
  simulated power failure; a message is lost if acknowledged and never read. Findings: no loss
  with simple partitions, pauses or crashes in 2.12.1; loss with file corruption on a minority of
  nodes (one run lost 679,153 acknowledged writes of 1,367,069); loss with simulated power
  failure, because by default data is flushed to disk every two minutes while acknowledgements
  are sent at once (one run lost 131,418 of 930,005, "roughly thirty seconds of writes"); and a
  single simulated OS crash combined with pauses or partitions caused loss and a lasting
  split-brain. Versions 2.10.20 to 2.10.22 could lose an entire stream on process crashes alone,
  fixed in 2.10.23. Status at publication: the lazy sync risk documented by NATS, the other
  issues unresolved. (W22) `[verified: read in source]`
- **The same report on Kafka.** It notes that Kafka also does not sync before acknowledging and
  relies on replication, which protects against a process crash but not power failure across
  replicas. (W22, 3.4) `[verified: read in source]`
- **Redpanda 21.10.1 to 21.11.2 (Jepsen, April 2022; Kafka-compatible).** Tested with the safest
  settings: replication 3, auto-commit off, `acks=all`, idempotence on, `read_committed`.
  Findings relevant here: with default settings the Java client reported idempotence enabled but
  the server needed a flag to support it, so any pause, crash or partition could duplicate
  writes; with idempotence explicitly on at both ends, version 21.10.1 still duplicated (one
  pause-only test: five duplicates in 2,922 attempts), fixed in 21.10.3 per the results table;
  in 21.11.2, partitions and membership changes lost or indefinitely delayed 9,988 of 11,225
  acknowledged messages in one run with the strongest settings, unresolved at publication.
  (W21, 3.1, 3.2, 3.6, table) `[verified: read in source]`
- **The duplicate window is narrow.** In every case observed the original request had to succeed
  and its acknowledgement fail to arrive in time, triggering the retry. (W21, 3.2)
  `[verified: read in source]`
- **Transactional IDs are easy to get wrong.** Jepsen quotes a Confluent passage saying each
  transactional ID must always consume the same input partitions, calls the passage misleading,
  and says the real requirement is that each input partition is consumed by at most one
  transactional ID. (W21, background) `[verified: read in source]`
- **Rebalances inside a transaction** caused consumers to go back to earlier positions; to avoid
  it users "must" provide a rebalance listener and abort the current transaction on reassignment.
  (W21, 3.10) `[verified: read in source]`
- **Bufstream 0.1.0 and Kafka's protocol (Jepsen, November 2024).** The report characterises
  write loss, aborted reads and torn transactions in Kafka's transaction protocol itself
  (KAFKA-17754), unresolved at publication. (W23, summary) `[verified: read in source]` Detail is
  in `research/ordering/talks-and-incidents.md` (I4).
- **Jepsen's standing caveat**, in both W21 and W22: the tests can show the presence of bugs, not
  their absence. `[verified: read in source]`

### 2.9 What the team itself must build (drawn together)

All `[derived]` from the sections named, for the writer to check against them.

- At-most-once: nothing, but accept and measure the loss. Fits data of low value or short life
  (W11's wording).
- At-least-once, the usual choice (W14, W25): on the producer, wait for the durable
  acknowledgement and retry until it comes or a deadline passes, then decide where an undeliverable
  message goes; on the consumer, acknowledge only after the work is done (W9: "should not
  acknowledge messages until it has done whatever it needs to do"); size the visibility timeout
  or lock to the work and extend it during long work (W7); make the receiver idempotent (step
  48); give a message that never succeeds an exit and watch that exit (2.7).
- A broker's deduplication window covers producer retries inside the window only (SQS FIFO 5
  minutes, Service Bus 10 minutes by default); it does not cover a consumer crash after the work.
- "Exactly-once" modes cover a stated scope: one Kafka cluster's topics; one Pub/Sub region and
  pull subscribers; one stream processor's state and transactional sinks. Outside that scope the
  team is back to at-least-once and idempotent effects (2.5).

---

## 3. Numbers

Only numbers read in a source this session. Each carries its conditions.

| # | Number | What it measures | Source, date, conditions |
|---|--------|------------------|--------------------------|
| N1 | `acks=all`; `enable.idempotence=true`; `retries` 2147483647; `delivery.timeout.ms` 120000 (2 minutes) | Kafka producer defaults | W2, version 4.4 docs. Defaults, not measurements. |
| N2 | `enable.auto.commit=true`; `auto.commit.interval.ms` 5000 (5 seconds); `isolation.level` `read_uncommitted` | Kafka consumer defaults | W3, version 4.4. |
| N3 | at most 5 | In-flight requests per connection allowed with idempotence | W2, `enable.idempotence`. |
| N4 | `transaction.timeout.ms` 60000 (1 minute); Streams with exactly-once: 10000 (10 seconds) and `commit.interval.ms` 100 ms | Kafka transaction timeout defaults | W2; W4. |
| N5 | 3 brokers; replication factor 3 with `min.insync.replicas` 2 | What transactions need by default, and what the Streams docs strongly recommend for exactly-once | W2 `transactional.id`; W4. A requirement and a recommendation. |
| N6 | "on the order of 10 ms" | Kafka producer waiting for a committed acknowledgement | W1. Stated in prose, no conditions. Also N22 of `research/queues-and-logs/`. |
| N7 | 3%; 20% | Kafka transactional producer throughput below (a) an at-least-once in-order producer, (b) an `acks=1` producer with five in-flight requests | W16, 2017. Vendor's own benchmark; 1 KB messages, transactions lasting 100 ms; first release (0.11). Not re-measured for current versions in anything read. |
| N8 | 15% to 30%; none | Kafka Streams exactly-once throughput loss at a 100 ms commit interval (15% at 1 KB, 30% at 100 bytes); at a 30-second interval for 1 KB or larger | W16, 2017, vendor's own. |
| N9 | "up to 10 - 100 milliseconds per message" | Added latency of Kafka 0.11 transactional production in one user's testing | W24. No set-up described. A user report, not a benchmark. |
| N10 | 30 seconds default; 12 hours maximum; "2 minutes" suggested starting point when unsure | SQS visibility timeout | W7. Service limits and advice. |
| N11 | 5 minutes | SQS FIFO deduplication interval | W7. |
| N12 | 10 minutes default; 20 seconds minimum; 7 days maximum | Service Bus duplicate detection window | W11, page updated 13 Oct 2026. |
| N13 | 1 minute; 10 | Service Bus default lock duration; default maximum delivery count | W11. |
| N14 | 70 ms + 10 ms per send; "at least 8 seconds" sequential; "well under one second" overlapped | Service Bus worked example, 10 sends | W11. Illustrative arithmetic by the vendor, not a measurement. The 8-second figure does not follow from the stated inputs (4.2). |
| N15 | 60 seconds; 600 seconds | Pub/Sub exactly-once: default acknowledgement deadline if none given; maximum lease extension | W5, page updated 10 Dec 2026. |
| N16 | "an order of thousands of messages per second" | Pub/Sub client throughput with ordering and exactly-once together | W5. Vendor statement, no test conditions. |
| N17 | "a factor of 250" | RabbitMQ throughput decrease with AMQP transactions per publish, against no transactions | W10. No version or conditions. Also N26 of `research/queues-and-logs/`. |
| N18 | "a few hundred milliseconds" | RabbitMQ confirm latency for persistent messages under constant load | W10. |
| N19 | 2 more attempts, after 1 and 2 minutes; up to 6 hours | Lambda asynchronous invocation: retries on function error; retry period for throttling and system errors | W8, third page. Defaults. |
| N20 | 24 hours and up to 185 times | EventBridge default retry policy | W8, fourth page. |
| N21 | up to three days; three times over a few hours | Stripe webhook retries in live mode; in a sandbox | W27. |
| N22 | 10 seconds | GitHub webhook: response time after which a delivery is recorded as failed | W27. |
| N23 | every two minutes | NATS JetStream default interval between flushes to disk | W22, 3.4, for version 2.12.1. |
| N24 | 131,418 of 930,005; 679,153 of 1,367,069 | Acknowledged messages lost in one NATS 2.12.1 test run with simulated power failure; in one run with file corruption on a minority of nodes | W22, 3.4 and 3.2. Five-replica stream; single runs chosen by the author as examples, not rates. |
| N25 | 5 of 2,922; 9,988 of 11,225 | Redpanda: duplicates in one pause-only run of 21.10.1 with idempotence on; acknowledged messages lost or indefinitely delayed in one run of 21.11.2 | W21, 3.2 and 3.6. Single example runs under injected faults. |
| N26 | "a few hundred msg/s" | NATS throughput with a forced sync after each message | NATS configuration docs as quoted in W22. Second-hand. |

### Derived arithmetic

- NATS power-failure run: 131,418 / 930,005 = 14.1% of acknowledged messages. File-corruption
  run: 679,153 / 1,367,069 = 49.7%. `[derived]` from N24. These describe single runs.
- Redpanda: 5 / 2,922 = 0.17% duplicated; 9,988 / 11,225 = 89.0% lost or delayed. `[derived]`
  from N25. Single runs.
- Service Bus example: 10 sends × (70 ms + 10 ms) = 0.8 seconds. `[derived]` from the inputs in
  N14; the page prints 8 seconds.
- MQTT packets per message: QoS 0, 1; QoS 1, 2; QoS 2, 4. `[derived]` from W26.
- Kafka auto-commit at defaults: positions are committed at most every 5 seconds, so after a hard
  stop the committed position and the work done can differ by up to about 5 seconds of messages.
  `[derived]` from N2; W24 says "a few seconds".

---

## 4. Disagreements and open questions

### 4.1 Disagreements between sources

1. **Is exactly-once "possible"?** Treat (W14) and Brooker (W15): not as delivery; fake it with
   idempotence. Narkhede (W16) and the Kafka docs (W1): yes, as processing within Kafka, given
   cooperation from the application. Pub/Sub (W5) and MQTT (W26) use "exactly-once delivery" for
   a property of one subscription or one hop. All agree side effects outside the system are not
   covered. The page should define which sense it means each time it uses the phrase.
2. **Does Kafka give at-least-once "by default"?** The Kafka docs say so (W1). Jepsen says this
   "appears untrue", pointing at `auto.offset.reset = latest` and at auto-commit (W23, 6.2).
3. **Can Kafka's auto-commit lose messages?** New Relic (W24) says yes: an auto-commit can cover
   messages pulled into memory and not yet processed. Jepsen first asserted the same, then
   withdrew the specific claim on 13 Nov 2024 after readers objected that the Java client commits
   the offsets of the poll before the most recent one; Jepsen adds that the vendor it worked with
   says some clients commit one and some the other, and that "more research is warranted" (W23,
   "Updates"). Kafka's own config entry says only that offsets are committed periodically in the
   background (W3). **For the page:** state the safe rule (turn auto-commit off and commit after
   the work, as T1 in the talks file and W21 do) and do not state as fact that the default loses
   data. New Relic's scenario involves messages buffered in memory beyond the poll loop, which
   may be the distinguishing condition. `[derived]`
4. **Transactional ID rule.** Confluent's article (as quoted in W21) and Jepsen's correction
   differ on what must be held constant. KIP-447 (W18) later changed the design. The page should
   not give a rule for choosing transactional IDs; point to the docs.
5. **Deduplicate or be idempotent?** RabbitMQ recommends idempotent consumers "rather than"
   explicit deduplication (W9). Service Bus and Stripe describe checking message or event IDs
   (W11, W27). Cloudflare describes both in one sentence (W25). Not a real conflict: step 48
   covers the choice.
6. **Sync before acknowledging.** Jepsen argues acknowledged-then-lost data under correlated
   power failure should be taken seriously and that NATS should sync by default (W22). NATS
   engineers, as the report relays, answered that most deployments put each node in a separate
   availability zone. Kafka makes the same choice as NATS (W22). The page can say an
   acknowledgement from a replicated broker may mean "in memory on several machines", not "on
   disk".

### 4.2 Not verified, or weak

- **The Service Bus "8 seconds"** (N14) does not match its own inputs. Do not repeat it; use the
  idea (sequential awaits multiply round trips) without the number.
- **The RabbitMQ "factor of 250"** (N17) has no conditions and is old. If used, say the vendor
  states it without conditions.
- **Kafka throughput figures** (N7, N8) are the vendor's, from 2017 and the first release. No
  independent or current measurement was found.
- **Pub/Sub exactly-once latency**: stated as "significantly higher" with no figure. No figure
  was found anywhere read.
- **W21's funding statement** was not re-read this session.
- **W26's editors** are from memory.
- **SQS FIFO consumer-side behaviour** ("a FIFO message whose visibility timeout expires is
  delivered again") is derived from two pages, not stated on the exactly-once page.
- **RabbitMQ `main` branch** may describe an unreleased version.
- **The "inbox table" pattern** (record the processed message ID in the same transaction as the
  effect) still has no primary source read under that name; see `research/idempotency/`.
- **How often duplicates happen in normal running**: no source gives a rate for a healthy system.
  SQS says "on rare occasions", Cloudflare "in rare occasions", Stripe "occasionally", Kinesis
  "usually low" for producer retries. None is a number.

### 4.3 What the fact checker should re-check first

1. Kafka defaults in N1 and N2 against the 4.4 config pages, and the three "must"s in W1's "Using
   Transactions".
2. The Pub/Sub limits list in 2.4 against W5, item by item.
3. The Jepsen figures N24 and N25 and which version each belongs to; that N24's power-failure
   figure is a simulated failure, and that the report says no loss was seen with simple
   partitions, pauses or crashes in 2.12.1.
4. The auto-commit disagreement (4.1, item 3): that the page does not assert loss as fact.
5. N7 and N8 and their conditions.
6. The Lambda and EventBridge wording "discards" and "is dropped", and the default retry numbers.

---

## 5. Further reading picks

1. **Tyler Treat, "You Cannot Have Exactly-Once Delivery"** (W14; the page says a 7 minute read).
   The shortest statement of why, with the acknowledge-before or acknowledge-after choice.
   https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/
2. **Marc Brooker, "Exactly-Once Delivery May Not Be What You Want"** (W15; short, about 900
   words by my count of the text). Separates delivery from processing with one worked story.
   https://brooker.co.za/blog/2014/11/15/exactly-once/
3. **Apache Kafka documentation, "Message Delivery Semantics" and "Using Transactions"** (W1; two
   sections of the design page). The vendor's own account, including where its exactly-once
   stops. https://kafka.apache.org/44/design/design/
4. **Google Cloud, "Exactly-once delivery"** (W5; one documentation page). Worth reading for its
   "Things to know" list: a model of a vendor stating a guarantee's limits.
   https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery
5. **Jepsen, "NATS 2.12.1"** (W22; a long report, the summary and section 3.4 are enough). What
   testing an at-least-once promise looks like and what "acknowledged" can hide.
   https://jepsen.io/analyses/nats-2.12.1
6. **Saltzer, Reed and Clark, "End-to-End Arguments in System Design"** (W12; about 10 pages).
   The two sections read here are half a page each and are the root of the whole argument.
   https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf

---

## 6. Could not source

- **Flink's and Debezium's own documentation** on delivery guarantees: both hosts refuse (X1; and
  `debezium.io` per earlier notes).
- **The older Jepsen tests of RabbitMQ and Kafka**: host refused earlier (X2).
- **Any current, independent throughput comparison** of at-most-once, at-least-once and
  transactional settings on one system: none found.
- **A measured duplicate rate for a healthy queue**: none found (4.2).
- **Azure Event Grid, Amazon SNS and Amazon MQ delivery pages**: not opened for lack of time; SNS's
  retry page was downloaded and not read, so nothing from it is used.
- **Books** (B1 to B3) and **Gray 1978** (B4): `model memory`, supporting no claim.

---

## Run log, revision 1 (2026-12-26)

PostgreSQL 16 (`postgres:16` container, `psql`). The page's SQL, extracted from the page, with
`handled` keyed on `(consumer, message_id)` and `depot` keyed on `name`, starting with no depot
row. Count and saved IDs after each case: first run 1, 1; repeat 1, 1; same ID under another
consumer name 2, 2; session terminated before commit, unchanged; two copies of one new ID at once
3, 3. The `calls` table (the `calling` record): a duplicate insert did nothing; the conditional
update from `refused` to `calling` changed one row, and a second attempt after that changed none
(with `attempts<3` in the predicate). No broker or text service.
