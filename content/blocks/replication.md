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
minutes: 13
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# How do copies of data stay in step?

## The short version

**A copy of your data is either a little behind, or your write waited for
it.**

Keeping the same data on several machines is called replication. Most
often one machine, the leader, takes every write and sends its log to the
others, which replay it. If the leader answers you before another machine
has the change, a crash can lose a write you were told was saved. If it
waits, every write is slower, and can stall when the other machine is
unreachable.

Replacing a dead leader is called failover. It is where copies lose data.

## Before you read

- [How does a database store and find data?](how-databases-work.md): each
  change is flushed to a log before the database says "committed".
- [What can go wrong between two machines?](unreliable-networks.md): a
  timeout is a guess, and silence cannot tell a slow machine from a dead
  one.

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

In the most common arrangement, one replica is the **leader** and every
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
end, where a crashed server would do so once. The log can be sent as a
stream of records over a connection, as they are written.

MySQL and MongoDB do the same with logs of their own.

One leader gives one order. Kleppmann's notes give the reasoning: replicas
that start in the same state and apply the same changes in the same order
end in the same state, provided each change gives the same result wherever
it runs. MySQL's manual warns that a SQL statement whose result can vary is
hard to replicate. Its default is to copy the changed rows.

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
applied it. If no replica acknowledges within a time limit, the leader
goes back to asynchronous copying until one catches up.

![A timeline of one write in five steps. The client sends a write, the leader flushes it to its own log, the leader sends the log record, the follower flushes it to its own log, and the follower replays it. An asynchronous leader answers the client after step 2. A synchronous leader answers after step 4. If the leader dies between those two points, the asynchronous client has been told committed and the follower does not have the write, while the synchronous client has no answer yet and nothing it was promised is missing.](../assets/replication/when-the-client-is-answered.svg)

*One write, two places to answer. Our own drawing.*

The synchronous client that got no answer is in the "unknown" case of the
networks step: its write may or may not survive.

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
4. **Deal with the old leader.** Whatever it committed and had not sent is
   not on the new leader. When a former MongoDB primary rejoins, it reverts
   those writes, which MongoDB calls a rollback.

![Two log rows before a failover and two after. Before, the leader's log holds writes 1 to 7 and the follower's holds 1 to 5; writes 6 and 7 were answered as committed and not yet sent. After the leader dies, the follower becomes the new leader under term 2 and takes two new writes in positions 6 and 7. The old leader's log, under term 1, still holds its own 6 and 7. The entries differ on the two machines, and the old leader's must be undone before it rejoins.](../assets/replication/failover-loses-writes.svg)

*What a failover loses. Illustrative; our own drawing.*

The **term** in the picture is a counter that goes up at each election.
"How it fails" shows its use.

### Two other shapes, in outline

**Several leaders.** More than one machine accepts writes, so two of them
can change the same item at the same time: a **conflict**. Our sources
show three ways out. Keep the write with the later timestamp and discard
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
more than 3. Such a set of answers is called a **quorum**. "Going deeper"
lists what this does not guarantee.

## What it costs

- **Slower writes, if you wait.** At least one network round trip is added
  to every commit.
- **Stalled writes, if you wait and the follower is gone.** Kafka's
  documentation says so of its own setting for a minimum number of in-sync
  copies: below that number, writes are refused.
- **Lost writes, if you do not wait.** The amount is whatever the leader
  had not sent.
- **Old answers from followers.**
- **No more room for writes.** In MySQL's description each replica executes
  every change it copies. So copies add room for reads only, as the page on
  read replicas works out.
- **Disk on the leader.** A PostgreSQL primary may discard old log before
  a standby has received it, and the standby must then be rebuilt from a
  full copy. Telling the primary to keep the log risks filling its disk.
- **A procedure to practise.** PostgreSQL's manual recommends switching
  leaders regularly as a test. After a failover, it notes, there is one
  copy until a new standby is built.

## Rough numbers

