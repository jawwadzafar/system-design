---
title: "How is data split across machines?"
slug: partitioning
type: building-block
stage: building-blocks
learned:
  - "Say what splitting by range and by hash each make cheap and dear, and which requests reach one machine or all."
  - "Work out the share of keys that move when a machine is added, under hash modulo N and under fixed slots."
  - "Recognise a hot key and an ever-growing partition from their symptoms, and say why more machines do not cure a hot key."
summary: "Data is cut into partitions by ranges of a key or by its hash; the key decides which requests reach one machine and which reach all, and how much moves when a machine is added."
minutes: 13
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/partitioning/fact-check-3.md
comprehension: pass       # round 1, 2026-12-24, reviews/partitioning/comprehension-1.md
last_reviewed: 2026-12-24
---

# How is data split across machines?

## The short version

**The key you split by decides which requests touch one machine and which
touch all of them.**

When one machine cannot hold the data or take the writes, the data is cut
into pieces, and each piece lives on a different machine. This is
partitioning, also called sharding. A rule turns each row's key into a
piece: by ranges of the key, or by a hash of it.

A request that names the key goes to one machine. A request that does not
must ask every machine. The key is very hard to change later.

## Before you read

- [What can one machine do?](one-machine.md): a machine is four resources,
  and the first to run out sets its limit.
- [How does a database store and find data?](how-databases-work.md): an
  index finds a row by its key without reading the whole table.
- Step 14, on replication: every copy applies every write, so copies add
  room for reads only.

## In plain words

One machine has a limit. Its disk fills, or requests arrive faster than it
can serve them. Copies of the data do not lift the limit on writes, because
each copy has to apply every write.

**Partitioning** puts each row on one of several machines, so each machine
stores and serves only a part of the table. The 2022 paper on DynamoDB, a database service of Amazon Web
Services (AWS), gives both reasons in one phrase: a table is divided to
handle its throughput and its storage.

Products name a piece differently. It is a partition in DynamoDB, a shard
in the database MongoDB, a tablet in Google's Bigtable, a range in the
database CockroachDB and a hash slot in Redis Cluster. This page says **partition**.

One field of each row, the **partition key**, decides where the row lives.
A rule turns a key into a partition, and a map says which machine holds
that partition.

![Two requests arrive at three machines, A, B and C. The first names the partition key, customer 42, so the rule sends it to machine B alone. The second asks for all late orders and names no key, so it has to be sent to all three machines.](../assets/partitioning/one-machine-or-all.svg)

*With the key, one machine. Without it, all of them. Our own drawing.*

## How it works

### Split by ranges of the key, and neighbours stay together

Sort the rows by key and cut the order into consecutive stretches. Bigtable
does this, according to Google's 2006 paper: rows are kept in key order,
and each stretch of neighbouring keys is one unit that is placed on a
machine. The rule is a list of boundaries.

What this makes cheap is reading keys that are close together. The paper
says a read of a short range of rows typically needs only a small number of
machines.

What it makes dear is a key that only grows, such as a timestamp. Every new
row belongs at the end of the order, so every insert goes to the last
range. The documentation of Google's database Spanner says such inserts go
to a single server. MongoDB's manual says this reduces or removes the
advantage of spreading writes.

### Split by a hash of the key, and load spreads while neighbours scatter

A **hash function** turns any key into a number that looks random, and
gives the same number for the same key every time. Partition by that number
and not by the key. DynamoDB does: its documentation says the key goes into
an internal hash function, whose output picks the partition.

What this makes cheap is an even spread. MongoDB's manual recommends a
hashed key for fields that only grow.

What it makes dear is reading a range. Keys that were neighbours are
unlikely to share a partition, so the same manual says a range query is
more likely to go to every shard.

![The same nine keys placed on three machines in two ways. Split by range, machine A holds keys 1 to 3, B holds 4 to 6 and C holds 7 to 9, so a read of keys 4 to 6 touches only B, and new keys 10, 11 and 12 all go to C. Split by hash, the keys are scattered, so the same read touches all three machines, and new keys land on any of them.](../assets/partitioning/range-against-hash.svg)

*The same keys, split two ways. The hash placement is made up. Our own
drawing.*

