---
title: "What can go wrong between two machines?"
slug: unreliable-networks
type: building-block
stage: building-blocks
learned:
  - "Name the four things a network can do to a message, and the four causes that fit one unanswered call."
  - "Explain why a timeout is a guess, and why no number of acknowledgements makes both sides certain."
  - "Say, for any remote call in a design, what happens when the caller does not know whether it worked."
summary: "A message between two machines can be lost, delayed, duplicated or reordered, and a caller that hears nothing cannot tell why; so every remote call can end in 'unknown', and any verdict that a machine is dead can be wrong."
minutes: 14
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/unreliable-networks/fact-check-3.md
comprehension: pass       # round 2, 2026-12-24, reviews/unreliable-networks/comprehension-2.md
last_reviewed: 2026-12-24
---

# What can go wrong between two machines?

## The short version

**Across a network, "I do not know whether it happened" is a normal answer,
and a design must say what it does then.**

A message between two machines can be lost, delayed, duplicated or delivered
out of order. A caller that hears nothing cannot tell a lost request from a
lost reply, a slow machine or a dead one. A time limit ends the wait. It
does not say which of the four happened.

So every remote call has three outcomes: it worked, it failed, or you do not
know. And anything that declares another machine dead can be wrong.

## Before you read

- [What happens to one request?](one-request.md): a request is a chain of
  **hops**, and its time is counted in **round trips**, a message out and
  its reply back. Every hop is a place to fail.
- [What is system design?](../foundations/what-is-system-design.md): the
  parcel tracker, where a scanner that gets no reply sends its scan again.

## In plain words

Inside one machine, the parts share one fate. That is how Jacob
Gabrielson puts it in the Amazon Builders' Library: if the processor dies,
everything dies with it, and there is nothing left to handle.

A call across a network is different. The caller, the network and the
machine being called can each fail on its own while the others carry on.
Martin Kleppmann's lecture notes for a University of Cambridge course on
distributed systems call that a **partial failure**. Leslie Lamport, in a 1987 e-mail about the
servers at his lab, turned it into a wry definition: "A distributed
system is one in which the failure of a computer you didn't even know
existed can render your own computer unusable."

Take a driver's scanner in the parcel tracker. It sends a scan and waits.
Nothing comes back. Four different things may have happened: the request
was lost on the way, the reply was lost on the way back, the server is
slow, or the server is dead. From the scanner all four look the same.

![Four cases, each with a caller and a server. In the first the request is lost on the way and the work is not done. In the second the request arrives, the work is done, and the reply is lost. In the third the request arrives and the server is slow, so no reply has been sent yet. In the fourth the request reaches a server that is dead. In all four the caller sees the same thing: no reply.](../assets/unreliable-networks/same-silence.svg)

*Four causes, one symptom. Our own drawing.*

In the first case the scan was never recorded. In the second it was. In the
other two it depends on the moment the server slowed or died.

## How it works

### A network does four things to a message

Kleppmann's notes give a standard model of a network link: a message may
be lost, duplicated or reordered. Delay is a separate assumption, and
under the harshest one a message may take any length of time.

**TCP (Transmission Control Protocol)**, the layer under most requests,
hides loss and duplication inside one connection. But it gives
up after a time limit of its own. Past that point, the notes say, the
application has to retry and to recognise repeats itself.

### One round trip is eight steps, and each can fail alone

Gabrielson breaks one request and its reply into eight steps. The client
hands the request to the network, the network delivers it, and the server
checks it, then changes its own state. The same four follow for the reply.

The client sees only its own end. If the connection is refused, or the
network is unavailable at the moment of sending, it knows the server never
got the request. After a timeout, he writes, the result is unknown: the
work may or may not have happened. If the request was not delivered, the
work was not done. If the reply was not delivered, it was. The client sees
the same silence.

So a remote call has three outcomes where a local call has two: it worked,
it failed, or the caller does not know. Gabrielson's own list has five:
post failed, retryable, fatal, unknown and success.

### More messages do not buy certainty

An acknowledgement is a message and can be lost too. Then it needs its
own, and so on.

Jim Gray, in his 1978 notes on database operating systems, set this as a
puzzle. Two generals win only if they attack together. They can talk only
by runners, and a runner may get lost. They want a protocol, a plan of
messages, after which both are sure to march. This is the **two-generals
problem**, and Gray showed that no protocol with a fixed number of
messages solves it.

1. Suppose such protocols exist, and take the shortest one.
2. Lose its last runner.
3. If both still march, that message was not needed. Leave it out and you
   have a working protocol that is shorter, which contradicts step 1.
