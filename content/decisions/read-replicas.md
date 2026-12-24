---
title: "Should you add read replicas?"
slug: read-replicas
type: decision
area: scaling
summary: "Add read replicas only when a tuned database still cannot answer all its reads, send them only the reads that can be slightly old, and know whether the main database could cope with the replicas gone."
minutes: 11
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# Should you add read replicas?

## The short answer

**Only for too many reads.** A read replica is a second database server that
keeps a copy of your main one and answers questions from the copy. The copy is
always slightly behind.

Add replicas when your main database, with its slow queries already fixed,
still cannot answer everything it is asked. Send a replica only the requests
that can accept a slightly old answer. By default, everything else stays on
the main database.

Replicas do not help if the trouble is too many changes, one slow query, or
too much data. **And a replica is not a backup.**

## Before you read

- You know what a database query is.
- You have a rough count of your requests a second. See
  [How big is it? Estimating load](estimate-load.md).
- A cache is the other common way to take work off a database. See
  [Should you add a cache?](add-a-cache.md)

## In plain words

A shop has one stock book. Every sale and delivery is written in it, and
staff look things up in it all day. When the queue to look things up grows too
long, the shop makes copies of the book, for looking up only. Each change is
still written in the original first, and reaches the copies a moment later.

A request that only looks at data is a **read**. A request that changes data
is a **write**. The server that takes every write is the **primary**. It sends
each change, in order, to the other servers, and they apply the changes in the
same order. Each of those servers is a **replica**. One that answers reads is
a **read replica**. Your application cannot write to it.

![Your application sends writes to the primary and reads to the replicas. The primary sends each change on to the replicas, where it arrives a moment later. That delay is the replication lag.](../assets/read-replicas/primary-and-replicas.svg)

The copying is called **replication**. By default, in the databases
PostgreSQL and MySQL, the primary does not wait for its replicas. It confirms
a write as soon as it has saved the write itself. So a replica is always a
little behind, and the delay is called **replication lag**.

Two things follow. A replica can give an answer that is out of date. And
every replica must apply every write, so replicas add room for reads only.

## When to choose what

### First: name the problem you have

**Load** is the amount of work a server is asked to do. Replicas help with
some kinds of load and not with others.

| Your problem | Do replicas help? | Why |
|---|---|---|
| More reads than one server can answer | Yes | Reads that can be slightly old move to replicas |
| Big reports slow everyone else down | Yes | Reports run on a replica of their own |
| The primary might die | Yes, as a standby | A **standby** is a replica kept ready to take over as primary |
| Too many writes | No | Every write still goes to one server, and each replica must apply it too |
| One slow query | No | A replica runs the same query on the same data |
| Too much data | No | Each replica is a full copy |
| A mistake might destroy data | No | A replica copies a mistaken delete as faithfully as anything else. Keep backups |

The "one slow query" row is our own reasoning; no source we read says it in
those words. Fix the query first, as you would
[before adding a cache](add-a-cache.md).

### Then: decide which reads may be old

Go through the places where your code reads data. Mark each one "may be
slightly old" or "must be current". Start with every read on the primary,
which is what MongoDB, another database, does by default. Move the first
kind to replicas, one place at a time.

Keep these on the primary:

- **A read your code uses to decide a write.** Shopify, the online shop
  platform, points out that an old answer used this way does permanent damage.
- **A read inside a group of steps that also writes.** A PostgreSQL replica
  refuses the write.
- **A user's reads straight after that user's own write.** Otherwise people
  save a change and do not see it.

The usual first tool for the third case: after a user writes, send that
user's reads to the primary for a short, fixed time. GitHub, the code hosting
site, used five seconds before 2017. The load balancer built into GitLab,
another code host, uses up to 30 seconds, and goes back to replicas sooner if
they have caught up.

### Give each replica one job

A standby and a read replica want opposite settings. PostgreSQL's
documentation says a standby should never fall far behind, while a replica
for long queries may need to pause copying while a query runs. During that
pause, everyone reading from that replica sees older data. If the pause is
capped, the long query is cancelled instead.

So do not run reports on the replica your users read from, and do not count
a busy read replica as your standby.

### The decision in one picture

![Three questions in order. Is your problem too many reads, with the slow queries already fixed? If no, replicas will not help. Can many of those reads use a slightly old answer? If no, replicas will not help. Could the primary carry every read and write with the replicas gone? If yes, the replicas are headroom: add replicas for reads that can be slightly old. If no, you depend on them: do the same, and also keep a spare replica.](../assets/read-replicas/three-questions.svg)

To answer question 3, add up your reads and writes as shown under "Rough
numbers", and compare the total with what the primary can do.

