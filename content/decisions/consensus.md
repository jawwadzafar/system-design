---
title: "When do you need consensus, and what do you use for it?"
slug: consensus
type: decision
stage: decisions
learned:
  - "Say whether a job needs consensus at all, by asking what two answers at once would cost."
  - "Choose between a write in a database you already run, a database that elects its own primary, and a coordination service."
  - "Work out how many members survive a failure during maintenance, and what one write to the group waits for."
summary: "Only where two answers at once would do harm you cannot put right afterwards. Then: one conditional write in a shared database; a database that elects its own primary; else a coordination service, kept small and off the request path. Never write your own."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/consensus/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/consensus/comprehension-1.md
last_reviewed: 2026-12-25
---

# When do you need consensus, and what do you use for it?

## The short answer

**Only where two machines acting on different answers to one question
would do harm you cannot put right afterwards.** Ask in order:

- No such harm: no consensus needed. Let the answer be briefly stale.
- Every machine that asks it shares one database you already run: no new
  system. Decide it there, with one conditional write.
- Which copy of a database is primary, and the product can elect its own
  by majority: let the database elect it.
- Anything else: a **coordination service** beside your system: three or
  five members, kept small and off the request path.

Never write your own.

## Before you read

- [How do machines agree on one answer?](../blocks/agreement.md) By
  **majority**; without one the group stops.
- [How do copies of data stay in step?](../blocks/replication.md) A
  **primary** takes the writes.
- [How do you make a retry safe?](idempotency.md) A **conditional write**
  applies only if its condition holds.

## In plain words

The [agreement step](../blocks/agreement.md) showed how a group keeps one
answer by majority.

The parcel tracker's courier has two depots, North and South, and one
spare van. Each depot's planning program may take it, and tells the other
when it does. Suppose the link between them is cut and both want van 12.

Each planner hears nothing, and cannot tell a cut link from a dead peer.
If planners take the van on silence, both take it: "who has van 12?" has
two answers at once, and one depot misses the collections it promised.
If they wait on silence, one crash blocks the van. A pair has no rule
safe both ways.

Three can do what two cannot. Keep the answer in a separate group of three
machines, and have both planners ask it who has the van. A cut that splits
three leaves two on one side, a majority, and only that side answers. The
planner that reaches it takes the van; the other, whichever it is, gets no
answer and waits.

![Top: the North planner and the South planner, with the link between them cut. Each hears nothing and cannot tell whether the other is dead. If each takes the spare van on silence, both hold van 12; if each waits on silence, one crash blocks it. Bottom: the same cut, with both planners asking a group of three members. The North planner reaches members 1 and 2, which are 2 of 3, a majority, so the group answers and North takes van 12. The South planner reaches only member 3, which is 1 of 3, too few, so it gets no answer and waits. Swap the sides and South takes it while North waits: either way, one holder at most.](../assets/consensus/a-pair-cannot-tell-three-can.svg)

*Our own example and drawing.*

Google's 2016 book *Site Reliability Engineering* finds that a pair of
servers cannot choose a leader correctly by heartbeats, regular "I am
alive" messages. It lists needs that are consensus in another form, among
them choosing a leader, knowing who is in a group, and locks. Our summary:
two machines each act on a belief the other does not hold, and the result
cannot be put right afterwards.

Consensus comes inside a product: a database that picks its own primary,
or a **coordination service**, a small store such as ZooKeeper, etcd or
Consul, run as its own group of machines to keep such answers for other
programs.

## When to choose what

### First: would two answers at once do harm you cannot put right?

The tracker shows each van on a map. If two servers disagree for a few
seconds about where van 7 is, the next position report corrects both. No
consensus needed. Let the answer be
[briefly stale](how-consistent.md).

Fly.io, a hosting company, wrote in 2022 that it stopped routing by load
and health from Consul: stale hints were enough.

### Then: does every machine that asks share one database?

Suppose both planners use the tracker's database, whose primary takes
every write. It can pick the winner. One row says who has the spare van;
North takes it like this:

