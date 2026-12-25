---
title: "Why can machines not agree on the time?"
slug: time-and-order
type: building-block
stage: building-blocks
learned:
  - "Say which of a machine's two clocks to read for a duration and which for the time of day, and why."
  - "Number events with a counter carried on messages, and say what a lower number does and does not prove."
  - "Compare two vector clocks to tell whether one event came before the other or the two were concurrent."
summary: "Every machine keeps its own clock, each a little wrong, so a later timestamp does not prove a later event; counters carried on messages give an order that needs no clock."
minutes: 14
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/time-and-order/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/time-and-order/comprehension-1.md
last_reviewed: 2026-12-25
---

# Why can machines not agree on the time?

## The short version

**A timestamp is one machine's reading of its own clock, and no two clocks
agree.**

Each machine keeps its own time and is corrected over the network. That leaves it wrong by milliseconds, sometimes by far more. So a
later timestamp from another machine does not prove a later event.

What a system can know is narrower. One event came before another only if
news of the first could have reached the second: on the same machine, or
along a chain of messages. Counters carried on messages keep that order
with no clock at all.

## Before you read

- [What can go wrong between two machines?](unreliable-networks.md): the
  delay of a message has no upper bound.
- [How do copies of data stay in step?](replication.md): when two machines
  change one item, keeping the write with the later timestamp discards the
  other.

## In plain words

Programs read the clock for two different jobs. One is a duration: how long
a call took, whether a time limit has passed, when a cache entry expires.
The other is an order: which of two events came first.

Across machines the second job goes wrong. Machines keep time from their
own clock devices. An article by Cockroach Labs, the company behind the
database CockroachDB, says they are rarely exactly in step, with no
absolute time to check them against.

Martin Kleppmann's lecture notes on distributed systems, from the
University of Cambridge, give the smallest case. Machine A sends B a
question, stamped from A's clock. B replies, stamped from B's clock. If A's
clock is a little fast, the reply carries an earlier time than the question it
answers. In the picture, suppose A's clock runs 5 ms fast and each message
takes 1 ms.

![Two machines exchange a question and a reply. Machine A's clock runs 5 milliseconds fast, so it stamps its question 105 when the true time is 100. Machine B's clock is correct, and it stamps its reply 102. Sorted by timestamp, the reply comes before the question it answers.](../assets/time-and-order/reply-stamped-before-question.svg)

*An effect stamped before its cause. Illustrative; our own drawing.*

## How it works

### A machine has two clocks, for two jobs

The **time-of-day clock** says what time it is. On Linux, by its manual
pages, it counts seconds since the start of 1970 in UTC (Coordinated
Universal Time). It can be set, and when it is set its reading jumps,
forwards or backwards.

The **monotonic clock** says how much time has passed. The same pages say it
cannot be set, it counts from a start that is left undefined, and a later
reading is never lower than an earlier one. Its value, by Kleppmann's
notes, cannot be compared between machines.

### Quartz drifts, and the correction comes over a network

A computer keeps time by counting the vibrations of a quartz crystal.
Some run faster, by Kleppmann's notes: crystals differ from
the factory, and their rate changes with temperature. How quickly a clock gains or loses time is its **drift**, counted in parts
per million (ppm). One ppm is a microsecond gained or lost every second.

To correct the drift, a background program, the time daemon, asks a server
with a better clock, using **NTP (Network Time Protocol)**. The client
times the round trip, less the time the server held the request, and
assumes half of it was spent in each direction. If the
two directions differ, the estimate is off, and the notes say most networks
give no sign of it.

Suppose a 10 ms round trip that took 8 ms out and 2 ms back. The client
assumes the reply took 5 ms, so it treats the server's reading as 5 ms old.
It is 2 ms old. The client's clock ends up 5 − 2 = 3 ms ahead. The FAQ of chrony, a time daemon, gives the worst case: half the
round trip.

A small error is corrected by running the clock slightly fast or slow,
which is **slewing**. A large one is corrected by setting the clock, which
is **stepping**: the moment the time-of-day clock jumps. In
Kleppmann's account of the NTP client the line between them is 125 ms. Above 1,000 seconds the daemon does nothing and leaves the clock to
an operator.

