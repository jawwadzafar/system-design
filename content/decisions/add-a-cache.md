---
title: "Should you add a cache?"
slug: add-a-cache
type: decision
stage: decisions
learned:
  - "Say when a cache is worth adding, and what to try first."
  - "Write cache-aside with an expiry on every entry."
  - "Work out the load on the database if the cache empties, and protect it."
summary: "Add a cache only after the slow thing is as fast as you can make it, start with cache-aside and an expiry on every entry, and know whether your database could survive the cache being empty."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-24, reviews/add-a-cache/fact-check-3.md
comprehension: pass       # round 5, 2026-12-24, reviews/add-a-cache/comprehension-5.md
last_reviewed: 2026-12-24
---

# Should you add a cache?

## The short answer

**Not first.** A cache makes repeated reads fast by keeping a second copy of
the answers, which can be out of date and can vanish.

Add one when the same answers are read far more often than they change,
slightly old answers are acceptable, and you have tried to fix the slowness.
Start with **cache-aside**, where your code asks the database only if the
cache has no answer. Give every cached answer an expiry time.

Ask: **could your database carry the full load with the cache empty?** If not,
the system depends on the cache, and the database needs protecting.

## Before you read

- You know what a database query is, and that some are slow.
- Optional: for the mechanics, with code you can run, see
  [Redis and caching](https://jawwadzafar.github.io/zero-to-prod/learn/data/redis-and-caching)
  in our sibling handbook, Zero to Prod.

## In plain words

A shop keeps its best sellers on the counter. Most customers are served from
the counter in seconds. Only unusual requests send someone to the warehouse.

A **cache** is the counter: a small, fast store of recent answers, usually
held in memory. Your application asks the cache first. If the answer is there,
that is a **hit**. If not, that is a **miss**: the application asks the
database, then puts the answer in the cache for next time. Each stored answer
is called an **entry**.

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

The catch: there are now two copies of the data. The database holds the truth,
and the cache holds a copy of what was true when it was saved. Everything hard
about caching comes from that.

## When to choose what

### First: whether

Two conditions must both hold:

1. **The same answers are read far more often than they change.**
2. **A slightly old answer is acceptable.**

If each request needs its own unique answer, or a wrong answer is costly (a
bank balance, a permission check), leave the cache out.

And one thing to do first: **make the slow thing fast.** Often the real
problem is a wasteful query, or a missing **index** (a lookup structure that
lets a database find rows without reading them all). A cache would only hide
it. A cache earns its place when the database is still slow after that, or
would be expensive to make more powerful.

### Then: which kind

| Pattern | What happens | Choose it when |
|---|---|---|
| **Cache-aside** | Your code checks the cache, and on a miss reads the database and saves a copy | Default. Works with any cache |
| **Read-through** | Your code asks only the cache. The cache fetches on a miss | Your cache software offers it. Caching logic stays out of your code |
| **Write-through** | A write goes to the cache, which writes the database before replying | Your cache software offers it, and a read straight after a write should be a hit with the new value |
| **Write-behind** | The cache replies at once and writes the database later | Almost never, in our judgement. A write can be lost after the cache has said it succeeded |

Cache-aside in full. A **key** is the name an answer is stored under,
such as `user:42`. `ttl` is how long to keep the entry, explained below.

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

Two details in `write` matter:

- **Database first, then cache.** If you clear the cache first, a read can
  arrive in between, fetch the old value from the database, and save it again.
- **Delete the entry. Do not replace it with the new value.** Suppose one
  write sets a value to 1 and another, just after, sets it to 2. Their cache
  updates can arrive in the opposite order, leaving 1 in the cache. A deleted
  entry cannot be wrong. The next read refills it.


### Where it lives

Most applications run on several servers.

- **Inside each server's memory.** Fastest, and nothing new to run. But every
  server has its own copy, so two servers can give different answers. And a
  new or restarted server starts empty, so each release (a new version of
  your code going live) briefly sends more load to the database.
- **A shared cache on the network** (such as Redis or Memcached).
  One copy for all servers, and it survives a release. But it is one more
  system to run, monitor and upgrade, with failures of its own.

### How entries stay fresh

Give every entry a **TTL (time to live)**. This is the expiry time from the
short answer: after it, the cache discards the entry. A TTL does not make an
entry correct. It limits how long it can be wrong.

We found no trustworthy rule for choosing the value. Start from how old an
answer your users can accept: if five minutes old would be fine, start at
five minutes. The delete in `write` above is what normally lets people see
their own changes straight away.

### The decision in one picture

![Three questions in order. Are the same answers read far more often than they change? If no, do not cache. Is a slightly old answer acceptable? If no, do not cache. Could the database carry the full load with the cache empty? If yes, the cache is a speed-up: use cache-aside with an expiry time on every entry. If no, the system needs it: do the same, and also protect the database.](../assets/add-a-cache/three-questions.svg)

To answer question 3, multiply your usual database load as shown under "Rough
numbers", or test with the cache switched off.

If the answer is no, you have two options. Make the database more powerful
until the answer is yes. Or keep the cache and protect the database with the
defences under "How it fails": limit how many requests may reach the database
at once, and never empty the whole cache at once.

## What it costs

- **Stale answers.** Some readers will see old data. You choose how old, not
  whether.
- **A slower miss.** A miss costs a cache lookup, a database read and a cache
  write. With a low hit ratio a cache makes things slower.
- **Two behaviours instead of one.** The system does different work depending
  on what happens to be cached, which makes problems harder to reproduce.
- **A hidden dependency.** Once the cache absorbs most reads, it is tempting to
  shrink the database to match. Then the database can no longer manage
  without the cache.

## Rough numbers

**Speed.** A shared in-memory cache on the same network can answer in under a
millisecond. Facebook reported that half of its cache requests took
under a third of a millisecond (333 microseconds), and the slowest 5% took
more than 1.135 milliseconds. (Live systems, published in 2013, including
time spent in the application's own code.)

**Hit ratio and speed.** Average time per read is the cache time, plus the
database time multiplied by the share of requests that miss. Suppose the cache
takes 1 ms and the database 50 ms. With 90% hits, the average is
1 + 0.1 × 50 = 6 ms, against 50 ms with no cache. With 99% hits it is 1.5 ms. These inputs are
illustrative, not measured.

**Hit ratio and load.** With 90% hits the database sees one tenth of the
reads. So if the cache empties, the database gets ten times its
usual load at once.

![Bar chart: database load multiplies by 2 at a 50% hit ratio, by 10 at 90%, and by 100 at 99% if the cache empties](../assets/add-a-cache/load-if-cache-empties.svg)

*The better the cache works, the bigger the jump when it is gone.*

**Small changes are large.** Dropping from 99% hits to 98% doubles the load on
the database: misses go from 1 in 100 to 2 in 100. Watch the number of misses per second, not only the hit ratio.

**The slowest requests are not helped.** A miss is as slow as before, plus the
cache lookup. If 5 in every 100 requests miss, the slowest 1 in 100 are almost
certainly misses.

## How it fails

### Many requests miss at once

A popular entry expires. Every request that arrives before it is refilled
misses, and each one runs the same expensive query. This is a **cache
stampede**. At 10 requests a second and a query that takes 3 seconds, that is
about 30 copies of the same query.

*Defence:* let one request rebuild the entry while the others wait for its
result. Or keep an expired entry a little longer, and serve the old value
while one request refreshes it.

### The cache empties and cannot refill

This is the failure that takes sites down. It depends on one fact: a request
that waits too long gives up (a **timeout**), and a request that gave up saves
nothing in the cache.

![A loop. The cache is emptied. Every request goes to the database. The database overloads and requests give up waiting. A request that gave up saves nothing in the cache, so the cache stays empty and it goes round again.](../assets/add-a-cache/empty-cache-loop.svg)

It usually takes turning away some requests for a while to break the loop.

Slack described this in 2022. A routine upgrade of another program on its
cache servers caused many of them, one after another, to be swapped for empty
ones at a busy time, and the hit ratio fell. One query that was cheap when cached was very expensive on a
miss. The database overloaded, queries timed out, and the cache could not
refill. To recover, Slack limited how many clients could connect and changed
the query.

*Defence:* keep enough database capacity to survive an empty cache, or limit
how many requests may reach the database at once. Empty or restart cache
servers a few at a time, slowly enough for each to refill, and not at the
busiest hour. Bring traffic back gradually after an outage. Test with the
cache switched off.

### An entry is wrong and stays wrong

Two requests overlap:

1. A read misses, and fetches the value 42 from the database.
2. Before the read saves its copy, a write changes the value to 43 and
   deletes the cached entry.
3. The read, running late, saves 42.

The database says 43, the cache says 42, and nothing is certain to correct it
until that value is written again.

*Defence:* a TTL on every entry, so "wrong forever" becomes "wrong until it
expires".

### An error deletes good entries

In 2010 Facebook was down or unreachable for many users for about two and a
half hours. Its software treated a database error as a sign that a cached
value was bad. It deleted the value and asked the database again, which caused
more errors.

*Defence:* when the database is failing, keep serving the value you have.
Stale (out of date) is usually better than empty.

## Going deeper

For readers with more experience.

**Latency cache or capacity cache.** Google's book *Site Reliability
Engineering* names the two cases behind question 3. A latency cache cuts
latency (delay), and the service still copes without it. A capacity cache is one
the service cannot carry its load without. The paper "Metastable Failures in
Distributed Systems" gives an idealised example: a database good for 300
queries a second behind a 90% cache appears to serve 3,000, and everything
above 300 is at risk.

**"It falls back to the database" is a benefit only for a latency cache.**
Vendor documentation presents falling back as resilience. Engineering guidance
from Amazon and Google, and Facebook's account of its 2010 outage, present
unlimited fallback as a cause of outages. Both are right; they describe
different caches.

**Cache-aside or read-through under failure.** With read-through, the cache
sits between your code and the database. If the cache is down, your code sees
the database as down and has no way round it. But a read-through cache can
keep filling an entry after the request that asked for it has given up, which
lets a system climb out of the empty-cache loop. With cache-aside your code
does the filling, so when its requests give up, nothing is filled.

**Fixing the wrong-entry problem properly.** Facebook's memcache paper describes
a **lease**: a token given to a reader that misses. The reader must present it
to save a value, and a delete in the meantime cancels it. Leases also limit
stampedes. On a set of keys prone to them, peak database queries fell from
17,000 to 1,300 a second. Version numbers are another approach: the cache
refuses to replace a newer version of an entry with an older one.

**Refreshing early at random.** Each reader may refresh an entry slightly before it expires, with a
chance that rises as expiry approaches. A 2015 paper shows that one simple
formula gives the best trade-off between refreshing too early and letting a
stampede form, among methods that need no knowledge of the request rate.

**"Write-through" has two meanings.** Above, the cache writes the database.
Some documentation means your code writes both.

## Check yourself

<details>
<summary>1. In one sentence, when should you add a cache?</summary>

When the same answers are read far more often than they change, slightly old
answers are acceptable, and you have already tried to fix the slowness.

</details>

<details>
<summary>2. Your cache has a 95% hit ratio and is about to be restarted empty. What should you check first?</summary>

Whether the database can carry twenty times its usual read load (1 ÷ 0.05). If
it cannot, restart the cache servers a few at a time, letting each refill, or
limit traffic while the cache refills.

</details>

<details>
<summary>3. A brief database fault has been fixed, but the site stays down and the cache is nearly empty. What is happening?</summary>

The empty-cache loop. Every request misses and goes to the database, the
database overloads again, requests give up, and a request that gave up saves
nothing. Reduce the traffic reaching the database until the cache refills.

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
- **"Scaling Memcache at Facebook"** (paper, about an hour). The source for
  memcache's leases and much of today's practice. The authors' conference talk
  is also online; we read its slides and have not watched the video.
  [Paper](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf),
  [talk](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. For talks we read
slides or transcripts. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Amazon Builders' Library, [Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/), 2019 | full text read | When a cache is worth it; local or shared; hidden dependency; two behaviours; fallback; a cache in the request path; choosing a TTL; serving the old value; limiting requests to the database; testing with the cache off |
| Marc Brooker, [Caches, Modes, and Unstable Systems](https://brooker.co.za/blog/2021/08/27/caches.html), 2021 | full text read | The self-feeding empty-cache loop |
| Microsoft, [Cache-Aside pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside), Azure Architecture Center | full text read | Cache-aside; database first, then delete; a low hit ratio; fallback as resilience |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), NSDI 2013 | full text read; charts not seen | Speed figures; delete on write; the wrong-entry race; stampede defences; leases and the 17,000 to 1,300 figure; upgrading cache servers slowly |
| Bronson and others, [Metastable Failures in Distributed Systems](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf), HotOS 2021 | full text read | The 300 and 3,000 example; cache-aside or read-through under failure |
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), 2016 | partial read: the cold-caching section and other cache passages | Latency cache and capacity cache; gradual ramp-up |
| Vattani, Chierichetti and Lowenstein, [Optimal Probabilistic Cache Stampede Prevention](https://www.vldb.org/pvldb/vol8/p886-vattani.pdf), VLDB 2015 | partial read: introduction, model, results, pseudocode | Stampede size (10 a second for 3 seconds); early random refresh |
| Meta Engineering, [Cache made consistent](https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/), 2022 | partial read: first half | The 42 and 43 example; version numbers |
| AWS, [Caching strategies for Memcached](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html), ElastiCache documentation | partial read: lazy loading, write-through and TTL sections | The cost of a miss; what a TTL does; the second meaning of write-through; fallback as resilience |
| Oracle, [Coherence: Caching Data Sources](https://docs.oracle.com/en/middleware/standalone/coherence/14.1.1.0/develop-applications/caching-data-sources.html) | partial read: the four pattern sections | Read-through, write-through, write-behind |
| Slack Engineering, [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22/), 2022 | full text read (completed by the fact checker in round 2) | The Slack incident |
| Facebook Engineering, [More Details on Today's Outage](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/), 2010 | full text read | The 2010 outage |
| Nishtala, [Scaling Memcache at Facebook, NSDI talk](https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala), 2013 | slides read | Recommended as a talk; no claim rests on it alone |

**Our own reasoning, not taken from a source:**

- The arithmetic in "Rough numbers", shown on the page.
- "Make the slow thing fast first", and the examples of costly wrong answers.
- The reason to delete an entry instead of replacing it (overlapping writes).
  The memcache paper gives a different reason: repeating a delete is harmless.
- "Almost never" for write-behind. Oracle's documentation describes the
  conditions under which writes can be lost; the verdict is ours.
- A TTL as the backstop for the wrong-entry race.
- Cache-aside as the default choice.
- "Empty or restart cache servers a few at a time": our advice, drawing on the
  memcache paper's account of slow upgrades and on Slack's own practice.
- In "Going deeper", the conclusion that falling back to the database helps
  only a latency cache.
- The 42 and 43 example follows Meta's article, adapted to delete-on-write.
  The race itself is described in the memcache paper as a "stale set".

The Amazon link now redirects to a copy of the same article on another AWS
site. The research notes and review reports for this page are kept in the
project repository.