```sql
UPDATE spare_vans
SET held_by = 'north'
WHERE van = 12
  AND held_by IS NULL;
```

The last line is the condition: the row changes only while nobody has the
van. If both try, the database runs one update first. The other
matches no row, so that planner knows it lost. No new system. The
reasoning is ours.

A role, such as leader, is a row too. By
[the step on locks](distributed-locks.md), another program may take it
only once the holder's time limit has run out, and each grant carries a
rising number, so the old holder's late writes can be refused.

The row is only as sound as the database's own choice of primary: the next
question.

### Otherwise: a product with consensus inside

**Which copy of a database is primary.** A row cannot settle this: the
copies are the database. MongoDB's manual says
members with a vote elect the primary by majority, and a primary that
reaches only a minority steps down. If the product can elect its own by
majority, let the database elect it. Our test: its documentation
describes such an election.

If it does not, this is "anything else". Patroni manages failover, the
switch to a new primary, for the database PostgreSQL. It keeps a **leader
key**, which the primary must keep renewing, in a coordination service of
three or five members.

**Anything else:** a leader among programs with no shared database, the
members of a group, a setting all must see alike. Use a coordination
service beside your system: three or five members, kept small and off the
request path:

- **Small data:** names, settings, who leads. Kilobytes an item.
- **Few writes:** one when a leader, member or setting changes. Never one
  per user request.
- **Off the request path:** no user request waits on a call to it.
  Programs read at start, then follow changes: etcd sends each one,
  through a **watch**.

![Two arrangements. On the request path: every user request makes the program ask the coordination service, so when the service is slow or down every request waits or fails. Off the request path: the program reads from the coordination service at start, is told of changes and keeps the last answer, so a user request is served without a call to the service, and when the service is down only changes wait.](../assets/consensus/off-the-request-path.svg)

*Our own drawing.*

These follow three of six criteria in a 2016 University at Buffalo
report, whose authors treat a broken one as grounds for a closer look, not
a ban. Our addition: decide ahead what each program does
while the service is unreachable. Carry on where a stale answer is safe,
such as a setting. Stop where it is not, such as leading.

**Never write your own.** That covers a protocol coded from a paper and a
scheme of heartbeats. Google's book says to use implementations that are
proven and extensively tested.

| What you find | Do |
|---|---|
| Two answers at once do no harm you cannot put right afterwards | No consensus needed. Let the answer be briefly stale |
| Harm, and every machine that asks shares one database you already run | No new system. Decide it there, with one conditional write. Only as sound as that database's choice of primary |
| Harm, which copy of a database is primary, and the product can elect its own by majority | Let the database elect it |
| Harm, and anything else | A coordination service beside your system: three or five members, kept small and off the request path. Five if it must survive a failure while one member is down for maintenance; otherwise three |
| Always | Never write your own |

### The decision in one picture

![Three questions in order. First: would two answers at once do harm you cannot put right afterwards? If no, no consensus is needed: let the answer be briefly stale. If yes, the second: does every machine that asks share one database you already run? If yes, no new system: decide it there, with one conditional write. If no, the third: is it which copy of a database is primary, and can the product elect its own by majority? If yes, let the database elect it. If no, it is anything else: a coordination service beside your system, three or five members, kept small and off the request path. Whichever branch: never write your own.](../assets/consensus/when-do-you-need-consensus.svg)

*Our rule; no source states it as a whole.*

## What it costs

- **A wait on every write.** etcd's documentation says no request finishes
  faster than a network round trip between members plus a forced write to
  disk, one finished before the reply.
- **Machines of its own.** etcd's hardware page says fast disks matter
  most: slow writes can make heartbeats time out and start an election.
  Kubernetes, which runs programs across machines and keeps its state in
  etcd, says to give etcd dedicated machines and never autoscale it.
- **A second system.** Kafka, a log broker, used ZooKeeper. Its project's
  proposal to stop lists the price: a second distributed system to learn,
  configure, secure and deploy, and state in two places that can disagree.
