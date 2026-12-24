---
title: "Should you add a cache?"
slug: add-a-cache
type: decision
area: scaling-reads
summary: "Add a cache only after the slow thing is as fast as you can make it, start with cache-aside and an expiry on every entry, and know whether your database could survive the cache being empty."
minutes: 10
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# Should you add a cache?

## The short answer

**Not first.** A cache makes repeated reads fast by keeping a second copy of
the answers. That copy can be out of date, and it can disappear.

Add one when the same answers are read far more often than they change, a
slightly old answer is acceptable, and you have already tried to make the slow
thing fast. Start with **cache-aside**, and give every
entry an expiry time.

Then ask: **could your database carry the full load if the cache were
empty?** If not, the cache is holding the system up, and must be run that way.

## Before you read

- You know what a database query is, and that some are slow.
- New to caching? [Redis and caching in Zero to Prod](https://jawwadzafar.github.io/zero-to-prod/learn/data/redis-and-caching)
  teaches the mechanics with code you can run. This page is about the decision.

## In plain words

A shop keeps its best sellers on the counter. Most customers are served from
the counter in seconds. Only unusual requests send someone to the warehouse.

A **cache** is the counter: a small, fast store of recent answers, usually
held in memory. Your application asks the cache first. If the answer is there,
that is a **hit**. If not, that is a **miss**: the application asks the
database, then puts the answer in the cache for next time.

```mermaid
flowchart TD
    R["A read arrives"] --> Q(["Is the answer<br/>in the cache?"])
    Q -- "yes: a hit" --> H["Return it<br/>(fast)"]
    Q -- "no: a miss" --> D["Ask the database<br/>(slower)"]
    D --> S["Save a copy<br/>in the cache"]
    S --> T["Return it"]
```

The share of requests that are hits is the **hit ratio**. It is the number
that tells you whether the cache is earning its place.

The catch: there are now two copies of the data. The
database holds the truth, and the cache holds a copy of what was true when it
was saved. Everything hard about caching comes from that.

## When to choose what

### First: whether

A cache is worth considering when all three hold:

1. The thing behind it is slow, or expensive to make bigger.
2. Many requests ask for the same answers, so hits are likely.
3. Readers can live with an answer that is a little out of date.

Leave it out when most requests would miss, when each request needs its own
unique answer, or when a wrong answer is costly (a balance, a permission
check). And try the cheaper fix first: a missing index or a wasteful query is
often the real problem, and a cache would only hide it.

### Then: which kind

| Pattern | What happens | Choose it when |
|---|---|---|
| **Cache-aside** | Your code checks the cache, and on a miss reads the database and saves a copy | Default. Works with any cache |
| **Read-through** | Your code asks only the cache. The cache fetches on a miss | The cache product offers it, or many clients share one data source |
| **Write-through** | A write goes to the cache, which writes the database before replying | A read right after a write must see the new value |
| **Write-behind** | The cache replies at once and writes the database later | Almost never. It can lose writes it has already confirmed |

Cache-aside in full:

```text
read(key):
  v = cache.get(key)
  if v is missing:
    v = db.read(key)
    cache.set(key, v, ttl)
  return v

write(key, v):
  db.write(key, v)
  cache.delete(key)
```

Two details in the write matter. Write the database first, then the cache.
And **delete** the cached entry; do not overwrite it. A deleted entry is
refilled by the next read. Repeating a delete does no harm.

### Where it lives

- **Inside each server's memory.** Fastest, and nothing new to run. But every
  server has its own copy, so two servers can give different answers, and a
  new or restarted server starts empty.
- **A shared cache on the network** (Redis and Memcached are common choices).
  One copy for all servers, and it survives your deployments. But it is one
  more system to run, and one more thing that can fail.

### How entries stay fresh

Give every entry a **TTL (time to live)**: a time after which the cache
discards it. A TTL does not make an entry correct. It limits how long it can
be wrong. Add delete-on-write, as above, when people must see their own
changes straight away.

### The three questions, in order

![Three questions in order. Read far more often than changed? If no, do not cache. Slightly old answer acceptable? If no, do not cache. Could the database carry the full load with the cache empty? If yes, the cache is a speed-up: use cache-aside with a TTL on every entry. If no, the cache is holding the system up: add database capacity or run the cache as a critical system.](../assets/add-a-cache/three-questions.svg)

## What it costs

- **Stale answers.** Some readers will see old data. You choose how old, not
  whether.
- **A slower miss.** A miss costs a cache lookup, a database read and a cache
  write. With a low hit ratio a cache makes things slower.
- **Two behaviours instead of one.** The system does different work depending
  on what happens to be cached, which makes problems harder to reproduce.
- **Something else to run.** A shared cache needs monitoring, capacity and
  upgrades, and it has failures of its own.
- **A hidden dependency.** Once the cache absorbs most reads, it is tempting to
  shrink the database to match. Then the database can no longer manage
  without the cache.

## Rough numbers

**Speed.** A shared in-memory cache on the same network answers in under a
millisecond. Facebook measured a median of 333 microseconds and a 95th
percentile of 1.135 ms for a cache round trip in production, published in
2013, including time spent in the client.

**Hit ratio and speed.** Average time per read is the cache time plus the miss
share times the database time. Suppose the cache takes 1 ms and the database
50 ms. With 90% hits, the average is 1 + 0.1 × 50 = 6 ms. With 99% hits it is
1.5 ms. These inputs are illustrative, not measured.

**Hit ratio and load.** With 90% hits the database sees one tenth of the
reads. Turn that around: if the cache empties, the database gets ten times its
usual load at once.

![Bar chart: database load multiplies by 2 at a 50% hit ratio, by 10 at 90%, and by 100 at 99% if the cache empties](../assets/add-a-cache/load-if-cache-empties.svg)

*The better the cache works, the bigger the jump when it is gone.*

**Small changes are large.** Dropping from 99% hits to 98% doubles the load on
the database. Watch the number of misses per second, not only the hit ratio.

**The slowest requests are not helped.** A miss is as slow as before, plus the
cache lookup. With 5% misses, your slowest 1% of requests are all misses.

## How it fails

### Many requests miss at once

A popular entry expires. Every request that arrives before it is refilled
misses, and each one runs the same expensive query. This is a **cache
stampede**. At 10 requests a second and a query that takes 3 seconds, that is
about 30 copies of the same query, each slowing the others.

*Defence:* let one request rebuild the entry while the others wait for its
result, or serve the old value while one request refreshes it.

### The cache empties and cannot refill

This is the failure that takes sites down.

```mermaid
flowchart TD
    A["Cache is emptied<br/>(restart, deploy, failure)"] --> B["Every request<br/>goes to the database"]
    B --> C["Database overloads,<br/>queries time out"]
    C --> D["Timed-out queries<br/>fill nothing"]
    D -.->|"cache stays empty"| B
```

The loop feeds itself. It continues after the original cause is gone, and it
usually takes cutting traffic to break it.

Slack described exactly this in 2022. A routine upgrade restarted cache
servers at a busy time, and the hit ratio fell. One query that was cheap when
cached was very expensive on a miss. The database overloaded, queries timed
out, and the cache could not refill. Recovery required limiting how many
clients could connect.

*Defence:* keep enough database capacity to survive an empty cache, or limit
how many requests may reach the database at once. Bring traffic back
gradually after an outage. Test with the cache switched off.

### An entry is wrong and stays wrong

A read misses and fetches the value 42. Before it saves that copy, a write
changes the value to 43 and deletes the cached entry. Then the slow read saves
42. The database says 43, the cache says 42, and nothing will correct it.

*Defence:* a TTL on every entry, so "wrong forever" becomes "wrong until it
expires".

### An error empties the cache

In 2010 Facebook was unreachable for about two and a half hours. Clients
treated a database error as a sign that their cached value was bad, deleted
it, and asked the database again, which caused more errors.

*Defence:* when the database is failing, keep serving the old value. Stale is
usually better than empty.

### A new server starts cold

Caches inside each server are empty after every deployment or restart, so a
deployment briefly sends more load to the database. With many servers
restarting together, that is the empty-cache failure above.

## Going deeper

**Latency cache or capacity cache.** Google's SRE book names the two cases
behind the short answer. A latency cache makes things faster and the service
still copes without it. A capacity cache is one the service cannot carry its
load without. The paper "Metastable Failures in Distributed Systems" gives an
idealised example: a database good for 300 queries a second behind a 90% cache
appears to serve 3,000, and everything above 300 is at risk.

**"It falls back to the database" is a benefit only for a latency cache.**
Vendor documentation presents fallback as resilience. Accounts of real outages
from Amazon, Google and Facebook present unlimited fallback as the cause. Both
are right; they describe different caches.

**Cache-aside or read-through under failure.** A cache that sits in the
request path makes its own outage look like an outage of the data source, and
the caller cannot work around it. But it can keep filling an entry after the
caller has given up, which is how a system climbs out of the empty-cache loop.
With cache-aside the application does the filling, so when its queries time
out, nothing is filled.

**Fixing the stale-entry race properly.** Facebook's memcache gives a reader
that misses a token called a **lease**. The reader must present it to save a
value, and a delete in the meantime cancels it. Leases also limit stampedes:
on a set of keys prone to them, peak database queries fell from 17,000 to
1,300 a second. Version numbers on entries are the other approach.

**Refreshing early at random.** Instead of locks, each reader can decide to
refresh an entry slightly before it expires, with a probability that rises as
expiry approaches. A 2015 paper shows a simple formula for this is the best
choice among those that need no knowledge of the request rate.

**Load tests miss it.** A cache behaves well under heavy, regular traffic. The
dangerous change is in which keys are requested, not how many requests arrive.

**The word "write-through" is used two ways.** Some documentation means the
cache writes the database for you. Other documentation means your code writes
both. Check which one a source means.

## Check yourself

<details>
<summary>1. In one sentence, when should you add a cache?</summary>

When the same answers are read far more often than they change, slightly old
answers are acceptable, and you have already tried to make the slow thing
fast.

</details>

<details>
<summary>2. Your cache has a 95% hit ratio and is about to be restarted empty. What should you check first?</summary>

Whether the database can carry twenty times its usual read load (1 ÷ 0.05). If
it cannot, restart a part at a time or limit traffic while the cache refills.

</details>

<details>
<summary>3. After a brief database fault, the site stays down even though the database is healthy again. The cache is nearly empty. What is happening?</summary>

The empty-cache loop. Every request misses and goes to the database, the
database overloads, queries time out, and timed-out queries fill nothing.
Reduce the traffic reaching the database until the cache refills.

</details>

## Read or watch next

- **Marc Brooker, "Caches, Modes, and Unstable Systems"** (blog post, about 5
  minutes). Why a cache can make a system less reliable, in one page.
  [Read](https://brooker.co.za/blog/2021/08/27/caches.html)
- **Slack, "Slack's Incident on 2-22-22"** (about 12 minutes). The empty-cache
  loop in a real system, and how they got out.
  [Read](https://slack.engineering/slacks-incident-on-2-22-22/)
- **Amazon Builders' Library, "Caching challenges and strategies"** (about 15
  minutes). The most complete practical overview.
  [Read](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/)
- **"Scaling Memcache at Facebook"** (paper, about an hour). Where leases and
  much of today's practice come from. The authors' conference talk is also
  online; we read its slides and have not watched the video.
  [Paper](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf),
  [talk](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala)

Reading times are our estimates from length.

## Sources

What each source was used for, and how much of it was actually read. Nothing
here was watched: for talks we read slides or transcripts only.

| Source | Access | Used for |
|---|---|---|
| Amazon Builders' Library, [Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/), 2019 | full text read | When a cache is worth it; local or shared; hidden dependency; two behaviours; fallback |
| Marc Brooker, [Caches, Modes, and Unstable Systems](https://brooker.co.za/blog/2021/08/27/caches.html), 2021 | full text read | The self-feeding empty-cache loop; why load tests miss it |
| Microsoft, [Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), Azure Architecture Center | full text read | Cache-aside; write the database first, then delete; when not to cache |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), NSDI 2013 | full text read (figures not seen) | Latency numbers; delete on write; leases and the 17,000 to 1,300 figure |
| Bronson and others, [Metastable Failures in Distributed Systems](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf), HotOS 2021 | full text read | The 300 and 3,000 example; cache-aside or read-through under failure |
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), 2016 | partial read: the cold-caching section and other cache passages | Latency cache and capacity cache; gradual ramp-up; testing |
| Vattani, Chierichetti and Lowenstein, [Optimal Probabilistic Cache Stampede Prevention](https://www.vldb.org/pvldb/vol8/p886-vattani.pdf), VLDB 2015 | partial read: introduction, model, results, pseudocode | Stampede size (10 a second for 3 seconds); early random refresh |
| Meta Engineering, [Cache made consistent](https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/), 2022 | partial read: first half | The 42 and 43 race; version numbers |
| AWS, [Caching strategies for ElastiCache](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html) | partial read | The cost of a miss; what a TTL does; the second meaning of write-through |
| Oracle, [Coherence: Caching Data Sources](https://docs.oracle.com/en/middleware/standalone/coherence/14.1.1.0/develop-applications/caching-data-sources.html) | partial read: the four pattern sections | Read-through, write-through, write-behind |
| Slack Engineering, [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22/), 2022 | partial read: mechanism and recovery sections | The Slack incident |
| Facebook Engineering, [More Details on Today's Outage](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/), 2010 | full text read | The 2010 outage |
| Nishtala, [Scaling Memcache at Facebook, NSDI talk](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala), 2013 | slides read | Recommended as a talk; no claim rests on it alone |

The arithmetic in "Rough numbers" is our own and is shown on the page. The TTL
as a backstop for the stale-entry race is our own inference from the sources
above, not a recommendation quoted from them. Research notes with the full
access log are in `research/add-a-cache/`.