Each figure is one vendor's manual or one organisation's report.

| What | Figure | Where and when |
|---|---|---|
| Lag, asynchronous | typically under one second | PostgreSQL 19 manual, if the standby can keep up; not a measurement |
| Wait added by synchronous commit | at least one round trip | PostgreSQL 19 manual |
| Semi-synchronous time limit | 10 seconds by default | MySQL 8.4 manual. GitHub, the code host, set 500 ms in 2018 |
| Electing a new primary | median should not typically exceed 12 seconds | MongoDB manual, shown as version 9.0; an expectation, at default settings |
| Outage in an automated failover | 10 to 13 seconds in most cases, up to 25 | GitHub on MySQL, June 2018 |

**What asynchronous copying loses.** The loss at failover is about the
write rate times the lag at that moment. Suppose 500 writes a second and
0.2 seconds of lag: 500 × 0.2 = 100 writes. Both inputs are illustrative.
A real instance: in October 2018 GitHub counted 954 writes that had not
been copied, on one of its busiest groups of servers.

**No general figure.** No passage we read gives a vendor-neutral
measurement of lag under load, or a failover time for PostgreSQL itself.

## How it fails

### A failover works as designed and still strands writes

GitHub's own account of October 2018: network maintenance cut one link for
43 seconds. Software that managed failover, itself run by majority vote,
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
out of date. It led for seven minutes. Records created then got identifiers
that did not match a second data store, and 16 private repositories were
reachable by the wrong people.

### Two machines both believe they lead

A leader judged dead may be slow, cut off or paused. If it carries on
taking writes after another is promoted, the copies diverge. This is
**split brain**. PostgreSQL's manual warns of it: "both systems think they
are the primary, which will lead to confusion and ultimately data loss".

One defence is to shut the old leader down by force. Google's Site
Reliability Engineering book gives a case where two servers, each set to
shut the other down, both fire on a slow network.

The other defence makes the old leader's writes fail. Kleppmann, in a 2016
post on locks, describes a **fencing token**: a number that goes up each
time the lock is granted and is sent with every write. Storage rejects a
write whose number is lower than one it has seen. The term does that job
for leaders.

MongoDB's manual says two nodes may both believe they are primary for a
while. Only one can complete writes that a majority must acknowledge, and
the other's writes will be rolled back.

## Going deeper

**What W + R > N does not give.**

- It is true only in normal operation, in the words of a 2012 paper on
  quorum staleness by Peter Bailis and co-authors. Dynamo sends a write to
  the first N healthy machines, which may be stand-ins that a later read
  does not ask. The Dynamo paper calls this a sloppy quorum.
- A write reported as failed may still be stored. If fewer than W replicas
  answer, those that took the write keep it. The documentation of Riak, a
  Dynamo-style database, says so.
- A read can still go backwards. Kleppmann's notes show one client reading
  a new value while a write is in flight, and a second client, starting
  later, reading the old one from a different pair of replicas.
- Overlap is a setting. Bailis's paper records that in 2012 Cassandra,
  another Dynamo-style database, defaulted to N = 3 with W = R = 1. That is
  1 + 1 = 2, not more than 3.

**The wrong rule for choosing a leader.** Jepsen, a project that tests
databases against their claims, explained in 2017 why "longest log" and
"latest timestamp" both fail. A cut-off leader keeps appending writes
nobody acknowledged, and can end with more of them, or a later clock time.
MongoDB's newer protocol compares the term first.