4. If not, a general who needed that message stays put. Its sender cannot
   know it was lost, so he marches alone. The protocol did not work.

Either way there is no shortest working protocol, so no protocol of fixed
length works. Kleppmann's notes give the conclusion: however many messages
are exchanged, neither general can ever be certain that the other will
turn up.

In a remote call the caller and the server are the two generals. As the
notes put it, a sender learns that a message arrived only by getting a
reply. So whoever sent the last message cannot know it arrived, and no
number of acknowledgements makes both sides certain.

### A timeout is a guess, not a detection

A **failure detector** is anything that decides whether another machine is
alive. Kleppmann's notes describe the usual one: send a message, wait, and
label the other machine crashed if no reply comes within a timeout. They
also state its limit. It cannot tell a crashed machine from a temporarily
unresponsive one, a lost message or a delayed one.

A detector built on a timeout is exact only where message delay and machine
speed have known upper bounds, links are reliable, and a crashed machine
stays down. There, silence past the bound can only mean a crash. Real
systems, the
notes say, behave well most of the time and now and then have delays with
no bound. The causes sit on both sides: on the wire, resent messages and
congestion; on the machine, scheduling and pauses while memory is
reclaimed.

Under those conditions no exact detector exists. What does exist is one
that is right in the end. For a while it may call a live machine dead, or
a dead one alive.
A timeout is a decision to stop waiting. How long to wait is settled in
[How should a call fail?](../decisions/timeouts-and-retries.md)

### A partition cuts links, not machines

