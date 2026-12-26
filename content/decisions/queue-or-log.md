---
title: "A queue or a log?"
slug: queue-or-log
type: decision
stage: decisions
learned:
  - "Say where waiting work should sit: nowhere, a jobs table, a queue broker, a log, or a log feeding jobs."
  - "Write the statement a worker uses to claim a job from a table, and the sweep that frees a dead worker's job."
  - "Measure the sign that jobs have outgrown the table, and tell it apart from stuck cleanup."
summary: "Caller needs the result: no queue. A job: a jobs table. A queue broker if waits persist despite more workers, claims slow tenfold and cleanup is not stuck. Events read by several, or again: a log. Both: a log feeding jobs."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/queue-or-log/fact-check-2.md
comprehension: pass       # round 2, 2026-12-26, reviews/queue-or-log/comprehension-2.md
last_reviewed: 2026-12-26
---

# A queue or a log?

## The short answer

**Start with a jobs table.**

- The caller needs the result to carry on: no queue.
- A **job**, work for one handler, or an event only one reader will ever
  need: a jobs table in your database.
- Jobs wait too long despite more workers, claims at peak take ten times
  their quiet-hour time, and clean-up is not stuck: use a queue broker.
- **Events** (something happened) that several readers need, or that must
  be read again: a log, kept long enough.
- Both needs: events to one log; a reader that needs per-message handling
  turns each into a job.

## Before you read

- [How do queues and logs work?](../blocks/queues-and-logs.md) Step 18.
  Broker, consumer, acknowledgement, partition, retention, poison message,
  dead-letter queue.
- [Call it now or queue it for later?](sync-or-async.md) Step 38. Whether
  to queue at all; a backlog.
- [What does a transaction promise?](../blocks/transactions.md) All or
  nothing, inside one database.

## In plain words

The parcel tracker marks parcel 81 delivered and must email the person
waiting for it. By step 38's test the email can wait: nobody needs its
result to carry on. So it sits in one of three places
until a worker does it.

**A jobs table** is a table in the database you already run, with one row
for each waiting job. A **job** is a message that asks one **handler**,
the code that does the work, for one piece of work. Suppose the tracker's database is PostgreSQL. The tracker
adds the row in the transaction that marks the parcel:

```sql
BEGIN;
UPDATE parcels SET status = 'delivered'
WHERE id = 81;
INSERT INTO jobs (kind, parcel_id)
VALUES ('delivery_email', 81);
COMMIT;
```

Both rows change or neither does. No worker can see the job before the
commit, and a rollback removes it.

**A queue broker** is step 18's queue, run as a separate system. It tracks
each message and deletes it once acknowledged.

**A log** is step 18's log, also separate. It keeps every message for its
retention period, and each reader keeps its own place.

An **event** is a message that says something happened and names no
handler: "parcel 81 delivered". The status page, invoicing and reports may
each want it. A Google guide draws the same line: a task (our job) names its
handler; a published message (our event) need not know who receives it.