If the answer is no, the system cannot run without its replicas. Keep one
more replica than the reads need, and find out how long it takes to build a
new one. The defences are under "How it fails".

## What it costs

- **Money.** Amazon's managed database service, RDS, bills a replica as a
  full database server. Google's documentation for its own service warns that
  a replica smaller than its primary can fall behind. So budget one more
  server of the primary's size for each replica.
- **Stale answers.** Stale means out of date. Some readers will see old data.
  You choose which readers, not whether.
- **A decision for every read.** With one database, no read needed a label.
  Now each one is "may be old" or "must be current", and a wrong label is a
  bug that shows only when lag is high. This cost is our judgement.
- **More to run.** You need to measure lag and be warned when it grows. You
  need a practised way to rebuild a replica. You need a plan for when the
  primary dies: PostgreSQL does not include software that notices a dead
  primary and puts a standby in its place.
- **A hidden dependency.** Once replicas carry most reads, the primary alone
  may no longer be able to. Then losing the replicas takes the site down.

## Rough numbers

**Lag in normal conditions.** Each figure is one organisation's statement.

- PostgreSQL's documentation: typically under one second, if the replica is
  powerful enough to keep up.
- GitHub, 2017, on MySQL: under a second expected. One snapshot of four
  groups of servers showed 0.04 to 0.39 seconds.
- Amazon Aurora, a database whose replicas share one set of disks with the
  primary: usually much less than 100 milliseconds, by Amazon's
  documentation.

None of these is a limit. Amazon and GitHub both say lag rises under heavy
writes. We found no independent measurement of lag under load.

**What replicas take off the primary.** Suppose 1,000 reads and 100 writes a
second, and 30% of reads must be current. The primary keeps all the writes and
30% of the reads: 100 + 0.3 × 1,000 = 400 requests a second, down from 1,100.
The other 700 reads go to replicas. With two replicas that is
700 ÷ 2 = 350 reads each, and each replica also applies all 100 writes.

**If most reads must be current, replicas buy little.** At 90%, the primary
keeps 100 + 0.9 × 1,000 = 1,000 of its 1,100 requests.

**Losing one replica.** The rest share its reads. Going from 2 replicas to 1
doubles the reads on the survivor (350 becomes 700). From 3 to 2 adds half.
From 5 to 4 adds a quarter.

All the inputs here are illustrative.

## How it fails

### A user saves a change and it seems to vanish

1. A user saves a new name. The write goes to the primary.
2. The next page reads the name from a replica.
3. The change has not reached that replica, so the page shows the old name.
4. The change arrives a moment later.

![A timeline with a user, the primary and a replica. The user saves a new name on the primary, then reads it back from the replica and gets the old name, because the change reaches the replica only afterwards.](../assets/read-replicas/change-seems-to-vanish.svg)

*Defence:* send a user's reads to the primary for a short time after that
user writes.

### One big write makes every replica fall behind

A change to very many rows at once is slow to copy. GitHub's example is a
job that changes 100,000 rows. Software that shares reads among replicas
often stops using one that lags. GitLab's, by default, skips a replica more
than 60 seconds behind, and sends reads to the primary if none is left. A big
write delays all replicas together, so all reads can land on the primary at
once. That last step is our reasoning.

*Defence:* split big changes into small batches, and pause while lag is high.
GitHub used batches of 50 to 100 rows.

### The replicas are gone and the primary cannot cope

Cloudflare, a company whose network sits in front of many websites,
described this in 2020. After a fault, two groups of database servers each
put a standby in place of the primary, with no data lost. A defect then
meant every replica had to be rebuilt. One group handled authentication
(checking who a caller is), mostly reads, and had relied on a replica to take
load off its primary. The new
primary took every read and write, and was overloaded. The rebuild took
hours. Cloudflare's dashboard and its API (the interface customers' programs
use) were degraded for six hours and 33 minutes.

*Defence:* size the primary, or the replicas that would remain, to carry the
reads. Decide in advance which reads you would turn away.

### A lagging replica breaks, and it was not a backup

GitLab described this in 2017. A burst of load made its one standby fall
behind. The primary then discarded records of changes the standby still
needed, so the standby had to be rebuilt from a full copy. During the manual
rebuild, an engineer meaning to clear the standby's data deleted the
primary's. The standby was already empty, and the daily backups had been
failing unnoticed. The site was down for about 18 hours and lost about six
hours of database changes.

*Defence:* keep backups and test restoring them. Write down the rebuild and
practise it.

## Going deeper

For readers with more experience.

