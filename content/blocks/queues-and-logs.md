---
title: "How do queues and logs work?"
slug: queues-and-logs
type: building-block
stage: building-blocks
learned:
  - "Trace a message through a queue and through a log, and say when each one deletes it."
  - "Explain why a message can arrive twice in either design, and where its order is kept and where it is not."
  - "Recognise a poison message, a timeout shorter than the work and a backlog that fills its store from their symptoms."
summary: "A queue hands each message to one consumer and deletes it once acknowledged; a log keeps every message and a place for each reader. In both, a message can arrive twice."
minutes: 14
status: published
fact_check: pass          # round 3, 2026-12-25, reviews/queues-and-logs/fact-check-3.md
comprehension: pass       # round 1, 2026-12-25, reviews/queues-and-logs/comprehension-1.md
last_reviewed: 2026-12-25
---

# How do queues and logs work?

## The short version

**A queue forgets a message once a consumer confirms it. A log keeps the
message and each reader's place.**

Both sit between a program that produces work and a program that does it,
so the two need not run at the same moment or the same pace.

A queue tracks every message: handed out, confirmed, deleted. A log tracks
one number for each reader and deletes by age.

In both, the work and the confirmation are two separate steps. A failure
between them makes the message arrive again. Expect every message at least
once, not exactly once.

## Before you read

- [What can go wrong between two machines?](unreliable-networks.md): an
  acknowledgement is a message and can be lost, so silence does not tell
  you whether the work was done.
- [How is data split across machines?](partitioning.md): a hash of a key
  picks a partition.
- [How do copies of data stay in step?](replication.md): a log is a list
  of changes in order.

## In plain words

One program has work for another: send this email, resize this picture.
If it calls the other directly, both must be running now, and the caller
moves at the pace of the slower one.

Put a third program between them. The sender, the **producer**, writes a
description of the work, a **message**, to it. The receiver, the
**consumer**, takes messages from it and does the work. The program in the
middle is a **broker**. RabbitMQ's guide describes one in those terms, and
all three can be on different machines.

Our sources name three things this buys. The producer does not wait for
the consumer. The consumer can be away: an Amazon article gives a device
that is offline when a message is published and expects to catch up when
it reconnects. And work is kept while the consumer's side is failing,
where a direct call would have dropped it.

Brokers are built in two ways, and the difference is what each one
remembers.

![Two ways to hold messages. A queue hands each message to one of its consumers and deletes it when that consumer acknowledges it. A log appends each message at the end under a growing number, the offset, and deletes nothing on reading: reader group A is at offset 5 and reader group B at offset 2, each with its own place.](../assets/queues-and-logs/queue-and-log.svg)

*A queue remembers each message. A log remembers each reader's place. Our
own drawing.*

## How it works

### A queue hands a message out, waits, then deletes it

A **queue** keeps messages in the order they arrived and gives each one to
a consumer. Several consumers can take from one queue, and only one of
them gets a given message.

The broker has to know when it may delete. RabbitMQ, a broker, offers two
answers. It can delete as soon as it has sent the message, which loses the
message if the connection closes before the consumer has it. Or it can
wait for an **acknowledgement**: a confirming note from the consumer,
sent when the consumer chooses. On this page that is after the work is
finished.

If the consumer's connection closes with messages unacknowledged, RabbitMQ
puts them back on the queue. They are delivered again, perhaps to another
consumer. This is **redelivery**.

Amazon SQS (Simple Queue Service), a queue service of Amazon Web Services
(AWS), uses a clock in place of the connection. Receiving a message hides
it from other consumers for a set period, the **visibility timeout**. The
consumer must delete the message before the period ends. If it does not,
the message becomes visible again and any consumer can receive it. Google
Cloud's Pub/Sub service has the same idea under the name acknowledgement
deadline.

Google's documentation states the trade in that period. Too short, and
duplicates become more likely. Too long, and a message whose consumer
failed waits longer to be tried again.

### A log appends and keeps, and a reader's place is one number

All of that is bookkeeping for every single message. Kafka is a broker
whose design avoids it. Its authors, then at LinkedIn, described it in a
2011 paper, called the Kafka paper below. Kafka's documentation lists
what a queue must track: a message is locked so it is not handed out
twice, then marked as consumed so it can be removed.

In Kafka, a **topic** is a named stream of messages,
split into partitions. Each partition is a **log**: a sequence that is
only ever added to at the end. A new message gets an **offset**, a number
that only grows within its partition.