![The parcel tracker's waiting work can sit in three places. In a jobs table: a table inside the database the tracker already has, next to the parcels table, with workers taking rows from it. In a queue broker: a separate system that hands each message to one worker and deletes it once acknowledged. In a log: a separate system that keeps every event for its retention period, read by the status page, invoicing and reports, each at its own place.](../assets/queue-or-log/where-waiting-work-sits.svg)

*Three places for waiting work. Our own drawing.*

## When to choose what

### First, step 38's question

The caller needs the result to carry on: no queue.

### A job starts in a jobs table

One system to run, not two, is the reason. Brandur Leach, who has written
on such tables since 2015 and has his own job queue, River, and
37signals, makers of the email service HEY, both give it. The table:

```sql
CREATE TABLE jobs (
  id         bigserial PRIMARY KEY,
  kind       text NOT NULL,
  parcel_id  bigint NOT NULL,
  state      text NOT NULL
             DEFAULT 'waiting',
  attempts   int NOT NULL DEFAULT 0,
  claimed_at timestamptz
);
CREATE INDEX ON jobs (id)
WHERE state = 'waiting';
```

The index holds only waiting rows, so claims skip `failed` ones.

A worker takes a job with one statement, the **claim**:

```sql
UPDATE jobs
SET state = 'running',
    claimed_at = now(),
    attempts = attempts + 1
WHERE id = (
  SELECT id FROM jobs
  WHERE state = 'waiting'
  ORDER BY id
  LIMIT 1
  FOR UPDATE SKIP LOCKED
)
RETURNING id, kind, parcel_id;
```

`FOR UPDATE` locks the row the inner query picks. `SKIP LOCKED` passes over
a row another worker has locked, instead of waiting.
PostgreSQL's manual calls this an inconsistent view of the data, unfit for
general use but suited to several consumers of a queue-like table.

- **The first row.** Job 1, for parcel 81, is waiting. Worker A claims it,
  sends the email, then runs `DELETE FROM jobs WHERE id = 1`.
- **Two workers at once.** B claims during A's claim, passes over the locked
  job 1 and takes job 2. With nothing waiting, try again in
a second.
- **A crash.** A dies after its claim, and job 1 would stay `running` for
  ever. So a sweep runs every minute:

```sql
UPDATE jobs
SET state = CASE
      WHEN attempts >= 5 THEN 'failed'
      ELSE 'waiting' END
WHERE state = 'running'
  AND claimed_at
      < now() - interval '5 minutes';
```

Five to six minutes after A's claim, job 1 is waiting again. A handler that
fails without crashing is left to the same sweep. After five tries the job
is `failed`, the table's dead-letter queue: alarm on it. A half-hour outage
can use all five; afterwards, put those jobs back:

```sql
UPDATE jobs
SET state = 'waiting', attempts = 0
WHERE state = 'failed';
```

A slow worker loses its job too, and the email can go twice. So set the
five minutes well above your longest job, and make the handler
[safe to repeat](idempotency.md).

### The sign that it is time to move

Time every claim. The sign needs all three:

1. Jobs wait longer than you accept, and adding workers does not shorten
   the wait.
2. At peak, the median claim takes ten times its quiet-hour median.
3. Clean-up is not stuck. PostgreSQL's **vacuum** removes deleted rows later
   ("How it fails" says why that matters). While claims are slow, run
   `VACUUM (VERBOSE) jobs;` and find the first count of rows that "are dead
   but not yet removable". Far more than you finish in a few seconds means
   something old is stopping the clean-up, often a long transaction. Fix
   that, not the queue.

Otherwise time claims again after that vacuum. Still slow: our reading is
that the machine is too busy. Send new jobs to a queue broker and let
workers empty the table.

### Events several readers need go to a log

Amazon Web Services (AWS) says to use its stream, a log, when more than one
application needs the same data, and its queue when no other does. A log
also lets a reader move its place back and read again, as far as retention
reaches.

Get the event into the log through step 34's **outbox**: write it to a
table in the transaction that marks the parcel, and let a relay send it on.

### Both needs: one log, and jobs made from it

Nehme Bilal, in a 2025 article on choosing a broker, advises producing to a
stream, read directly or through a queue. We put a jobs table where he puts
a queue. The email sender needs **per-message handling**, one message
retried or set aside without touching the others. So a job maker reads the
log and inserts a job for each "delivered" event.

The same event can make two jobs: the relay may send it twice, the job maker
may crash before saving its place, and moving its place back remakes every
job. A finished job's row is gone, so the handler must catch the repeat.
Alarm on the job maker's lag too: an event that expires unread is lost
without an error to the writer.

### The decision in one picture

![Two questions in order. First: does the caller need the result to carry on? If yes: no queue. If no, second: what is the message? A job, work for one handler, or an event only one reader will ever need: a jobs table in the database you have; when jobs wait longer than you accept and more workers do not shorten the wait, a claim at peak takes ten times its quiet-hour time and clean-up is not stuck, move the jobs to a queue broker. Events that several readers need, or that must be read again: a log, kept long enough. Both needs: events to one log, and a reader that needs per-message handling turns each into a job.](../assets/queue-or-log/none-table-broker-or-log.svg)

*Our rule. No source states it as a whole, and the sign is ours.*

## What it costs

- **A jobs table puts the work inside your database.** It shares one machine with your
  application's queries, as the database vendor PlanetScale notes.
- **A queue broker is a second system.** Iterable, which sells a customer
  engagement platform, wrote in 2020 that with RabbitMQ nothing was left to
  inspect after an acknowledgement. And the job no longer commits with your
  data, so you need the [outbox](cross-service-transactions.md), again a
  table that deletes rows: watch its clean-up too.
- **AWS's managed Kafka, step 18's log broker, is paid for whether or not
  messages flow.** That is our reading: it bills by the broker hour and the
  gigabyte stored. Its queue service, SQS, bills by the request. Google's
  guide says that with managed Kafka the team still picks cluster size and
  partition count.
- **With ordinary consumer groups, a log leaves per-message handling to
  you.** Monzo, a British bank, wrote in 2024 that it built a library on
  Kafka to retry and set aside single messages, and gave up ordering to do
  so.



## Rough numbers

**A jobs table carries real load.** 37signals wrote in December 2023 that
it had moved 5.6 million of HEY's daily jobs to its table, on the database
MySQL. Our sum: 5,600,000 ÷ 86,400 seconds in a day = about 65 jobs a
second on average. No peak is given.

**A modest rate was enough to break one.** Leach's 2015 test of the fault
under "How it fails", with a transaction left open, ran at roughly 50 jobs a
second on PostgreSQL 9.4: 50 × 86,400 = 4,320,000 a day, fewer than that.
The time to lock a job, its claim, rose from under 0.01 seconds to 0.1
seconds and above. Our "ten times" borrows only that size, as a rough mark.

**A log's disk follows retention, a queue's the backlog**, says the
RabbitMQ team. Our sum, with one gigabyte
(GB) as 1,000,000 kilobytes (KB): suppose 100 events a second of 1 KB each,
and count one copy. A log keeping 7 days, Kafka's default from step 18,
holds 100 × 86,400 = 8,640,000 KB = 8.64 GB a day, × 7 = 60.48 GB, at all
times. A queue after a one-hour stoppage holds 100 × 3,600 = 360,000 KB =
0.36 GB.

## How it fails

### One long transaction stalls the jobs table

PostgreSQL does not remove a deleted row at once. The vacuum removes it once
no open transaction could still see it, and a jobs table deletes nearly
every row it holds. One long transaction anywhere on that database holds the
vacuum back, so claims walk past more deleted rows and slow down.

Leach, then at the hosting company Heroku, wrote the account in 2015. He
opens with a scene: over 10,000 jobs waiting while workers look
healthy, and after close to an hour the cause, a transaction another team
had left open. PlanetScale re-ran his test in 2026 on PostgreSQL 18. The
queue stayed near empty for the period in which the original collapsed, but
deleted rows still piled up steadily.

*Defence:* end old transactions (`transaction_timeout`, from PostgreSQL 17, set on
your application's roles),
and keep other teams' queries off that database, Leach's lesson. PlanetScale
warns that timeouts do not stop overlapping short queries from doing the
same damage.

### A broker holds, or drops, a message nobody is working on

The company Prequel wrote in 2023 that each of its RabbitMQ consumers
fetched the next message while still working on the current one. With jobs
that run for hours, a fetched job waited while other workers were free, and
a customer saw transfers up to a few hours late. Prequel found no prefetch
setting that stopped it, and says it may have used the broker wrongly.
RabbitMQ documents the prefetch count as a limit on unacknowledged messages.

The DVLA, Britain's driver licensing agency, wrote in 2023 that more than
20 messages it calls critical sat on an SQS dead-letter queue. The first
alarm was not acted on, and it did not repeat. SQS keeps a message at most
14 days, so they were deleted. The team rebuilt them from source records,
and calls that luck.

*Defence:* an alarm that repeats while anything is parked, and one on the
age of the oldest unfinished message.

### One bad message stops a partition of a log

A reader cannot get past a failing message without giving up on it, so its
partition waits: Monzo and Bilal both describe
this.

*Defence:* turn events into jobs, so one failed send stops nothing else.
A message the job maker itself cannot read still needs setting aside, as
Monzo does, in a second topic (Kafka's word for a named log).

## Going deeper

**The products are converging.** Kafka's version 4.4 documentation
describes share groups: several consumers on one partition, records
acknowledged one at a time, and a 30-second lock by default on each
delivered record. The RabbitMQ team says RabbitMQ has had a log type,
streams, since version 3.9. Its comparison with Kafka, written by a rival
and open about it, says share groups still lack per-message delay,
priority and expiry, and calls the old advice "out of date on both sides".
Our reading: choose by the behaviour you need, not by product name.

**Whether a database should hold jobs is argued.** Leach wrote in 2015
that calling PostgreSQL a poor fit for a job queue was at least partly
correct. In 2023 he wrote that he had understated the benefits, and that
Heroku never replaced its table. Gunnar Morling, in a 2025 essay, accepts a table for
jobs and rejects it as a log: replay and independent groups of readers
would have to be rebuilt. He also advises an existing tool over a table
you build. He works at Confluent, which sells Kafka.

**Running your own log is real work.** Honeycomb, a monitoring
company, reported that on 5 December 2025 a clean-up step after a planned
exercise destroyed Kafka brokers. Several partitions had no leader, and
event intake in its European region was down for multiple hours.

## Check yourself

<details>
<summary>1. Where does waiting work go?</summary>

No queue if the caller needs the result. A job, or a one-reader event: a
jobs table. Long waits despite more workers, tenfold claim time at peak and
clean-up not stuck: a
queue broker. Events for several readers, or to read again: a log, kept long
enough. Both: the log, feeding jobs where per-message handling is needed.

</details>

<details>
<summary>2. A clinic texts a confirmation for each booking. Billing, reports and a feature planned for next year all need every "visit booked" message. What goes where?</summary>

Both needs: the events go to one log through the outbox, and the text sender
turns each into a job. The new feature reads old events only if the log
keeps them that long; otherwise it uses the database.

</details>

<details>
<summary>3. Emails leave later than promised. A claim takes 90 ms at peak, 3 ms in a quiet hour. VACUUM reports thousands of dead rows not yet removable; you finish ten jobs a second. Move to a queue broker?</summary>

No. Clean-up is stuck. End whatever stops it, often a long report, vacuum,
and measure again.

</details>

## Read or watch next

- **Brandur Leach, "Postgres Job Queues & Failure By MVCC" and "River"**
  (about 25 and 10 minutes). The fault in a jobs table, then the same
  author's case for one. First read in part, second in full.
  [First](https://brandur.org/postgres-queues),
  [second](https://brandur.org/river)
- **37signals, "Introducing Solid Queue"** (5 minutes). A jobs table in
  production, with its numbers. Read in full.
  [Read](https://dev.37signals.com/introducing-solid-queue/)
- **Monzo, "How we built a queue on top of Kafka"** (about 15 minutes).
  What per-message handling on a log takes. Read in part.
  [Read](https://monzo.com/blog/how-we-built-a-queue-on-top-of-kafka)
- **DVLA, "Improving our dead-letter queues"** (10 minutes). Losing parked
  messages. Read in part.
  [Read](https://dvla.github.io/posts/2023-03-improving-our-dead-letter-queues/)

Reading times are our estimates, except the DVLA's, which its page states.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources
were not seen, so nothing here rests on a figure. Documentation and
vendor pages are as the sites served them in December 2026.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL Global Development Group, [SELECT, "The Locking Clause"](https://www.postgresql.org/docs/current/sql-select.html), current documentation, titled version 19 | partial read: the locking clause synopsis, the whole of "The Locking Clause" to the paragraph on `LIMIT`, and the compatibility note | What `SKIP LOCKED` does; the inconsistent view; not for general use; its fit for several consumers of a queue-like table |
| PostgreSQL Global Development Group, [Client Connection Defaults](https://www.postgresql.org/docs/current/runtime-config-client.html), current documentation | partial read: by our fact check only, the timeout settings | `transaction_timeout` and what it ends |
| Brandur Leach, [Postgres Job Queues & Failure By MVCC](https://brandur.org/postgres-queues), 2015 | partial read: most sections; not the end of "Descending the B-tree" or the start of "Predicate specificity"; charts not seen | A job is invisible until the commit and removed by a rollback; deleted rows, the clean-up and the long transaction; the account of the fault: over 10,000 jobs, healthy-looking workers, close to an hour, another team's open transaction; the test at roughly 50 jobs a second; lock time from under 0.01 seconds to 0.1 and above; ending old transactions and not sharing across teams; the 2015 conclusion |
| Brandur Leach, [River: a Fast, Robust Job Queue for Go + Postgres](https://brandur.org/river), 2023 | full text read; diagrams not seen | One system to run; a job committed with its data; PostgreSQL 9.4 as the version of the 2015 test; the 2023 view that he had understated the benefits; Heroku never replacing its table |
| Rosa Gutiérrez, 37signals, [Introducing Solid Queue](https://dev.37signals.com/introducing-solid-queue/), 2023 | full text read | One system to run; 5.6 million of HEY's daily jobs moved to the table, on MySQL |
| Simeon Griggs, PlanetScale, [Keeping a Postgres queue healthy](https://planetscale.com/blog/keeping-a-postgres-queue-healthy), 2026 | partial read: from the top through the dead-row sections, the tools, the re-run and its results table; not the product sections | Deleted rows and the clean-up; the queue sharing a machine with the application's queries; the re-run on PostgreSQL 18; overlapping short queries doing the same damage, which timeouts do not stop |
| Prequel, [SQL Maxis: Why We Ditched RabbitMQ And Replaced It With A Postgres Queue](https://www.prequel.co/blog/sql-maxis-why-we-ditched-rabbitmq-and-replaced-it-with-a-postgres-queue/), 2023 | partial read: all prose paragraphs; code and diagram not read | The fetched job that waited behind hours-long work; transfers up to a few hours late; no setting found; its own doubt about its use of the broker |
| Gunnar Morling, ["You Don't Need Kafka, Just Use Postgres" Considered Harmful](https://www.morling.dev/blog/you-dont-need-kafka-just-use-postgres-considered-harmful/), 2025 | partial read: the whole argument; the last few lines read only by our fact check | A table for jobs and not as a log; what would be rebuilt; an existing tool over a table you build; his employer |
| Google, [Choosing Pub/Sub or Cloud Tasks](https://docs.cloud.google.com/pubsub/docs/choosing-pubsub-or-cloud-tasks), updated December 2026 | full text read | A task whose sender names the handler against a published message whose sender does not know who receives it |
| Google, [Choose Pub/Sub or Cloud Managed Service for Apache Kafka](https://docs.cloud.google.com/pubsub/docs/choose-pubsub-kafka), updated December 2026 | full text read | With managed Kafka the team still picks cluster size and partition count |
| Amazon Web Services, [Amazon SQS FAQs](https://aws.amazon.com/sqs/faqs/) and [Amazon Kinesis Data Streams FAQs](https://aws.amazon.com/kinesis/data-streams/faqs/), undated | partial read: the answers comparing SQS with Kinesis | The stream when more than one consuming application needs the same data, the queue when no other consumer does |
| Amazon Web Services, [Amazon SQS pricing](https://aws.amazon.com/sqs/pricing/) and [Amazon MSK pricing](https://aws.amazon.com/msk/pricing/), undated | partial read: what counts as a request, and what is billed for brokers; the price tables did not load | SQS billed by the request; managed Kafka billed by the broker hour and by stored gigabyte |
| Nehme Bilal, [Beyond Trends: A Practical Guide to Choosing the Right Message Broker](https://www.infoq.com/articles/choosing-message-broker/), InfoQ, 2025 | partial read: the takeaways, the introduction, the SQS sections and the Kafka passages on replay, poison messages and autoscaling | Producing to a stream, read directly or through a queue; no replay from a queue; replay from a log; a message that cannot be processed stopping its partition |
| Constantijn, Monzo, [How we built a queue on top of Kafka](https://monzo.com/blog/how-we-built-a-queue-on-top-of-kafka), 2024 | partial read: from the top through the two stated wins; not the interface examples or the closing | The library for retrying and setting aside single messages; the second topic; giving up ordering; a bad message stopping a partition |
| Greg Methvin, Iterable, [How Apache Pulsar is Helping Iterable Scale its Customer Engagement Platform](https://www.infoq.com/articles/pulsar-customer-engagement-platform/), InfoQ, 2020 | partial read: the takeaways, the comparison of streaming and queueing, RabbitMQ's limits, why Pulsar | Nothing left to inspect after an acknowledgement, with RabbitMQ |
| RabbitMQ team, Consumer Prefetch, in the [authors' repository](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/consumer-prefetch.md) | partial read: by our fact check only, the definition of the prefetch count | A limit on unacknowledged messages |
| RabbitMQ team, [RabbitMQ vs. Apache Kafka](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/compare/kafka.md), the authors' repository, as read in December 2026 | partial read: the introduction, the sections on per-message handling, share groups, performance and operations, and the use-case table | A log's disk following retention and a queue's the backlog; streams since version 3.9; what share groups lack, as a rival's account; "out of date on both sides" |
| Apache Kafka project, [Design, "The Share Consumer"](https://kafka.apache.org/44/design/design/), version 4.4 | partial read: the whole of "The Share Consumer" | Share groups; the 30-second default lock |
| Tom Collins, DVLA, [Improving our dead-letter queues](https://dvla.github.io/posts/2023-03-improving-our-dead-letter-queues/), 2023 | partial read: from the top through the loss, the recovery and the first alarm design | The lost messages; the alarm not acted on, which did not repeat; the 14 days; the rebuild, and calling it luck |
| Honeycomb, [Incident Report: Exercises, Cleanups, and Evacuations](https://www.honeycomb.io/blog/incident-report-exercises-cleanups-and-evacuations), dated February 2026 in the page's metadata | partial read: from the summary through the first recovery work; not the analysis or the lessons | The destroyed brokers; partitions with no leader; intake down for multiple hours |

**Our own reasoning, not taken from a source:**

- The rule as a whole, its order, the picture. The jobs
  table as the place to start is our choice among accounts that disagree.
  The log rule is AWS's; the both-needs rule follows Bilal, and putting a
  jobs table in it is ours.
- The sign: the three parts, the median, ten times, and reading `VACUUM`'s
  count against a few seconds of jobs. The ratio's size is borrowed from
  Leach's test, which measured a fault and proposed no such rule.
- The `jobs` table and index, the statements, the sweep, the five attempts
  and the five minutes. We ran them on PostgreSQL 16: one claim, two claims
  at once, a claim swept and requeued, a claim past 200,000
  failed rows using the index, and `VACUUM` with another transaction open.
  The locking clause is PostgreSQL's.
- Calling the `failed` state the table's dead-letter queue, and that a
  slow worker's job can run twice.
- Every sum: 65 jobs a second, 4,320,000 a day, and the disk figures from
  our supposed 100 events a second of 1 KB.
- "Choose by the behaviour you need".
- That a broker or a log needs the outbox, the repeats and the lag alarm,
  and that AWS's managed Kafka is paid for whether or not messages flow.
- The parcel tracker's email and events, the clinic and the 90 ms
  scenario, both drawings, and the short descriptions of companies.

**Left out because we could not verify it:** any price; any speed
figure, because the benchmarks we read were
vendors' own; a first-hand report of a log's
retention deleting data before a slow reader reached it; a dated incident
report of a poison message stopping a partition; how many jobs a second a
jobs table can take on stated hardware; an account of a team that moved
from a log back to a queue with numbers. Google's guide has a row of
typical latencies that our copy may have put in the wrong columns, so we
do not use it. Several well-known accounts could not be read, because
their sites refuse automated readers or did not answer, and nothing here
rests on them. The research notes for this page are kept in the project
repository.