### The map is held by a router, by every node, or by the client

Something must know which machine holds which partition. Our sources put
the map in three places.

- **A router in front.** The application talks to a routing process, which
  holds the map and passes each request on. MongoDB's router caches the map
  from a set of configuration servers.
- **Any node.** A node is one machine of the group, and the client sends
  its request to any of them. Redis Cluster calls a partition a slot. A node that does not own the key's slot does
  not pass the request on. It replies with an error, `MOVED`, that names
  the owner, and the client sends the request again there.
- **The client.** The client library keeps its own copy of the map and goes
  straight to the right machine. Bigtable's library caches locations. The
  2007 paper on Dynamo, Amazon's earlier key-value store, says this can skip
  a forwarding step.

A copy of the map can be out of date. In Redis Cluster a wrong guess is corrected when made: a node that no longer owns the slot answers `MOVED`
again. That costs one more trip, and does not stop the request reaching
the wrong machine first.

### Hash modulo N moves most keys when a machine is added

The plainest rule numbers the machines from 0 and takes the remainder when
the hash is divided by the number of machines, N. That remainder is
written `hash mod N`. Here the remainder is the machine. There is no
separate map, so changing N changes the rule for every key.

Take twelve keys with hashes 0 to 11 on three machines, and add a fourth.
The arithmetic is ours.

```text
hash   0 1 2 3 4 5 6 7 8 9 10 11
mod 3  0 1 2 0 1 2 0 1 2 0  1  2
mod 4  0 1 2 3 0 1 2 3 0 1  2  3
stays  y y y . . . . . . .  .  .
```

Only hashes 0, 1 and 2 keep their machine. Nine of twelve keys move:
9 ÷ 12 = 75%. Both rows repeat every 3 × 4 = 12 hashes, so the share is the
same for any large, evenly spread set of keys.

The new machine should end with a quarter of the keys, so 25% is the least
that can move. The other 50% travel between old machines and balance
nothing. Going from N machines to N + 1, the rows repeat every N × (N + 1)
hashes and only the first N keep their place. The reason: two remainders
are equal only when the hash is that remainder plus a multiple of both N
and N + 1, and the first such multiple after zero is N × (N + 1). So 1 key
in N + 1 stays. From 10 to 11 machines, 10 ÷ 11 = 91% of keys move.

### Three rules move only what the new machine needs

**A ring.** Treat the hash values as a circle: after the largest value
comes the smallest. Give each machine a random position on it. In Dynamo, a
key belongs to the first machine found going clockwise from the key's hash.
A new machine takes over only the keys between the machine before it and
itself, all from the next machine clockwise. The paper says an arrival or
departure affects only a machine's neighbours.

A worked case of ours: a circle of hashes 0 to 11, with machines A, B and C
at positions 0, 4 and 8. A key goes to the first position larger than its
hash, so B owns hashes 0 to 3, C owns 4 to 7 and A owns 8 to 11. Add
machine D at position 2. Hashes 0 and 1 now meet D first. Two of twelve
keys move, both from B to D. A and C are untouched.

A 1997 paper by David Karger and colleagues named the idea **consistent
hashing**: a key may move to a new machine, never between two old ones.

The ring does not make shares equal, because random positions leave gaps of
unequal length. In the worked case the shares end as 4, 2, 4 and 2.
Dynamo's answer is to give each machine many positions, its **virtual
nodes** (vnodes in the database Cassandra). Cassandra's documentation says
a new machine then takes roughly equal data from the others.

**A fixed number of slots, moved whole.** Keep the modulo, and divide by a
constant that is larger than any likely number of machines. Redis Cluster
uses 16384 slots. A key's slot never changes. A separate map says which
machine owns each slot. Its specification treats adding and removing a
machine as one operation: moving slots from one machine to another.

With 12 slots on three machines, each owns four. A fourth machine takes one
slot from each: 3 ÷ 12 = 25%, the least possible.

![Two ways to go from three machines to four with twelve keys. Under hash modulo N, the machine for each hash is the remainder, and nine of the twelve keys change machine, most of them between old machines. With twelve fixed slots, each old machine hands one whole slot to the new machine, so three of twelve move and nothing moves between old machines.](../assets/partitioning/what-moves.svg)

