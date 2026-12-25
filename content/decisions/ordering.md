---
title: "Does order matter, and how do you keep it?"
slug: ordering
type: decision
stage: decisions
learned:
  - "Say how much order a stream of events needs: none, within one entity, or across entities."
  - "Number an entity's events and write the consumer's check that drops a late or repeated one."
  - "Work out how many events a second one key can take, and spot a key that is too coarse."
summary: "Ask for the least order that keeps the result right: none if swapping events changes nothing; in one entity, number its events and apply only a higher number, in the same write, or only the next if events carry changes; across entities, one writer numbers all."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/ordering/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/ordering/comprehension-1.md
last_reviewed: 2026-12-25
---

# Does order matter, and how do you keep it?

## The short answer

**Ask for the least order that keeps the result right. Never trust
arrival order alone.** An **event** is a message that something happened.

Would the result change if two events swapped places?

- **No:** ask for no order.
- **Only within one entity** (usual): number its events where they are
  made. Apply an event only if its number is higher than the last
  applied, checked in the same write, not before; otherwise drop it. If
  events carry changes, not whole states: apply only the next number; hold
  later ones.
- **Across entities too:** one writer numbers every event; apply only the
  next number.

## Before you read

- [How do queues and logs work?](../blocks/queues-and-logs.md) The broker
  hands a message out again until a consumer acknowledges it. A log keeps
  order inside one partition.
- [Why can machines not agree on the time?](../blocks/time-and-order.md) A
  later timestamp does not prove a later event.
- [How do you make a retry safe?](idempotency.md) A **conditional write**
  changes a row only if a condition holds.

## In plain words

The parcel tracker records every scan of a parcel. After each scan it
sends an event through a broker: parcel 81 is out for delivery, then
delivered. A second program, the status service, is the consumer: it
takes the events and keeps the one line a customer sees.

The tracker sent them in order; nothing yet makes the status service
apply them so. Suppose two copies of it share the work, consumers A and
B. A takes the first event and stalls. B takes the second and finishes.
Then A finishes. The customer's line now reads "out for delivery" for a
delivered parcel.

