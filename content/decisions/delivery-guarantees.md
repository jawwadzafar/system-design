---
title: "What does “delivered” mean? Choosing delivery guarantees"
slug: delivery-guarantees
type: decision
stage: decisions
learned:
  - "Choose at most once or at least once from what a lost or repeated message would do."
  - "Say what each crash between receiving, working and acknowledging loses or repeats."
  - "Guard an outside call that accepts no unique ID, and say which error you accepted."
summary: "If losing a message needs no repair, send it once. Otherwise deliver at least once and make repeats harmless where the work is done; where you cannot, choose which error you can live with."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/delivery-guarantees/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/delivery-guarantees/comprehension-1.md
last_reviewed: 2026-12-26
---

# What does “delivered” mean? Choosing delivery guarantees

## The short answer

**Choose by what a loss and a repeat would do.** If a lost message needs no
repair, send it **at most once**: never try again.

Otherwise deliver **at least once**: try again until it is confirmed, and
make repeats harmless where the work is done.

If that work cannot be made safe to repeat, such as a call to an outside
service that accepts no unique ID, choose which you can better live with: a
missed call or a double one. Do not plan on **exactly-once** delivery.

## Before you read

- [How do queues and logs work?](../blocks/queues-and-logs.md) A consumer
  acknowledges a message to say it is finished with it.
- [How do you make a retry safe?](idempotency.md) Repeats need a unique ID.
- [One action, two services](cross-service-transactions.md): an **outbox**
  saves a message with the change that caused it.

## In plain words

In the parcel tracker, a "parcel delivered" message goes through a
**broker**, the server that holds messages, to a **consumer**, the program
that acts on them. The consumer texts the customer.

The consumer has two things to do: the work, and the **acknowledgement**, the
note that tells the broker not to send the message again. A crash can fall
between them, so their order decides what you get.

![Two orders of the same two steps. Acknowledge first, then work: a crash between them means the work is never done, so the message is lost. Work first, then acknowledge: a crash between them means the message comes again, so the work may be done twice.](../assets/delivery-guarantees/ack-order.svg)

*Our own drawing.*

Acknowledge first and you have **at most once**: a message may be lost and is
not sent again. Work first and you have **at least once**: it is not dropped
while the broker keeps it and retries, but the work may run twice.

**Exactly once** would mean neither. The sender cannot get that by trying
harder: when no reply comes, it cannot tell a lost message from a lost
reply. What you can build is at-least-once delivery whose repeats change
nothing.

## When to choose what

### Ask three questions, for each effect

An **effect** is one thing done because of the message: a row changed, a text
sent. Give each effect its own copy of the messages (its own queue, or on a
log its own consumer group, a set of consumers that saves its own place), with its
own consumer. Two consumers on one queue
share the messages between them instead.

![Question 1: does a lost message need no repair? If yes, send it at most once. If no, question 2: can a repeat of this effect be made harmless? If yes, deliver at least once and block the repeat. If no, question 3: is a double better than a miss? If yes, deliver at least once and accept doubles. If no, record the attempt and then call at most once.](../assets/delivery-guarantees/three-questions.svg)

*Our own rule.*

**1. Does a lost one need no repair?** Nothing depends on it: a live position
that the next reading replaces. Acknowledge before the work and do not retry.
If no effect of the message needs repair, send without waiting too, with your
library's retries off. Count the losses, say by numbering messages. Allen Wang
of DoorDash, a delivery company, described in 2022 accepting a small loss of
analytics events, in a mode built only for them.
Their sending proxy still retried.

**2. Can a repeat be made harmless?** Yes, if any one of these holds:

- The effect sets an end result, such as "status is delivered". If an older
  message can arrive late, also [check its number](ordering.md).
- The effect is in your database, which can record the message's ID in the
  same transaction.
- The service you call accepts a unique ID and ignores a second call with it.

**3. If not, which error can you live with?** A second alert to an engineer
on call costs little, so retry. A second payment may cost more than a missed
one, so do not retry blindly.

### At least once, hop by hop

A message makes several **hops**, and any one can drop it.

- **Sender.** Save the message in an outbox, with its ID, in the same
  transaction as the change. Publish, wait for the broker's confirmation,
  then mark it sent. A crash before the mark publishes it again, so use your
  ID: a broker may number the two copies differently.
- **Broker.** Have the confirmation wait for copies on several machines, and
  set the minimum number of copies. Keep messages, dead letters included, for longer than a consumer may be down or a person may take to look.
- **Consumer.** Acknowledge only after the effect is saved.
- **Retries that never succeed.** Move the message to a **dead-letter
  queue**, a holding place that a person watches.