*What moves when a fourth machine joins. Derived on this page. Our own
drawing.*

**Ranges that split as they grow.** Here the rule is the list of
boundaries, and the machine count is not in it. Ranges are made by
splitting: a Bigtable table starts as one range and is split automatically
as it grows, and CockroachDB splits a range that reaches its size limit. A
split by itself sends nothing to another machine, as we read the Bigtable
paper: the server holding the range commits the split by recording the new
range in the table of locations.

Moving, in MongoDB: the background balancer migrates data one
range at a time, to reach an even amount of data on each shard. A new machine starts empty, so whole ranges go to it.

## What it costs

- **A query that needs every partition.** Sugu Sougoumarane, a creator of
  Vitess, a sharding layer for the database MySQL, said in a 2018 talk
  that its router sends a query without the key to all shards and gathers
  the results.
- **An index on another field.** His example is an order, which belongs to
  a user and to a merchant and can live with only one. Store orders with
  users, and finding a merchant's orders asks every shard. The alternative
  Vitess documents is a separate table from field value to location. It
  costs an extra write, and a row of it is most likely not on the shard of
  the row it points to. One change then writes to two shards.
- **A change that spans partitions.** A
  [transaction](transactions.md) is all-or-nothing because one machine's
  log records it. Two partitions have two logs, and either machine can
  fail alone. Redis Cluster allows a multi-key command only when all the
  keys are in one slot. Vitess and Citus, which spreads the database
  PostgreSQL over machines, name a protocol, two-phase commit, that we did
  not research. Treat such a change as restricted or costly.
- **A key you are held to.** The key was chosen for the queries you had.
  Slack, the workplace chat product, wrote in 2020 that it had split by
  customer workspace. Large customers' shards then reached the largest hardware,
  and a few machines ran hot while most were underused.

Whether and when to split is a later decision page, on splitting a
database into shards.

## Rough numbers

| What | Figure | Where and when |
|---|---|---|
| Slots in Redis Cluster | 16384 | Its specification, as served December 2026 |
| Default size of a range | 100 to 200 MB; 128 MB; at most 512 MiB | Bigtable paper, 2006; MongoDB manual, shown as 9.0; CockroachDB documentation, v26.4 |
| Partitions against machines | 480 on 32 | Notion's engineering blog, 2021 |

**What the range sizes imply.** A table of one tebibyte (TiB) is 1,024 ×
1,024 = 1,048,576 MiB. At 512 MiB a range at most, that is at least 1,048,576 ÷ 512 = 2,048 ranges.
So the map has thousands of entries, and is itself data to store and find.

**Why 480.** Notion's account says the number lets machines be added while
shares stay equal: it divides evenly by many machine counts, 32, 40 and 48
among its examples. In 2023 it went from 32 machines to 96 by moving whole
partitions: 480 ÷ 32 = 15 a machine before, 480 ÷ 96 = 5 after.

**No measured share.** No passage we read gives a measured share of data
moved when a real system added a machine. The shares on this page are
arithmetic.

## How it fails

### One key takes most of the traffic

A hash spreads keys evenly. It does not spread requests, because every
request for one key goes to one partition. DynamoDB's documentation says
uneven requests create hot partitions, which are **throttled**: requests
above the partition's limit are refused.

Discord, a chat service, described the symptom in 2023. One busy channel's messages for one time window were one partition. Its
traffic slowed the machines that held it, and every query those machines
served became slower.

Splitting does not help. The DynamoDB paper says a partition with heavy
traffic to a single item will not benefit from a split, and CockroachDB's
documentation says the same of a range where one key takes 99% of the
traffic. Discord changed database and still put a service in front that
merges identical requests arriving together.

### One partition grows without limit

In its 2017 account, Discord first keyed messages by channel, so one
channel was one partition and grew for ever. Cassandra, its database then,
warned about partitions over 100 MB. Discord added a window of about ten
days to the key, so a partition became one channel for one window. The
cost: for a quiet channel, several windows must be
queried to collect enough messages.

### The map fails, and healthy partitions with it

AWS published a summary of a DynamoDB disruption that began on a Sunday,
20 September. The summary does not state the year.