![Parcel 81's two events leave the broker in order: number 3, out for delivery, then number 4, delivered. Consumer A takes number 3 and stalls. Consumer B takes number 4 and writes "delivered" first. Consumer A then writes "out for delivery" over it. The customer sees "out for delivery" for a delivered parcel.](../assets/ordering/finished-out-of-order.svg)

*Our own drawing.*

Order comes in three sizes, our simplification.

- **No order.** Events may be applied in any sequence.
- **Per-key order.** Events that share a key, here the parcel's id, are
  applied in the sequence they were made. Two parcels' events may mix.
- **Total order.** Every consumer sees all events in one sequence.

## When to choose what

### First: would swapping two events change the result?

If swapping two events leaves the consumer in the same state, it needs no
order. Counting scans per depot is like this: one and one more make two
either way.

Martin Kleppmann's University of Cambridge lecture notes give the rule:
updates that give the same result in either order let copies that see
them in different orders agree. Adding an item and removing it do not: our
example.

### Usually: only within one entity

An **entity** is one thing with an identity: a parcel, an account. Two
authors for Particular Software, which sells a messaging framework, wrote
in 2019 that where order matters it is "usually per order, per customer,
or per product, not across the whole system".

**The sender numbers.** The tracker keeps a number on each parcel's row.
The transaction that records a scan adds one, and the event carries the
new number. Chris Tacey-Green, head of engineering at the bank Investec,
described such numbering in a 2025 talk. He said this probably needs a
unique index on id and number, so two writers cannot clash.

**The consumer compares, in the same write.** The status service stores
each parcel's status and the number of the last event applied. The wrong
version reads that number, compares it in code, then writes: between the
read and the write another consumer can apply a newer event, and the
older one lands on top. Put the comparison inside the statement that
writes. Our own statements, for event 4, "delivered":

```sql
INSERT INTO parcel_status
  (parcel_id, status, version)
VALUES (81, 'none yet', 0);

UPDATE parcel_status
SET status = 'delivered', version = 4
WHERE parcel_id = 81 AND version < 4;
```

The first creates a new parcel's row. Run it outside any transaction: for a known parcel the primary key refuses it. Ignore that error. The second is the check. One row
changed: applied. None: late or repeated, so drop it. By
hand:

```text
First event: no row. Event 1, "collected"
  INSERT makes the row: none yet, 0
  UPDATE: 0 < 1. One row changed: applied
  Row is now: collected, 1
Newer event: row is at depot, 2. Event 4
  INSERT is refused: the row exists
  UPDATE: 2 < 4. One row changed: applied
  Row is now: delivered, 4
Older event: row is delivered, 4. Event 3
  INSERT is refused: the row exists
  UPDATE: 4 < 3 is false. No row: drop
  Row is still: delivered, 4
```

![A parcel's first event finds no row. The row is created at number 0, and event 1 is higher than 0, so it is applied. Later the status service stores "at depot", number 2, for parcel 81. If event 3 arrives and then event 4, both are higher than the stored number and both are applied. If event 4 arrives first it is applied, and event 3, arriving second, is not higher than 4 and is dropped. Both arrival orders end at "delivered", number 4.](../assets/ordering/number-check-both-orders.svg)

*Our own example and drawing.*

Elasticsearch, a search engine, documents such a check between its own
copies.

To **key delivery**, send each event with its entity's id as the message
key, so that a broker with per-key order hands out that entity's events in
the order it got them. Whole-state events do not need it, by our
reasoning: the check ends right in any arrival order.

### When the event is a change, not the whole new state

"One more failed attempt" is a change, not a whole status: every one must
be applied, once, in turn. This branch is our construction.

- **Key delivery by the entity's id,** so events mostly arrive in turn and
  few wait.
- **Apply only the next number.** Same two statements; for event 4, `version = 3`.
- **Hold a higher one in a table of your own, and acknowledge it.**
  Tacey-Green described a consumer that meets number 2 before number 1
  backing off to retry later. Keyed, that can stall: a broker that serves
  a key one message at a time sends nothing else of that key meanwhile.

```text
on event n for entity e:
  conditional write, version = n - 1
  one row changed: applied
  no row changed: read e's version
    n is not higher: drop
    n is higher: save the event
      in held, with the time
  acknowledge the message

every few seconds, for each held row:
  it is now the next number:
    apply it the same way, delete it
  it is not higher: delete it
  it is older than the limit:
    stop applying e's events, alert
```

Set the limit well above how late events normally run; suppose one
minute. Never skip a gap: the count would be wrong. Fetch the stopped
entity's state and number from the sender, then apply held events above
that number. Stripe, a payments company, likewise says consumers can fetch
what an early event depends on.

### Rarely: across entities

First look for a larger entity: our advice. Parcels competing for the
last space on a van need order per van, not across all vans.

If there is none, one writer numbers every event. On the tracker, our
sketch: one counter row that every scan's transaction raises by one, so
all scans take turns. Consumers apply only the next number and hold later
ones, as above: a skipped event concerns another entity, so nothing later
repeats it.

Kleppmann's notes describe such a leader handing messages on in sequence.
Keeping it alive through a failure needs
[step 20's consensus](../blocks/agreement.md); step 37 decides when.

### The decision in one picture

![Two questions in order. First: would the result change if two events swapped places? If no, ask for no order. If yes, second: does it change only if both events concern one entity? If no, it changes even across entities: one writer numbers every event, and consumers apply only the next number. If yes, number each entity's events where they are made; the consumer applies an event only if its number is higher than the last it applied, in the same write. Two more rules sit in that box. A late or repeated event is not higher: drop it. If the event is a change, not the whole new state, also key delivery by the entity's id, apply only the next number, and hold a higher one until the gap fills, up to a time limit.](../assets/ordering/how-much-order.svg)

*Our rule. No source states it whole.*

## What it costs

**No order** costs nothing at the broker. The consumer must give the same
result in any sequence, and still drop repeats.

**Order within one entity** costs:

- **A stored number for each entity**, and a conditional write for each
  event.
- **One key, one message at a time,** if you key delivery. SQS, a queue
  service from Amazon Web Services (AWS), keeps strict order inside one
  **message group**, one key's messages, in a FIFO (first in, first out)
  queue. Once a consumer has messages of a group, no more of it are handed
  out until those are deleted or their visibility timeout, the time they
  stay hidden, runs out.
- **A blocked key.** The page on ordering for Pub/Sub, Google's broker,
  warns that a key whose messages go unacknowledged can slow other keys. A
  **dead-letter topic**, a place for messages that keep failing, may not
  preserve order. So choose, by our reasoning: move a failing message
  aside if events carry whole states; let it block its key if they carry
  changes. That page, updated in December 2026, says keeping order makes
  publishing less available and delivery slower.
- **Waiting at the consumer.** Tacey-Green said one that waits for a gap
  is doing a queue's job itself, and scales worse.

**One writer** costs its capacity and its availability. Kleppmann's notes
call the leader a single point of failure.

## Rough numbers

**One key goes as fast as one consumer.** Pub/Sub pull allows one
outstanding batch per key (handed out, not yet acknowledged). Its page
says delivery for one key is limited by how fast the consumer processes.
The sum is ours. Suppose one event takes 20 ms to handle: 1 ÷ 0.02 = 50
events a second for one key, however many consumers.

- Key by depot, coarser than by parcel. Suppose a depot scans 120 parcels
  a second at peak: 120 − 50 = 70 events a second join a backlog.
  After ten minutes that is 70 × 600 = 42,000 events. Pub/Sub's page calls
  this a **hot key**. Its remedy and SQS's: more, finer keys.
- One sequence for everything is one key. Suppose 3,000 events a second:
  3,000 ÷ 50 = 60 times what it can take.

**Documented limits**, read on 25 December 2026, are quotas per queue or partition, not measurements. The 50 above is one key's ceiling inside it.

- SQS FIFO: 300 calls a second for each kind of request on each partition,
  its own split of a queue, or 3,000 messages a second in batches of ten.
  A high-throughput mode allows 2,400 to 70,000 calls a second, by region;
  AWS advises spreading load over message groups.
- SQS standard queues: "nearly unlimited", with no figure.

## How it fails

### The order is lost before the broker

Kafka's producer documentation, version 4.4: with the setting
`enable.idempotence` off, retries on and more than one request in flight,
a failed batch can be retried after a later batch succeeded, and land
behind it. With it on, the default, order is kept for up to five in
flight.

*Defence:* number events where they are made, not where they are sent.

### The order is lost after the broker

Microsoft's documentation for Azure Service Bus, a broker, says its
sequence numbers fix the order in which messages are queued and taken, not
the order in which work on them finishes.

*Defence:* the number check, in the same write.
[Step 35](distributed-locks.md) told, from a report by AWS, of a program
that checked once, before starting, that its plan was newer than the last
one applied, ran slowly, and wrote it over a newer one. The reading is
ours.

### The number does not match the order of commits

Oskar Dudycz, on the site event-driven.io in 2022, explains that a
database **sequence**, its built-in counter, hands out a number before the
transaction commits. So two transactions can commit in the opposite order
to their numbers. A reader that takes every row numbered
above the last one it saw skips the row that committed late. The relay of
[step 34](cross-service-transactions.md), which sends rows from a table to
the broker, can be such a reader.

By our reasoning this page's counter is not exposed. It is a column on
the parcel's own row, so a second scan of that parcel waits for the first
to commit, and a rollback takes its number back.

*Defence, ours:* have the relay pick rows by a "not yet sent" mark, not by
"numbered above the last I saw". A row that commits late is still
unmarked, so it is found. If it leaves after a higher number, the
consumer's check covers that.

### A timestamp stands in for the number

Cloudflare, a network company, described in 2020 its earlier store for
customers' settings, where a copy asked for changes since a timestamp. If
a lost change went unnoticed, it was never asked for again. The
replacement numbers every change, each one higher by one, from the one
data centre that takes all writes. A copy compares each number with the
last it applied, so it sees a missing change at once.

*Defence:* a counter from one writer, not a clock.

## Going deeper

**Whether a consumer may order by timestamp.** Wise, a payments company,
tells consumers of most of its event types to order them by when the
business event happened. Stripe says its events can arrive in another
order than they were made, and that its timestamp, in whole seconds,
should not be used to order them. Our reading: it turns on how fine the
timestamp is and who set it.

**A gap is not always a missing event.** For one event type Wise publishes
a sequence field, and warns that its numbers can skip with no event lost.
"Apply only the next number" needs numbers with no holes.

**Whether to want ordered delivery at all.** The Particular article argues
that consumers should expect any order, and ends by recommending its
vendor's feature. Facebook's 2015 paper on Wormhole, its system for
publishing database updates to other systems, lists in-order delivery
among its challenges. Our reading: the first is about commands between
services, the second about copying stored data.

**An order nobody carried.** Jepsen, a project that tests databases,
reported in November 2024 that Kafka's transaction protocol carries
nothing that puts one client's requests in order. With pauses and network
faults injected, a delayed commit message from an earlier transaction
arrived during a later one and committed part of it.
Seen in Bufstream and in Kafka, with the official Java client at
version 3.8.0. Bufstream is a Kafka-compatible broker. A test shows it can
happen, not how often. We did not check later releases.

## Check yourself

<details>
<summary>1. How much order do you ask for?</summary>

The least that keeps the result right. Swapping changes nothing: no order. Only within one entity: number its events;
apply only a higher number, in the same write, and drop a late or repeated
event. If events carry changes, apply only the next number and hold later
ones. Across entities too: one writer numbers every event; apply only the
next number.

</details>

<details>
<summary>2. A library sends "lent" and "returned" events for each book copy. A page shows whether a copy is in; a report counts loans. What order does each need?</summary>

The count: no order. The page: order within one entity, the copy. Number
each copy's events; apply only a higher number, in the same write.

</details>

<details>
<summary>3. A hotel board shows room 12 occupied after the guest left. One consumer retried "checked in" after another applied "checked out". What went wrong?</summary>

Order was lost after the broker; the board trusted arrival order.
Number each room's events; apply only a higher number, in the same write.
The late "checked in" is not
higher: drop it.

</details>

## Read or watch next

- **Google Cloud, "Order messages"** (about 10 minutes). A vendor on
  what per-key order costs. Read in part.
  [Read](https://docs.cloud.google.com/pubsub/docs/ordering)
- **Van der Stelt and Boike, "You don't need ordered delivery"** (about 8
  minutes). The case for taking any order. A vendor's blog. Read in full.
  [Read](https://particular.net/blog/you-dont-need-ordered-delivery)
- **Cloudflare, "Introducing Quicksilver"** (25 minutes by its own label).
  A timestamp failing, a counter replacing it. Read in part.
  [Read](https://blog.cloudflare.com/introducing-quicksilver-configuration-distribution-at-internet-scale/)

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources
were not seen, so nothing here rests on a figure. Documentation is as the
sites served it on 25 December 2026; vendor limits change.

| Source | Access | Used for |
|---|---|---|
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: the sections on delivery order in broadcast, on the two ways to a total order, on timestamps and concurrent writes, and on the downsides of state machine replication | The levels of delivery order, weaker to stronger, which our three sizes simplify; updates that give the same result in either order letting copies agree; a leader handing messages on in sequence; the leader as a single point of failure |
| Dennis van der Stelt and David Boike, Particular Software, [You don't need ordered delivery](https://particular.net/blog/you-dont-need-ordered-delivery), 2019 | full text read | The quotation on order being per order, customer or product; the argument that consumers should accept any order; that the article ends by recommending its vendor's feature |
| Amazon Web Services, SQS Developer Guide, [FIFO queue delivery logic](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-understanding-logic.html), undated | full text read | Strict order inside one message group of a FIFO queue; no more of a group handed out until received messages are deleted or their visibility timeout expires |
| Amazon Web Services, SQS Developer Guide, [High throughput for FIFO queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/high-throughput-fifo.html), undated | partial read: from the use cases through partitions and optimising partition use | AWS's advice to spread load across message groups for the higher quota; more, finer keys as the remedy; a partition as SQS's own split of a queue |
| Amazon Web Services, SQS Developer Guide, [Amazon SQS message quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html), undated | partial read: the rows on message group id and message throughput | 300 calls a second for each action on each partition, and 3,000 messages a second in batches of ten; 2,400 to 70,000 calls a second by region; "nearly unlimited" for standard queues |
| Google, Cloud Pub/Sub documentation, [Order messages](https://docs.cloud.google.com/pubsub/docs/ordering), updated 10 December 2026 | partial read: the prose from the introduction through enabling ordering; console steps and code samples not read | One outstanding batch for each ordering key, for pull; a key with unacknowledged messages slowing other keys; a dead-letter topic that may not preserve order; publishing less available and delivery slower with order kept; delivery for one key limited by the consumer's speed; the hot key and finer keys |
| Apache Kafka documentation, [Producer Configs](https://kafka.apache.org/44/configuration/producer-configs/), version 4.4 | partial read: three entries, on retries, idempotence and requests in flight | A retried batch landing behind a later one with idempotence off; order kept for up to five requests in flight with it on, the default |
| Microsoft, Azure Service Bus documentation, [Message sessions](https://learn.microsoft.com/en-us/azure/service-bus-messaging/message-sessions), updated 30 October 2026 | partial read: the first-in, first-out pattern, session locks, the note on dead-lettered messages, and sequencing against sessions | Sequence numbers fixing queuing and taking order, not the order work finishes |
| Elastic, Elasticsearch reference, [Optimistic concurrency control](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/optimistic-concurrency-control), undated | partial read: the opening three paragraphs and the one that introduces the sequence-number parameters | A version check between its own copies of data, so a stale copy cannot win over a fresh one |
| Chris Tacey-Green, [Event-Driven Patterns for Cloud-Native Banking](https://www.infoq.com/presentations/patterns-payment-system/), InfoQ Dev Summit Munich 2025, published 2026 | partial read of the official transcript: the passage on event ordering to the summary, and the first question and answer. Not watched | Numbering each event of one entity; the advice that this probably needs a unique index on id and number; the consumer that backs off when an earlier number is missing; such a consumer doing a queue's job and scaling worse |
| Oskar Dudycz, [How Postgres sequences issues can impact your messaging guarantees](https://event-driven.io/en/ordering_in_postgres_outbox/), 2022 | partial read: from the start to the beginning of the first remedy; its pictures not seen | A sequence number handed out before the transaction commits; transactions committing in the opposite order to their numbers; a reader skipping the row that committed late |
| Geoffrey Plouviez, Cloudflare, [Introducing Quicksilver](https://blog.cloudflare.com/introducing-quicksilver-configuration-distribution-at-internet-scale/), 2020 | partial read: the old replication protocol, the paragraphs on replay and drift, the sequence number, the production volumes; the storage-engine comparison and charts not read | A copy asking for changes since a timestamp; a lost change that went unnoticed never being asked for again; the counter rising by one from the one data centre that takes all writes; a missing change seen at once |
| Amazon Web Services, [Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/101925/), 2025 | partial read: the two paragraphs on the race between workers applying plans | The check made once before starting, the slow run, and the older plan written over a newer one, as step 35 tells it |
| Wise, [Event ordering](https://docs.wise.com/guides/developer/webhooks/event-ordering), undated | partial read: from the top through timestamp precision | Ordering most event types by the time the business event happened; the sequence field on one event type, whose numbers can skip with no event lost |
| Stripe, [Receive Stripe events in your webhook endpoint](https://docs.stripe.com/webhooks), undated | partial read: the section on event ordering | Events that can arrive in another order than they were made; a whole-second timestamp not to be used for ordering; that a consumer can fetch what an early event depends on |
| Sharma and others, Facebook, [Wormhole: Reliable Pub-Sub to Support Geo-replicated Internet Services](https://www.usenix.org/system/files/conference/nsdi15/nsdi15-paper-sharma.pdf), NSDI 2015 | partial read: the abstract, the challenges in the introduction, two paragraphs of section 3 | In-order delivery among its challenges |
| Kyle Kingsbury, Jepsen, [Bufstream 0.1.0](https://jepsen.io/analyses/bufstream-0.1.0), 2024 | partial read: the summary, the passage on a torn transaction, the discussion of the Kafka transaction protocol | Nothing in the protocol ordering one client's requests; the delayed commit that committed part of a later transaction, traced in Bufstream, a Kafka-compatible broker, and seen in Kafka too; Kafka's Java client at version 3.8.0; the injected pauses and faults |

**Our own reasoning, not taken from a source:**

- The rule as a whole: ask for the least order that keeps the result
  right, and never trust arrival order alone; the swap question; the two
  questions in the picture. Each branch draws on the sources named beside
  it.
- The three sizes of order as a simplification. Kleppmann's notes rank
  different levels.
- Adding an item and removing it as a pair whose order matters. The notes
  use that pair for a different point.
- Putting the comparison in the same write, and the wrong version that
  reads, compares in code and then writes. The higher-wins check rests on
  Elasticsearch's page and on our reasoning; the need to make it in the
  same write is our reading of the AWS report, as in step 35.
- The two SQL statements, the row created at number 0, the primary key
  refusing the insert for a known parcel, and the three cases worked by
  hand.
- That whole-state events need no keyed delivery, and what "key delivery"
  means as an instruction.
- The whole branch for change events: treating them differently from
  whole-state events, keying their delivery, the condition on the number
  just before, the table of held events, acknowledging a held event so
  that a keyed broker does not stall, the job that runs every few
  seconds, the time limit and its one-minute example, and never skipping
  a gap. Tacey-Green describes the consumer that waits and retries;
  Stripe's page says a consumer can fetch. The rest is ours.
- "Number events where they are made, not where they are sent", and
  adding one to a number on the parcel's row in the scan's transaction.
- Looking for a larger entity before asking for a total order; the one
  counter row as the single writer on the tracker; and why order across
  entities needs the next number exactly.
- Choosing between a blocked key and a broken order by what the events
  carry, from the Pub/Sub page's two warnings; and that a consumer under
  no order must still drop repeats.
- That step 34's relay can be a reader of the kind Dudycz describes; that
  this page's per-parcel counter is not exposed, because a second scan of
  one parcel waits for the first to commit; and the defence of a "not yet
  sent" mark on each row.
- "A counter from one writer, not a clock" as general advice from
  Cloudflare's account; and reading a consumer that finishes late as
  order lost after the broker.
- The 20 ms to handle an event, the 120 and 3,000 events a second and
  every figure worked from them; that the 50 a second is one key's
  ceiling inside a queue's quota. That delivery for one key is limited by
  the consumer's speed is the Pub/Sub page's; the heading and the sum are
  ours.
- The readings marked "our reading" under "Going deeper".
- The parcel 81 example, the three drawings, and the library and hotel
  scenarios in "Check yourself".

**Left out because we could not verify it:** any measurement of ordered
against unordered delivery on one system; any first-hand report of a
broker reordering messages in production with stated customer harm; the
often-quoted figure for one thread at the LMAX exchange, which we have
only at second hand; whether changing a Kafka topic's partition count
breaks per-key order, which we could not source; whether current Kafka
releases close the gap Jepsen reported. Several well-known sources could
not be read, because their sites refuse automated readers, and one book
was not opened. Nothing here rests on them. The research notes for this
page are kept in the project repository.