**Making the primary wait.** PostgreSQL can hold each commit until a standby
has the change (**synchronous** replication). Only the strictest level,
`remote_apply`, waits until the standby can show the change to readers, and
the documentation says this gives consistent reads across servers "in simple
cases". Every write then waits at least one network round trip, and if the
standby is unreachable, commits can wait indefinitely unless other standbys
are listed. Datadog, a monitoring company, published one benchmark in 2026:
average latency (delay) rose 53% at `remote_apply`. It does not state the
baseline or the hardware.

**MySQL's semi-synchronous mode** waits for a replica to receive a change,
not to apply it, so it does nothing for stale reads. After a timeout it
falls back to not waiting at all. GitHub ran it with a 500 millisecond
timeout in 2018.

**A common shape.** Datadog and Amazon RDS both describe synchronous standbys
kept for failover (replacing a dead primary), with read replicas left
asynchronous, meaning the primary does not wait for them.

**Better than a fixed window.** A fixed time on the primary is a guess about
lag. GitHub replaced its five seconds with a check of measured lag, which
moved about 30% of the requests that had been going to the primary over to
replicas. PostgreSQL's current documentation describes a stricter method:
note the log position of your commit, and make the replica wait until it has
replayed that far. Starting with a fixed window is our suggestion.

**Time going backwards.** Two reads can land on replicas with different lag,
so the second shows an older state than the first. Shopify sends related
reads to the same replica, which stops that but does not let you read your
own writes.

**Failover can fork your data.** In 2018 GitHub lost a network link for 43
seconds. Software put replicas in another region in place of the primaries.
The old primaries held a few seconds of writes that had never been copied,
954 of them on one busy group of servers. By the time engineers responded,
the new primaries had taken nearly 40 minutes of writes of their own, so
neither side could follow the other. Service was degraded for 24 hours and
11 minutes.

## Check yourself

<details>
<summary>1. In one sentence, when should you add read replicas?</summary>

When a database with its slow queries fixed still cannot answer all its
reads, and many of those reads can accept a slightly old answer.

</details>

<details>
<summary>2. Your primary handles 200 writes and 2,000 reads a second, and half the reads must be current. How much load do replicas remove?</summary>

The primary keeps 200 + 0.5 × 2,000 = 1,200 requests a second, down from
2,200. Replicas take the other 1,000 reads.

</details>

<details>
<summary>3. During a nightly clean-up job, users report that changes they saved hours ago have gone missing, and then the changes come back. What is happening?</summary>

The job changes many rows at once, and the replicas fall far behind. Reads
from them show data from before the users' changes. Split the job into small
batches and pause it while lag is high.

</details>

## Read or watch next

- **GitHub, "Mitigating replication lag and reducing read load with freno"**
  (about 15 minutes). What lag is, and why big writes cause it.
  [Read](https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/)
- **GitLab, "Postmortem of database outage of January 31"** (about 15
  minutes, our estimate). Plain language. Why a replica is not a backup.
  [Read](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/)
- **Cloudflare, "A Byzantine failure in the real world"** (about 10
  minutes). Replicas the primary could not manage without. We did not read
  its closing paragraphs.
  [Read](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/)