Storage servers had to confirm with a metadata service, the keeper of the
map, which partitions they held. A brief network disruption made many ask at once. The lists had
grown, so some answers took longer than the servers' time limit. A server
with no answer stopped taking requests and asked again, which kept the
metadata service overloaded. The error rate settled at about 55%. From the
network disruption at 2:19 am to recovery for most customers at 7:10 am
was 4 hours 51 minutes.

## Going deeper

**"Consistent hashing" names more than one mechanism.** The ring is
one. Dynamo's paper moves to a different scheme: the hash space is cut
into equal fixed partitions that move whole. One reason it gives is that a machine
joining the ring made the others scan their stores for the keys to hand
over, where a fixed partition is transferred as one file. Ask which
mechanism a product means.

**An even ring takes many positions.** A 2014 paper from Google by John
Lamping and Eric Veach measured how evenly a ring shares the key space.
With 100 positions a machine, the standard error of a machine's share, as a
fraction of the average, was 0.0997; with 1,000 it was 0.0316. That is
about 10% and about 3%.

**A key in two parts is a middle path.** Only the first part is hashed.
Suppose the first part is the customer and the second the order date. In
DynamoDB, items with the same partition key are kept close together, sorted
by a second field, so one query can read a stretch of them in order.

## Check yourself

<details>
<summary>1. What does splitting by range make cheap and dear, and what does splitting by hash?</summary>

Range keeps neighbouring keys together, so reading a stretch touches few
machines, and a key that only grows sends every insert to the last range.
Hash spreads keys evenly, and a range read is likely to ask every machine.

</details>

<details>
<summary>2. A store places keys by hash mod 4 and adds a fifth machine. What share of keys changes machine, and what share had to?</summary>

The remainders repeat every 4 × 5 = 20 hashes, and only hashes 0 to 3 keep
their machine: 4 ÷ 20 = 20% stay and 80% move. The new machine needs a
fifth of the keys, 20%.

</details>

<details>
<summary>3. A chat store is split by a hash of the channel. A few machines are slow while the rest are idle, and adding machines changed nothing. What happened?</summary>

One channel takes most of the traffic. Every request for a key goes to one
partition, so a hash cannot spread it and a split cannot divide it.

</details>

## Read or watch next

- **Dynamo paper, sections 4.2 and 6.2** (about three pages of sixteen).
  The ring, virtual nodes, and why the authors moved to fixed partitions.
  Read; figures not seen.
  [Read](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)
- **Redis Cluster specification, "Key distribution model" and "MOVED
  Redirection"** (a few screens). Fixed slots, a map and a redirect, in
  full. Read in part.
  [Read](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/)
