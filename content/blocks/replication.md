---
title: "How do copies of data stay in step?"
slug: replication
type: building-block
stage: building-blocks
learned:
  - "Say where a write is when the leader answers, under asynchronous and synchronous copying, and what each risks."
  - "Trace a failover step by step, and name the writes it loses and how two leaders arise."
  - "Check whether a write quorum and a read quorum overlap, and say what the overlap does not guarantee."
summary: "A leader sends its log to followers that replay it; a copy is either a little behind or the write waited for it, and replacing a dead leader is where copies lose data."
minutes: 14
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/replication/fact-check-3.md
comprehension: pass       # round 2, 2026-12-24, reviews/replication/comprehension-2.md
last_reviewed: 2026-12-24
---

# How do copies of data stay in step?

## The short version

**A copy of your data is either a little behind, or your write waited for
it.**

Keeping the same data on several machines is called replication. Often
one machine, the leader, takes every write and sends its log to the
others, which replay it. If the leader answers you before another machine
has the change, a crash can lose a write you were told was saved. If it
waits, every write is slower, and can stall when the other machine is
unreachable.

Replacing a dead leader is called failover. It is where copies lose data.

## Before you read

- [How does a database store and find data?](how-databases-work.md): each
  change is flushed to a log before the database says "committed".
- [What can go wrong between two machines?](unreliable-networks.md): a
  timeout is a guess, silence cannot tell a slow machine from a dead one,
  and a call can end in "unknown".

## In plain words

**Replication** means keeping a copy of the same data on several machines.
Each copy is a **replica**. The manuals of the databases MySQL and MongoDB,
and Martin Kleppmann's lecture notes for a University of Cambridge course
on distributed systems, give three reasons to do it.

- **Survive losing a machine.** If one replica fails, the others still
  have the data.
- **Serve more reads.** Requests that only fetch data can be spread over
  the copies.
- **Be nearer to users.** Copies can sit in different parts of the world,
  close to the people who read them.

If the data never changed, you would copy it once and be done. Kleppmann's
notes say where the difficulty lies: in managing changes to the data.

In a widely used arrangement, one replica is the **leader** and every
write goes to it. The others are **followers**. The leader sends them its
changes, and they apply those changes in the same order.

![A client sends every write to one machine, the leader, which adds it to its log. The leader sends the log to two followers, and each follower replays it, so all three machines apply the same changes in the same order.](../assets/replication/leader-and-followers.svg)

*One leader, two followers. Our own drawing.*

Products name the two roles differently: primary and standby in
PostgreSQL, source and replica in MySQL, primary and secondary in MongoDB.

Two things decide how such a system behaves: whether the leader waits for a
follower before it answers you, and what happens when the leader dies.

## How it works

### The leader's log is what gets copied

A database flushes each change to a log, and after a crash redoes the
changes from that log. Replication reuses it. PostgreSQL's manual describes a standby as a server in
continuous recovery: it applies the primary's log as it arrives, without
end, where a crashed server would do so once.

MySQL and MongoDB do the same with logs of their own.

One leader gives one order. Kleppmann's notes give the reasoning: replicas
that start in the same state and apply the same changes in the same order
end in the same state, provided each change gives the same result wherever
it runs. MySQL's manual warns that a SQL statement whose result can vary,
such as a `DELETE` with a `LIMIT` and no `ORDER BY`, is hard to replicate.
Its default is to copy the changed rows, not the statement.

### The leader answers before a copy has the change, or after

What matters is where the change is when the leader says "committed".

**On the leader only.** The leader answers once the change is in its own
log and sends it on afterwards. This is **asynchronous** replication, the
default in PostgreSQL and MySQL. PostgreSQL's manual states the risk: if
the primary crashes, some committed transactions may not have reached the
standby, and the loss grows with the delay between the two.

**On the leader and on a follower's disk.** The leader holds its answer
until a follower has flushed the change. This is **synchronous**
replication. In PostgreSQL's account, data is then lost only if both
machines crash together. The price is that every commit waits at least one
network round trip, and that a commit may never complete if the standby it
is waiting for has crashed.