### A later timestamp is not a later event

The replication step met the rule that keeps the write with the later
timestamp: **last write wins**. Cassandra, a database that uses it, stamps
each write from the client's clock, or from a database server's if the client
sends no timestamp.

The rule loses data in two ways.

- **Two writes, neither aware of the other.** The rule keeps one and drops the other, even when every clock is right.
- **A later write from a slow clock.** It gets the lower timestamp, so the
  newer value is dropped and the older one kept. No error is raised.

### "Happened before" is defined by messages, not by clocks

Leslie Lamport's 1978 paper on time and clocks defines order without a
clock. Event a **happened before** event b
in three cases.

1. Both are on the same machine, and a came first there.
2. a is a message being sent and b is its arrival.
3. a happened before some event that happened before b.

If neither of two events happened before the other, they are
**concurrent**. That does not mean "at the same time". It means no chain of
messages leads from one to the other, so neither could have influenced the
other. This order is partial: some pairs of events have no order at all.

### A counter on every message keeps that order

A **logical clock** counts events, not seconds. In Lamport's scheme, as
Kleppmann's notes write it, each machine keeps one counter and follows
these rules.

```text
on any event:  t = t + 1
on send:       attach t to the message
on receive:    t = max(t, t_message) + 1
```

![Three machines number their events with counters. Machine C's events are 1, 2 and 3, and the third sends a message carrying 3 to machine B. B's events are 1, then 4 when that message arrives. Machine A's only event is 1, which sends a message carrying 1 to B, where it arrives as event 5. Along every arrow the numbers rise. A's event 1 and C's event 3 are joined by no arrows: they are concurrent, although 1 is less than 3.](../assets/time-and-order/counters-on-messages.svg)

*Lamport's counters on three machines. Illustrative; our own drawing.*

In the picture every counter starts at 0. C's message carries 3 and finds
B at 1, so B moves to 3 + 1 = 4. A's carries 1 and finds B at 4, so B
moves to 4 + 1 = 5.

If a happened before b, a has the lower number. The reverse does not
follow. A's send has 1 and C's send has 3, yet the two are concurrent. So
when a has the lower number, that proves only that b did not happen
before a.

Sorting by number, with ties broken by machine name, puts every pair of
events in one order that never contradicts happened-before. Concurrent
events land in it arbitrarily.

### One counter per machine tells concurrent from ordered

A **vector clock** is a list with one counter for every machine. In
Kleppmann's notes, a machine raises its own entry on every event and
attaches the whole list to each message. On receipt it takes the larger of
each pair of entries, then raises its own.

If every entry of one list is less than or equal to the other's, and the
lists differ,
the first event happened before the second. If each list is larger
somewhere, the events are concurrent.

Number the picture this way, as (A, B, C). A's send is (1, 0, 0) and C's
send is (0, 0, 3): each is larger somewhere, so they are concurrent. B
holds (0, 1, 0) when C's message arrives. It takes the larger of each pair,
(0, 1, 3), then raises its own entry: (0, 2, 3). No entry of C's send is
larger than that, so C's send came first.

Dynamo, Amazon's key-value store, attaches such a list to every stored
version of an item, by its 2007 paper. A version whose list is less than
or equal in every entry is an ancestor: the other replaces it. We count a missing server as 0. The paper's example, redrawn, with servers X, Y and Z:

```mermaid
flowchart TD
    D1["Version 1, via server X<br/>X: 1"] --> D2["Version 2, via X<br/>X: 2"]
    D2 --> D3["Version 3, via Y<br/>X: 2, Y: 1"]
    D2 --> D4["Version 4, via Z<br/>X: 2, Z: 1"]
    D3 --> D5["Merged, via X<br/>X: 3, Y: 1, Z: 1"]
    D4 --> D5
```

Versions 3 and 4 were both written from version 2, through different
servers. Version 3 is larger for Y and version 4 for Z, so neither
replaces the other. Dynamo returns both to the client, which merges
them and writes the result. The list detects the conflict. It does not
resolve it.

## What it costs

Each way of ordering events gives something up.

- **A time-of-day timestamp** can mislead once the clocks differ by more
  than the gap between the events. Under last write wins, the loss is
  silent.
- **A Lamport counter** has no tie to the time of day. A 2014 paper on
  hybrid clocks, by Kulkarni, Demirbas and colleagues, lists
  that first among its objections: you cannot ask what the state was at a
  given time. The counter also cannot tell concurrent from ordered, and it
  has to travel on every message.
- **A vector clock** grows. Kleppmann's notes say every client or node
  needs an entry, and with many clients the list can grow bigger than the
  data. Dynamo drops the oldest entry once a list reaches a threshold; its
  paper suggests 10. The paper says this can leave it unclear which
  version is the ancestor, and that production had not yet shown it.
- **Concurrent versions** have to be merged by somebody. A later decision
  page, on ordering, covers how.

## Rough numbers

| What | Figure | Where and when |
|---|---|---|
| Drift of a typical computer clock | Under 100 ppm; much more is possible, for example in some virtual machines | chrony's FAQ, undated; a rule of thumb, not a measurement |
| NTP over the public internet | Tens of milliseconds; at times 100 ms or more on uneven or busy routes | The 2014 hybrid clocks paper, as background; not its own measurement |
| NTP inside one company | Mostly within 10 ms with one daemon; an estimated error of hundreds of microseconds after moving to chrony | Facebook's own tests, 2020 |
| A cloud time service | Designed for the low tens of microseconds | AWS (Amazon Web Services), 2023; a design target, on supported machine types |
| The worst-case clock error that Google's database Spanner works with | About 1 to 7 ms, 4 ms on average | Google, in production, 2012 paper |

**What 100 ppm implies.** A day has 86,400 seconds. 100 microseconds a
second × 86,400 = 8,640,000 microseconds, or 8.64 seconds a day if nothing
corrects the clock. That arithmetic is ours.

**What 10 ms implies.** Suppose the clocks of two machines are 10 ms apart and each takes
1,000 writes a second. In any 10 ms each takes 1,000 × 0.01 = 10 writes
whose order against the other machine's writes a timestamp cannot settle.

**No trustworthy number.** We found no measured spread of drift across a
fleet of servers, and no account from production of how often last write
wins loses data.

## How it fails

### A duration taken from the time-of-day clock goes negative

UTC now and then gains a **leap second** to follow the Earth's rotation.
A design document for the Go language by Russ Cox, from January 2017,
says most systems handle it by setting the clock back to
repeat a second.

Cloudflare's own account of 1 January 2017 shows the result. Its DNS
(Domain Name System) software, written in Go, timed the servers it queried
by subtracting two readings of the time-of-day clock. At midnight UTC the
clock went back a second. Lookups that normally took a few milliseconds
came out with negative durations, and a negative value later reached a
function that crashes on one. At the peak about 0.2% of DNS queries were
affected.

The defence is the monotonic clock for every duration. Where there is
none, Cloudflare's advice is to check whether a difference is negative.

Google's defence, by its own description, has been to hide the leap from
its machines since 2008. Its time servers run slightly slow for hours, so
the second is absorbed with no jump. This is a **leap smear**.

### The newer write gets the older timestamp

Nothing fails visibly: a value changes back. Jepsen, which tests databases,
ran Scylla, a database compatible with Cassandra, with clocks pushed apart
on purpose in 2020. Writes the database had acknowledged were lost, and
clocks one second apart were enough. Waiting for most or all replicas does
not prevent it. A write with a higher timestamp can cancel another,
whichever was really made first. This is a hostile test. It shows the loss is possible,
not how often it happens.

### The daemon reports a good clock that is wrong

chrony's FAQ says a clock whose measured difference from its server is
steady to nanoseconds can still be off by milliseconds, because the two directions of the
network differ. And a daemon that has refused a huge correction leaves the
clock wrong until somebody notices. Kleppmann's advice: when a design depends on
clocks agreeing, measure how far apart they are and watch that figure.

### A paused machine does not know that time passed

A process can be stopped for a while and resume unaware. Kleppmann's
notes name scheduling and pauses to reclaim memory among the causes.

[The replication step](replication.md) met one result: a paused leader
that wakes and carries on taking writes after another was promoted. A defence there used no clock: whoever receives a write checks a number that
only rises.

CockroachDB's documentation describes another case: a virtual machine is
suspended, moved to another host and resumed. Briefly its clock is behind,
and a client could be given out-of-date data.

## Going deeper

**Order made outside the system is invisible to it.** Lamport's example: a
person sends request A, then telephones a friend, who sends request B from
another machine. B may get the lower number, because the phone call is not
a message the system saw. He gives two cures: carry the number across by
hand, or use physical clocks synchronised tightly enough. The next two
designs use physical clocks.

**A hybrid logical clock** is the subject of the 2014 paper. Its timestamp
has two parts: the largest physical time the machine has seen, on its own
clock or on a message, and a counter for events that share it. It respects
happened-before and stays close to the time of day. CockroachDB uses one
for every transaction, and still needs clocks roughly right. By its
documentation, read in December 2026, the allowed difference between clocks defaults to
500 ms, and a node that is 80% of it out of step with at least half the
others shuts itself down: 0.8 × 500 = 400 ms.

**Bound the error, then wait it out.** Spanner's clock, TrueTime, returns
a range it guarantees the true time lies in. Time servers with
satellite receivers and atomic clocks keep it narrow. Before a commit
becomes visible, Spanner waits until its timestamp has definitely passed,
so a transaction that starts afterwards always gets a later one.
The paper puts the expected wait at no less than twice the average bound.
Cockroach Labs' article says the wait needs no atomic clock, but waiting
out an NTP-sized error on every write is impractical. CockroachDB
instead reruns some reads.

**Whether last write wins is ever acceptable.** The Dynamo paper offers it
as an option and names customers' session data as a fit. Riak,
another database, recommends against it in its documentation and
prefers to keep concurrent writes side by side.

**One order for everyone.** Lamport wanted the tie-broken order so that
every machine applies the same commands in the same sequence. His method
needs every machine to take part, so one failure halts it. Surviving that
is the next step, on agreement.

## Check yourself

<details>
<summary>1. Why does a later timestamp from another machine not prove a later event, and what can a system know?</summary>

Each machine reads its own clock, and the clocks differ. A system can know
that one event happened before another only when both are on one machine
or a chain of messages joins them.

</details>

<details>
<summary>2. Two versions of a record carry the vector clocks (3, 1, 0) and (2, 1, 2). Did one replace the other? What if the second were (3, 2, 0)?</summary>

No: each is larger somewhere, the first in entry one, the second in entry
three. They are concurrent, and both are kept. Against (3, 2, 0), every
entry of the first is less than or equal, so it came before and can go.

</details>

<details>
<summary>3. A service logs how long each call took. Once, at midnight, it logs durations of about minus one second and a worker crashes. What happened, and what is the fix?</summary>

The durations subtract two readings of the time-of-day clock, and the
clock was set back between them, by a leap second or a step. Measure
durations with the monotonic clock.

</details>

## Read or watch next

- **Martin Kleppmann, "Distributed Systems" lecture notes, chapter 3 and
  section 4.1** (about sixteen pages). From quartz to vector clocks, each
  algorithm in a few lines. Read in full; the videos were not watched.
  [Read](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf)
- **Leslie Lamport, "Time, Clocks, and the Ordering of Events in a
  Distributed System"** (paper). The first sections hold the whole idea.
  Read as far as the physical clocks section.
  [Read](https://lamport.azurewebsites.net/pubs/time-clocks.pdf)
- **Cloudflare, "How and why the leap second affected Cloudflare DNS"**
  (5 minutes). One outage from subtracting two readings of the wrong clock.
  Read in full.
  [Read](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/)
- **Cockroach Labs, "Living Without Atomic Clocks"** (article). Ordering
  transactions without special hardware, and what is given up. Read in
  full.
  [Read](https://www.cockroachlabs.com/blog/living-without-atomic-clocks/)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Leslie Lamport, [Time, Clocks, and the Ordering of Events in a Distributed System](https://lamport.azurewebsites.net/pubs/time-clocks.pdf), Communications of the ACM, 1978 | partial read: the author's own copy, a scan; the abstract, the introduction, the sections on the partial ordering, logical clocks, ordering the events totally and anomalous behaviour, and physical clocks up to the start of the synchronisation algorithm; figures not seen | Happened-before in three rules and concurrency; a clock as a number given to each event; the lower number for the earlier event; the order made total by a fixed order on names; the telephone example and its two cures; the same commands in the same sequence, and one failure halting the method |
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: all of chapter 3 and section 4.1, and passages on pauses, last writer wins and commit timestamps; pictures on the slides not seen | The uses of time; the reply stamped before its question; the monotonic clock's value not comparable between machines; quartz, drift and 1 ppm; the round trip timed less the server's own time, the half each way and most networks giving no sign; slewing, stepping, 125 ms and 1,000 seconds; "concurrent" not meaning simultaneous; the three counter rules; the reverse not following; the vector clock, its comparison and its size; leap seconds in UTC; the daemon left wrong and the advice to monitor; a process paused unaware and two of its causes |
| Linux man-pages project, [clock_gettime(2)](https://man7.org/linux/man-pages/man2/clock_gettime.2.html), as served December 2026 | partial read: the descriptions of the clocks from the realtime clock to the boot-time clock, and the lines on setting the clock | The time-of-day clock counting from 1970, settable and subject to jumps; the monotonic clock not settable, its undefined start, and readings that do not go backwards |
| Russ Cox, [Proposal: Monotonic Elapsed Time Measurements in Go](https://go.googlesource.com/proposal/+/master/design/12914-monotonic.md), last updated January 2017 | partial read: the abstract and the background sections on clocks, computer clocks and the start of the one on Go; the proposal itself not read | A leap second handled by setting the clock back to repeat a second |
| chrony project, [Frequently Asked Questions](https://chrony-project.org/faq.html), undated | partial read: the paragraph on typical drift and the answer on how accurate the system clock is; the rest only scanned for keywords | Drift under 100 ppm and more in some virtual machines; half the round trip as the worst case; a steady measured offset that is still milliseconds wrong |
| Kimball and Sharif, Cockroach Labs, [Living Without Atomic Clocks](https://www.cockroachlabs.com/blog/living-without-atomic-clocks/), page dated January 2022 | full text read; one figure seen only as its caption | Each machine's own clock, rarely exactly in step, with no absolute time; the wait needing no atomic clock and being impractical at NTP-sized error; rerunning some reads |
| Apache Cassandra documentation, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), undated | partial read: the data versioning section and the sentence contrasting Cassandra with Dynamo's vector clocks | Whose clock stamps a write; last write wins |
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf), SOSP 2007 | partial read: section 4.4 on data versioning and one paragraph of section 6; its figure not seen | A list of counters on every version; an ancestor as a version no entry of which is larger; the five versions of the example and their servers; both versions returned to the client to merge; dropping the oldest entry at a threshold of about 10, and its admitted risk; timestamp reconciliation and session data |
| Kulkarni, Demirbas, Madeppa, Avva and Leone, [Logical Physical Clocks and Consistent Snapshots in Globally Distributed Databases](https://cse.buffalo.edu/tech-reports/2014-04.pdf), technical report, 2014 | partial read: the abstract, section 1, the problem statement, the algorithm and its explanation, four corollaries as stated, the section on resilience and the opening results; proofs not read | A logical clock's lack of any tie to the time of day; NTP at tens of milliseconds and at times 100 ms or more; the two parts of a hybrid timestamp and what it keeps |
| Oleg Obleukhov, Facebook, [Building a more accurate time service at Facebook scale](https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/), 2020 | partial read: the introduction, the paragraphs on leap seconds and architecture, and the passages comparing the two daemons; charts not seen | Within 10 ms, and hundreds of microseconds after the move |
| Levinson and Ridoux, AWS, [It's About Time: Microsecond-Accurate Clocks on Amazon EC2 Instances](https://aws.amazon.com/blogs/compute/its-about-time-microsecond-accurate-clocks-on-amazon-ec2-instances/), 2023 | partial read: the first three paragraphs and the section on ClockBound | The design target of the cloud time service |
| Corbett and others, Google, [Spanner: Google's Globally-Distributed Database](https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf), OSDI 2012 | partial read: the abstract and introduction, section 3, parts of 4.1.2 and 4.2.1, one sentence of 5.1, section 5.3 and the close of section 7; one figure seen only as its caption | The bound of 1 to 7 ms and its average; the range that contains the true time; the time servers; the commit wait and its expected length |
| John Graham-Cumming, Cloudflare, [How and why the leap second affected Cloudflare DNS](https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/), 2017 | full text read; two charts not seen | The incident, the 0.2%, and the advice to check for a negative difference |
| Google, [Leap Smear](https://developers.google.com/time/smear), last updated October 2023 | full text read | Smearing since 2008, and clocks run slightly slow for hours |
| Cockroach Labs, [Operational FAQs](https://www.cockroachlabs.com/docs/stable/operational-faqs), documentation read December 2026 | partial read: the two answers on clock synchronisation | The suspended virtual machine; the 500 ms default and the shutdown at 80% |
| Cockroach Labs, [Transaction Layer](https://www.cockroachlabs.com/docs/stable/architecture/transaction-layer), documentation read December 2026 | partial read: the parts on hybrid logical clocks, the enforcement of the maximum offset, reads inside the uncertainty window and non-blocking transactions | A hybrid logical clock on every transaction; the shutdown rule |
| Kyle Kingsbury, Jepsen, [Scylla 4.2-rc3](https://jepsen.io/analyses/scylla-4.2-rc3), 2020 | partial read: the background on last write wins, the first part of section 3.1 and one paragraph of the discussion | Acknowledged writes lost with clocks pushed apart; one second being enough; waiting for most or all replicas not preventing it; a higher timestamp cancelling another write |
| Riak documentation, [Causal Context](https://docs.riak.com/riak/kv/latest/learn/concepts/causal-context/index.html), undated | partial read: from the top to the start of the section on usage | The recommendation against resolving by timestamp |

**Our own reasoning, not taken from a source:**

- The figures in the first picture: a clock 5 ms fast, messages of 1 ms,
  and the stamps 105 and 102. The case itself is from Kleppmann's notes.
- The example of the 8 ms and 2 ms directions and its 3 ms error. The
  notes give the method and chrony's FAQ the worst case.
- Splitting what last write wins loses into two cases. The first is in
  Kleppmann's notes; the second follows from his example and is what
  Jepsen's test shows.
- The example in the second picture: its events, its two messages and
  every number, and the same events written as vector clocks. The rules are
  Lamport's and Kleppmann's.
- The sentence that a time-of-day timestamp can mislead once clocks differ
  by more than the gap between two events.
- Reading a server with no entry in Dynamo's list as 0, so that the notes'
  comparison of two lists applies to it.
- The arithmetic: 8.64 seconds a day, the ten writes in 10 ms, and 400 ms
  as 80% of 500 ms.
- The wording of the short version, the headings, the sentence that a
  vector clock detects a conflict and does not resolve it (Dynamo's paper
  and Riak's documentation both leave the merge to the client), and the
  sentence that the two designs after Lamport's example use physical
  clocks. Kleppmann's notes make that link for Spanner's clock.
- The three pictures, and the three self-check questions.

We could not open Justin Sheehy's article "There is No Now": its publisher
refused automated readers. We found no account by an affected company of
the leap second outages of June 2012, and no first-hand report from
production of data lost to clocks that disagreed, so the page cites a test and says
so. The current NTP FAQ gives 128 ms where Kleppmann's notes give 125 ms
for the step threshold; we cite the notes. The research notes for this
page are kept in the project repository.