- **Notion, "Herding elephants"** (a blog post). Choosing a partition key
  and a count of partitions, first hand. Read in part.
  [Read](https://www.notion.com/blog/sharding-postgres-at-notion)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures inside the sources were not seen. Documentation versions
are those the sites served in December 2026.

| Source | Access | Used for |
|---|---|---|
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf), 2007, an author's own copy | partial read: sections 4.2 and 6.2 in full, the first paragraphs of 4.3, 4.5 and 6.4; figures not seen | The ring and the first machine clockwise, with a position larger than the key's; each machine answering for the stretch between the machine before it and itself; only neighbours affected; uneven shares from random positions; many positions per machine and the name virtual nodes; a client library that can skip forwarding; the move to fixed equal partitions, the scan and the file transfer |
| Karger and others, [Consistent Hashing and Random Trees](https://people.csail.mit.edu/karger/Papers/web.pdf), 1997, an author's own copy | partial read: the abstract, the opening of section 4, the definitions in 4.1, the construction in 4.2 | The name consistent hashing; a key moving to a new bucket and not between old ones |
| Chang and others, [Bigtable: A Distributed Storage System for Structured Data](https://research.google.com/archive/bigtable-osdi06.pdf), 2006, Google's copy | partial read: "Rows" in section 2, the opening of section 5, section 5.1, the paragraphs of 5.2 on splits | Rows in key order cut into ranges called tablets; short range reads needing few machines; the client library caching locations; a table starting as one tablet and splitting; a split committed by recording the new tablet in the table of locations; 100 to 200 MB |
| Apache Cassandra documentation, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html) | partial read: the three parts on consistent hashing, the token ring and multiple tokens per node | The name vnode; a new machine taking roughly equal data from the others. It also says that under modulo, adding a node may invalidate almost all mappings, which our arithmetic works out |
| MongoDB manual, [Hashed Sharding](https://www.mongodb.com/docs/manual/core/hashed-sharding/), shown as 9.0 | partial read: from the top through the comparison of hashed and ranged sharding | Hashed keys recommended for fields that only grow; range queries more likely sent to all shards; the name shard |
| MongoDB manual, [Data Partitioning with Chunks](https://www.mongodb.com/docs/manual/core/sharding-data-partitioning/), shown as 9.0 | full text read | The 128 MB default |
| MongoDB manual, [Sharded Cluster Balancer](https://www.mongodb.com/docs/manual/core/sharding-balancer-administration/), shown as 9.0 | partial read: the introduction, the first point of the internals, the migration thresholds, and the part on adding and removing shards (that part read by the fact checker) | The background balancer migrating data one range at a time, to even out the shards; a new shard having no data |
| MongoDB manual, [Router (mongos)](https://www.mongodb.com/docs/manual/core/sharded-cluster-query-router/), shown as 9.0 | partial read: the routing paragraphs | The router caching the map from the configuration servers |
| Redis, [Cluster specification](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/) | partial read: the parts on roles, key distribution, hash tags, the two redirections and live reconfiguration | 16384 slots; the slot as a function of the key; `MOVED` and the retry; `MOVED` again after a change; adding a machine as moving slots; multi-key commands only within one slot |
| The Vitess Authors, [Vindexes](https://vitess.io/docs/24.0/reference/features/vindexes/), v24.0 | partial read: from the mapping of column values through the lookup types | The separate lookup table, its extra write and its rows on other shards; two-phase commit named |
| Citus Data, [Concepts](https://docs.citusdata.com/en/stable/get_started/concepts.html) | partial read: nodes, coordinator and workers, sharding models, distributed data through shards, placements, co-location | PostgreSQL over several machines; two-phase commit named |
| Cockroach Labs, [Load-Based Splitting](https://www.cockroachlabs.com/docs/stable/load-based-splitting) and [Replication Controls](https://www.cockroachlabs.com/docs/stable/configure-replication-zones), v26.4 | partial read: the first page through choosing a split point; two rows of the second | One key with 99% of traffic, which a split does not help; a range split when it reaches its largest size, 512 MiB by default; the name range |
| Google Cloud, [Spanner schemas overview](https://cloud.google.com/spanner/docs/schema-and-data-model), updated December 2026 | partial read: choosing a primary key, database splits, load-based splitting | Growing keys sending inserts to one server |
| Amazon Web Services, DynamoDB Developer Guide, [Partitions and data distribution](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.Partitions.html) and [partition key design](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html) and [distributing your workload](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-uniform-load.html) | full text read | The internal hash function; items with one key kept close together, sorted by a second field; hot partitions and throttling |
| Elhemali and others, [Amazon DynamoDB](https://www.usenix.org/system/files/atc22-elhemali.pdf), USENIX ATC 2022 | partial read: the paragraph on partitions in section 3, the opening of section 4 and of 4.1, all of "Splitting for consumption" | A table divided for throughput and storage; what throttling means; a single hot item not helped by a split |
| Lamping and Veach, [A Fast, Minimal Memory, Consistent Hash Algorithm](https://arxiv.org/pdf/1406.2294), 2014 | partial read: the abstract, the introduction, the first paragraph of related work, the comparison of uniformity | The two standard errors. Its example of 10 shards grown to 12 makes the point that the least to move is the new machines' share |
| Sugu Sougoumarane, [Massively Scaling MySQL Using Vitess](https://www.infoq.com/presentations/vitess/), QCon San Francisco 2018 | partial read: passages of the official transcript on what Vitess is, routing and sharding concepts, and the order example; video not watched | Vitess as a sharding layer; a query without the key sent to all shards; the order example |
| Garrett Fidalgo, Notion, [Herding elephants](https://www.notion.com/blog/sharding-postgres-at-notion), 2021 | partial read: the opening, application-level sharding, the decisions on key and counts, the lessons | 480 on 32, 15 each; the reason for 480, with 32, 40 and 48 as its examples |
| Ganguli and others, Notion, [The Great Re-shard](https://www.notion.com/blog/the-great-re-shard), 2023 | partial read: the opening through the capacity decision, the division of schemas, the copy step; the cutover not read | 32 machines to 96, 15 to 5, whole partitions moved |
| Stanislav Vishnevskiy, Discord, [How Discord Stores Billions of Messages](https://discord.com/blog/how-discord-stores-billions-of-messages), 2017 | partial read: the requirements, the data modelling, the closing section | The channel as partition; the 100 MB warning; the ten-day window and its cost |
| Bo Ingram, Discord, [How Discord Stores Trillions of Messages](https://discord.com/blog/how-discord-stores-trillions-of-messages), 2023 | partial read: the part on hot partitions, the data services, the results | The hot channel slowing its machines; the service that merges requests; hot partitions after the change of database |
| Ganguli, Iaquinti, Zhou and Chacón, Slack, [Scaling Datastores at Slack with Vitess](https://slack.engineering/scaling-datastores-at-slack-with-vitess/), 2020 | partial read: the opening, the workspace design and its four problems, the first paragraphs on the new approach | Splitting by workspace; customers' shards reaching the largest hardware; hot spots beside an underused fleet |
| Amazon Web Services, [Summary of the Amazon DynamoDB Service Disruption](https://aws.amazon.com/message/5467D2/) | partial read: the context, the cause, the timeline to recovery, the corrective actions; sections on other services not read | The incident: the membership check, the grown lists, the time limit, the retries, about 55%, and the times 2:19 am and 7:10 am from which we took 4 hours 51 minutes |

**Our own reasoning, not taken from a source:**

- The wording of the short version. The fact under its first part is the
  sources': a query without the key goes to every shard (the Vitess talk).
  That the key is very hard to change is our judgement, from Slack's and
  Notion's accounts.
- The modulo example with twelve hashes, its 75%, 25% and 50%, the rule of
  1 in N + 1 and the reason given for it, the 91%, the 80% in the second
  self-check question, and the sentence that under modulo there is no
  separate map.
  Cassandra's documentation and the Lamping and Veach paper state the
  conclusion in words; the numbers are ours.
- The twelve-slot example. Redis Cluster's slots are the mechanism.
- The ring's worked case, with machines at 0, 4 and 8 and a fourth at 2,
  and the words "all from the next machine clockwise". The rule it follows
  is the Dynamo paper's.
- Sorting the ways to find the map into three, and the rules for moving
  less into three. Each one's content is sourced.
- The sentence that a redirect does not stop a request reaching the wrong
  machine first.
- The wording that a hash spreads keys and not requests. The fact is the sources':
  Dynamo's paper says even keys give even load only if access is not highly skewed,
  DynamoDB's guide warns against one heavily requested key value, and the DynamoDB
  paper says hot partitions come from traffic to a few items.
- The sentences that two partitions have two logs and either machine can
  fail alone, that a change across partitions should be treated as
  restricted or costly, that one change then writes to two shards, and
  that the key was chosen for the queries you had.
- That the machine count is not in the rule, that a split alone sends nothing
  elsewhere, and that whole ranges go to a new machine. Bigtable's paper: a split
  goes in its table of locations. MongoDB's: a new shard has no data; data moves a
  range at a time.
- The 2,048 ranges in a tebibyte, and the 4 hours 51 minutes. The divisions of 480 are written out by us; Notion states
  the 15 and the 5.
- Reading 0.0997 and 0.0316 as about 10% and about 3%, and the customer
  and order date as the two parts of a key.
- The three pictures. The hash placement in the second is made up.
- The three self-check questions and their answers.

We could not open the publisher's copy of the Karger paper, whose site
refuses automated readers; an author's copy was read. Posts by Figma and
Instagram on this subject could not be opened and nothing here rests on
them. Martin Kleppmann's book was not opened. The research notes do not
cover how two-phase commit works, or general names for the two kinds of
index over partitioned data, so the page gives neither. The research notes
for this page are kept in the project repository.