**In between: wait for one of several, for a while.** MySQL's
**semi-synchronous** mode waits until at least one replica has received
the change and flushed it, not until all have, and not until any has
replayed it. If no replica acknowledges within a time limit, the leader
goes back to asynchronous copying until one catches up. MongoDB can wait
for a majority of its members to have the change, and calls that a
majority write.

![A timeline of one write in five steps. The client sends a write, the leader flushes it to its own log, the leader sends the log record, the follower flushes it to its own log, and the follower replays it. An asynchronous leader answers the client after step 2. A synchronous leader answers after step 4. If the leader dies between those two points, the asynchronous client has been told committed and the follower may not have the write, while the synchronous client has no answer yet and nothing it was promised is missing.](../assets/replication/when-the-client-is-answered.svg)

*One write, two places to answer. Our own drawing.*

The synchronous client that got no answer cannot tell what happened. The
follower may have flushed the change before the leader died, or may not,
so the write may or may not survive. The networks step called this outcome
"unknown".

Step 5 is separate from step 4. In PostgreSQL only the strictest setting
waits until the standby has replayed the change, so that queries there see
it.

### A follower is a moment behind

The delay between a commit on the leader and its appearing on a follower is
**replication lag**. Because of it, a reader sent to a follower can see two
odd things.

- **Its own write is missing.** A client writes on the leader, reads from a
  follower straight away, and the change is not there yet. To the client,
  Kleppmann's notes say, the value looks lost.
- **Time goes backwards.** A client reads from one follower and then from a
  more lagged one. It sees newer data, then older.

Living with lag is the subject of two later pages:
[Should you add read replicas?](../decisions/read-replicas.md) and
[How fresh do reads need to be?](../decisions/how-consistent.md)

### When the leader dies, four things must happen

1. **Notice.** A follower sees only silence, which is not proof. MongoDB's
   members send each other heartbeats
   every two seconds and mark a member unreachable after ten. PostgreSQL's
   manual says it ships no software to identify a failed primary.
2. **Choose a new leader.** MongoDB lets a member become primary only if a
   majority votes for it and no member it can see has a newer log. Choosing
   a leader safely is the subject of a later step, on how machines agree.
3. **Move the writers.** Clients must be sent to the new leader.
   PostgreSQL's manual mentions moving an IP address. GitHub, the code
   host, described in 2018 a proxy that is told which machine leads.
4. **Deal with the old leader.** Whatever it committed and had not sent is
   not on the new leader. When a former MongoDB primary rejoins, it reverts
   those writes, which MongoDB calls a rollback.

![Two log rows before a failover and two after. Before, the leader's log holds writes 1 to 7 and the follower's holds 1 to 5; writes 6 and 7 were answered as committed and not yet sent. After the leader dies, the follower becomes the new leader and takes two new writes in positions 6 and 7, written in term 2. The old leader's log still holds its own 6 and 7, written in term 1. The entries differ on the two machines, and the old leader's must be undone before it rejoins.](../assets/replication/failover-loses-writes.svg)

*What a failover loses. Illustrative; our own drawing.*

The **term** in the picture is a counter that goes up at each election.
"How it fails" shows its use.

### Two other shapes, in outline

**Several leaders.** More than one machine accepts writes, so two of them
can change the same item at the same time: a **conflict**. Here are three ways out. Keep the write with the later timestamp and discard
the other, which Kleppmann's notes label data loss. Keep both and let the
application merge them, as Dynamo, Amazon's key-value store, did for
shopping carts in its 2007 paper. Or put all transactions in one agreed
order and roll back the second of two that touch the same row, as MySQL
Group Replication does.

**No leader.** Each item is stored on N replicas. A write is sent to all of
them and succeeds when W have answered; a read returns when R have
answered. If W + R is more than N, the replicas that took the write and
those that answered the read share at least one machine, so the read sees
that write or a later one. With N = 3 and W = R = 2: 2 + 2 = 4, which is
more than 3. Such a set of replicas is called a **quorum**: the W that must
answer a write are the write quorum, the R that must answer a read the read
quorum.

Stored values carry a version, so that answers can be compared. In
Cassandra, a database of this shape, it is a timestamp and the later one
wins. Dynamo returns every version that is not an ancestor of another.
"Going deeper" lists what the overlap does not guarantee.

