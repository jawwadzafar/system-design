# Research notes: "What does 'delivered' mean? Choosing delivery guarantees" (talks and incidents)

Step 40, slug `delivery-guarantees`, a decision page. Companion to `written-sources.md` (IDs W,
N). Date of access: 2026-12-26. No video was watched or listened to.

**Not repeated here.** Duplicate-send incidents already logged for step 33
(`research/idempotency/`: PostHog, LaunchNotes, Buttondown), the DVLA dead-letter retention loss
and Honeycomb (`research/queue-or-log/`), Slack and Cloudflare (`research/queues-and-logs/`),
GitHub's double billing (`research/cross-service-transactions/`, I1) and Cobot's double charge
(`research/payment-ledger/`).

**Headline.** No talk found is devoted to the choice between the three guarantees with a
transcript. Four talks by practitioners touch it in passages: two choose at-least-once, one
accepts loss on purpose, one leans on a broker's deduplication window. Three incident reports not
used by earlier steps show the three outcomes: duplicates from a failed "mark as done", deliberate
loss to escape a poison message, and delay plus downstream loss and duplicates despite an outbox.

---

## 1. Source access log

Pages were downloaded with a plain `curl` under its default client name and converted with `w3m`;
the text was read directly, not through a digest (except where a row says so). Robots files were
read for `www.infoq.com` (names one bot only, not ours), `incident.io`, `help.zoho.com`,
`www.pagerduty.com` (content signals all yes): none disallows the paths used.

| ID | Title | Speaker or author | Event / publisher, date | URL | Length | Access level | What was read |
|----|-------|-------------------|--------------------------|-----|--------|--------------|---------------|
| T1 | Building High-Fidelity Data Streams | Sid Anand | QCon London 2023; InfoQ page 18 Oct 2023 | https://www.infoq.com/presentations/high-fidelity-data-streams/ | 41:40 (player on page) | `partial read` | InfoQ transcript: the "Reliability" passage and the passage on rebalancing duplicates near the end, plus lines found by keyword (retries). Slides not seen. |
| T2 | How to Build a Reliable Kafka Data Processing Pipeline, Focusing on Contention, Uptime and Latency | Lily Mara (OneSignal) | QCon New York 2023; InfoQ page 2 Jan 2024 | https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/ | 49:33 | `partial read` | InfoQ transcript: from subpartition processing and the commit buffer through "Model Concession" and the start of the Postgres section. Also used by steps in `queues-and-logs` and `queue-or-log`. |
| T3 | From Zero to a Hundred Billion: Building Scalable Real-Time Event Processing at DoorDash | Allen Wang | QCon Plus November 2022; InfoQ page 9 Jun 2023 | https://www.infoq.com/presentations/doordash-event-system/ | 48:54 | `partial read` | InfoQ transcript: the passages on acceptable loss, the producing proxy, the Flink consumer example, and the Q&A on lossless publishing and dead-letter queues. |
| T4 | Delivering Millions of Notifications within Seconds During the Super Bowl | Zhen Zhou (Duolingo) | InfoQ Dev Summit Boston; InfoQ page 9 Jul 2024 | https://www.infoq.com/presentations/on-demand-notification-system/ | 47:49 | `partial read` | InfoQ transcript: the deduplication passage, the Super Bowl day outcome and the closing lessons. |
| I1 | TransMail - Duplicate notification emails | Zoho (community forum notice) | Page metadata gives 1 Jul 2020; the text states no date | https://help.zoho.com/portal/en/community/topic/transmail-duplicate-notification-emails | n/a | `full text read` (the notice; comments not read) | First-party. |
| I2 | Intermittent downtime from repeated crashes | Lawrence Jones (incident.io) | incident.io blog, 30 Nov 2022 | https://incident.io/blog/intermittent-downtime | n/a | `full text read` | First-party. |
| I3 | August 28 Kafka Outages: What Happened and How We're Improving | PagerDuty | PagerDuty Engineering, 4 Sep 2025, edited 5 Sep | https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/ | n/a | `partial read` | Summary, triggering event, Kafka impact, customer impact and table rows, service recovery, follow-ups. First-party. A tool digest was seen first; everything below was checked in the raw text. |

**Discarded or failed**