- **A stop you must plan for.** Without a majority the service takes no
  writes. Ours, from the step on locks: no leader can renew, and one that cannot renew must stop before its time limit ends. Patroni by default
  makes the primary read-only once it cannot renew its key: it cannot tell
  a broken network from a dead store.
- **Careful changes of members.** etcd's rules: one at a time, and remove
  a failed member before adding its replacement. It will not force-remove
  dead members: a majority lost for good means a new group from a
  snapshot.

## Rough numbers

**Three or five.** A majority is half the members, rounded down, plus one.
Our sums, the spare reached two ways:

| Members | Majority | May fail |
|---|---|---|
| 3 | 3 ÷ 2 = 1.5, down to 1; 1 + 1 = 2 | 3 − 2 = 1. Again: (3 − 1) ÷ 2 = 1 |
| 5 | 5 ÷ 2 = 2.5, down to 2; 2 + 1 = 3 | 5 − 3 = 2. Again: (5 − 1) ÷ 2 = 2 |

With one member down for maintenance, three can lose 1 − 1 = 0 more, and
five 2 − 1 = 1. ZooKeeper's guide for release 3.9.4 gives that reason for
five. Our rule: five if it must survive a failure while one member is down
for maintenance; otherwise three.

**What one write waits for.** etcd's performance page for version 3.6
gives working figures with no method. A round trip takes up to several
hundred microseconds inside a data centre and about 50 ms within the
United States. A forced write is often under 1 ms on a solid-state disk.
Our sum: under 1 + under 1 = under 2 ms in one data centre, and about
50 + 1 = 51 ms across the US. These are floors, not predictions.

## How it fails

### The majority is lost to load, not to dead machines

Elastic, a search software company, reported on a cloud outage of 4
February 2019. One region kept its system state in a three-member
ZooKeeper group, and engineers were replacing the group's hosts. After two
replacements, client connections failed and reconnected in bulk. The
leader was overwhelmed and shut down, and the group could not keep a
majority. After separate host faults, less client load restored it. The
region's deployments were partly or wholly unavailable, 02:50 to 09:28
UTC.

The report's own causes: health metrics that called the hosts healthy but did not show their state, and other components' dependence on the group.
Our reading: three members have no spare while one is being replaced.

*How it shows:* reconnects climb, then no leader. *Defence, ours:* five
members, and clients that reconnect slowly.

### An election does not finish

Stripe, a payments firm, reported its outage of 10 July 2019, naming no
database. Two nodes of one shard, a piece of a split database, had stalled
days earlier yet still passed health checks. When the shard's primary
failed, the shard could not elect a new one and took no writes. A restart
forced an election. Recovery: 27 minutes in.

Our lesson: a database that elects its own primary can still fail to
elect one.

*How it shows:* no primary, with nodes reported healthy. *Defence:*
Google's book says to watch for members that lag, whether a leader exists,
and how often it changes.

### A client mishandles a change of members

Monzo, a British bank, described its outage of 27 October 2017. Two weeks
before, it had grown its etcd group from three members to nine, three per
zone, to survive losing a zone and one more. On the day, routing
proxies missed an update about new instances of a service. Monzo later
traced this to a Kubernetes and etcd-client fault: after such a change,
requests can time out. Restarting the proxies then exposed a second,
different fault.

*Defence, ours:* rehearse a change of members with the real clients.

## Going deeper

**Three or five is argued.** Kubernetes's documentation recommends five
etcd members in production. MongoDB's manual calls three the standard.
ZooKeeper's guide says three is usually enough. They use the sums in
"Rough numbers" and differ on the default.

**A service or a library.** Google's 2006 paper on Chubby, its lock
service, argues for a service: a client can then make progress with one of
its own machines up, because the service supplies the voters. Kafka went
the other way. Its proposal keeps metadata in Kafka itself, and a talk
published in 2020 by Colin McCabe of Confluent puts a Raft group of three
nodes, maybe five, in it. That was a plan; we could not read the
finished feature's documentation.

