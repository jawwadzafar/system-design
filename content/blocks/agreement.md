---
title: "How do machines agree on one answer?"
slug: agreement
type: building-block
stage: building-blocks
learned:
  - "Work out the majority for a group of any size, and how many failed members the group survives."
  - "Explain why a newly elected leader cannot lack a change that an earlier leader committed."
  - "Tell a group that has stopped deciding from one that decided wrongly, and name what stopped it."
summary: "A group of machines agrees by majority: one leader per numbered term, and a change is final once its leader has it on a majority. The group never decides wrongly, but it can stop deciding."
minutes: 14
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/agreement/fact-check-2.md
comprehension: pass       # round 2, 2026-12-25, reviews/agreement/comprehension-2.md
last_reviewed: 2026-12-25
---

# How do machines agree on one answer?

## The short version

**Any two majorities of a group share a member, so two different answers
cannot both win.**

A group of machines agrees by electing one leader for each numbered term,
and a change is decided once its leader has it on a majority. A later
leader needs votes from a majority. One of those voters holds the change,
so nothing decided is lost.

The group never decides wrongly. It can stop deciding: with no majority in
contact, or with no steady leader, it waits.

## Before you read

- [What can go wrong between two machines?](unreliable-networks.md):
  silence does not prove a machine is dead, and a timeout is a guess.
- [How do copies of data stay in step?](replication.md): a leader, its
  followers, their logs, and a term that goes up at each election.
- The step on time and order: a counter can order events where clocks
  cannot.

## In plain words

The [replication step](replication.md) left a question open. When a leader
dies, something must choose its replacement, and must never choose two.
Martin Kleppmann's lecture notes from the University of Cambridge frame it
so: one fixed leader is a single point of failure, replacing it by hand
takes minutes at best, and replacing it automatically is the job of an
agreement protocol.

The difficulty is the one from the
[networks step](unreliable-networks.md). Kleppmann notes that a timeout
can wrongly blame a healthy leader, say when the network slows for a
moment. Two machines can then each believe they lead.

Leslie Lamport, a computer scientist, states the problem in a 2001 paper:
machines propose values, and exactly one of those is picked. Kleppmann
adds that the choice is final. Getting a group to do this is called
**consensus**.

Real systems agree on a list, not on one value. The paper on Raft, an
agreement protocol published in 2014 by Diego Ongaro and John Ousterhout
of Stanford University, describes the arrangement. Each machine keeps a
log of commands, one entry per command, and runs them in order. If a command gives the same result
wherever it runs, every machine reaches the same state. The paper calls
this a **replicated state machine**.

![One log kept on five machines, drawn as a list of four entries with a mark for each machine that has stored the entry. Entries 1 and 2 are on all five machines. Entry 3 is on the leader and followers A and B, three of five, a majority, so entries 1 to 3 are final. Entry 4 is on the leader and follower A only, and is not final yet.](../assets/agreement/one-log-five-copies.svg)

*One log, five copies, counted entry by entry. Illustrative; our own
drawing.*

Google's book *Site Reliability Engineering* treats choosing a leader as
the same problem in another form, and locking as one more. The protocols
here assume machines that stop and restart, and messages that are lost,
late or repeated. They do not cover a machine that sends false messages.

## How it works

### Any two majorities share a member

Take five machines. A majority is three. Two groups of three need six
places, and there are five machines, so at least one machine is in both
groups.

Lamport's paper builds on this: if each machine accepts at most one value,
no two values can each be accepted by a majority. Raft uses the overlap twice, once
to choose a leader and once to keep what was decided. The rest of this
section follows Raft. Two stores that other systems coordinate through,
etcd and Consul, use it.

### A term has at most one leader

Raft numbers its **terms** 1, 2, 3 and so on. An election opens each
term, and each machine stores the current term, which only goes up.

The leader sends regular messages, called **heartbeats**, to show it is
alive. A follower that hears nothing for a set time, its **election
timeout**, adds one to its term and becomes a **candidate**. It votes for
itself and asks every other machine for its vote.

Each machine gives one vote per term, and writes the vote to disk before
it answers. A candidate wins with votes from a majority of the whole
group. Two candidates cannot both win one term, because the machine their
majorities share would have voted twice.

A term can end with no winner, when the votes split. The candidates then
time out and try again in a higher term. To stop that repeating, each
machine picks its timeout at random from a range, 150 to 300 ms in the
paper's example. Usually one machine's timer runs out well ahead, and it
is leader before any other starts.

### An old leader is refused, not stopped