- **PostgreSQL documentation, "Log-Shipping Standby Servers"** (about 30
  minutes, our estimate). The levels of waiting, and reading your own writes.
  We read those sections, not the whole chapter.
  [Read](https://www.postgresql.org/docs/current/warm-standby.html)

## Sources

What each source was used for, and how much of it we read. We watched no
video and no claim on this page rests on a talk.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL documentation, [Log-Shipping Standby Servers](https://www.postgresql.org/docs/current/warm-standby.html), version 19 | partial read: introduction, planning, standby operation, streaming replication, synchronous replication, read-your-writes consistency | The primary does not wait by default; lag typically under one second; synchronous levels and `remote_apply`; "in simple cases"; commits waiting on an unreachable standby; waiting for a log position; discarded log records forcing a rebuild |
| PostgreSQL documentation, [Hot Standby](https://www.postgresql.org/docs/current/hot-standby.html), version 19 | partial read: user's overview and handling query conflicts | A replica refuses writes; opposite settings for a standby and a query replica; pausing replay or cancelling the query; replicas must apply every write |
| PostgreSQL documentation, [Failover](https://www.postgresql.org/docs/current/warm-standby-failover.html), version 19 | full text read | PostgreSQL includes no software to detect a failed primary; practising the procedure |
| PostgreSQL documentation, [Comparison of Different Solutions](https://www.postgresql.org/docs/current/different-replication-solutions.html), version 19 | partial read: the prose and most of the feature matrix | A standby as a way to take over quickly; each replica is a copy of the whole server |
| MySQL 8.4 Reference Manual, [Semisynchronous Replication](https://dev.mysql.com/doc/refman/8.4/en/replication-semisync.html) | full text read | MySQL does not wait by default; semi-synchronous waits for receipt, and falls back after a timeout |
| Amazon RDS User Guide, [Working with DB instance read replicas](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_ReadRepl.html) | partial read: introduction, use cases, how read replicas work, Multi-AZ, storage table | Replicas for read load and for reports; billing as a full instance; a synchronous standby beside asynchronous read replicas |
| Amazon Aurora User Guide, [Replication with Amazon Aurora](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Replication.html) | partial read: the Aurora Replicas section | Shared storage; lag usually much less than 100 milliseconds, rising under heavy writes |
| MongoDB Manual, [Read Preference](https://www.mongodb.com/docs/manual/core/read-preference/) | partial read: introduction, mode table, behaviour, four of the modes | Reads go to the primary by default |
| Google Cloud SQL for MySQL documentation, [Replication lag](https://docs.cloud.google.com/sql/docs/mysql/replication/replication-lag) | partial read: overview and the provisioning and query sections | A replica smaller than its primary can lag |
| GitLab documentation, [Database Load Balancing](https://docs.gitlab.com/administration/postgresql/database_load_balancing/) | partial read: stale reads, balancing queries, primary sticking | Up to 30 seconds on the primary after a write; skipping a replica 60 seconds behind; falling back to the primary |
| Fernández and Noach, GitHub, [Mitigating replication lag and reducing read load with freno](https://github.blog/engineering/infrastructure/mitigating-replication-lag-and-reducing-read-load-with-freno/), 2017 | full text read; one chart not seen | Replicas must apply every write; the five-second rule; lag figures; the 100,000-row example; batches of 50 to 100 rows; measured lag and the 30% figure |
| Noach, GitHub, [MySQL High Availability at GitHub](https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/), 2018 | partial read: the opening, and from semi-synchronous replication to the conclusion | The 500 millisecond timeout |
| Saunders, Shopify, [Read Consistency with Database Replicas](https://shopify.engineering/read-consistency-database-replicas), 2021 | partial read: up to the description of the pinning algorithm | Old answers used to decide a write; related reads sent to one replica |
| Sampath, Datadog, [When failover isn't safe](https://www.datadoghq.com/blog/engineering/postgresql-ha-kubernetes), 2026 | partial read: up to the benchmark results and the first failure scenario; charts not seen | The 53% benchmark figure; synchronous standbys with asynchronous read replicas |
| Kleppmann, [Distributed Systems lecture notes](https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf), University of Cambridge, 2021 | partial read: three passages on replication and failover | One primary sends changes in order; the saved change that seems to vanish |
| Terry and others, [Session Guarantees for Weakly Consistent Replicated Data](https://www.cs.cornell.edu/courses/cs734/2000FA/cached%20papers/SessionGuaranteesPDIS_1.html), Xerox PARC | partial read: abstract, sections 1, 3.1, 3.2, parts of 4 and 5 | A second read that shows an older state than the first |
| Warner, GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | full text read; diagrams not seen | The 2018 GitHub incident |
| GitLab, [Postmortem of database outage of January 31](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/), 2017 | full text read | The 2017 GitLab incident; a replica is not a backup |
| Lianza and Snook, Cloudflare, [A Byzantine failure in the real world](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/), 2020 | partial read: from the start to the first two paragraphs of the last section | The 2020 Cloudflare incident |

**Our own reasoning, not taken from a source:**

- "Replicas do not fix a slow query", in the short answer and the table. It
  follows from a replica being a copy of the same data, but no source we read
  states it.
- "Fix the query first", and the order of the three questions in the picture.
- The stock book comparison, and the saved-name example in "How it fails".
- "Start with every read on the primary and move them one at a time". MongoDB's
  default supports the starting point; the method is ours.
- "Do not run reports on the replica your users read from". PostgreSQL
  documents the conflict between long queries and copying; the advice is ours.
- "Budget one more server of the primary's size for each replica", from the
  Amazon and Google statements beside it.
- "A decision for every read" as a cost, and "a hidden dependency".
- All the arithmetic in "Rough numbers" and "Check yourself", with made-up
  inputs.
- That one big write can remove every replica from use at once and send all
  reads to the primary. GitLab documents the fallback; the chain is ours.
- "Keep one more replica than the reads need" and "decide which reads you
  would turn away".
- Calling `remote_apply` the strictest level, and suggesting a fixed window
  as the place to start.

**Left out because we could not verify it:** how many replicas each managed
service allows, and any typical lag figure from MySQL's own manual.

The paper by Terry and others was read in a copy on a university course
page that shows no year. A later conference talk by Cloudflare engineers
tells the 2020 incident slightly differently; this page follows the written
post only. The research notes and review reports for this page are kept in
the project repository.