### A repeat your database can block

This counts delivered parcels, in PostgreSQL. The **primary key** of
`handled`, which refuses a second equal value, is the pair
`(consumer, message_id)`, so two effects of one message do not block each
other. `depot` is keyed by `name`.

```sql
WITH new AS (
  INSERT INTO handled
    (consumer, message_id)
  VALUES ('depot-count', 'm-17')
  ON CONFLICT DO NOTHING RETURNING 1
)
INSERT INTO depot AS d (name, delivered)
SELECT 'north', 1 FROM new
ON CONFLICT (name)
DO UPDATE SET delivered = d.delivered + 1;
```

One statement saves the ID and the count together or not at all, creating the
depot's row if needed. Acknowledge after it commits, even if nothing changed.
A crash before the commit leaves nothing; after it, the returning message
changes nothing. Give `handled` a saved-at time, so old IDs can be removed.

On PostgreSQL 16 a repeat did not count, a second consumer name did, a session
killed before committing left nothing, and of two copies at once one counted.

### A call that takes no ID

Suppose the text service accepts no ID and a double text is worse than a
missed one. First save a row keyed by consumer name and message ID, holding
the text, the state `calling`, when it entered that state and the attempts so
far. From then on the row, not the message, owns the work:

1. Insert the row and commit. If the key is already there, only acknowledge.
2. Acknowledge the message.
3. Call the service, with your client library's automatic retries off.
4. On success, mark the row `sent`. On a clear refusal, a reply saying nothing
   was sent, mark it `refused`.

A crash before step 1 commits brings the message back. A crash after it and
before step 4 commits leaves `calling`, as does no reply or an unclear error.
Nobody calls again automatically.

A scheduled job may retry `refused` rows a limited number of times, first
setting `calling` and a new time with an update that requires `refused`, so
only one worker takes each. A person reviews rows left `calling` well past the
call's time limit and asks the service before resending. If it cannot say,
leave a miss.

This is at most once for automatic calls, with every unknown written down. The
hops before it stay at least once.

## What it costs

| Choice | What can go wrong | What you pay |
|---|---|---|
| At most once | Loss | A count of what went missing |
| At least once, repeats blocked | Delay | Confirmations, retries, an ID and its record, a dead-letter queue |
| At least once, doubles accepted | Doubles | Confirmations, retries, a dead-letter queue |
| Record, then call once | Missed calls | A commit per message and someone to clear unknowns |

These hold only if you build every hop as above.

The record of handled IDs grows with every message. It has to outlast the
longest possible redelivery, including a person replaying the dead-letter
queue weeks later. The same limit applies to a service that accepts your ID:
it remembers for a while, not for ever. Check how long before you rely on it.

A product's **exactly-once** setting is not a fifth choice. It removes some
repeats inside a stated boundary, at a price in speed; "Going deeper" says
where the boundaries lie.

## Rough numbers

**How often you save your place.** Some consumers record their position in a
stream of messages on a timer. Kafka, a message broker, does so by default
every 5 seconds (version 4.4 documentation). Suppose 200 messages a second:
5 × 200 = 1,000 messages sit between two saves, and after a crash about that
many may be read again, or be marked done without being done. Where a loss matters, turn
the timer off and save after the work.

**How long duplicate checks remember.** These are documented settings, read
in December 2026.

| Product | What it remembers, or retries | How long |
|---|---|---|
| Amazon SQS first-in-first-out queue | Repeated sends | 5 minutes |
| Azure Service Bus duplicate detection | Repeated sends | 10 minutes by default |
| Stripe webhooks (calls to your server) | It retries for | Up to 3 days, in live mode |

The first two catch a sender's repeat, not a consumer that crashed after its
work. Stripe also lets a person resend by hand, for up to 15 days from its
Dashboard and 30 days from its command line. If anyone may do that, remember
IDs for at least 30 days.

**What waiting costs.** Kafka's documentation says waiting for a committed
write can take "on the order of 10 ms". We found no trustworthy rate of
duplicates in a healthy system.

## How it fails

### Acknowledged before the work was done

Lily Mara of OneSignal, a messaging company, showed the trap in a 2023 talk.
In a Kafka partition you save one position. Work on messages 1, 2 and 3 at
once, save "past 3" when 3 finishes first, then crash: 1 and 2 are never
read again.

*Defence:* save the position only past an unbroken run of finished messages.

### The work outlasts the lock

A queue hides a message while you work on it, for a limited time: 30 seconds
by default in SQS. Run longer and a second consumer gets it while you are
still going.