When some links drop or delay every message for an extended time, the
network is **partitioned** (Kleppmann's definition). A 2018 study of
partition failures by Ahmed Alquraan and co-authors names three shapes:

- **Complete**: two groups of machines cannot talk to each other at all.
- **Partial**: two groups are cut off from each other, while a third can
  still reach both.
- **Simplex**: traffic flows in one direction only.

![Three machines, A, B and C. The link between A and C is cut. The links from A to B and from B to C work. A cannot reach C, and both can reach B, so A believes C is down while B sees nothing wrong.](../assets/unreliable-networks/partial-partition.svg)

*A partial partition. Our own drawing.*

What a database does while its machines
cannot reach each other is a choice, covered in
[How fresh do reads need to be?](../decisions/how-consistent.md)

### A machine can be half working

A **heartbeat** is a regular "I am alive" message from one machine to
whatever watches it. A 2017 paper by Peng Huang and co-authors, drawing on
Microsoft's Azure cloud, says the usual defences assume a part is either
correct or stopped. It names the case in between. A system is in **grey failure** when at
least one of its users sees it as unhealthy while the system's own observer
sees it as healthy.

Their example: a request handler is stuck while the part that sends
heartbeats still runs. Whatever reads the heartbeats sees a healthy
machine. A client sees a dead one.

![One machine with two parts. Its heartbeat part is running, and its heartbeats reach a health checker, which sees a healthy machine. Its request handler is stuck, so a client's request gets no reply, and the client sees a dead machine. One machine, two verdicts.](../assets/unreliable-networks/half-working.svg)

*Grey failure: the observer and the user see different things. Our own
drawing of the paper's example.*

### What follows for any design

- Every remote call has three outcomes, and the design says what happens on
  "unknown".
- Every remote call needs a time limit: silence has no natural end.
- Any call may arrive twice. The way out of "unknown" is to ask again, and
  "unknown" includes work that was done. TCP cannot help: a retry is a new
  request, which only the application can recognise as a repeat. Making
  that harmless is
  [How do you make a retry safe?](../decisions/idempotency.md)
- Any verdict that a machine is dead may be wrong.

Whether to wait for a reply at all is
[Call it now or queue it for later?](../decisions/sync-or-async.md)

## What it costs

**More cases to write and to test.** Gabrielson works an example: a
program with 10 test scenarios on one machine makes four remote calls that
can each end five ways. That is 4 × 5 = 20 cases for each scenario, and
10 × 20 = 200 tests. It is an illustration, not a measurement.

**Hiding faults is not free.** Retries and error correction mask loss, at a
price in speed. A 2018 study by Haryadi Gunawi and co-authors collected 101
reports of hardware that kept running in a degraded state. Its network reports had packet loss or corruption of 1% to 50%, and
the retries that followed cut throughput by orders of magnitude.

**Spare parts help less against a half-working part.** Huang and co-authors
give the case of a core network switch. When one crashes, traffic is routed
around it. When one silently drops some packets, it is not, because its
neighbours still see it as up. With many calls behind each request, nearly
every request crosses every core switch, so one grey switch delays nearly
all of them.

**Acting on a verdict costs something too.** Declaring a machine dead
starts a takeover: another machine assumes its role. "How it fails" has two cases where the takeover became
the incident.

## Rough numbers

This page gives no rate of network partitions. Our sources do quote counts,
but each is second-hand and for one network: Peter Bailis and Kyle Kingsbury
cite a study that found more than 500 partitions in five years on a
California education network. We read none of the studies behind those
counts. Bailis and Kingsbury's 2014 survey of real network failures says of
the evidence in general: "much of what we believe about the failure modes of
real-world distributed systems is founded on guesswork and rumor."

What has been measured is the failure of parts.

| What | Figure | Where and when |
|---|---|---|
| Link failures a day | mean 40.8, median 18.5 | Microsoft, tens of data centres, October 2009 to September 2010 |
| Links more than 99.99% available | about 80% | The same study |
| Backbone sites that lose every link | half fail less than once in 1,710 hours | Facebook, October 2016 to April 2018 |

The Microsoft study is by Phillipa Gill and co-authors (2011). Its lesson is
in the first two rows together: parts that are each very reliable still fail
every day when there are thousands of them. The study adds that a logged
failure need not become an outage.

The Facebook figure is from a 2018 study by Justin Meza and co-authors. It
counts sites on the backbone, which the paper calls edges. A site counts as
failed only when all of its links, at least three, are down. A year has
8,760 hours, and 8,760 ÷ 1,710 ≈ 5, so the median site failed about five
times a year. Half recovered within 10 hours.

## How it fails

### Both sides decide the other is dead

GitHub described this in 2012. Its file servers ran in pairs: one active,
one standing by. A switch upgrade blocked traffic between switches for roughly
a minute and a half, and many servers stopped hearing their partner's
heartbeat. Each decided to take over and sent a command to
power its partner off.
When the network returned, both machines in some pairs believed they were
active, and they shut each other down. Recovery took over five hours. Two
machines each acting as the one in charge is called **split brain**.

*How it shows:* two machines both act as the one in charge of the same
data.

GitHub's 2018 report shows what 43 seconds can cost. Maintenance broke the
link to its main data centre for that long. The program that picks which database copy takes changes runs as several
copies itself. Those outside the main site lost contact with it, formed a
majority, and moved that role to database copies on the other coast. When the link returned, each side
held changes the other lacked. Service was degraded for 24 hours and 11
minutes.

### The detector sees a healthy part

Cloudflare reported that in November 2020 a network switch half-worked for
six minutes. Some of its control protocols kept running while it failed to
forward all packets. Because it still looked alive, traffic was not moved
to its healthy twin. The report says a full failure would have been
handled.

The same fault put three coordinating machines into a partial partition.
Such a group has a **leader**, the one machine that changes go through,
and picks it by a vote called an **election**. One machine could not reach
the leader but could reach the third, and the third could reach both. The
first kept calling elections and the third kept voting for the existing
leader. The report says the group became read-only until the switch
recovered. The effects lasted 6 hours and 33 minutes.

*How it shows:* users see errors and slowness while health checks pass.

### A call that fails forever, quietly

Amazon Web Services reported in 2012 that some storage servers kept trying
to reach a data-collection server that had been replaced. No alarm went
off, because missing data was tolerated. But the code that retried leaked
memory. Days later the storage servers were too short
of memory to keep up with requests. Volumes slowed, and some stopped
answering.

*How it shows:* a resource shrinks slowly on machines with no errors.

Alquraan's study looked at 136 partition failures in 25 systems and
classed 90% as silent: the client got no error or warning. In 88%, cutting
off one machine was enough to cause the failure. The sample is not random.

## Going deeper

**What theory says cannot be done.** Fischer, Lynch and Paterson's 1985
paper assumes no limit on how slowly a process runs or how long a message
takes, no shared clocks, and no way to detect a death, so one process cannot
tell whether another has stopped or is running very slowly. Their theorem:
in that model no deterministic protocol for agreeing on a value is
guaranteed to finish if even one process may die. It holds even when every
message is delivered exactly once. Agreement is a later step on this path.

**A payment is not two generals.** Kleppmann notes that a shop charging a
card does not match the puzzle exactly. A payment can be refunded, and the
shop can ask the payment service afterwards what happened.

**How often partitions happen is argued.** Bailis and Kingsbury conclude
both that partitions happen in many real environments and that some
networks really are reliable. Meza's study says Facebook had seen no
catastrophic partition that cut its data centres off from each other. Alquraan's study quotes a count for Google from a paper we could read only
as an abstract, so we do not repeat it.

## Check yourself

<details>
<summary>1. What are the three outcomes of a remote call, and why can a timeout not reduce them to two?</summary>

It worked, it failed, or the caller does not know. A timeout only ends the
wait. The same silence fits a lost request, a lost reply, a slow machine
and a dead one.

</details>

<details>
<summary>2. Your service asks a payment provider to charge a card, and the call times out. What do you know, and what must the design say?</summary>

You do not know whether the card was charged. The design must not treat
the timeout as "failed". It says how to find out: ask the provider what
happened, or send the request again in a form the provider can recognise
as a repeat.

</details>

<details>
<summary>3. Every health check is green. Customers report that about a third of requests hang. Restarting one machine cures it. What was happening?</summary>

A grey failure. One machine answered the health check while its request
handling was stuck. The checker and the users were observing different
things, so the checker's verdict was wrong.

</details>

## Read or watch next

- **Jacob Gabrielson, "Challenges with distributed systems"** (about 20
  minutes). The eight steps and the unknown outcome. We read about three
  quarters.
  [Read](https://aws.amazon.com/builders-library/challenges-with-distributed-systems/)
- **Bailis and Kingsbury, "The Network is Reliable"** (13 pages). Dozens of
  short accounts of real partitions, open about being anecdotes.
  [Read](https://www.bailis.org/papers/partitions-queue2014.pdf)
- **Huang and others, "Gray Failure"** (6 pages). The half-working case
  and why heartbeats miss it.
  [Read](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf)
- **Martin Kleppmann, Cambridge lecture notes, chapter 2**. Two generals,
  timing models and failure detectors. We read parts; the lecture videos
  were not watched.
  [Read](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf)
- **Cloudflare, "A Byzantine failure in the real world"** (the page says 10
  minutes). A half-working switch, step by step.
  [Read](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/)

The first reading time is our estimate.

## Sources

What each source was used for, and how much of it we read. We watched no
video and listened to no audio. Pictures and charts inside the sources were
not seen.

| Source | Access | Used for |
|---|---|---|
| Jacob Gabrielson, [Challenges with distributed systems](https://aws.amazon.com/builders-library/challenges-with-distributed-systems/), Amazon Builders' Library, undated | partial read: from the introduction through "Handling unknown unknowns", roughly the first three quarters | Shared fate on one machine; client, network and server failing independently; the eight steps; the refused connection as the case where the client knows the request never arrived; the unknown result after a timeout; five outcomes of a remote call; 10 scenarios becoming 200 |
| Leslie Lamport, [e-mail "distribution"](https://lamport.azurewebsites.net/pubs/distributed-system.txt), 28 May 1987 | full text read | The quoted definition; that it was about servers at his lab |
| Martin Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: section 2.1 in full; the parts of 2.3 on links, partitions and timing models; the part of 2.4 on failure detectors; section 1.1 on partial failure (read by the fact checker) | The term partial failure; lost, duplicated, reordered; unbounded delay; what TCP hides and where it stops; that neither general can ever be certain; the link from two generals to a sender awaiting a reply; the usual failure detector and what it cannot tell apart; when a timeout is exact; causes of delay on the wire and on the machine; the detector that is right in the end; the definition of a partition; the payment caveat |
| Jim Gray, [Notes on Data Base Operating Systems](https://jimgray.azurewebsites.net/papers/dbos.pdf), 1978 | partial read: the subsection "The generals paradox" and the paragraphs around it, of 89 pages | The two-generals problem and its proof |
| Alquraan, Takruri, Alfatafta and Al-Kiswany, [An Analysis of Network-Partitioning Failures in Cloud Systems](https://www.usenix.org/system/files/osdi18-alquraan.pdf), OSDI 2018 | partial read: abstract, introduction, section 2.1, findings 1 to 5 and their tables as text; section 3 on method and limits (read by the fact checker) | The three shapes of partition; 136 failures in 25 systems; 90% silent and what silent means; 88%; that the sample is not random; that it quotes a count for Google |
| Huang and six co-authors, [Gray Failure: The Achilles' Heel of Cloud-Scale Systems](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf), HotOS 2017 | full text read; figures seen only as captions | The definition of grey failure; the stuck handler with a working heartbeat; the assumption of correct or stopped; the core switch that silently drops packets |
| Gunawi and 20 co-authors, [Fail-Slow at Scale](https://www.usenix.org/system/files/conference/fast18/fast18-gunawi.pdf), FAST 2018 | partial read: abstract, introduction, the passages on fault conversion and time to detect | 101 reports; 1% to 50% loss and what the retries cost |
| Bailis and Kingsbury, [The Network is Reliable](https://www.bailis.org/papers/partitions-queue2014.pdf), ACM Queue, 2014 | full text read: the copy on Bailis's own site, body and references 1 to 17 | The quotation on guesswork; the count of more than 500 partitions, which it cites from a study we did not open; the two-sided conclusion |
| Gill, Jain and Nagappan, [Understanding Network Failures in Data Centers](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/01/sigcomm11netwiser.pdf), SIGCOMM 2011 | partial read: abstract, introduction, the study period, the table of failures per day | Link failures per day; about 80% of links above four nines; a logged failure is not an outage |
| Meza, Xu, Veeraraghavan and Mutlu, [A Large Scale Study of Data Center Network Reliability](https://research.facebook.com/publications/a-large-scale-study-of-data-center-network-reliability/), IMC 2018 | partial read: abstract, major observations and the backbone passages | 1,710 hours and 10 hours; how a failed site (the paper's edge) is counted; no catastrophic partition between data centres |
| Fischer, Lynch and Paterson, [Impossibility of Distributed Consensus with One Faulty Process](https://groups.csail.mit.edu/tds/papers/Lynch/jacm85.pdf), 1985 | partial read: abstract and introduction; one sentence of the model section, that processes act deterministically, read by the fact checker; the rest of the model and the proof were not read | The model's assumptions and the theorem as stated in the introduction |
| GitHub, [Downtime last Saturday](https://github.blog/2012-12-26-downtime-last-saturday/), 2012 | partial read: background, what went wrong, file server impact, start of recovery | The 2012 incident; the term split brain |
| GitHub, [October 21 post-incident analysis](https://github.blog/2018-10-30-oct21-post-incident-analysis/), 2018 | partial read: summary, background, timeline, first parts of next steps | The 2018 incident |
| Tom Lianza and Chris Snook, Cloudflare, [A Byzantine failure in the real world](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/), 2020 | full text read by the fact checker, through the postscript; images not seen. The writer's notes covered all but the last paragraphs | The 2020 incident. The report calls the fault Byzantine, and its postscript says omission fault fits better; the page applies neither word |
| Amazon Web Services, [Summary of the October 22, 2012 AWS Service Event in the US-East Region](https://aws.amazon.com/message/680342/), 2012 | partial read: the first section only | The retry that leaked memory |
| Govindan and others, [Evolve or Die](https://research.google/pubs/evolve-or-die-high-availability-design-principles-drawn-from-googles-network-infrastructure/), SIGCOMM 2016 | abstract only | Nothing on the page. It is the paper behind the Google figure we do not give |
| Waldo, Wyant, Wollrath and Kendall, *A Note on Distributed Computing*, 1994 | could not access: the author's pages and the publisher's record refused the request | Nothing on the page |

**Our own reasoning, not taken from a source:**

- The four rows of the first picture. Kleppmann lists four things a
  timeout cannot tell apart (a crashed machine, an unresponsive one, a lost
  message, a delayed message) and elsewhere separates a lost request from a
  lost acknowledgement. Splitting the lost message in two, folding the
  delayed message into "slow", and marking which rows leave the work done
  are ours. So is the same reading under the eight steps.
- Folding Gabrielson's five outcomes into three, and counting two for a
  local call.
- In the two-generals passage: the proof set out as numbered steps,
  including that the sender cannot know his runner was lost and so marches
  alone; and reading the caller and the server as the two generals. Gray's
  proof is five sentences. Kleppmann's example is a shop and a payment
  service; the acknowledgement of an acknowledgement is his.
- "Silence past the bound can only mean a crash", and "a timeout is a
  decision to stop waiting".
- The list under "What follows for any design", as a summary. Its items
  rest on the sources named in the sections above it. That a retry is a
  new request is our gloss on Kleppmann's point that the application must
  recognise repeats itself.
- "Acting on a verdict costs something too", the gloss of a takeover, and
  the three "how it shows" lines.
- Calling the Cloudflare case a partial partition, by the definitions in
  Alquraan's study, and the one-clause definitions of a leader and an
  election. The report does not use the term partial partition.
- The arithmetic 8,760 ÷ 1,710, 4 × 5 and 10 × 20, and the reading of the
  Microsoft table.
- The three self-check questions and their answers. The second answer
  follows Kleppmann's remark that a shop can ask afterwards.

Three posts on Kyle Kingsbury's personal site were not used: the site
refuses automated readers. The list of fallacies attributed to Peter
Deutsch was read only in James Gosling's copy and is not used. *Designing Data-Intensive Applications* was not opened and
supports nothing here. The research notes and review reports for this page
are kept in the project repository.