A consumer reads a partition in order, asking each time for the messages
from offset N on. So, in the documentation's words, "the position of a
consumer in each partition is just a single integer, the offset of the
next message to consume". Saving that number is called **committing**. It
means: I have everything before this. Kafka stores the number in an
internal topic, apart from the messages.

The broker does not know whether every reader has finished, so it does not delete on consumption. It deletes by age: a message is removed after a set
period, its **retention**. Two things follow:

- **Replay.** A consumer can move its position back and read again, for
  instance after fixing a bug in its own code.
- **Many independent readers.** A **consumer group** is a set of consumers
  that share the work of a topic. Each group keeps its own offsets, so
  several groups read the same topic at their own pace. With queues,
  RabbitMQ's documentation says, that takes a queue for each reader.

A Kafka consumer asks for messages; the broker does not push them. A
consumer slower than the producers lags, and makes up the gap later.

### Either way, a message can arrive twice

The consumer does two things: the work, and telling the broker. They
cannot happen at the same instant. Kafka's documentation describes the
gap: when a consumer fails after the work and before the
acknowledgement, the message ends up consumed twice.

![A timeline in five steps. The broker delivers a message to consumer 1. Consumer 1 does the work: the email is sent. Consumer 1 crashes before its acknowledgement reaches the broker. The broker, having heard nothing, delivers the same message to consumer 2. Consumer 2 does the work again, so the email is sent twice.](../assets/queues-and-logs/done-but-not-acknowledged.svg)

*Work done, no acknowledgement, message delivered again. Our own
drawing.*

A log has the same gap, in two forms. Process, then commit: a crash
between the two makes the next consumer read those messages again. That
is **at least once**. Commit, then process: a crash between the two means
those messages are never processed. That is **at most once**. In a log,
what repeats is everything after the last committed offset, not one
message.

A slow consumer looks like a dead one. If the work outlasts the visibility
timeout, SQS gives the message to a second consumer while the first is
still working. The broker can repeat as well: Pub/Sub's documentation says
that "although rare, any message can be redelivered at any time". And a
producer that gets a network error cannot tell whether its message was
stored, so sending again may store it twice.

RabbitMQ, SQS and Pub/Sub give the same instruction: make the
consumer **idempotent**, meaning that doing the work twice has the same
effect as doing it once.
[How do you make a retry safe?](../decisions/idempotency.md) shows how.

### Order survives within one partition, or with one consumer

A queue hands messages out in arrival order, yet RabbitMQ's documentation
says several consumers on one queue can break it: a redelivered message
lands behind newer ones already delivered. And two consumers finish in
their own time. For strict order RabbitMQ offers a queue on which only one
consumer is active at a time.

Kafka promises order within one partition and none across partitions. The
producer picks the partition, usually by a hash of a key, so everything
for one customer lands in one partition and stays in order.

To keep that order, a partition is read by one consumer of a group at a
time. The Kafka paper gives the reason: sharing a partition would need
locks and state for each message. So a group cannot use more consumers
than the topic has partitions, and an idle consumer cannot help a busy
one. For balance, the paper advises far more partitions than consumers.
With many partitions to share out, the load can be spread evenly.

![A producer picks a partition by a hash of the customer ID. All messages of customer A are in partition 0 and are worked in order by consumer 1; those of customer B are in partition 1 with consumer 2. A third consumer in the same group has no partition and gets no work.](../assets/queues-and-logs/one-partition-one-consumer.svg)

*Order is kept inside a partition, and the partitions cap the consumers.
Our own drawing.*

When a consumer joins or leaves, the partitions are shared out again: a
**rebalance**. The new owner starts from the committed offset, and repeats
whatever the old owner did after it.

## What it costs

- **Delay.** Every message waits for a consumer. A 2019 article in the
  Amazon Builders' Library, Amazon's collection of engineering articles,
  states the trade: a system that is more durable and more available,
  and now and then slower, because of retries.
- **One more thing that can be down.** The producer is now only as
  available as the broker. The broker is also a store that must survive
  losing a machine. Kafka today keeps each partition as a replicated log
  with a leader and followers.