## What it costs

- **Slower writes, if you wait.** At least one network round trip is added
  to every commit.
- **Stalled writes, if you wait and the follower is gone.** Kafka's
  documentation says so of its minimum number of in-sync
  copies, those caught up with the leader: below it, writes that
  ask for every in-sync copy are refused.
- **Lost writes, if you do not wait.** The amount is whatever the leader
  had not sent.
- **Old answers from followers.**
- **No more room for writes.** In MySQL's description each replica executes
  every change it copies. So copies add room for reads only, as the page on
  read replicas works out.
- **Disk on the leader.** Without a log archive, a PostgreSQL primary may discard old log before
  a standby has received it, and the standby must then be rebuilt from a
  full copy. Telling the primary to keep the log risks filling its disk.
- **A procedure to practise.** PostgreSQL's manual says switching leaders regularly also tests the failover. After a failover, it notes, there is one
  copy until a new standby is built.

## Rough numbers

Each figure is one vendor's manual or one organisation's report.

| What | Figure | Where and when |
|---|---|---|
| Lag, asynchronous | typically under one second | PostgreSQL 19 manual, if the standby can keep up; not a measurement |
| Semi-synchronous time limit | 10 seconds by default | MySQL 8.4 manual |
| Electing a new primary | median should not typically exceed 12 seconds | MongoDB manual, shown as version 9.0; an expectation, at default settings |
| Outage in an automated failover | 10 to 13 seconds in most cases, up to 25 | GitHub on MySQL, June 2018 |

**What asynchronous copying loses.** The loss at failover is about the
write rate times the lag at that moment. Suppose 500 writes a second and
0.2 seconds of lag: 500 × 0.2 = 100 writes. Both inputs are illustrative.
In October 2018 GitHub counted 954 writes that had not
been copied, on one of its busiest groups of servers.

**No general figure.** No passage we read gives a vendor-neutral
measurement of a follower's lag under load, or a failover time for PostgreSQL itself.

## How it fails

### A failover works as designed and still strands writes

GitHub's own account of October 2018: network maintenance cut one link for
43 seconds. Software that managed failover
promoted replicas on the far side of the cut. The old leaders held a brief
period of writes that had never been copied, and the new leaders then took
writes of their own. Each side had writes the other lacked. Service was
degraded for 24 hours and 11 minutes.

### A slow leader is taken for a dead one

GitHub described this in September 2012. A schema change put heavy load on
the leader, and its health checks failed. The cluster manager moved the
role to another node. That node's in-memory cache was cold, so it failed
its checks in turn, and the role moved back.

The next day the manager's nodes rejected each other's messages and held
two elections without coordinating. One made a leader of a node known to be
out of date. It led for seven minutes. The application used identifiers
issued by MySQL to find data in a second store, and those issued in that
window did not line up across the two. As a result 16 private repositories
were reachable by the wrong people.

### Two machines both believe they lead

A leader judged dead may be slow, cut off or paused. If it carries on
taking writes after another is promoted, the copies diverge. This is
**split brain**. PostgreSQL's manual warns of it: "both systems think they
are the primary, which will lead to confusion and ultimately data loss".

One defence is to shut the old leader down by force, which PostgreSQL's
manual leaves to you: you need a way to tell the old primary it no longer
leads. Google's Site Reliability Engineering book gives a case where two
servers, each set to shut the other down, both fire on a slow network. The
pair ends with both active, or both down.

The other defence makes the old leader's messages fail, by checking the
term. Two sources say who checks.

- **A follower checks what it is sent.** Jepsen, which tests databases,
  says this of Raft, an agreement protocol that MongoDB's newer one borrows
  from: a secondary accepts writes only from the most recent primary and
  ignores older terms. Its 2017 analysis found MongoDB builds skipping it,
  since fixed.
- **The leader asks before it acts.** In the protocol in Kleppmann's
  lecture notes, a leader checks before each decision that a quorum of
  followers knows of no leader with a later term.

Kleppmann's 2016 post on locks has the same check for a lock: a number
that goes up each time the lock is granted is sent with every write, and
storage rejects a write whose number is lower than one it has seen. He
calls it a **fencing token**.