Kleppmann's notes say what this gives. One leader per term can
be guaranteed. Two machines that each believe they lead, in different
terms, cannot be prevented.

So every message carries its sender's term. A machine that sees a larger
term than its own adopts it. A request marked with a smaller term is
turned down, and the reply carries the receiver's own term. The old leader
reads the reply and goes back to being a follower.

![An old leader still in term 3 sends an entry to a follower that has moved to term 4. The follower refuses the entry and replies with term 4. The old leader adopts term 4 and steps down to follower. The refusal is what tells the old leader it has been replaced.](../assets/agreement/old-leader-refused.svg)

*A stale term is refused. Our own drawing.*

Raft's paper likens terms to a logical clock, the kind of counter the step
on time and order described.

### An entry is committed once a majority has stored it

A client sends a command to the leader. The leader appends it to its log
as a new **entry** and sends it to every follower in parallel. Each
follower writes the entry to disk and answers.

Once the leader that created the entry has it stored on a majority, the
entry is **committed**. It is final. The leader runs the command and
answers the client. Later messages tell followers how far the log is
committed, and they run the commands up to that point.

A slow minority does not delay this. The leader keeps resending to the
others for as long as needed.

A leader change can leave logs that differ. etcd's documentation says
what that can cost: entries the old leader had not committed may be
rewritten, and what was committed always survives.

A check finds and repairs the difference. Each message carries the
position and term of the entry just before the new ones. A follower that
lacks that exact entry refuses. The leader then retries from further back,
until it reaches an entry both logs hold. The follower deletes
what comes after that entry and takes the leader's entries.

### A new leader holds every committed entry

A machine refuses its vote to a candidate whose log is less up to date
than its own. The comparison is of the last entries. The later term wins,
and with equal terms the longer log wins.

A committed entry is on a majority. A winning
candidate has votes from a majority. At least one machine is in both: it
holds the entry and it voted for the winner. The paper shows it refuses a
candidate whose log lacks it.