**Automatic or human.** After 2012 GitHub made failover of its main
database start only by hand. By 2018 it ran automatic failover again, and
met the October incident. Google's book argues that when the network is
bad, a human is no better placed than machines that agree among
themselves.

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
other. Raise W to 3: 3 + 3 = 6. Even then, stand-in machines taking a
write during a failure can break the overlap.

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
  [Read](https://www.postgresql.org/docs/current/warm-standby-failover.html)
- **GitHub, "GitHub availability this week"** (8 minutes). Three failover
  faults in one candid report. We read the incident sections.
  [Read](https://github.blog/news-insights/the-library/github-availability-this-week/)
- **Apache Kafka design documentation, "Replication"** (roughly 1,800
  words). The in-sync set against majority voting. Read in full.
  [Read](https://kafka.apache.org/44/design/design/)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures inside the sources were not seen. Manual versions are those
the sites served in December 2026.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL manual, [Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html), version 19 | partial read: the introduction, standby operation, streaming replication and its monitoring, the opening of replication slots, cascading replication, all of synchronous replication and read-your-writes consistency; other parts not read | A standby in continuous recovery; the log sent as a stream; the names primary and standby; asynchronous as the default, what a crash loses and the loss growing with the delay; synchronous commit, loss only if both crash, the round trip, the commit that may never complete; lag typically under one second; discarded log, the rebuild and the risk to the primary's disk |
| PostgreSQL manual, [Failover](https://www.postgresql.org/docs/current/warm-standby-failover.html), version 19 | full text read | No software to identify a failed primary; moving clients; the quotation on two primaries; shutting the old primary down by force; one copy after failover; switching regularly as a test |
| PostgreSQL manual, [Write Ahead Log settings](https://www.postgresql.org/docs/current/runtime-config-wal.html), version 19 | partial read: the `synchronous_commit` entry and one other entry | Only `remote_apply` waiting for replay |
| PostgreSQL manual, [Write-Ahead Logging](https://www.postgresql.org/docs/current/wal-intro.html), version 19 | full text read | The log flushed first and redone after a crash |
| MySQL 8.4 manual, [Replication](https://dev.mysql.com/doc/refman/8.4/en/replication.html) | full text read: the chapter-opening page | Spreading reads; distant copies; asynchronous as the default; the names source and replica |
| MySQL 8.4 manual, [Semisynchronous Replication](https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html) and its configuration page | full text read: both pages; the installing and monitoring pages not opened | What semi-synchronous waits for; the fallback and its 10-second default |
| MySQL 8.4 manual, [Replication Implementation](https://dev.mysql.com/doc/refman/8.4/en/replication-implementation.html) and Replication Formats | partial read: the two opening pages and part of the page on statement and row formats | The binary log copied and executed by each replica; statements that are hard to replicate; rows as the default |
| MySQL 8.4 manual, [Switching Sources During Failover](https://dev.mysql.com/doc/refman/8.4/en/replication-solutions-switch.html) | partial read: from the start through promoting a replica | Clients redirected to the new leader |
| MySQL 8.4 manual, [Group Replication](https://dev.mysql.com/doc/refman/8.4/en/group-replication-summary.html) | partial read: the first five paragraphs | One agreed order and rolling back the second transaction |
| MongoDB manual, [Replication](https://www.mongodb.com/docs/manual/replication/), [Rollbacks](https://www.mongodb.com/docs/manual/core/replica-set-rollbacks/) and [Elections](https://www.mongodb.com/docs/manual/core/replica-set-elections/), version shown as 9.0 | partial read: Replication from the start through read preference, with its first footnote; the other two pages whole | Surviving the loss of a server; more read capacity; copies in other data centres; the log copied by secondaries; heartbeats, the ten seconds and the 12-second expectation; who may become primary; the rollback; two nodes believing they are primary |
| Apache Kafka documentation, [Design: Replication](https://kafka.apache.org/44/design/design/), version 4.4 | full text read of that section; the rest of the page not read | Writes refused below the minimum in-sync count |
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: all of chapter 5, the opening of chapter 6 and two passages around slides 109 to 110 and 132 to 134 | The definition of replication and where its difficulty lies; copies near users; same changes in the same order; the leader and followers; the write that looks lost; last write wins as data loss; the quorum rule, the overlap and N = 3 with 2 and 2; the quorum read that goes backwards |
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf), 2007, an author's own copy | partial read: the abstract, sections 4.3 to 4.6, the opening of section 6, and passages in sections 2.3, 4.7 and 6.3 | Keeping both versions for the application to merge; N, R and W; the first N healthy machines and the sloppy quorum |
| Apache Cassandra documentation, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), undated | partial read: the overview, data versioning, replica synchronization and tunable consistency | Writes sent to all replicas; the overlap rule |
| Riak KV documentation, [Replication Properties](https://docs.riak.com/riak/kv/latest/developing/app-guide/replication-properties/index.html), version 2.2.3 | partial read: the introduction, the parameter table, and the parts on R, W, primary reads and writes | A failed write that may still be stored |
| Bailis and others, [Probabilistically Bounded Staleness for Practical Partial Quorums](http://www.bailis.org/papers/pbs-vldb2012.pdf), 2012, an author's own copy | partial read: the abstract and sections 1, 2.2, 2.3 and 5.6 | "Normal operation"; Cassandra's 2012 default; the term Dynamo-style. None of its staleness figures is used |
| Kyle Kingsbury, Jepsen, [MongoDB 3.4.0-rc3](https://jepsen.io/analyses/mongodb-3-4-0-rc3), 2017 | partial read: the abstract, sections 1 to 3 and the start of section 4 | Why latest timestamp and longest log fail; the term compared first |
| Google, *Site Reliability Engineering*, [Managing Critical State](https://sre.google/sre-book/managing-critical-state/), 2016 | partial read: the three case studies and the paragraphs around them; the body of the chapter not read | Two servers shutting each other down; a human being no better placed |
| Martin Kleppmann, [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html), 2016 | partial read: the passage on a paused lock holder and the section on fencing | The fencing token; a paused holder. Nothing rests on this post alone |
| Warner, GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | partial read for this page: the summary, the background, the first 21 minutes of the timeline, the section on data inconsistencies and two follow-up items. Read in full for the page on read replicas | The 2018 incident; the 954 writes |
| Newland, GitHub, [GitHub availability this week](https://github.blog/news-insights/the-library/github-availability-this-week/), 2012 | partial read: the opening, the background, both days' accounts and the summary of causes; two later sections not read | The 2012 incident; failover started only by hand |
| Noach, GitHub, [MySQL High Availability at GitHub](https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/), 2018 | partial read: eight passages, among them failure detection, semi-synchronous replication, limitations and results; the introduction and conclusion not read | The 500 ms limit; the 10 to 13 and 25 seconds; automatic failover in 2018 |
| Doug Terry, [Replicated Data Consistency Explained Through Baseball](https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf), 2011 | full text read by the researcher of the page on how fresh reads need to be; not re-opened for this page | A reader seeing newer data, then older |

**Our own reasoning, not taken from a source:**

- The wording of the short version, and the sentence naming the two things
  that decide how a system behaves. The facts under them are the manuals'.
- Arranging failover as four steps. Each step's content is sourced.
- The three pictures. The log positions and the two stranded writes in the
  failover picture are made up.
- The sentence that a synchronous client with no answer is in the
  "unknown" case.
- The loss arithmetic with 500 writes a second and 0.2 seconds. The
  PostgreSQL manual says only that loss grows with delay.
- Saying that a term does the job of a fencing token for leaders.
  Kleppmann's post is about locks; his lecture notes and Jepsen's analysis
  describe terms.
- The heading that the 2018 failover worked as designed.
- The sums 1 + 1 = 2 for Cassandra's 2012 default, and those in the second
  self-check question.
- The three self-check questions and their answers.

We could not open Kyle Kingsbury's earlier partition tests on his own site,
which refuses automated readers, or the 1994 paper by Douglas Terry and
colleagues on session guarantees. Martin Kleppmann's book on this subject
was not opened, and nothing here rests on it. Several figures in the
Bailis and Dynamo papers were left out because the research notes ask for
a check against the originals. The research notes for this page are kept
in the project repository.