- **Failures the producer never sees.** Once the broker accepts a message,
  the producer has been told yes. A later failure shows only as retries or
  as waiting messages. So Amazon measures on the consumer's side, and
  watches the age of the messages in the queue. For a log the
  measure is **lag**: how far a group's committed offset is behind the
  newest message in a partition. A talk from the company OneSignal counts
  it in messages. Engineers at the company Cloudflare describe it as a
  delay.
- **Duplicates and lost order as the normal case.** Every consumer needs
  idempotent handling.
- **A cost particular to each design.** A queue's broker keeps state for
  every message. A log fixes how many consumers can work at once when the
  number of partitions is chosen.

Whether to queue work at all, and whether to pick a queue or a log, are
later decision pages.

## Rough numbers

All are documented defaults and limits, as the documentation stood in
December 2026.

| What | Figure |
|---|---|
| SQS, visibility timeout | 30 seconds by default, 12 hours at most |
| Pub/Sub, acknowledgement deadline | 10 seconds by default, 600 at most |
| SQS, how long a message is kept | 4 days by default, 14 at most |
| Kafka version 4.4, retention | 7 days by default |
| Kafka version 4.4, longest gap between a consumer's requests before it is treated as failed | 5 minutes by default |
| Pub/Sub with a dead-letter topic set, attempts before a message is moved to it | 5 by default, counted approximately |
| RabbitMQ quorum queues (one of its queue types), the limit on delivery attempts | 20 failed deliveries by default, per the repository copy |

**What the acknowledgement times imply.** At Pub/Sub's default, a consumer
that takes 11 seconds over a message, and does not extend the deadline,
has passed 10 seconds and is sent the message again. Work that takes
longer than the default needs a longer period, or a consumer that keeps
extending it. SQS calls such an extension a heartbeat.

**What the Kafka figures imply.** With defaults, a consumer may go 5
minutes without asking before its partitions go to another. The messages
it has not read are kept 7 days. The retention period is the time a
stopped consumer has to come back.

**No rate of duplicates.** The sources say duplicates are rare and give no
figure, so we give none. We also found no current, like-for-like
comparison of queue and log speed.

## How it fails

### One message can never be processed

A message that makes its consumer fail is never acknowledged. It is
delivered again, fails again, and so on. RabbitMQ calls it a **poison
message**.

The defence is a count. The broker counts deliveries of each message and,
past a limit, moves the message to another queue, a **dead-letter queue**.
It is an ordinary queue. One trap: a RabbitMQ quorum queue past its limit
drops the message when no destination for dead letters is configured.
Amazon alarms on any message in a dead-letter queue, because it means a
bug.

A plain log has no count per message. A consumer that cannot process the
message at its position stays there, and lag grows on that partition,
unless its own code skips past.

### The timeout is shorter than the work

Under overload, work slows. The Amazon article describes what follows
when it slows past the visibility timeout: each message is handed to a
second and then a third consumer while the first is still working. The
symptom is more work, and more duplicates, at the moment the system is
slowest.

### The backlog fills the queue's own store

Slack, the workplace chat product, wrote in December 2017 about an outage
about a year earlier. Its job queue was kept in the memory of Redis, an
in-memory store. A slow database made jobs finish more slowly than they
arrived. The queue grew until Redis reached its memory limit. New jobs
could not be added, so every operation that depended on the queue failed.

Fixing the database did not end it. Taking a job off the queue also
needed a little free memory, so the queue stayed stuck until people
intervened. The post gives no duration. Slack then put Kafka in front of
Redis as a durable buffer.

### A reader falls off the end of a log

Retention deletes messages whether or not they were read. A 2015 paper by
Martin Kleppmann and Jay Kreps implies it: a consumer that falls
further behind than the retention period loses the messages it has not
read. A Kafka setting then decides: the oldest message left, the newest,
a set time back, or an error. Each jump skips messages without an error.

## Going deeper

**The two designs are mechanisms, not products.** RabbitMQ now has
streams: a log that reading does not consume, added, its documentation
says, in part as its queues delete on consumption and cannot replay.
Kafka's version 4.4 documentation describes share groups: several consumers on one partition,
each message acknowledged singly under a lock with a time limit, and
delivery attempts counted. A group may then have more consumers than
partitions. Redis Streams keeps a log and, for each group, a
list of entries delivered and not yet acknowledged. It has no timeout by
default: entries of a consumer that died stay assigned to it until
another consumer claims them.