| Candidate | What happened |
|-----------|---------------|
| Duolingo, "How We Created a High-Scale Notification System" (InfoQ, QCon London 2024) | Downloaded; same system as T4. Not used. |
| Slide decks by Matthias J. Sax and others on Kafka exactly-once (SlideShare) | `could not access`: the host's robots file refuses AI clients by name. Not fetched. |
| Confluent videos and Kafka Summit session pages found by search | Title or listing only. Not opened, not recommended. |
| Akshat Vig and Khawaja Shams on DynamoDB Streams (InfoQ news write-up, QCon SF 2016) | Seen in a search digest only. No transcript found. Not used. |
| GitHub, "Revenge of the double billing" | Redirected; already logged at step 34. Not re-read. |
| Salesloft duplicate emails (July 2025) | Seen only as a second-hand mention in a search digest. Not opened, supports no claim. |
| Company post-mortem on a double charge caused by queue redelivery, or on loss from early acknowledgement | None found. Search hits were tutorials, personal anecdotes, constructed examples or bug reports. |

---

## 2. What each talk teaches

Tags: `[verified: read in source]`, `[derived]`.

**T1, Anand (Datazoom).**
- He builds reliability hop by hop: if each process-and-link is transactional, the chain is; by
  that he means at-least-once. `[verified: read in source]`
- The ingest node writes to Kafka, flushes and waits with `acks=all` before acknowledging its own
  caller. The sending node sets `enable.auto.commit` to false and acknowledges to Kafka only after a
  2xx from the external destination; on a problem it does not acknowledge. `[verified]` He says
  `acks=all` waits for "those brokers" (three); Kafka's wording is the in-sync replicas (W2, W3),
  so use the documentation's wording. `[derived]`
- Retries are tiered: local retries first, then a retry topic with longer delays; failures that can
  never succeed are not retried. `[verified]`
- Cooperative rebalancing with the sticky assignor produced heavy duplicate consumption during
  autoscaling; in one load test more than 100% on a node. He says a bug was filed and they were
  evaluating fixes. `[verified]` One team's test on one version; not a property of the assignor.

**T2, Mara (OneSignal).**
- Processing several messages of one partition at once breaks Kafka's single commit position:
  committing message 3 while 1 and 2 are still in progress means a crash never replays 1 and 2.
  Their fix is an in-memory commit buffer that commits only the contiguous finished run.
  `[verified]` This is a way to get at-most-once by accident. `[derived]`
- The model is at-least-once, so the same message will be read more than once. They wrote the Kafka
  offset into Postgres with the update and compare it, so an update is not applied twice.
  `[verified]`
- Her aside: exactly-once delivery is a large bucket you pour money into, and it does not work.
  `[verified]` An opinion, not a measurement.

**T3, Wang (DoorDash).**
- Loss is chosen for analytical events: under 0.1% is said to be acceptable. Their REST proxy
  answers the client once the record is in the producer buffer, without waiting for the broker;
  proxy-side retries (to another partition) keep loss under 0.001% (speaker's figure, no method
  given). `[verified]`
- In the Q&A he says this path is for analytical data only, and lossless publishing would need the
  client to get the broker's real acknowledgement. `[verified]` So one company can hold two
  guarantees for two kinds of data. `[derived]`
- A consumer loop that never commits an offset has no stated guarantee; where the commit goes
  decides it. He also calls a dead-letter queue essential to minimise loss. `[verified]`
- He says Flink's S3 file sink "guarantees ... exactly once delivery" at checkpoint completion.
  `[verified]` as said; it is a scoped sink guarantee (compare W19).

**T4, Zhou (Duolingo).**
- A campaign must go out once even if several marketers press send. They used an SQS FIFO queue's
  deduplication by message ID, with its 5 minute window, and note its throughput limit
  (300 requests a second as stated in the talk; check against current AWS docs before use).
  `[verified]`
- On the day two people pressed the button and one message went out. `[verified]`
- Limit for the page: this stops a duplicate send into the queue inside the window. It does not
  make delivery to the phone exactly once. `[derived]` (compare W7).

---

## 3. Real incidents

### I1. Zoho TransMail: sent, but could not be marked as sent

- **What happened.** For 1 hour 25 minutes (01:50 to 03:17 PDT) Zoho's transactional email service
  sent duplicate notification emails for several Zoho products. `[verified]`
- **Mechanism.** A memory problem in a dependent application meant the server could not record an
  email as processed after sending it, so it was retried until the record could be written.
  `[verified]` This is the window between effect and acknowledgement, held open. `[derived]`