A library is not a product. etcd's Raft library leaves the network and the
disk to the program that embeds it. Jepsen, a project that tests
databases, reported 21 issues in June 2020 in unreleased builds of a Raft
module for Redis, a cache; all but one seem fixed.

**Across regions.** etcd's hardware page says to keep members in one data
centre where possible, and Consul's reference architecture keeps one
cluster inside a region. Spanner, Google's database, spans regions: it
replicates each piece of its data with Paxos, another protocol, and adds
read-only replicas that do not vote. A second region is a later step.

**Tested by outsiders.** Jepsen's 2020 report on etcd 3.4.3 found reads,
writes and transactions correct under its faults, and its locks not. It
adds that tests show bugs, not their absence.

## Check yourself

<details>
<summary>1. When do you need consensus, and what do you use?</summary>

Only where two answers at once would do harm you cannot put right
afterwards. Then, in order: one conditional write in a database every
machine that asks already shares; a database that elects its own primary
by majority; else a coordination service of three or five members, kept
small and off the request path. Never write your own.

</details>

<details>
<summary>2. A cinema's price updater runs on three machines; only one may push prices. All three use the bookings database. Install etcd?</summary>

No. Two pushers would do harm, but every machine that asks shares one
database you already run. No new system: decide it there, with one
conditional write.

</details>

<details>
<summary>3. A three-member coordination service has one member down for patching. Another's disk fails and writes stop. What went wrong?</summary>

Three survive 3 − 2 = 1 failure, and maintenance used it: 1 − 1 = 0. Five
survive 5 − 3 = 2, leaving 2 − 1 = 1. Five if it must survive a failure
while one member is down for maintenance; otherwise three.

</details>

## Read or watch next