**One number cannot describe work done out of order.** Lily Mara of
OneSignal gave the case in a talk. A consumer works on messages 0 to 3 at
once and finishes 0 and 3 first. Committing 3 says that 1 and 2 are done
as well, and a crash then loses them. Their fix commits only the longest
finished run from the front.

**Whether a full buffer should push back is argued.** Refusing or slowing
the producer is called **back-pressure**. Kleppmann and Kreps write that
Kafka topics deliberately give none: the log on disk is the buffer.
RabbitMQ can cap a queue, and at the cap it drops the oldest messages by
default or, if set to, refuses new ones. Amazon's article says many of
its systems reject work at the producer when a backlog cannot be cleared,
while order processing accepts orders and lets the backlog build. Google's
book on site reliability engineering for steady load prefers a short
queue in a server, to refuse early.

**Features called "exactly once" have small print.** Kafka's documentation
says so of such claims in general. Its own producer can remove the
duplicates that producer resends cause. SQS's first-in-first-out queues
drop a resend of the same message within 5 minutes. Neither covers a
consumer's side effects. A later page covers delivery guarantees.

## Check yourself

<details>
<summary>1. A consumer has finished a message. What does a queue do with that message, and what does a log do?</summary>

The queue deletes it when the acknowledgement arrives. The log keeps it
until it is older than the retention period; the consumer commits a new
offset, which means it has everything before that number.

</details>

<details>
<summary>2. A topic has four partitions, and a group of four consumers cannot keep up. You add four more consumers. What changes, and why?</summary>

Nothing. One partition is read by one consumer of a group at a time, so
four partitions give work to four consumers, and the new four sit idle.
The number of partitions set the limit.

</details>

<details>
<summary>3. A queue's consumers are busy all day, the number of waiting messages never falls, and the consumers' error output shows the same message ID failing every few seconds. What happened, and what is missing?</summary>

A poison message: it makes its consumer fail, is never acknowledged, and
is delivered again without end. A delivery limit with a dead-letter queue
is missing, and an alarm on that queue.

</details>

## Read or watch next

- **Kreps, Narkhede and Rao, the Kafka paper, sections 3.1 to 3.3**
  (seven pages in all). The argument for the log: offsets, pulling, and
  the partition as the unit of parallel work. Read in part.
  [Read](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf)