Neither check covers what an old leader answers alone. MongoDB's
manual says two nodes may both believe they are primary for a while, and a
former primary that has not noticed still serves its clients. Their reads
may be stale. Only the real primary can complete a majority write, and the
other's writes will be rolled back.

## Going deeper

**What W + R > N does not give.**

- It is promised "under normal operation", in the words of a 2012 paper on
  quorum staleness by Peter Bailis and co-authors. Dynamo sends a write to
  the first N healthy machines, which may be stand-ins that a later read
  does not ask. The Dynamo paper calls this a sloppy quorum.
- A write reported as failed may still be stored. Riak, a Dynamo-style
  database, documents it for its strict setting: if too few of an item's
  own replicas answer, those reached still keep the write.
- A read can still go backwards. Kleppmann's notes show one client reading
  a new value while a write is in flight, and a second client, starting
  later, reading the old one from a different pair of replicas.
- Overlap is a setting. Bailis's paper records that in 2012 Cassandra
  defaulted to N = 3 with W = R = 1. That is
  1 + 1 = 2, not more than 3.

**The wrong rule for choosing a leader.** Jepsen's analysis explains why
choosing the longest log, or the latest timestamp, fails. A cut-off leader keeps appending writes
nobody acknowledged, and can end with more of them, or a later clock time.
MongoDB's newer protocol compares the term first.

**Automatic or human.** After its 2012 outages GitHub made failover of its main
database start only by hand. By 2018 it ran automatic failover again. Google's book argues that when the network is too bad for machines to agree on a leader, a human is likely no better placed.

Ordering two writes without trusting clocks belongs to a later step, on
time and order.

## Check yourself

<details>
<summary>1. A leader can answer before or after a follower has the change. What does each choice risk?</summary>

Before: if the leader dies, a write the client was told is committed may be
on no other machine. After: every write waits at least a round trip, and
stalls if the follower is gone.

</details>

<details>
<summary>2. A leaderless store keeps N = 5 copies, with W = 2 and R = 3. Is a read sure to meet the latest acknowledged write in normal operation? What is the smallest change that makes it so?</summary>

No. 2 + 3 = 5, which is not more than 5, so the two sets can miss each
other. Raise W to 3, or R to 4: either sum is 6.

</details>

<details>
<summary>3. After a failover, customers report orders that were confirmed and are now missing. The old leader, restarted, holds rows the new one lacks. What happened?</summary>

Replication was asynchronous. The old leader answered "committed" for
writes it had not sent, and the follower was promoted without them. They
exist only on the old leader, and are undone there before it rejoins.

</details>

## Read or watch next

- **Martin Kleppmann, Distributed Systems lecture notes, chapter 5** (about
  nine pages). Quorums and why a leader gives order, from first
  principles. We read the chapter; the videos were not watched.
  [Read](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf)