![The five machines of the first picture, drawn as a count of votes after the leader has crashed. The leader and followers A and B hold a committed entry, entry 3. Follower D, whose log stops at entry 2, asks for votes and needs three. It gets its own and follower C's. The third could only come from a machine that holds the entry, and those refuse a candidate whose log lacks it. D stays at two votes and cannot lead.](../assets/agreement/two-majorities-share-a-member.svg)

*One candidate's vote count. Illustrative; our own drawing.*

In the picture the refusal is plain: follower D's log is the shorter one.
The general case is the step we skip: the paper's proof, not this outline,
shows that a log without a committed entry always loses the comparison.

### It never decides wrongly, and it may not decide

The group makes two promises of different strength. **Safety** means
nothing wrong happens: one entry per position, and a committed entry
stays. Raft's paper says safety is kept whatever the timing. It survives
delay, loss, repeats, reordering and restarts.

**Liveness** means something is eventually decided. The paper promises it
only when more than half the machines are up, connected to one another
and reachable by clients. It also needs the time to send a message to every member and
hear back to be far shorter than the election timeout.

Liveness cannot be promised outright. The theorem in the
[networks step](unreliable-networks.md) says why: with no limit on delay,
no deterministic protocol is guaranteed to finish if even one machine may
die. Deterministic means it never uses chance. Its authors caution that
this does not rule out solving the problem in practice. Lamport draws the
consequence: a reliable election needs chance or a clock, such as a
timeout. Raft uses both.

## What it costs

- **A round trip and disk writes on every write.** The leader writes the
  entry, sends it out, and waits until a majority has written it. Google's
  book lists those steps, and etcd's documentation says every request has
  to reach the disks of a majority of members.
- **One machine in the path of every write.** Google's book notes that all
  changes go through the leader. A client far from it pays an extra
  network trip, and what the leader can send limits the group.
- **Slower writes as the group grows.** etcd's documentation advises
  against more than seven members, because each write goes to more
  machines.
- **Stops.** In an election etcd processes no writes. With no majority,
  a group commits nothing at all.
- **Distance.** A group spread over data centres waits on every write for
  the nearest majority to answer.
- **A hard thing to build.** *Paxos Made Live*, a 2007 paper from Google,
  reports that a page of pseudocode became several thousand lines of C++.
  Google's book advises relying on an implementation that others have
  proven and tested hard.

A later page settles when agreement is worth these costs.

## Rough numbers

| Members | Majority | Failures survived |
|---|---|---|
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 2 |
| 7 | 4 | 3 |

These rows are in etcd's documentation for version 3.6 and in Consul's,
read in December 2026. The rule: halve the size, round down, add one. For
five: 5 ÷ 2 = 2.5, rounded down 2, plus 1 is 3, and 5 − 3 = 2 may fail. A
fourth member raises the majority to three and survives one failure, as
three do. etcd's documentation gives that as the reason for odd sizes.

**Time without a leader.** etcd 3.6 ships with a heartbeat every 100 ms
and an election timeout of 1,000 ms, and says an election takes about one
election timeout. So a crashed leader costs about a second without writes.
That is our sum, not a measurement. Google's 2006 paper on Chubby, its
lock service, reports elections of 6, 4 and up to 30 s. These are
different systems and different measures. One production report of an
etcd failover, below, says about 10 seconds. It does not give that
cluster's timeout setting, so they cannot be compared: ours is arithmetic on defaults, theirs one event.

**What one write waits for.** Google's book, 2016, uses working figures,
not measurements. A round trip inside a data centre takes about a
millisecond, and New York to London is 70 ms. If a small disk write takes
about 10 ms, then 1,000 ÷ 10 = 100 operations a second, before several are
grouped into one disk write.

## How it fails

### Without a majority, it stops

The Raft project's site says a group with more failures than it tolerates
gets no further "but will never return an incorrect result". Consul's
documentation says a person usually has to step in to recover. Google's
book warns why: the missing members may have seen a decision the survivors
did not, so forcing a new group risks losing data.

*How it shows:* writes time out on every member, and none is leader.

### With a majority up, it can still decide nothing

Cloudflare, a network company, reported that on 2 November 2020 a switch
began to half-work. Behind it sat one of the three etcd members it names.
That member could not reach the leader but could reach the third member,
which could reach both.

Cloudflare says the cut-off member called election after election and
backed itself; the third member backed the leader each time. Elections
block writes, so the cluster was read-only until the switch recovered six
minutes later. The effects lasted six hours and 33 minutes.

The report says only that the elections ended in ties. Our guess, from
the term rule: each election raised the term, and a leader shown a larger
term steps down.

*How it shows:* repeated elections, with a majority running.

### It keeps deciding, too slowly to use

Roblox, an online games platform, was down for 73 hours in October 2021.
Its report describes one Consul cluster of five voting members, used by
many systems. It reports no lost majority. Median Consul write time
rose from under 300 ms to 2 seconds.

The report gives two causes, neither in the protocol's rules: a new Consul
feature that blocked writes under heavy load, and the library that stores
Consul's log. It also notes that hardware which is slow, not failed, can
drag down the whole cluster.

That fits the earlier rule: a slow follower in a minority is not waited
for. The leader is in every write's path, as is software all members run.

*How it shows:* write times climb, and no majority is lost.

### The election is quick and the client is not

Grafana Labs, which hosts a metrics service, described in April 2020 the
loss of the machine running its etcd leader. Another member took over in
about 10 seconds, as designed. Two clients kept a connection to the dead
machine, and some writes failed for about 12 minutes until they were restarted.

After a leader change, a write that timed out may or may not be
committed: the unknown outcome of the networks step. Raft's paper has clients
number their commands, so a retry is not run twice, as in the
[step on safe retries](../decisions/idempotency.md).

## Going deeper

**Paxos reaches the same place by other steps.** In Lamport's protocol a
proposer picks a number and asks a majority to promise to accept nothing
numbered lower, and to report what they have already accepted. It must
then propose the highest-numbered value reported, or its own if none was.
A 2020 paper by Heidi Howard and Richard Mortier finds the two protocols
very similar. They differ mainly in the election. A Raft leader must
already have an up-to-date log. A Paxos leader may fill its log in after
winning.

**"Stored on a majority" has a condition.** The rule: "the leader that
created the entry". Raft's paper explains that an entry from an earlier
term can sit on a majority and still be overwritten. A leader counts
copies only for entries of its own term, and earlier ones become committed
along with them.

**A read needs care too.** A leader that has been replaced without knowing
could answer from an old copy. Raft has it check with a majority, by
heartbeat, before it answers. Chubby gives its leader a lease
instead, a promise from a majority that lasts a few seconds. The Raft
paper objects that a lease's safety hangs on clocks.

**A majority is enough, and not required.** A 2016 paper, *Flexible
Paxos*, shows the overlap is needed only between electing and replicating.
Its example: of 10 members, 3 can replicate if 8 take part in elections.
We read only its opening.

**Agreement is not all-or-nothing commit.** A transaction across several
machines must commit on all or none. The usual protocol, **two-phase
commit**, has a coordinator ask every participant to prepare, and commit
only if all say yes. Kleppmann sets out the contrast: consensus tolerates
crashed members while a majority works, and commit needs every vote. Jim
Gray and Lamport's 2004 paper adds that participants who are prepared
must wait if the coordinator fails. Changing two systems at once is a
later page.

## Check yourself

<details>
<summary>1. Why can two leaders not both win the same term, and why can a new leader not lack a committed entry?</summary>

Both rest on one fact: any two majorities share a member. A shared member
votes once per term, so only one candidate wins. And a shared member
holds the committed entry, and refuses its vote to a log without it.

</details>

<details>
<summary>2. A group has four members. Someone proposes a fifth, and someone else proposes dropping to three to save money. What does each change do to the failures survived?</summary>

Four members need a majority of three and survive one failure. Five need
three and survive two. Three need two and survive one, the same as four.
Adding a fifth buys a second failure. Dropping to three loses nothing in
failures survived.

</details>

<details>
<summary>3. In a three-member cluster all three processes run. One cannot reach the leader but can reach the third. Writes fail for minutes and the logs show election after election. Was anything decided wrongly?</summary>

No. Safety is intact: nothing wrong was committed. Liveness is lost: that
member keeps starting elections, and elections block writes. Look at its
network path.

</details>

## Read or watch next

- **Ongaro and Ousterhout, "In Search of an Understandable Consensus
  Algorithm (Extended Version)"** (18 pages). The protocol this page
  follows; sections 5 and 8 are the core. We read most of it, not log
  compaction.
  [Read](https://raft.github.io/raft.pdf)
- **Martin Kleppmann, Distributed Systems lecture notes, chapter 6**
  (about 10 pages). From one leader to terms and quorums in small steps.
  Read in part.
  [Read](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf)
- **Chandra, Griesemer and Redstone, "Paxos Made Live"** (16 pages). What
  it took to run the algorithm in production. Read in part.
  [Read](https://research.google.com/archive/paxos_made_live.pdf)
- **Roblox, "Roblox Return to Service"** (a long read). A coordination
  cluster as a single point of failure. Read in part.
  [Read](https://blog.roblox.com/2022/01/roblox-return-to-service-10-28-10-31-2021/)

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no talk. Pictures inside the sources were not seen.
Documentation is as the sites served it in December 2026.

| Source | Access | Used for |
|---|---|---|
| Diego Ongaro and John Ousterhout, [In Search of an Understandable Consensus Algorithm (Extended Version)](https://raft.github.io/raft.pdf), 2014 | partial read: the abstract, sections 1 to 5, the start of 6, section 8, 9.1 to 9.3 and part of 10; section 7 and most of 6 not read; figures seen only as captions | The log of commands and the replicated state machine; terms; elections, one vote per term written to disk, random timeouts and 150 to 300 ms; rejecting a smaller term and stepping down; terms as a logical clock; appending, committing and the consistency check; the voting rule and the overlap argument; safety not depending on timing; the two conditions for liveness; entries of earlier terms; reads; numbered client commands |
| Raft project, [The Raft Consensus Algorithm](https://raft.github.io/) | partial read: the opening sections and the lists of publications and talks | Stopping without returning an incorrect result |
| Leslie Lamport, [Paxos Made Simple](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf), 2001 | partial read: sections 1 and 2 and the start of 3 | The problem of choosing a single value; two majorities sharing a member, and at most one value; randomness or real time for elections; the outline of Paxos |
| Fischer, Lynch and Paterson, [Impossibility of Distributed Consensus with One Faulty Process](https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf), 1985 | partial read: the abstract, the introduction, one paragraph of section 2, Theorem 2 and the conclusion; the proof not read | The theorem as restated from the networks step; the authors' remark about practice |
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: the opening of chapter 6, section 6.1, the first page of 6.2 and four slides of 7.1 | A fixed leader as a single point of failure; a timeout wrongly blaming a healthy leader; the choice being final; one leader per term and two leaders in different terms; "deterministic" in the theorem; consensus against atomic commit |
| Google, *Site Reliability Engineering*, [ch. 23, Managing Critical State](https://sre.google/sre-book/managing-critical-state/), 2016 | partial read: how consensus works, the Paxos overview, architecture patterns through locking, and the performance parts on latency, stable leaders, batching, disk access and number of replicas; figures not seen | Leader election and locking as the same problem; faults not covered; the steps of one write; writes through the leader; forcing a new group risking data loss; the advice on implementations; the working figures and the 100 a second |
| Chandra, Griesemer and Redstone, [Paxos Made Live](https://research.google.com/archive/paxos_made_live.pdf), 2007 | partial read: sections 1 to 4, 5.1 to 5.4, the end of 6, section 7 and the start of 8 | Pseudocode becoming several thousand lines |
| Mike Burrows, [The Chubby lock service for loosely-coupled distributed systems](https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/), 2006 | partial read: the abstract, section 1, 2.1, half of 2.2, 2.4 and part of 4.1 | Election times, up to 30 s; the leader's lease |
| etcd, [Frequently asked questions](https://etcd.io/docs/v3.6/faq/), documentation for v3.6 | full text read | The table of majorities; why odd sizes; no more than seven members; waiting on a distant majority |
| etcd, [Tuning](https://etcd.io/docs/v3.6/tuning/), documentation for v3.6 | full text read | The 100 ms heartbeat and 1,000 ms election timeout |
| etcd, [Failure modes](https://etcd.io/docs/v3.6/op-guide/failures/) and [Hardware recommendations](https://etcd.io/docs/v3.6/op-guide/hardware/), documentation for v3.6 | partial read: of the first, leader failure, majority failure, network partition and bootstrapping; of the second, the disks section and one sentence on networks | Uncommitted entries rewritten and no committed write lost; no writes during an election; an election taking about an election timeout; a majority writing every request to disk |
| HashiCorp, [Consul: Consensus](https://developer.hashicorp.com/consul/docs/architecture/consensus) | full text read | Consul using Raft; the table of majorities; nothing committed without a majority; manual recovery |
| Jim Gray and Leslie Lamport, [Consensus on Transaction Commit](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2003-96.pdf), 2004 | partial read: the abstract, sections 1 to 3 and the start of 4.1 | Commit on all or none; two-phase commit; waiting when the coordinator fails |
| Howard, Malkhi and Spiegelman, [Flexible Paxos](https://arxiv.org/pdf/1608.06696v1.pdf), 2016 | partial read: the abstract and the first page and a half of the introduction; the proof not read | Overlap needed only between electing and replicating; 3 and 8 of 10 |
| Heidi Howard and Richard Mortier, [Paxos vs Raft](https://arxiv.org/pdf/2004.05074), 2020 | partial read: the abstract, part of the introduction, one paragraph of section 4 and the closing sentence | The two protocols being similar and differing in the election |
| Cloudflare, [A Byzantine failure in the real world](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/), 2020 | partial read: the opening summary, three timeline entries, part of one section and the postscript | The November 2020 incident |
| Roblox, [Roblox Return to Service](https://blog.roblox.com/2022/01/roblox-return-to-service-10-28-10-31-2021/), 2022 | partial read: from the top to the first paragraphs of the section on changes | The October 2021 incident |
| Tom Wilkie, Grafana Labs, [How a production outage was caused by a bad etcd client setup](https://grafana.com/blog/how-a-production-outage-in-grafana-clouds-hosted-prometheus-service-was-caused-by-a-bad-etcd-client-setup/), 2020 | full text read | The stuck client after a leader change |

**Our own reasoning, not taken from a source:**

- The wording of the short version, and "refused, not stopped". The facts
  under them are Lamport's, the Raft paper's and Kleppmann's.
- The count of six places among five machines. Lamport and Google's book
  state the overlap; the arithmetic is ours.
- Reducing the paper's argument for a new leader to two steps, and naming
  the step we skip. The paper's own sketch is longer and we do not present
  ours as a proof. That follower D's shorter log makes the refusal plain
  is true of our picture only.
- That a second without writes follows from etcd's defaults: 1,000 ms,
  and its statement that an election takes about one timeout. Also that it cannot be set against Grafana's ten seconds.
- Reading Cloudflare's incident as a majority up and nothing decided.
  Cloudflare calls its fault Byzantine and its own postscript accepts that
  an omission fault describes it better.
- The guess at why Cloudflare's two healthy members stalled. It
  joins two rules from the Raft paper. The report does not give it, and we
  do not know that it is what happened.
- The heading over Roblox's incident, and squaring that incident with the
  rule that a slow minority delays nothing.
- That a timed-out write after a leader change is the unknown outcome of
  the networks step.
- The four "how it shows" lines, the three pictures, and the self-check
  questions and answers.

The year of Grafana's incident is not written in its post, which is dated
April 2020 and says 16 March; we give the post's date. We could not open
Elastic's 2016 report of a lost majority, so the page has no first-party
account of that failure. We found no first-party account of a group
committing two different values. Which protocol any named database uses
was not checked, so none is named. The research notes for this page are
kept in the project repository.