- **Numbers.** About 100,000 duplicates reached recipients; about 1.6 million duplicates were put
  in the outbound SMTP queue; about 1.5 million were blocked. `[verified]` (Zoho's figures.)
- **Fix.** The fault was fixed and rolled out; queued duplicates were blocked, and some genuine
  emails were removed with them, so some users may have missed notifications. `[verified]` The
  cleanup of duplicates caused loss. `[derived]`
- **Gives the page.** A retry with no bound and no independent record of the send turns a small
  storage fault into a flood. The last clause is `[derived]`; Zoho states no design change.

### I2. incident.io, 18 November 2022: a message that crashes the process

- **What happened.** 13 minutes of downtime within 15:40 to 16:12 GMT. `[verified]`
- **Mechanism.** A welcome-message event made the handler panic for a small set of customers. The
  app recovered panics, but Google's Pub/Sub client runs the handler in new goroutines, so the
  panic was unhandled and killed the whole single-process app, web included. Redelivery made it
  repeat. `[verified]` (The "bad event" was their working guess during the incident; the handler
  and code path were confirmed afterwards.)
- **Recovery.** They purged subscriptions with unacknowledged messages, saying this is safe because
  they treat async events as best-effort: dropping them only degrades service. `[verified]`
- **Fix.** Recover panics inside the handler; split web and worker processes. `[verified]`
- **Gives the page.** At-least-once redelivers a poison message forever unless there is an exit,
  and whether purging is acceptable is a delivery-guarantee decision best made before the incident.
  `[derived]` The post does not mention dead-letter queues.

### I3. PagerDuty, 28 August 2025: the outbox held, other paths did not

- **What happened.** A new feature created a Kafka producer per API request (a library behaviour),
  peaking near 4.2 million extra producers an hour, 84 times normal; broker heap ran out and the
  cluster failed. Two incidents, ending 10:10 UTC. `[verified]`
- **Delivery outcomes.** Messages from user actions on incidents were held by the transactional
  outbox and published after recovery. Event APIs could not enqueue and some requests got 502.
  Under 1% of email events were not processed. Webhook deliveries were delayed, dropped or
  duplicated; chat messages were duplicated; no notifications were dropped completely.
  `[verified]`
- **Read with care.** The summary says no previously accepted events or data were lost, while the
  table reports unprocessed email events and dropped webhooks, and a later section mentions data
  loss needing backfill (ksqlDB streams). Quote the specific rows, not the summary line.
  `[derived]`
- **Fix.** The feature was rolled back; follow-ups cover Kafka monitoring, change guardrails and
  recovery. `[verified]`
- **Gives the page.** A guarantee is per path, not per company: an outbox protects the hand-off to
  the broker, and each consumer and outbound channel has its own behaviour. `[derived]`

---

## 4. Numbers

| Number | Meaning | Source and context | Check |
|--------|---------|--------------------|-------|
| 1 h 25 min; ~100,000; ~1.6 million; ~1.5 million | Duration; duplicates received; duplicates queued; blocked | I1, vendor's notice, undated in text | read in raw text |
| 13 minutes within 32 | Downtime | I2, 18 Nov 2022 | read in raw text |
| ~4.2 million per hour; 84x | Extra Kafka producers at peak | I3, 28 Aug 2025 | read in raw text |
| <1%; ~16% delayed; ~23% delayed 5 min or more | Email events not processed; email events delayed; notifications delayed | I3 impact table | read in raw text |
| <0.1%; <0.001% | Acceptable loss; achieved loss for analytical events | T3, talk transcript, about 2022, speaker's figures | read in transcript |
| >100% | Duplicate consumption on a node in one load test during rebalancing | T1, 2023 | read in transcript |
| 5 minutes; 300 per second | FIFO deduplication window; FIFO limit as stated | T4; window matches N11, limit not checked | re-check limit |

---

## 5. Watch or read next

None of the videos was watched; the recommendations rest on transcript passages.

**Beginner friendly**
1. Lily Mara, OneSignal talk (T2), 49:33. Shows with four messages how committing out of order
   loses work, then why duplicates are expected. https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/
2. Zoho's notice (I1), a few minutes' read. Plain account of how "sent but not marked" repeats.
   https://help.zoho.com/portal/en/community/topic/transmail-duplicate-notification-emails

**Senior**
3. Sid Anand (T1), 41:40. At-least-once built link by link, with retries and a rebalancing
   surprise. https://www.infoq.com/presentations/high-fidelity-data-streams/
4. Allen Wang (T3), 48:54. A deliberate, bounded-loss choice and where it must not be used.
   https://www.infoq.com/presentations/doordash-event-system/
5. incident.io's review (I2). Poison message, redelivery and purging.
   https://incident.io/blog/intermittent-downtime

---

## 6. Open items for the fact checker

- All talk claims rest on transcript passages, not whole transcripts; levels are `partial read`.
- T4: InfoQ's page date may be the publication date, not the event date; the event year was not
  captured.
- I1: the year rests only on page metadata (1 Jul 2020). Give it as that or omit it.
- I3: keep the tension between "no accepted data lost" and the dropped items visible.
- T1: do not repeat its description of `acks=all` as "all three brokers".
- Not found: a first-party report of a double payment from redelivery, or of loss from
  acknowledging before the work. The page should not imply that such a report was read.