- **PostgreSQL manual, "Synchronous Replication" and "Failover"** (two
  short sections). What waiting buys, and what the database does not do
  for you. Read in full.
  [The first](https://www.postgresql.org/docs/current/warm-standby.html),
  [the second](https://www.postgresql.org/docs/current/warm-standby-failover.html)
- **GitHub, "GitHub availability this week"** (8 minutes). Three failover
  faults in one candid report. We read the incident sections.
  [Read](https://github.blog/news-insights/the-library/github-availability-this-week/)
- **Apache Kafka design documentation, "Replication"** (roughly 2,500
  words). The in-sync set against majority voting. Read in full.
  [Read](https://kafka.apache.org/44/design/design/)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures inside the sources were not seen. Manual versions are those
the sites served in December 2026.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL manual, [Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html), version 19 | partial read: the introduction, standby operation, streaming replication and its monitoring, the opening of replication slots, cascading replication, all of synchronous replication and read-your-writes consistency; other parts not read | A standby in continuous recovery; the names primary and standby; asynchronous as the default, what a crash loses and the loss growing with the delay; synchronous commit, loss only if both crash, the round trip, the commit that may never complete; lag typically under one second; discarded log, the rebuild and the risk to the primary's disk |
| PostgreSQL manual, [Failover](https://www.postgresql.org/docs/current/warm-standby-failover.html), version 19 | full text read | No software to identify a failed primary; moving an IP address; needing a way to tell the old primary; the quotation on two primaries; shutting the old primary down by force; one copy after failover; switching regularly as a test |
| PostgreSQL manual, [Write Ahead Log settings](https://www.postgresql.org/docs/current/runtime-config-wal.html), version 19 | partial read: the `synchronous_commit` entry and one other entry | Only `remote_apply` waiting for replay |
| PostgreSQL manual, [Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html), version 19 | full text read | The log flushed first and redone after a crash |
| MySQL 8.4 manual, [Replication](https://dev.mysql.com/doc/refman/8.4/en/replication.html) | full text read: the chapter-opening page | Spreading reads; distant copies; asynchronous as the default; the names source and replica |
| MySQL 8.4 manual, [Semisynchronous Replication](https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html) and its configuration page | full text read: both pages; the installing and monitoring pages not opened | What semi-synchronous waits for; the fallback and its 10-second default |
| MySQL 8.4 manual, [Replication Implementation](https://dev.mysql.com/doc/refman/8.4/en/replication-implementation.html) and Replication Formats | partial read: the two opening pages and part of the page on statement and row formats | The binary log copied and executed by each replica; statements that are hard to replicate; rows as the default |
| MySQL 8.4 manual, [Switching Sources During Failover](https://dev.mysql.com/doc/refman/8.4/en/replication-solutions-switch.html) | partial read: from the start through promoting a replica | Clients redirected to the new leader |
| MySQL 8.4 manual, [Group Replication](https://dev.mysql.com/doc/refman/8.4/en/group-replication-summary.html) | partial read: the first five paragraphs | One agreed order and rolling back the second transaction |
| MongoDB manual, [Replication](https://www.mongodb.com/docs/manual/replication/), [Rollbacks](https://www.mongodb.com/docs/manual/core/replica-set-rollbacks/) and [Elections](https://www.mongodb.com/docs/manual/core/replica-set-elections/), [Write Concern](https://www.mongodb.com/docs/manual/reference/write-concern/), version shown as 9.0 | partial read: Replication from the start through read preference, with its first footnote; the other two pages whole; the opening of the Write Concern page | Surviving the loss of a server; more read capacity; copies in other data centres; the log copied by secondaries; heartbeats, the ten seconds and the 12-second expectation; who may become primary; the rollback; the majority write; two nodes believing they are primary, the stale reads and the rolled-back writes |
| Apache Kafka documentation, [Design: Replication](https://kafka.apache.org/44/design/design/), version 4.4 | full text read of that section; the rest of the page not read | Writes refused below the minimum in-sync count |
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: all of chapter 5, the opening of chapter 6 and two passages around slides 109 to 110 and 132 to 134 | The definition of replication and where its difficulty lies; copies near users; same changes in the same order; the leader and followers; the write that looks lost; last write wins as data loss; the quorum rule, the overlap, the read and write quorum and N = 3 with 2 and 2; the quorum read that goes backwards; the term as a counter that goes up at each election; the leader checking with a quorum for a later term; timestamps telling which read answer is newer |
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf), 2007, an author's own copy | partial read: the abstract, sections 4.3 to 4.6, the opening of section 6, and passages in sections 2.3, 4.7 and 6.3 | Keeping both versions for the application to merge; returning versions that are not ancestors of one another; N, R and W; the first N healthy machines and the sloppy quorum |
| Apache Cassandra documentation, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), undated | partial read: the overview, data versioning, replica synchronization and tunable consistency | Writes sent to all replicas; the overlap rule; the later timestamp winning |
| Riak KV documentation, [Replication Properties](https://docs.riak.com/riak/kv/latest/developing/app-guide/replication-properties/index.html), version 2.2.3 | partial read: the introduction, the parameter table, and the parts on R, W, primary reads and writes | A write under the strict setting that is reported failed and still kept |
| Bailis and others, [Probabilistically Bounded Staleness for Practical Partial Quorums](http://www.bailis.org/papers/pbs-vldb2012.pdf), 2012, an author's own copy | partial read: the abstract and sections 1, 2.2, 2.3 and 5.6 | "Normal operation"; Cassandra's 2012 default; the term Dynamo-style. None of its staleness figures is used |
| Kyle Kingsbury, Jepsen, [MongoDB 3.4.0-rc3](https://jepsen.io/analyses/mongodb-3-4-0-rc3), 2017 | partial read: the abstract, sections 1 to 3 and the start of section 4; fact checker 1 read part of section 4; those of rounds 2 and 3 read it all. The analysis was funded by MongoDB | Why the longest log and the latest timestamp fail; the term compared first; in Raft, secondaries ignoring older terms; MongoDB builds that did not |
| Google, *Site Reliability Engineering*, [Managing Critical State](https://sre.google/sre-book/managing-critical-state/), 2016 | partial read: the three case studies and the paragraphs around them; the body of the chapter not read | Two servers shutting each other down; a human being no better placed |
| Martin Kleppmann, [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html), 2016 | partial read: the passage on a paused lock holder and the section on fencing | The fencing token; a paused holder. The description of the fencing token rests on this post alone |
| Warner, GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | partial read for this page: the summary, the background, the first 21 minutes of the timeline, the section on data inconsistencies and two follow-up items. Read in full for the page on read replicas | The 2018 incident; the 954 writes; the failover tool behaving as configured |
| Newland, GitHub, [GitHub availability this week](https://github.blog/news-insights/the-library/github-availability-this-week/), 2012 | partial read: the opening, the background, both days' accounts and the summary of causes; two later sections not read | The 2012 incident; failover started only by hand |
| Noach, GitHub, [MySQL High Availability at GitHub](https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/), 2018 | partial read: eight passages, among them failure detection, semi-synchronous replication, limitations and results; the fact checker (round 1) also read the opening and the section on the flow; the conclusion not read | The 10 to 13 and 25 seconds; automatic failover in 2018; the proxy told which machine leads; detect, promote and redirect as the order of a failover |
| Doug Terry, [Replicated Data Consistency Explained Through Baseball](https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf), Microsoft Research technical report, 2011 | full text read, in the Microsoft Research copy linked, by the researcher of the page on how fresh reads need to be; for this page re-opened only by the fact checker (round 1), who read the definition of monotonic reads and the reporter example | A reader seeing newer data, then older |

**Our own reasoning, not taken from a source:**

- The wording of the short version, and the sentence naming the two things
  that decide how a system behaves. The facts under them are the manuals'.
- Adding a fourth step, the old leader, to the three that GitHub's 2018
  article gives in order: detect, promote, redirect. Each step's content is
  sourced.
- The three pictures. The log positions and the two stranded writes in the
  failover picture are made up.
- Calling a synchronous client with no answer an "unknown" case. That the
  standby may or may not have the write is the PostgreSQL manual's.
- The loss arithmetic with 500 writes a second and 0.2 seconds. The
  PostgreSQL manual says only that loss grows with delay.
- Saying that the lock's check in Kleppmann's post is the same check as
  the term's. His post is about locks; his lecture notes and Jepsen's
  analysis describe nodes refusing an older term.
- That neither term check covers what an old leader answers alone.
  MongoDB's manual states what its clients can see; it does not mention
  the term there.
- That a later read may not ask the stand-ins that took a write. The Dynamo
  paper says only that reads and writes use the first N healthy machines.
- Applying Cassandra's timestamp rule to read answers. That reads compare
  versions is in Kleppmann's notes and the Dynamo paper.
- The words "still strands writes" in the first heading of "How it fails".
  That the failover tool behaved as configured is GitHub's own statement.
- The sum 1 + 1 = 2 for Cassandra's 2012 default (that this default does
  not overlap is the Bailis paper's own point), and the sums in the second
  self-check question.
- The three self-check questions and their answers.

We could not open Kyle Kingsbury's earlier partition tests on his own site,
which refuses automated readers, or the 1994 paper by Douglas Terry and
colleagues on session guarantees. Martin Kleppmann's book on this subject
was not opened, and nothing here rests on it. Several figures in the
Bailis and Dynamo papers were left out because the research notes ask for
a check against the originals. The research notes for this page are kept
in the project repository.