- **Google, *Site Reliability Engineering*, chapter 23** (long). Three
  failures without consensus, then how many members and where.
  Read in part.
  [Read](https://sre.google/sre-book/managing-critical-state/)
- **Ailijiang, Charapko and Demirbas, "Consensus in the Cloud"** (about 10
  pages). Six criteria for using a coordination service. Read in part.
  [Read](https://cse.buffalo.edu/tech-reports/2016-02.pdf)
- **Elastic, "Elastic Cloud Incident Report: February 4, 2019"** (a few
  pages). A small group losing its majority, hour by hour. Read in part.
  [Read](https://www.elastic.co/blog/elastic-cloud-incident-report-feburary-4-2019)

## Sources

What each source was used for, and how much of it we read. We watched no
talk: one was read in part through its official transcript. Pictures and
charts in the sources were not seen. Documentation without a version is as
its site served it on 25 December 2026; vendors' limits and
recommendations change.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [ch. 23, Managing Critical State](https://sre.google/sre-book/managing-critical-state/), 2016 | partial read: the opening recommendation, the three case studies, the section on deploying consensus systems and the section on monitoring; figures not seen | The verdict that a pair of servers cannot choose a leader correctly by heartbeats; the needs that are consensus in another form; proven and extensively tested implementations; what to watch |
| Ailijiang, Charapko and Demirbas, [Consensus in the Cloud: Paxos Systems Demystified](https://cse.buffalo.edu/tech-reports/2016-02.pdf), University at Buffalo technical report, 2016 | partial read: abstract, introduction, the six criteria, the section on use patterns, one later subsection; the protocol section, tables and figure not read | The criteria on the critical path, write rate and data size; a broken criterion as grounds for a closer look |
| Thomas Ptacek, Fly.io, [A Foolish Consistency: Consul at Fly.io](https://fly.io/blog/a-foolish-consistency/), 2022 | partial read: the opening, passages found by search, and the last three sections | Routing by gossiped load and health hints, not Consul's: stale hints were enough |
| MongoDB, [Replica Set Elections](https://www.mongodb.com/docs/manual/core/replica-set-elections/) and [Replica Set Deployment Architectures](https://www.mongodb.com/docs/manual/core/replica-set-architectures/) | partial read: passages found by search on elections, partitions and voting members | Election of the primary by a majority of voting members; a primary that reaches only a minority stepping down; three members as the standard deployment |
| Patroni project, [Introduction](https://patroni.readthedocs.io/en/latest/README.html) and [DCS Failsafe Mode](https://patroni.readthedocs.io/en/latest/dcs_failsafe_mode.html), latest tree | partial read: of the first, the paragraph on cluster size; of the second, the problem, the reasons and the mode | Managing failover for PostgreSQL; the leader key kept in a coordination service and renewed by the primary; three or five members for that service; demoting the primary to read-only by default, and why |
| Apache ZooKeeper, [Overview](https://zookeeper.apache.org/doc/r3.9.4/zookeeperOver.html), release 3.9.4 | partial read: five sentences found by search | ZooKeeper as a coordination service; items of bytes to kilobytes |
| etcd, [etcd versus other key-value stores](https://etcd.io/docs/v3.6/learning/why/), documentation for v3.6 | partial read: passages found by search, among them the sections on metadata and on coordination | etcd and Consul as stores of this kind |
| etcd, [Performance](https://etcd.io/docs/v3.6/op-guide/performance/), documentation for v3.6, page last modified April 2023 | full text read | The floor under a request; the round-trip and disk figures |
| etcd, [Hardware recommendations](https://etcd.io/docs/v3.6/op-guide/hardware/), documentation for v3.6, page last modified December 2024 | full text read | Fast disks mattering most; slow writes, heartbeat timeouts and elections; one data centre where possible |
| etcd, [Runtime reconfiguration](https://etcd.io/docs/v3.6/op-guide/runtime-configuration/) and [Design of runtime reconfiguration](https://etcd.io/docs/v3.6/op-guide/runtime-reconf-design/), documentation for v3.6 | full text read | One member at a time; removing a failed member before adding; a lost majority needing a new group; no forced removal of dead members |
| etcd, [Disaster recovery](https://etcd.io/docs/v3.6/op-guide/recovery/), documentation for v3.6 | partial read: all the prose; the command listings not read | Rebuilding from a snapshot |
| Apache ZooKeeper, [Administrator's Guide](https://zookeeper.apache.org/doc/r3.9.4/zookeeperAdmin.html), release 3.9.4 | partial read: the section on designing a deployment, three settings, the start of maintenance, and things to avoid | Three as usually enough; five for a failure during maintenance |
| Kubernetes, [Operating etcd clusters for Kubernetes](https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/) | partial read: prerequisites, resource requirements, the single and multi-node paragraphs, the opening on backups, scaling out | Kubernetes keeping its state in etcd; dedicated machines; no autoscaling; five members in production |
| Colin McCabe, Apache Kafka, [KIP-500: Replace ZooKeeper with a Self-Managed Metadata Quorum](https://cwiki.apache.org/confluence/display/KAFKA/KIP-500%3A+Replace+ZooKeeper+with+a+Self-Managed+Metadata+Quorum), updated 2020 | partial read: the motivation section | The price of a second system; state in two places; metadata kept in Kafka itself |
| Colin McCabe, Confluent, [Kafka Needs No Keeper](https://www.infoq.com/presentations/kafka-zookeeper/), talk, published 2020 | partial read of the official transcript: about the first 60% in order, the rest as passages found by search. Not watched | A Raft group of three nodes, maybe five, in Kafka: a plan |
| HashiCorp, [Consul reference architecture](https://developer.hashicorp.com/consul/tutorials/production-vms/reference-architecture) | partial read: recommended architecture, hardware sizing, network latency, the start of scaling | One cluster kept inside a region |
| Elastic, [Elastic Cloud Incident Report: February 4, 2019](https://www.elastic.co/blog/elastic-cloud-incident-report-feburary-4-2019), 2019 | partial read: opening, background, the whole timeline, root cause, resolution, the first line of impact; follow-up actions not read | The February 2019 outage |
| Stripe, [Root cause analysis: significantly elevated error rates on 2019-07-10](https://stripe.com/rcas/2019-07-10), 2019 | partial read: summary, both timelines, the root cause through the first event; remediation not read | The July 2019 outage |
| Monzo, [post-mortem of the outage of 27 October 2017](https://community.monzo.com/t/resolved-current-account-payments-may-fail-major-outage-27-10-2017/26296/95), 2017 | partial read: the component descriptions, the timeline to mid-afternoon, the paragraph on the client bug, two follow-up actions | The October 2017 outage, and the earlier growth from three members to nine |
| Mike Burrows, [The Chubby lock service for loosely-coupled distributed systems](https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/), 2006 | partial read: by the researcher of step 20, not reopened by the writer of this page; the abstract, section 1, the rationale, and parts of three other sections. Section 2.1 was re-read by the fact checker in round 1 | The argument for a service |
| etcd project, [raft README](https://raw.githubusercontent.com/etcd-io/raft/main/README.md), main branch | full text read | Network and disk left to the embedding program |
| Kyle Kingsbury, Jepsen, [Redis-Raft 1b3fbf6](https://jepsen.io/analyses/redis-raft-1b3fbf6), 2020 | partial read: abstract and discussion | 21 issues in unreleased builds, one left open |
| Kyle Kingsbury, Jepsen, [etcd 3.4.3](https://jepsen.io/analyses/etcd-3.4.3), 2020 | partial read: abstract, background, test design, the first findings, discussion | Reads, writes and transactions correct under test; locks not; etcd's watches as the feature that delivers each change; tests showing bugs, not their absence |
| Google Cloud, [Spanner: Replication](https://cloud.google.com/spanner/docs/replication), updated December 2026 | partial read: passages found by search on Paxos, voting and read-only replicas | Paxos for each piece of data; read-only replicas that do not vote |

**Our own reasoning, not taken from a source:**

- The rule as a whole: the test of harm you cannot put right afterwards,
  the three questions in their order, the table and the picture. The test
  is our summary of the book's three cases.
- The two depots and the spare van, the choice between taking and waiting
  on silence, and the group of three that both planners ask. That
  heartbeats cannot settle a leader for a pair is the book's verdict,
  credited in the text; the majority rule is the agreement step's.
- Deciding in a database every asker shares, the `spare_vans` row and its
  update, and that the row is only as sound as the database's choice of
  primary. The consensus sources we read do not say this. That a role
  needs a time limit and a rising number is the step on locks'.
- Checking a product's documentation for an election of the primary by a
  majority, as the test for the third question.
- "Never write your own" as a standing rule that also covers heartbeat
  schemes. The book gives the grounds.
- The three meanings of "kept small and off the request path" as a list.
  The Buffalo report supplies three criteria; kilobytes an item is
  ZooKeeper's description of itself. Deciding ahead what each program does
  while the service is unreachable is ours, as is that a leader unable to renew must stop before its time limit ends, which follows the
  step on locks.
- Choosing five if the service must survive a failure while one member is
  down for maintenance, and otherwise three. ZooKeeper's guide gives the
  reason for five; the rule for choosing is ours.
- Every sum under "Rough numbers": the majorities, the spare reached two
  ways, the spare during maintenance, and the floors of under 2 ms and
  about 51 ms. The inputs are the sources'.
- Reading Elastic's outage as three members with no spare; the lesson
  drawn from Stripe's; the two defences marked as ours; the "how it
  shows" lines.
- "A library is not a product."
- The van map, all three drawings, and the cinema and patching scenarios
  in "Check yourself".

**Left out because we could not verify it:** measured failover times for a
coordination service in production; a measured cost of adding consensus to
a write path, the same system with and without; a first-party account of a
group that lost its majority for good, or of a forced recovery and what it
lost; a current independent test of ZooKeeper or of Consul; how Kafka's
finished replacement for ZooKeeper is sized and run; size limits for
Consul's store. HashiCorp's own site and Kafka's documentation did not
serve their text to us, and nothing here rests on them. The research notes
for this page are kept in the project repository.
