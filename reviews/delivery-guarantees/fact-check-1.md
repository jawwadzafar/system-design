**Verdict: FAIL**

# Fact-check, round 1: delivery-guarantees

Checked 2026-12-26 against the sources, fetched again. 62 claims: 40 supported,
10 supported with a wording fix, 2 not supported, 1 could not verify, 9 own
inference that holds.

## Must fix (not supported)

1. **Claim 29, "A call that takes no ID".** "A crash anywhere after it leaves a
   `calling` row" is false. A crash after step 4 leaves `sent` or `refused`.
   Say: a crash after step 1 commits and before step 4 commits leaves
   `calling`; later, the row keeps the state it was marked with.
2. **Claim 52, "The retries run out".** "At least once became at most once" is
   wrong by the page's own definition (never try again). Lambda ran the event
   up to three times, then dropped it, so the work may have partly run more
   than once. Say: the at-least-once promise ended and the event is gone.

## Claims

S = supported, W = wording fix, N = not supported, U = could not verify, O = own
inference, holds.

| # | Claim (short) | Where | V | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | No repair needed: send once, never retry | Short answer, summary | O | Own rule, labelled; holds given Q1's definition of "no repair" | |
| 2 | Otherwise retry until confirmed, block repeats | Short answer | S | Kafka Design, delivery semantics; Kleppmann notes, retry plus deduplication | |
| 3 | Unguardable call: pick miss or double; do not plan on exactly-once | Short answer | O | Own rule; Treat supports the second half | |
| 4 | Acknowledgement stops resending | In plain words | S | Kafka Design | |
| 5 | Diagram and alt text: two orders, two outcomes | ack-order.svg | S | Kafka Design, orders 1 and 2; Treat | |
| 6 | At most once / at least once definitions; kept "while the broker keeps it and retries" | In plain words | S | Same | |
| 7 | No reply: lost message and lost reply look alike | In plain words | S | Kafka Design, publisher network error; Kleppmann, two generals | |
| 8 | At least once plus harmless repeats is what can be built | In plain words | S | Treat | |
| 9 | One consumer per effect | Three questions | O | Own rule, labelled | |
| 10 | Question diagram and alt text | three-questions.svg | S | Matches the text | |
| 11 | Live position: send without waiting, ack first, no retry | Q1 | O | Own reasoning | |
| 12 | Wang, DoorDash, 2022: chose to risk loss for analytics; not for other data | Q1 | W | InfoQ transcript: under 0.1% loss accepted; Q&A limits the async proxy to analytics. But the proxy **does retry** on the client's behalf, to keep loss under 0.001% | It sits under "do not retry" as if an example. Add that DoorDash did retry at its proxy, or say it is an example of accepting loss only |
| 13 | Three ways to make a repeat harmless | Q2 | S | Kafka Design (idempotent updates, offset with output); Stripe | |
| 14 | On-call alert against second payment | Q3 | O | Own example, labelled hypothetical | |
| 15 | Outbox, publish, wait, mark; crash republishes | Hops | S | Earlier step; logic holds | |
| 16 | A broker may number two copies differently | Hops | S | Pub/Sub page, publish-side duplicates | |
| 17 | Wait for copies on several machines | Hops | W | Kafka Design: `acks=all` waits only for the *current* in-sync set, which can be one machine; `min.insync.replicas` sets the floor | Add "and set the minimum number of copies" |
| 18 | Ack after the effect is saved; dead-letter queue | Hops | S | Kafka Design, order 2; earlier step | |
| 19 | SQL counts once; ID and count commit together | SQL | S | Read of the statement: one statement, one transaction. If the `depot` row is missing, the ID is saved and nothing is counted, and the message is then acknowledged | Optional: say the depot row must exist |
| 20 | "Acknowledge afterwards, whether it changed a row or not"; crash cases | SQL | S | Logic holds, subject to 19 | |
| 21 | Run on PostgreSQL 16: repeat, kill, two copies | SQL | U | The writer's own run; I did not re-run it. Labelled on the page as theirs | Keep |
| 22 | Step 1: insert `calling`, commit; duplicate only acks | No-ID call | S | Holds, including two concurrent copies under a unique key | |
| 23 | Steps 2 to 4 order | No-ID call | O | Holds | |
| 24 | Crash before step 1 commits brings message back | No-ID call | S | Not yet acknowledged | |
| 29 | Crash anywhere after it leaves `calling` | No-ID call | **N** | See must-fix 1 | |
| 25 | No reply leaves `calling`; no automatic recall | No-ID call | S | Follows from the steps. A client library that retries the HTTP call by itself would break it | Add: turn off the client's own retries |
| 26 | Job claims `refused` rows with a conditional update | No-ID call | S | Holds. A refusal that never succeeds is retried for ever | Cap it |
| 27 | Person reviews `calling` rows older than the call's limit | No-ID call | W | The row as described has no timestamp; a retried row would look old at once | Store when it became `calling`; allow a margin over the call limit; "checks with the service" assumes it can be asked |
| 28 | At most once for the call; hops before stay at least once | No-ID call | W | True of automatic calls; a resend by a person can still double | Say "automatically" |
| 30 | Cost table | What it costs | O | Labelled own reasoning | |
| 31 | Handled IDs must outlast longest redelivery, including replay; service forgets too | What it costs | S | SQS, Service Bus windows; own reasoning | |
| 32 | Exactly-once settings remove some repeats, at a speed price | What it costs | S | Kafka, Pub/Sub ("higher latency"), Confluent | |
| 33 | Kafka saves position every 5 seconds by default, 4.4 | Rough numbers | S | Consumer configs: `enable.auto.commit` true, interval 5000 ms | |
| 34 | 200 x 5 = 1,000 messages out of step | Rough numbers | S | Arithmetic; made-up rate is labelled | |
| 35 | Turn timer off, save after work | Rough numbers | O | Kafka Design, order 2 | |
| 36 | SQS FIFO: 5 minutes | Table | S | SQS exactly-once page | |
| 37 | Service Bus: 10 minutes default | Table | S | Duplicate detection page (Basic tier has no such feature) | Optional |
| 38 | Stripe retries up to 3 days | Table | S | Webhooks: up to three days, live mode | |
| 39 | Receiver needs at least 3 days; 432 times; 4,320 minutes | Rough numbers | W | Arithmetic right. Same Stripe page: manual resend works up to 15 days (Dashboard), 30 days (CLI) | Add the manual resend; the page's own rule (31) asks for it |
| 40 | First two catch sender repeats only | Rough numbers | S | Both act on sends | |
| 41 | Committed write can take about 10 ms | Rough numbers | S | Kafka Design | |
| 42 | Mara, 2023: commit past unfinished work loses 1 and 2 | How it fails | S | InfoQ transcript (their example numbers 0 to 3) | |
| 43 | SQS visibility 30 seconds; second consumer can get it; extend | How it fails | S | Visibility timeout page (extension capped at 12 hours) | |
| 44 | Zoho: could not mark sent, retried; 1 h 25; ~100,000; real mail removed | How it fails | S | Notice: duration, about 100 K duplicated to recipients, memory issue, some normal emails blocked | |
| 45 | Zoho page dated 2020 | How it fails | S | Page metadata, 1 July 2020 | |
| 46 | Zoho defence | How it fails | O | Labelled own reasoning (counted with 30) | |
| 47 | incident.io 2022: one event type crashed process, redelivered, 13 minutes, purge | How it fails | S | Post: 13 minutes over 32; purge safe as events are best-effort | |
| 48 | Lambda: two retries by default for async events | How it fails | W | Page: that is for **function errors**; throttles and system errors retry for up to 6 hours | Say "when your function returns an error" |
| 49 | Then discards unless a destination is configured | How it fails | S | Same page: dead-letter queue or on-failure destination | |
| 50 | NATS JetStream confirms at once, syncs every 2 minutes, by default | How it fails | S | Jepsen 3.4 | |
| 51 | Jepsen 2025: 131,418 of 930,005 "confirmed" messages lost on 2.12.1 after "a simulated power failure" | How it fails | W | 3.4 says "simulated power failures" (plural) and "messages"; it does not call 930,005 the confirmed count | "simulated power failures"; "of 930,005 messages, the lost ones already confirmed" |
| 52 | At least once became at most once | How it fails | **N** | See must-fix 2 | |
| 53 | Two generals; each ack moves the doubt | Going deeper | S | Kleppmann slides 22 to 24 | |
| 54 | Saltzer, Reed, Clark, 1981: want to know receiver acted | Going deeper | S | "Delivery guarantees" section | |
| 55 | Kafka transactions: output and position together; others need cooperation | Going deeper | S | Kafka Design (consumers need `read_committed`) | Optional: name it |
| 56 | Pub/Sub exactly-once: pull only, one region, publisher retries arrive as copies | Going deeper | S | Page: pull including StreamingPull; within a region; publish-side duplicates | |
| 57 | Stream processors: own state only; a text may go twice | Going deeper | S | Dataflow post, side effects | |
| 58 | Confluent 2017: 1 KB, 100 ms; 3% below at-least-once, 20% below one-machine ack | Going deeper | W | The at-least-once baseline was limited to **one request in flight**, in order; the other was at most once, unordered. It is Kafka's release, not Confluent's own product | "3% below an at-least-once producer sending one request at a time"; "measured Kafka's first transactional release" |
| 59 | Kafka says at least once by default | Going deeper | S | Kafka Design | |
| 60 | 2024 Jepsen disputes it; whether auto-commit loses depends on the client | Going deeper | W | Bufstream report 6.x: the dispute rests first on `auto.offset.reset = latest`. On auto-commit, its update withdraws the claim and says more research is needed; client differences are what Buf indicated | Name the reset setting; "may depend on the client and how it processes; Jepsen left it open" |
| 61 | `acks=1` "without also setting repeat protection on" switches it off silently | Going deeper | W | Producer configs: true if protection is **not** explicitly set. If it is set and conflicts, a `ConfigException` is thrown. The page implies setting it keeps protection with `acks=1` | "If you never set repeat protection yourself, `acks=1` switches it off without an error; if you did, the producer refuses to start. It needs `acks=all`." |
| 62 | Self-check answers 1 to 3 | Check yourself | S | Consistent with the steps | |

Ledger, reading-list and "not used" statements are covered below and are not
numbered.

## Ledger findings

- Access levels match the research log for the sources I compared; nothing rests
  on model memory or a secondary summary.
- "We watched no video" and transcript levels are honest.
- Kingsbury's Bufstream row is fine, but fix claim 60 so the page reflects the
  update at the top of that report.
- Flink documentation: the log shows a robots refusal. A Flink project blog was
  read and is not used; no problem.
- Reading times: Treat's "7 min read" is on the page. Others are labelled
  estimates.
- No copied text of note; no copied figures; vendor figures are labelled as
  vendor figures.

## Links

All external links returned 200 and show what the page says. The four internal
page links resolve to files.

## Not checked

- The PostgreSQL run (claim 21) and the `calling` insert and update tests: I am
  limited to downloading and reading.
- Videos and slides: not watched; transcripts only.
