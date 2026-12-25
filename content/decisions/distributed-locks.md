---
title: "Do you need a lock, and can you trust it?"
slug: distributed-locks
type: decision
stage: decisions
learned:
  - "Say whether a job needs a lock at all, by asking what two workers at once would cost."
  - "Trace how a stalled holder and a new holder both come to believe they hold one lease."
  - "Decide what the resource must check before a lock can protect correctness, and what to do when it cannot check."
summary: "Often you need no lock: conditional writes do the job. A lock that expires can be held by two workers at once, so alone it is enough only to save repeated work; for correctness the resource must check a fencing token on every write."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/distributed-locks/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/distributed-locks/comprehension-1.md
last_reviewed: 2026-12-25
---

# Do you need a lock, and can you trust it?

## The short answer

**Often you need no lock. Never trust one alone.**

A **lock** lets one worker at a time change a **resource**. It expires,
so a stalled worker can lose it unaware.

- If two workers at once only repeat work: a cheap lock with an expiry.
  Treat it as approximate.
- If they leave wrong data:
  - Each write can carry its own condition: no lock needed. Make each
    write conditional.
  - Otherwise: a lock whose fencing token the resource checks on every
    write.
  - It cannot check: no lock makes it safe. Make the action safe to repeat, or claim it first in your own database.

## Before you read

- [How do copies of data stay in step?](../blocks/replication.md) A
  fencing token is a number that rises with each grant; storage refuses a
  lower one.
- [Why can machines not agree on the time?](../blocks/time-and-order.md) A
  paused process does not know time passed.
- [How do you make a retry safe?](idempotency.md) A conditional write; a
  unique constraint; a request safe to repeat.

## In plain words

Inside one program a lock is a flag in memory. Machines share no memory,
so a third party keeps the flag. Workers ask a **lock service** for a
name, and it says yes to one of them. That one is the **holder**.

The parcel tracker bills its senders, the shops that post parcels, once a
month. The invoice run is installed on two workers, A and B, and only one
may run it. The invoice table is the resource.

A holder can crash and never hand the lock back, so each grant has a time
limit, after which the service may give it to another. Such a lock is a
**lease**.

The limit is also the weak point: the service cannot tell a dead holder
from a slow one. Suppose the lease lasts 20 seconds. A is granted the
lock at 0 s. At 8 s its machine pauses it for 22 seconds. At 20 s the lease
ends, and at 22 s the service grants the lock to B. At 8 + 22 = 30 s, A
wakes, knows none of this, and goes on writing invoices.