*Defence:* set the time above your slowest job, extend it during long work,
and keep the repeat check even so.

### Done, but not marked done

Zoho, a software company, reported (the page is dated 2020) that its email
service could send but could not record that it had, so it retried. In 1 hour
25 minutes about 100,000 duplicate emails reached people. Blocking the queued
copies also removed some real emails.

*Defence:* limit retries. Record the attempt before sending, and do not send
if that fails.

### One message that always crashes

incident.io, which makes incident software, reported a 2022 case: one kind of
event crashed the whole process, returned, and crashed it again, giving 13
minutes of downtime. The team purged the waiting messages, which it could do
because it treated them as droppable.

*Defence:* catch the failure inside the handler, cap the attempts, and decide
in advance what may be thrown away.

### The retries run out

AWS Lambda, which runs your code on demand, retries a failed event sent to it
asynchronously twice by default when your function returns an error, then
discards it unless you configured somewhere to put it. The at-least-once
promise ended and the event is gone.

*Defence:* a dead-letter queue with an alarm on it.

### The confirmation meant less than you thought

NATS JetStream, a message broker, by default confirms at once and writes to
disk every two minutes. Jepsen, an independent testing project, reported in
2025 that in one run with simulated power failures, version 2.12.1 lost
131,418 of 930,005 messages, and the lost ones had been confirmed.

*Defence:* read what a confirmation waits for, on the version you run.

## Going deeper

For readers with more experience.

**Why exactly-once delivery is out of reach.** Two parties whose messages can
be lost cannot become certain of each other's state: each acknowledgement
moves the doubt to the other side. This is the **two generals problem**.
Saltzer, Reed and Clark added in 1981 that knowing a message arrived is not
enough anyway: you want to know the receiver acted.

**Where "exactly once" is real.** Kafka's transactions save the output
messages and the consumer's position together, for work that reads from Kafka
and writes to Kafka. Its documentation says other destinations generally need
their cooperation. Google Cloud Pub/Sub's exactly-once delivery covers pull
subscribers within one region, and a publisher's own retries still arrive as
separate copies. Stream processors make similar promises about their own
state; a text sent from inside one may still go twice.

**The price inside the boundary.** Confluent, a company that sells Kafka,
measured Kafka's first transactional release in 2017: with 1 KB messages
committed every 100 milliseconds, throughput was 3% below an at-least-once
producer sending one request at a time, and 20% below one waiting for a single
machine with no ordering. These are a vendor's old figures.

**Defaults are not one promise.** Kafka's documentation says it gives at
least once by default. A 2024 Jepsen report disputes that, first because a
consumer with no saved position starts at the newest message by default
(`auto.offset.reset=latest`). Whether the automatic position save can lose
messages may depend on the client and how it processes; Jepsen left that open.
Set both yourself. One more trap: if you never set a Kafka producer's repeat
protection yourself, asking it to wait for only one machine (`acks=1`)
switches that protection off without an error; if you turned it on, the producer
refuses to start. It needs `acks=all`.

## Check yourself

<details>
<summary>1. When may you send a message without waiting and never retry it?</summary>

When no effect of it needs repair if lost: nothing depends on it. Count the
losses all the same.

</details>

<details>
<summary>2. A consumer adds loyalty points, stored in your own database, for each order message. What do you choose, and what do you build?</summary>

At least once, because lost points need repair. Record the message ID in the
same transaction that adds the points, under a key that includes this
consumer's name, and acknowledge after it commits.

</details>

<details>
<summary>3. A consumer records a <code>calling</code> row, calls a service that takes no ID, and crashes. Its acknowledgement was lost, so the message returns. What happens?</summary>

The insert finds the key, so the consumer only acknowledges. It does not call.
The row stays `calling`, and a person later asks the service whether the
call arrived.

</details>

## Read or watch next

- **Tyler Treat, "You Cannot Have Exactly-Once Delivery"** (7 minutes, by the
  page). The shortest statement of why.
  [Read](https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/)