- **Kafka documentation, "Design": "The Consumer" and "Message Delivery
  Semantics"**. Why acknowledging creates duplicates. Read in part.
  [Read](https://kafka.apache.org/44/design/design/)
- **RabbitMQ, "Consumer Acknowledgements and Publisher Confirms"**. The
  queue side: acknowledgement modes and putting messages back. Read in
  part, from the team's repository copy.
  [Read](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/confirms.md)
- **Slack, "Scaling Slack's Job Queue"** (a 14-minute read). A queue that
  locked itself when full. Read in part.
  [Read](https://slack.engineering/scaling-slacks-job-queue/)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures inside the sources were not seen. Documentation is as the
sites served it in December 2026.

RabbitMQ's own documentation site refused automated readers on its
documentation pages. The rows marked "repository copy" are the same
documents as Markdown in the RabbitMQ team's public repository, from its
main branch, which may describe a release newer than the current one.

| Source | Access | Used for |
|---|---|---|
| Kreps, Narkhede and Rao, [Kafka: a Distributed Messaging System for Log Processing](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf), NetDB 2011, the copy Kafka's own site links to | partial read: sections 1, 2, 3, 5 and 6 in full, the closing paragraph of section 4; figures not seen | The authors' employer and the year; a partition as a log with offsets; an acknowledged offset covering everything before it; deletion by age; moving the position back; consumer groups; one partition read by one consumer of a group, and the reason; many more partitions than consumers, to spread load evenly; order within a partition only; a rebalance and what the new owner repeats |
| Apache Kafka documentation, [Design](https://kafka.apache.org/44/design/design/), version 4.4 | partial read: Motivation, Persistence, The Producer, The Consumer, Message Delivery Semantics, The Share Consumer, the opening of Replication | The state a queue's broker keeps for each message; the quoted sentence on a consumer's position; the position stored in an internal topic, apart from the messages; pulling and the slow consumer; the gap between work and acknowledgement; at least once and at most once; the producer that cannot tell; the producer choosing a partition by key; idempotent updates; the warning on exactly-once claims and the producer that removes duplicates; share groups; a partition as a replicated log with a leader and followers |
| Apache Kafka documentation, [Introduction](https://kafka.apache.org/44/getting-started/introduction/), version 4.4 | partial read: "Main Concepts and Terminology" only | Producers not waiting for consumers; messages kept after consumption for a per-topic time; topics, partitions |
| Apache Kafka documentation, configuration reference for [topics](https://kafka.apache.org/44/configuration/topic-configs/) and [consumers](https://kafka.apache.org/44/configuration/consumer-configs/), version 4.4 | partial read: the entries for `retention.ms`, `max.poll.interval.ms` and `auto.offset.reset` among a dozen read | The 7 days; the 5 minutes, and the partitions going to another member; the choices when the stored offset points at deleted data |
| Kleppmann and Kreps, [Kafka, Samza and the Unix Philosophy of Distributed Data](http://sites.computer.org/debull/A15dec/p4.pdf), IEEE Data Engineering Bulletin, 2015 | partial read: the abstract, section 2 with 2.1, the passage of 4.2 on back-pressure, 4.4 | Each group keeping its own offsets; what repeats after a crash being everything since the last saved position; no more working consumers in a group than partitions; no back-pressure on topics; a consumer behind by more than the retention period losing unread messages |
| RabbitMQ team, [AMQP 0-9-1 Model Explained](https://www.rabbitmq.com/tutorials/amqp-concepts) | partial read: brokers, the model in brief, queues, consumers, acknowledgements, rejecting, prefetching | What a broker is; several consumers on one queue; the two times a broker may delete |
| RabbitMQ team, [Consumer Acknowledgements and Publisher Confirms](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/confirms.md), repository copy | partial read: from the top to the start of negative acknowledgements for publishes; code skipped | The message lost when deletion is on sending; unacknowledged messages put back when the connection closes, and delivered perhaps to another consumer; the instruction to be idempotent |
| RabbitMQ team, [Quorum Queues](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/quorum-queues/index.md), repository copy | partial read: the overview, length limit, the openings on dead lettering and consumer timeout, poison message handling, fault tolerance, data safety; about a fifth of the page | Quorum queues as one of RabbitMQ's queue types; the name poison message; the delivery limit of 20; the message dropped when no destination for dead letters is configured |
| RabbitMQ team, [Dead Letter Exchanges](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/dlx.md), repository copy | partial read: the first two sections and the first paragraph of "Safety" | The destination for dead letters being an ordinary one |
| RabbitMQ team, [Consumers](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/consumers.md) and [Queues](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/queues.md), repository copies | partial read: the openings on the acknowledgement timeout and the single active consumer; the two parts on message ordering | Several consumers and redelivery changing the order; one active consumer for strict order |
| RabbitMQ team, [Queue Length Limit](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/maxlength/index.md) and [Streams](https://raw.githubusercontent.com/rabbitmq/rabbitmq-website/main/docs/streams.md), repository copies | partial read: the overview and the two parts on behaviour at the limit; "What is a Stream" and the use cases | The cap, dropping the oldest by default or refusing new messages; streams as a log that reading does not consume, the reason given, and a queue for each reader otherwise |
| Amazon Web Services, SQS Developer Guide, [visibility timeout](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html) | partial read: down to the second best-practice point; one figure not seen | Receiving hides and does not remove; deletion before the period ends; the message visible again; the heartbeat; 30 seconds and 12 hours |
| Amazon Web Services, SQS Developer Guide, [at-least-once delivery](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/standard-queues-at-least-once-delivery.html) and [exactly-once processing](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) | full text read | The instruction to be idempotent; the resend dropped within 5 minutes |
| Amazon Web Services, SQS Developer Guide, [dead-letter queues](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html) and [message quotas](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/quotas-messages.html) | full text read (dead-letter queues); partial read (quotas: five rows) | A count of receives, then the dead-letter queue, which is an ordinary queue; retention of 4 days and at most 14 |
| Google Cloud, Pub/Sub documentation: [subscription properties](https://docs.cloud.google.com/pubsub/docs/subscription-properties), [subscription overview](https://docs.cloud.google.com/pubsub/docs/subscription-overview), [dead-letter topics](https://docs.cloud.google.com/pubsub/docs/dead-letter-topics) and [lease management](https://docs.cloud.google.com/pubsub/docs/lease-management), last updated December 2026 | partial read: retention and the acknowledgement deadline; the opening, workflow and default properties; dead-letter topics and their count; the opening on lease management | The acknowledgement deadline, 10 and 600 seconds; the trade between duplicates and delay; the quoted phrase on redelivery; the instruction to be idempotent; 5 attempts, counted approximately |
| Amazon Builders' Library, [Avoiding insurmountable queue backlogs](https://builder.aws.com/content/3EuRcgkTP1MI0c7zM8W6HL3WIqA/avoiding-insurmountable-queue-backlogs), 2019 | partial read: the opening sections, the measurements, and from back-pressure to debugging across hosts | Work kept through failures; the offline device; durability and availability for latency; the producer's availability; measuring on the consumer's side and by the age of messages; a second consumer given a message whose work outlasts the timeout, and a third under overload; the alarm on a dead-letter queue; rejecting at the producer, and order processing |
| Beyer and others (editors), [Site Reliability Engineering](https://sre.google/sre-book/addressing-cascading-failures/), chapter 22 | partial read: "Queue Management" only | For steady load, a short queue in a server |
| Redis, [Redis Streams](https://redis.io/docs/latest/develop/data-types/streams/) | partial read: consumer groups, recovering from failures, claiming, the comparison with Kafka partitions | Consumers finishing in their own time; the list of unacknowledged entries; no timeout by default |
| Hohpe and Woolf, [Competing Consumers](https://www.enterpriseintegrationpatterns.com/patterns/messaging/CompetingConsumers.html) and [Point-to-Point Channel](https://www.enterpriseintegrationpatterns.com/patterns/messaging/PointToPointChannel.html), the free excerpts of a 2003 book | partial read: problem, solution and first paragraph of each, and the Kafka example | Only one consumer receiving a given message; the idle consumer that cannot help a busy one |
| Lily Mara, OneSignal, [How to Build a Reliable Kafka Data Processing Pipeline](https://www.infoq.com/presentations/reliable-kafka-data-processing-pipeline/), a talk on a page InfoQ dates January 2024 | partial read: passages of the official transcript on lag, partitions and the commit problem; video not watched | Lag counted in waiting messages; the messages 0 to 3 and the fix |
| Boyle and Medda, Cloudflare, [Tales of Kafka at Cloudflare](https://www.infoq.com/presentations/kafka-cloudflare/), QCon London 2023 (the title has an at sign) | transcript read; video not watched | Lag as a delay; a partition's newest and committed offsets |
| Yadav, Smillie, Demmer and Johnson, Slack, [Scaling Slack's Job Queue](https://slack.engineering/scaling-slacks-job-queue/), December 2017 | partial read: the opening, the incident, the first architecture and its problems, the design for writing jobs to Kafka | The outage: the slow database, the memory limit, the failed operations, the memory needed to take a job off, the manual recovery, Kafka in front |

**Our own reasoning, not taken from a source:**

- The wording of the short version, and sorting brokers into two designs
  by what each remembers. Kafka's documentation makes the contrast between
  state for each message and one position.
- The first paragraph of "In plain words", on a direct call.
- The sentence that SQS uses a clock in place of the connection, and that
  Pub/Sub's deadline is the same idea. Each mechanism is the sources'.
- The email in the second picture, the customers in the third, and all
  three pictures.
- The 11 seconds against Pub/Sub's default, the reading of Kafka's 5
  minutes and 7 days, and the sentence that the retention period is the
  time a stopped consumer has to come back.
- That a log consumer stuck on one message stays there with lag growing
  unless its own code skips. It follows from an offset covering everything
  before it. We did not establish whether Kafka has a dead-letter feature
  for ordinary consumer groups, so the page claims none either way.
- That each jump after falling off the end skips messages without an
  error, and the name "falls off the end".
- That the symptom of a short timeout is more work at the slowest moment,
  and that the exactly-once features described cover no side effect of a
  consumer.
- In "What it costs": that the broker is one more thing that can be down
  and a store that must survive a machine, that the producer has been
  told yes, and the cost particular to each design, joined from the Kafka
  documentation and paper.
- The three self-check questions and their answers.

Jay Kreps's essay "The Log" could not be opened, because its publisher's
site refuses automated readers; nothing here rests on it. Books by Martin
Kleppmann and by Hohpe and Woolf were not opened beyond the free excerpts
listed. We found no first-hand, dated incident report that names a poison
message or a redelivery storm as its cause, so the page describes those as
mechanisms. The Slack post gives no date beyond "about a year ago" and no
duration. The research notes for this page are kept in the project
repository.
