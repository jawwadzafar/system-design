# Talks and incidents: a notification service (case study, step 67)

Researched 2026-12-26. Nothing was watched or listened to. Pages were read as
raw text (curl, default client name, robots files checked).

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Pellegrino and Zhou, "How We Created a High-Scale Notification System at Duolingo", QCon London 2024, https://www.infoq.com/presentations/duolingo-high-scale-notification/ (page shows 49:01) | transcript read | Whole transcript including questions; slides not seen |
| T2 | "Real-Time & Personalized Notifications @Twitter", InfoQ, https://www.infoq.com/presentations/twitter-notifications/ | abstract only | Page gave only a short description |
| I1 | PagerDuty, "August 28 Kafka Outages", 4 September 2025, https://www.pagerduty.com/eng/august-28-kafka-outages-what-happened-and-how-were-improving/ | full text read | Whole post |
| I2 | Jones, "Intermittent downtime from repeated crashes", incident.io, 2022, https://incident.io/blog/intermittent-downtime | full text read | Whole post. Also cited on `delivery-guarantees` |
| I3 | Buttondown, "Duplicate sends", https://buttondown.com/blog/incident-0021 (year not stated in extracted text) | full text read | Whole post |
| I4 | Buttondown, "Email sending & other tasks delayed", 31 July 2026, https://buttondown.com/blog/incident-0033 | full text read | Whole post |
| I5 | GitHub availability report, September 2025, https://github.blog/news-insights/company-news/github-availability-report-september-2025/ | full text read | Email delay entry and the rest |
| - | Netflix Zuul Push talk | not reopened | Transport; used on `push-or-poll` |

## What each source teaches

- T1: to send one campaign to millions within seconds, Duolingo prepared the
  audience ahead, loaded it into worker memory, pre-scaled, batched users per
  queue message (500 iOS, 250 Android) to stay within queue limits, and
  deduplicated repeated button presses with a FIFO queue's 5 minute window.
  It load-tested with silent pushes and found thread, task and cluster
  capacity bottlenecks. Two people did press the button. The speakers said
  Apple and Google told them there was no specific limit on their burst.
  [verified: read in source]

## Real incidents

- I1: a logic error created a new Kafka producer per API request; broker memory
  filled and the cluster failed. About 23% of notifications were delayed by 5
  minutes or more, none dropped; some webhooks were duplicated or dropped. An
  outbox kept unpublished messages. Webhook alerts drowned the core alerts.
  [verified: read in source]
- I2: one bad message type crashed the whole app repeatedly because a library
  ran the handler outside the recover; they purged queues and split web from
  workers. [verified: read in source]
- I3: a bug in per-domain rate limiting sent five newsletters many times over;
  an alert on duplicate deliveries caught it; a flag turned the limiter off.
  [verified: read in source]
- I4: an outside API throttled workers, their retries stalled the queue, and
  alerting missed it because it ran on the same queue. [verified: read in source]
- I5: high volume caused contention on outbound mail servers and delayed email
  notifications on two days, peaking around 50 minutes. [verified: read in source]

Design lessons [derived]: isolate priorities and channels; alert on duplicate
and late deliveries from a path that does not use the queue being watched; make
a poisonous message go aside, not crash the worker.

## Numbers

| Number | Source | Context |
|---|---|---|
| 4 million notifications, target 5 s; 95% out in 3.9 s, 99% in 5.7 s | T1 | One campaign, 2024; time to send from their system, not to arrive on devices |
| 23% of notifications delayed 5 minutes or more; 209 minutes impact | I1 | PagerDuty, August 2025 |
| Email delays peaking about 50 minutes; about 130 minutes in total | I5 | GitHub, September 2025 |

## Watch or read next

Not watched.

- Beginner: Duolingo talk (49 minutes): a whole send path under a deadline.
- Beginner: Buttondown duplicate sends (3 minutes).
- Senior: PagerDuty August 2025 (15 minutes): backlog and alert noise.
- Senior: incident.io crashes (14 minutes): a poison message.

## Open items for the fact checker

- T1: what the 3.9 s and 5.7 s measure; the FIFO window is as the speaker described it.
- I3: the post's year. I5: the post's prose dates the two delay windows 23 and
  24 September though its heading names only the 24th.
- No first-party incident about ignoring opt-outs or preferences was found.