- **Marc Brooker, "Exactly-Once Delivery May Not Be What You Want"** (about 5
  minutes). Delivery against processing.
  [Read](https://brooker.co.za/blog/2014/11/15/exactly-once/)
- **Apache Kafka, "Message Delivery Semantics" and "Using Transactions"**
  (about 15 minutes). Where one product's promise stops.
  [Read](https://kafka.apache.org/44/design/design/)
- **incident.io, "Intermittent downtime from repeated crashes"** (about 10
  minutes). A redelivered message in production.
  [Read](https://incident.io/blog/intermittent-downtime)

Unless marked, reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video; for talks we read the published transcripts.

| Source | Access | Used for |
|---|---|---|
| Apache Kafka, [Design](https://kafka.apache.org/44/design/design/), version 4.4 | partial read: delivery semantics and transactions | The two orders; lost message or lost reply; about 10 ms; position saved with output; other destinations; default claim |
| Apache Kafka, [Producer configs](https://kafka.apache.org/44/configuration/producer-configs/), 4.4 | partial read: seven entries | Waiting for copies; `acks=1` turning repeat protection off |
| Apache Kafka, [Consumer configs](https://kafka.apache.org/44/configuration/consumer-configs/), 4.4 | partial read: named entries | The 5-second position save |
| Google Cloud, [Exactly-once delivery](https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery) | partial read: prose without setup steps or code | Pull only, one region, publisher copies with different IDs |
| AWS, SQS [exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) and [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) | full text read | 5 minutes; 30 seconds; extending it |
| AWS, [Lambda asynchronous invocation errors](https://docs.aws.amazon.com/lambda/latest/dg/invocation-async-error-handling.html) | full text read | Two retries on a function error, then discard |
| Microsoft, [Service Bus duplicate detection](https://learn.microsoft.com/en-us/azure/service-bus-messaging/duplicate-detection) | full text read | 10 minutes |
| Stripe, [Webhooks](https://docs.stripe.com/webhooks) | partial read: retries and duplicates | Up to three days; resending by hand for 15 and 30 days |
| Saltzer, Reed and Clark, [End-to-End Arguments](https://web.mit.edu/Saltzer/www/publications/endtoend/endtoend.pdf), 1981 and 1984 | partial read: abstract and two sections | Arrival is not action |
| Martin Kleppmann, [Distributed Systems notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), 2021/22 | partial read: two sections | Two generals; retry plus deduplication |
| Tyler Treat, [You Cannot Have Exactly-Once Delivery](https://bravenewgeek.com/you-cannot-have-exactly-once-delivery/), 2015 | full text read | The reading pick; acknowledging before or after |
| Marc Brooker, [Exactly-Once Delivery May Not Be What You Want](https://brooker.co.za/blog/2014/11/15/exactly-once/), 2014 | full text read | Delivery against processing |
| Neha Narkhede, [Exactly-once Semantics Are Possible](https://www.confluent.io/blog/exactly-once-semantics-are-possible-heres-how-apache-kafka-does-it/), Confluent, 2017 | partial read: selected sections | 3% and 20% |
| Reuven Lax, [Exactly-once processing in Dataflow, part 1](https://cloud.google.com/blog/products/data-analytics/after-lambda-exactly-once-processing-in-google-cloud-dataflow-part-1), 2017 | partial read: side effects and shuffle | Outside effects may run twice |
| Kyle Kingsbury, [Jepsen: NATS 2.12.1](https://jepsen.io/analyses/nats-2.12.1), 2025 | partial read: summary, sections 1 to 4.1 | Flush interval and the lost-message run |
| Kyle Kingsbury, [Jepsen: Bufstream 0.1.0](https://jepsen.io/analyses/bufstream-0.1.0), 2024 | partial read: selected sections | The dispute over Kafka's default |
| Lily Mara, [Reliable Kafka pipeline](https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/), QCon New York 2023 | partial read: transcript passage | Committing past unfinished work |
| Allen Wang, [Real-time event processing at DoorDash](https://www.infoq.com/presentations/doordash-event-system/), QCon Plus 2022 | partial read: transcript passages | Accepting loss for analytics |
| Zoho, [Duplicate notification emails](https://help.zoho.com/portal/en/community/topic/transmail-duplicate-notification-emails), dated 2020 in page data | full text read: the notice | The Zoho incident |
| Lawrence Jones, [Intermittent downtime](https://incident.io/blog/intermittent-downtime), incident.io, 2022 | full text read | The crashing message |

**Our own reasoning, not taken from a source:**

- The three questions, their order, and one consumer for each effect.
- The `calling`, `sent` and `refused` scheme, and each crash outcome in it.
- The SQL, which we ran on PostgreSQL 16, with the repeat, second-consumer,
  two-copies and killed-session cases. We did not run the `calling` scheme
  against a real broker or text service; we ran only its insert and its
  `refused` update.
- Keeping messages at the broker longer than any outage.
- The table in "What it costs", and keeping handled IDs past the longest
  redelivery.
- The arithmetic, and the made-up 200 messages a second.
- The defences under "How it fails". The sources describe the failures.

**Not used.** We could not open Apache Flink's documentation or Pat Helland's
articles. We found no first-party account of a double payment from
redelivery, so the payment example is hypothetical.