![At second 30, three answers to who holds the invoice lock. The lock service says worker B, under grant 8, given at 22 seconds. Worker B says it does, under grant 8. Worker A, stalled from 8 seconds to 30 seconds while its 20-second lease ended, says it does, under grant 7. So two workers believe they hold one lock. Below, two things the invoice table can do with A's write: with no check it takes the write and some senders get two invoices; if it checks the grant number, then once B has written it has seen 8 and refuses 7.](../assets/distributed-locks/who-holds-the-lock.svg)

*Our own drawing; the workers, times and grant numbers are made up.*

The service made no mistake: it gave the lock to one worker at a time. What
it cannot do is stop A.

## When to choose what

### Ask what two at once would cost

Martin Kleppmann, author of Cambridge's lecture notes on distributed
systems, split locks by this question in a 2016 post. If a failed lock
means work done twice, it saves effort; if wrong or lost data, it protects
correctness. The table is our rule.

| What you find | Do |
|---|---|
| Two at once only repeat work | A cheap lock with an expiry. Treat it as approximate |
| Wrong data, and each write can carry its own condition | No lock needed. Make each write conditional |
| Wrong data, some writes cannot, and the resource can check a token | A lock that issues a fencing token, which the resource checks on every write |
| Wrong data, and the resource cannot check a token | No lock makes it safe. Make the action safe to repeat, or claim it first in your own database |

### Repeated work only: a cheap lock

A **cheap lock**, our name, is one in a store you already run. For this
case Kleppmann advises a single cache server: set a key only if it is
absent, with an expiry, and note in the code that the lock is approximate.

### Conditional writes: no lock

Our reasoning: if each write carries a condition that alone keeps it
right, such as "only if it does not exist yet", both workers may run, and
the store refuses the second of each pair. The invoice run is such a job
once the table has a unique constraint on sender and month: each sender
gets one invoice.

Jepsen, a project that tests databases, advised in a 2020 report that a
resource guarded by a lock be safe with the lock removed. That table is. A
lock kept on only saves repeated work, as in the first row.

### Otherwise: a token the resource checks

Suppose the run first deletes the month's drafts. A delete has nothing to
compare: A's late delete would remove B's rows.

The lock service numbers each grant: A's was 7, B's is 8. Every write
carries its grant number, and the resource refuses a number lower than one
it has seen. Once B has written, A's 7 is refused. In our sketch, the
table keeps the highest number taken, and every write is conditional on
it:

```text
write(change, grant):
  if grant < highest_grant: refuse
  highest_grant = grant
  apply change
```

If A wakes before B has written, the stored number is still 7 and A's
write is taken: a token cannot refuse it. It gives an order: after B's
first write, nothing more of A's gets in. So each holder presents its
number before it acts: B writes its 8 before reading anything.

The documentation of etcd, a store whose members
[agree by majority](../blocks/agreement.md), names the number to send, a
revision; Jepsen's report says the lock key's.

A token does not make several writes all-or-nothing: Jepsen's report notes
that a holder can still stop halfway. Our advice: make each step safe to repeat and record the steps as in
[the step before this one](cross-service-transactions.md).

### The resource cannot check

An outside service that takes no extra field cannot refuse a stale
request. Chubby, Google's lock service, has a stopgap that its 2006 paper
calls imperfect: when a holder is lost, nobody may take the lock for a
**lock-delay** of up to one minute. Consul, a store like etcd, has the
same, 15 seconds by default.

A delay makes two holders rarer, not impossible. Our advice: make the
action safe to repeat, as the retry step showed, so two at once only
repeat work.

Or claim it first. Suppose invoices go out through an e-mail service that
takes no token. Before each send, a worker inserts "sender 41, March" into
its own database under a unique constraint, and skips the send if refused.
A worker that dies before sending leaves it unsent; the last step shows a retry can repeat.

### The decision in one picture

![Three questions in order. First: would two workers at once only repeat work? If yes, use a cheap lock with an expiry and treat it as approximate. If no, data would be wrong, so ask the second: can each write carry its own condition? If yes, no lock is needed: make each write conditional. If no, ask the third: can the resource check a token on every write? If no, no lock makes it safe: make the action safe to repeat, or claim it first in your own database. If yes, use a lock that issues a fencing token, which the resource checks on every write.](../assets/distributed-locks/do-you-need-a-lock.svg)

*Our rule, built on Kleppmann's split. No source states it as a whole.*

## What it costs

- **In a majority store, every grant is a write to agree on.** By Chubby's
  2006 paper, its log update adds 5 to 10 ms to a write, timed at the
  client, and lock operations are writes.
- **A wait after a holder dies.** Nobody takes over until the lease has run
  out, plus any lock-delay. A shorter lease recovers sooner, and more often
  expires on a holder that was only slow.
- **A service that everything leans on.** By Chubby's paper, one system of
  hundreds of machines began a recovery lasting tens of minutes when Chubby chose a new leader.
- **A lock per request costs most.** With locks taken per transaction,
  Chubby's paper says, the service's load rises with all its clients'
  transactions together, and a brief outage may stall many.
- **Work in every resource.** With tokens, each one has to store the
  largest it has seen and compare. Chubby's paper finds them simple to use,
  but says important protocols change slowly, which is why it has
  lock-delay.

## Rough numbers

**How long nobody works.** Ours. Suppose a 20 s lease that the holder
renews every 5 s. If it dies right after a renewal, the lease has 20 s to
run. If it dies just before the next, 20 − 5 = 15 s. Add a lock-delay of
15 s: 15 + 15 = 30 s to 20 + 15 = 35 s with no holder.

**What one library sets.** Choosing a leader is taking a lock: the leader
is the holder. Kubernetes runs programs across machines. Comments in its
leader election library give its core clients' defaults: a 15 s lease, and
a leader that cannot renew gives up after 10 s. Ours: nobody else takes
over before 15 s, so an old leader that is not stalled stops
15 − 10 = 5 s early.

**Short leases failed under test.** Jepsen's 2020 report tested etcd 3.4.3;
a bug in its lock made this worse. With no fault injected, leases of 1 to
3 s mostly let two hold one lock after minutes of testing. In one test a
lock guarded updates that each read a set and wrote it back about a second
later: five machines, a 2 s lease, five processes, a pause injected every
5 s. About 18% of acknowledged updates were lost.

## How it fails

### Two holders at once

The stall in "In plain words" is one route. Kleppmann gives another: a
write sent in time that the network delivers after the lease has ended.
Checking the lease just before the write does not help, he notes: a stall
can fall between the two.

*Defence:* the token.

### A check made before acting goes stale

A report by Amazon Web Services (AWS) on an outage of October 2025
describes three independent programs that each applied ordered plans for
the DNS records of its database DynamoDB, which map its name to addresses.
Each checked once, before starting, that its plan was newer than the last
one applied. One ran unusually slowly. Meanwhile another applied a newer
plan and began deleting old ones. The slow one then wrote its much older
plan over the newer, and the clean-up deleted that plan, which removed
every address for the regional endpoint.

The report names no lock. The reading is ours: plans had an order, and
the comparison was not made at the moment of the write.

*Defence, ours:* put the comparison in the write.

### A lock that is not released

Close, by its engineer's 2021 account, used an old library lock in a cache
server. The key's value was the lock's expiry time, at most 60 s ahead,
and a waiter was allowed to overwrite a time that had passed. Under a
burst of requests, a waiter could read the key, be held up, and then write
a time worked out before another process took the lock. That holder's
release code saw an older time than its own, assumed the lock had passed
on, and did not delete the key.

Everyone waited for that time to pass: a section of about half a second
took up to 60 s a turn, and requests piled up until machines ran out of
memory. The post reports no customer impact.

*Defence:* Close's fix: its client library's current lock.

### Leases lapse across a fleet

The same AWS report covers a system that holds one lease per physical
server and renews through a check that needed DynamoDB. During the outage
the leases timed out. When DynamoDB returned, re-granting the whole fleet at
once took so long that attempts timed out and queued again.

*Defence, ours:* know what renewal depends on, and rehearse a mass
re-grant.

## Going deeper

**The argument over Redlock.** Redis, a cache server, documents Redlock,
an algorithm that takes the lock on independent servers, five in its
examples, and counts it held if a majority agree in time. Kleppmann's 2016
post makes two objections. Any lease is unsafe for correctness unless the
resource checks a token, and Redlock issues only a random value. And its safety rests on timing: his examples
are a server clock that jumps and a client that stalls while replies are
in flight. His verdict: too heavy to save repeated work, not safe enough
for correctness.

Salvatore Sanfilippo, the algorithm's author, replied the next day. A
resource that can reject stale writes hardly needs a strong lock, he
argues, and locks matter most where nothing else controls the resource.
The random value can serve in a conditional write on the resource. The
algorithm needs clocks that run at about the same rate, not clocks that
agree. A stall while acquiring is caught, because the client reads the
time before and after. A stall after that is not, which he says is true of
every lock that releases by itself. He accepted that Redis should read the
monotonic clock and rejected the verdict.

Kleppmann's update note says he stands by his conclusions. Redis's page
still presents the algorithm, and tells readers concerned with correctness
to implement fencing tokens. Our reading: where the resource can check,
both have it compare a value.

**Leaders are no safer.** The Kubernetes library's first comment says it
cannot promise a single acting leader.

## Check yourself

<details>
<summary>1. A lock protects correctness. When can you trust it?</summary>

Never alone. If each write can carry its own condition: no lock needed.
Otherwise: a lock with a fencing token, which the resource checks on
every write. If the resource cannot check, no lock makes it safe: make
the action safe to repeat, or claim it first in your own database.

</details>

<details>
<summary>2. Two servers each redraw a product thumbnail when its photo changes. A redraw takes 40 s of processor time and always gives the same file. Lock?</summary>

Two at once only repeat work. A cheap lock with an expiry, such as a key
in the cache server you already run. Treat it as approximate.

</details>

<details>
<summary>3. A payroll run takes a 10 s lease from a store that agrees by majority, then writes 300 payslip rows. Twice, rows appeared double. The store's log shows one holder at a time. Why?</summary>

A holder stalled past its lease and carried on. The lock was trusted
alone. Each row can carry its own condition, one payslip per employee per
month: make each write conditional, and the lease only saves repeated
work.

</details>

## Read or watch next

- **Martin Kleppmann, "How to do distributed locking"** (about 4,000
  words). The case for tokens. Read in full.
  [Read](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html)
- **Salvatore Sanfilippo, "Is Redlock safe?"** (about 3,000 words). The
  reply. Read in full.
  [Read](http://antirez.com/news/101)
- **Close, "Race to the Lock: A Postmortem Story"** (about 1,500 words). A
  library lock failing, line by line. Read in full.
  [Read](https://making.close.com/posts/race-to-the-lock/)

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures in the sources were not
seen, so nothing here rests on a figure, and both drawings are our own
design. Documentation is as the sites served it in December 2026.

| Source | Access | Used for |
|---|---|---|
| Martin Kleppmann, [How to do distributed locking](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html), 2016, with an update note | full text read; its two figures not seen | The split between a lock that saves effort and one that protects correctness; the single cache server for the first case, marked approximate in the code; the token checked by storage; the delayed write; why a check before the write does not help; both objections to Redlock and the verdict; the update note; the date of Sanfilippo's reply |
| Salvatore Sanfilippo, [Is Redlock safe?](http://antirez.com/news/101), 2016 | full text read; the comment thread not read | His reply, point by point: tokens and strong locks, locks mattering most where nothing else controls the resource, the random value in a conditional write, actions with nowhere to check a token (cited only under our own reasoning), clock rate, the stall during and after acquiring, the monotonic clock |
| Redis, [Distributed Locks with Redis](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) | full text read; the list of client libraries skimmed | The Redlock algorithm, five servers in its examples; the advice to implement fencing tokens |
| Mike Burrows, Google, [The Chubby lock service for loosely-coupled distributed systems](https://static.googleusercontent.com/media/research.google.com/en//archive/chubby-osdi06.pdf), OSDI 2006 | partial read: the second half of section 2.1, section 2.4, the first half of 2.8, section 4.1 and the first four items of 4.6 | Lock-delay of up to one minute, called imperfect; the log update adding 5 to 10 ms to a write; load and outages with locks per transaction; the recovery of tens of minutes; why it has lock-delay |
| Kyle Kingsbury, Jepsen, [etcd 3.4.3](https://jepsen.io/analyses/etcd-3.4.3), 2020 | partial read: the abstract, section 2.4, section 3.2, the lock rows of the issue table, the lock paragraphs of the discussion, section 4.1; one figure not seen | That a guarded resource should be safe with the lock removed; the lock key's revision as the token; that a token does not make several writes all-or-nothing; leases of 1 to 3 s mostly letting two hold one lock with no fault injected; the bug in that version's lock; the 18% figure and its set-up |
| etcd, [etcd versus other key-value stores](https://etcd.io/docs/v3.6/learning/why/), v3.6 | partial read: the ZooKeeper comparison bullets, the section on coordination and the notes on lock and lease | The revision as the number to send |
| HashiCorp, [Consul: Sessions and distributed locks overview](https://developer.hashicorp.com/consul/docs/automate/session) | full text read; one diagram not seen | Lock-delay of 15 s by default; that the delay is no guarantee (cited only under our own reasoning) |
| Ensar Basri Kahveci, Hazelcast, [Distributed Locks are Dead; Long Live Distributed Locks!](https://hazelcast.com/blog/long-live-distributed-locks/), 2019, a vendor's own account | partial read: the summary bullets, the paragraph on checking then acting, the opening of the session section, the fencing section through the note that every outside service must take part; code and the testing section not read | That each resource must store the largest token it has seen and compare; the stale holder that gets in before the new holder has shown its token, and presenting the token before acting |
| Kubernetes authors, [client-go leaderelection.go](https://raw.githubusercontent.com/kubernetes/client-go/master/tools/leaderelection/leaderelection.go), master branch | partial read: the package comment and the comments on three settings; the code not analysed | The 15 s and 10 s defaults for core clients; that it cannot promise a single acting leader |
| AWS, [Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/101925/), October 2025 | partial read: the opening summary, the DynamoDB section through the race, the paragraphs on leases in the EC2 section, the closing changes; the load balancer and other-services sections not read | The stale check and what it deleted; the leases that timed out and the re-granting that kept timing out |
| Alec Rosenbaum, Close, [Race to the Lock: A Postmortem Story](https://making.close.com/posts/race-to-the-lock/), 2021 | full text read; charts not seen | The old lock, the overwritten value, the release that did not delete, the 60 s turns, memory, no customer impact, the fix; the expiry time kept as the key's value, at most 60 s ahead; a waiter allowed to overwrite a time that had passed; requests piling up |

**Our own reasoning, not taken from a source:**

- The rule as a whole: the four rows, the three questions and their order,
  and the picture. The split by cost is Kleppmann's, and the test of
  removing the lock is Jepsen's.
- That a job whose writes each carry their own condition needs no lock,
  that the invoice run is one once its table has a unique constraint, and
  that a lock kept there only saves repeated work. The conditional write
  and the unique constraint are from the step on retries.
- The name "cheap lock".
- The draft-deleting run as a write that cannot carry a condition.
- The sketch of the check and its stored number. That the resource stores
  the largest token and compares is from the sources in the table.
- What a token can and cannot do when the stale holder writes first: that
  the write is taken, and that the token still gives an order. The case
  and the answer, presenting the token before acting, are from the
  Hazelcast post; "B writes its 8 before reading anything" is our reading
  of it.
- What to do about a holder that stops halfway: steps safe to repeat and recorded steps.
- "No lock makes it safe", claiming an action first with an insert in
  your own database, the e-mail example, and that an action made safe to
  repeat moves to the first row. Sanfilippo points out actions with
  nowhere to check a token; neither author shows a way to fence them.
- "A delay makes two holders rarer, not impossible", from the Chubby paper
  and Consul's page saying the delay is no guarantee.
- That the lock service made no mistake in the invoice example.
- "A shorter lease recovers sooner, and more often expires on a holder
  that was only slow."
- "Choosing a leader is taking a lock" and "Leaders are no safer".
- Every sum: the 15 to 20 s and 30 to 35 s with no holder, and the 5 s
  margin with its condition that the old leader is not stalled.
- Reading the AWS stale check as this page's failure, and "put the
  comparison in the write". The report uses neither idea.
- "Know what renewal depends on, and rehearse a mass re-grant". The report
  says only that no recovery procedure existed.
- "Everyone waited for that time to pass" in the Close account: the post
  says the lock stayed held until its expiry.
- That, where the resource can check, both authors in the Redlock argument
  have it compare a value.
- The invoice run, workers A and B, grants 7 and 8, both drawings, and the
  thumbnail and payroll scenarios.

**Left out because we could not verify it:** any first-hand report of a
lease expiring under a stalled holder and a second holder then damaging
data: we found none, and know the hazard from descriptions and tests; any
account of Redlock failing in production, and any independent test of it;
whether Redis now times expiry with a monotonic clock; whether the etcd
fault Jepsen found was fixed, and in which release; how other stores
number their grants, where we read it only second-hand; a measured
comparison of lock stores. A 2025 conference talk on leader election was
read as slides only and supports nothing here. The research notes for this
page are kept in the project repository.
