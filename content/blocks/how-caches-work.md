---
title: "How does a cache work?"
slug: how-caches-work
type: building-block
stage: building-blocks
learned:
  - "Explain why a cache works at all, and name the two patterns in requests that it depends on."
  - "Work out average response time, and the load on the store behind, from a hit ratio."
  - "Trace a stale entry and a stampede step by step, and say what a lease or coalescing stops."
summary: "A cache is a smaller, faster copy of answers that are dear to fetch; it trades freshness for speed, and its hit ratio becomes load the store behind it can no longer carry alone."
minutes: 13
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/how-caches-work/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/how-caches-work/comprehension-1.md
last_reviewed: 2026-12-25
---

# How does a cache work?

## The short version

**A cache trades freshness for speed.** It is a smaller, faster copy of
answers that are dear to compute or fetch.

It works because requests are uneven: a few items draw most of them, and an
item asked for a moment ago is likely to be asked for again. Being small,
it must choose what to throw out. Being a copy, it can be out of date.

The share of requests it answers is its hit ratio. Every hit is work the
store behind it no longer does, and may no longer be able to do.

## Before you read

- [What can one machine do?](one-machine.md): by that page's figures, a
  random read from memory is over a thousand times faster than one from a
  solid-state drive.
- [How does a database store and find data?](how-databases-work.md): a
  query costs page reads, and a file write waits in the operating system's
  cache.
- Step 14, on replication: a copy can lag its original.

## In plain words

Some answers are dear: a query that reads many pages, a call to another
service. A **cache** keeps copies of
answers already worked out, somewhere smaller and faster than the place
they came from, usually in memory. This page calls that place **the store
behind**. Most often it is a database.

Each copy is an **entry**, saved under a **key**, a name such as `user:42`.
A request that finds its entry is a **hit**. One that does not is a
**miss**: the answer is fetched from the store, and a copy is saved for
next time.

```mermaid
flowchart TD
    R["A read arrives"] --> Q(["Is there an entry<br/>for this key?"])
    Q -- "yes: a hit" --> H["Return the copy"]
    Q -- "no: a miss" --> D["Ask the store behind"]
    D --> S["Save a copy<br/>under the key"]
    S --> T["Return the answer"]
```

Because entries are copies, they can be thrown away. Redis, a widely used
cache server, says so in its documentation: entries are copies of data
stored durably elsewhere, so it is usually safe to discard them when memory
runs short.

A cache earns nothing when requests do not repeat. An article in the Amazon
Builders' Library, Amazon's engineering articles, says that if every
request needs a unique result, the hit rate is negligible.

## How it works

### A few items draw most requests, and recent ones come back

A 2015 paper on TinyLFU, a cache design met below, names two patterns. One
is **skew**: "a small number of objects are much more likely to be accessed
than other objects". The other is that the favourites change over time, so
what was asked for lately is a better guide than what was popular long ago.
This page calls that **recency**.

Skew has been measured, and so has how soon repeats come. A 1999 paper by
Lee Breslau and colleagues studied six traces of requests at web proxies
from 1996 to 1998. The page at popularity rank i was requested in
proportion to 1/i^α, with α between 0.64 and 0.83. At α = 1 the tenth most
popular page would draw a tenth of the requests of the first, and a larger
α falls faster.

On recency, the 1999 paper reports from earlier studies that the chance of
a repeat, k requests after a document's last request, is roughly
proportional to 1/k. Soonest is likeliest. The paper shows that skew alone
can produce this.

### The hit ratio sets the speed, and the load on the store

The **hit ratio** is hits ÷ (hits + misses).

A hit and a miss take different times, so the average depends on the
mix. No passage we read states the formula. It follows from the definition,
and the arithmetic is ours. Write h for the hit ratio.

```text
average = h × hit time
        + (1 − h) × miss time

h = 0.90: 0.9 × 1 + 0.1 × 51 = 6 ms
h = 0.99: 0.99 × 1 + 0.01 × 51 = 1.5 ms
```

The two worked lines suppose a hit takes 1 ms and a miss 51 ms: 1 ms for
the lookup that finds nothing, then a 50 ms query. Saving the copy is a
third trip, which we do not count.

The average hides the misses: at 99% hits, one request in a hundred still
takes 51 ms.

The store behind sees only the misses, so its load is the request rate
× (1 − h). At 1,000 requests a second, 90% hits leave it 100 a second and
99% leave it 10. Nine more points of hit ratio cut the store's work ten
times. Read the other way, a fall from 99% to 98% doubles it.

![Bar chart of the requests that reach the store behind out of every 1,000, by hit ratio. With no hits, 1,000. At 50%, 500. At 90%, 100. At 95%, 50. At 99%, 10. Going from 90% to 99% leaves the store a tenth of the work.](../assets/how-caches-work/store-load-by-hit-ratio.svg)

*Our arithmetic, not a measurement.*

### Caches sit at every layer between the processor and the user

- **The processor**: the Linux kernel's documentation describes its cache
  of memory address translations.
- **The operating system**: file data that has been read stays in the
  **page cache**, so later reads avoid the disk. The databases step met it
  under writes.
- **Inside the program**: a table in its own memory, one copy for each
  server, empty on a new server.
- **A shared cache server**, such as Redis or Memcached: one copy for all
  servers, a network trip away.
- **The browser**: a private cache, serving one user.
- **A content delivery network**, a later step: a shared cache a service
  deploys.

### When full, the cache guesses which entry will not be wanted

A cache is smaller than the data, so it fills, and admitting a new entry
means removing one. That removal is **eviction**.

**Least recently used (LRU)** evicts the entry whose last use is oldest.
The textbook build is a linked list: an entry moves to the head when it is
added or read, and the victim comes off the tail. The TinyLFU paper says
LRU adapts by itself when the favourites shift.

**Least frequently used (LFU)** counts uses and evicts the entry with the
lowest count. The same paper says that while popularity stays put, LFU
gives the highest hit ratio. Its weaknesses: the counts cost memory, and an
entry that was popular last week keeps its place on old counts.

**Real servers approximate.** Redis keeps no true LRU order, and its
documentation gives the reason: it costs more memory. To evict, Redis takes
a few keys at random and removes the one among them that has been idle
longest. A sample of 10, it says, comes very close to true LRU. The victim
is the oldest of a sample, so it may not be the oldest in the cache.

**Admission by frequency** decides what gets in. In TinyLFU, when the cache
is full and a new item arrives, the eviction rule names a victim as usual.
The newcomer replaces the victim only if it has been requested more often
lately. Its counts are approximate and fade over time: "Going deeper" has
the mechanism.

### A copy goes stale when the store changes and nothing tells the cache

Three mechanisms bound how long an entry can be wrong.

**An expiry time.** The entry is written with a **TTL (time to live)** in
seconds. After that, a read is treated as a
miss and the answer is fetched again. The guide to Amazon's cache service
says this does not guarantee a fresh value. It caps how old a wrong answer
can be.

**Deleting on write.** After a writer updates the store, it deletes the
entry, and the next read misses and refills it. That leaves a race, which
a 2013 paper from Facebook on its cache servers calls a stale set:

1. A read misses, and fetches the old value from the store.
2. A write changes the store and deletes the entry, which is already
   absent.
3. The read, running late, saves the old value.

Facebook's fix is a **lease**. On a miss, the cache server gives the reader
a token tied to that key. A delete of the key cancels the token, and the
server refuses a save that presents a cancelled token. Step 2 cancels the
token, so the save in step 3 is refused and the next read refills the
entry. A lease does not keep an entry fresh. It stops an old value being
saved after a newer delete.

**Writing through.** Every write to the store also updates the cache. The Amazon guide lists two
costs: the cache fills with entries nobody reads, and a new cache server
lacks an entry until it is next written.

Choosing among them is a decision page:
[Should you add a cache?](../decisions/add-a-cache.md).

## What it costs

- **Freshness.** Some readers get an old answer. An expiry time sets how
  old it can be, not whether it happens.
- **A slower miss.** The Amazon guide counts three trips for a miss: ask
  the cache, query the store, write the cache. At a hit ratio of zero, our
  example averages 51 ms before the third trip is counted, against 50 ms
  with no cache at all.
- **Memory for bookkeeping.** A 2020 study of Twitter's in-memory caches
  found that its cache server kept 49 bytes of
  metadata for each entry, and in a quarter of its workloads the mean value
  was under 100 bytes.
- **Two modes.** The Amazon article calls it modal behaviour: the system
  does one kind of work for cached keys and another for the rest, and
  trouble starts when the mix shifts.
- **A dependency nobody chose.** The same article describes a cache that
  begins as a helpful addition and ends as a part the service cannot
  operate without. "How it fails" shows how that happens.

## Rough numbers

| What | Figure | Where and when |
|---|---|---|
| Spread of requests | 25% to 40% of documents drew 70% of requests | Six web proxy traces, 1996 to 1998; Breslau, 1999 |
| Skew in in-memory caches | α mostly 1 to 2.5 | Twitter, 2020; week-long traces of 54 clusters |
| Miss ratio | Under 5% in 8 of the 10 busiest clusters; close to or under 1% in 6 of those | Twitter, 2020; mean over a week |
| One trip to a shared cache | Half under 333 microseconds; slowest 5% over 1.135 ms | Facebook, 2013; at production web servers, over 7 days; includes decoding the reply |

**What a 1% miss ratio implies.** The store sees 1 request in 100, and an
empty cache multiplies its load by 100. That arithmetic is ours. Twitter's
study says the store has to be sized for the highest miss ratio it will
meet.

**No trustworthy number.** We could not open a source on processor caches,
so this page gives no sizes or timings for them. No passage we read gives a
measured hit ratio for a browser or a content delivery network.

## How it fails

### A cold cache makes every request a miss

A cache that has lost its entries is **cold**. Google's book *Site
Reliability Engineering* says that when a cache is completely empty, 100%
of requests are costly.

It shows as a hit ratio near zero and a store at many times its usual load.
One of Google's defences is to add load slowly, so that a little traffic
warms the cache first.

### Many requests miss one key at once

A popular entry expires or is deleted. Every request that arrives before
the first refill finishes sees a miss and starts the same work. This is a
**cache stampede**. A 2015 paper by Andrea Vattani and colleagues sizes it:
at 10 requests a second and 3 seconds to recompute, 30
requests recompute the entry.

![Two timelines for one key whose entry has expired, with requests arriving ten a second and a refill that takes three seconds. Without a fix, every request that arrives in those three seconds queries the store: 30 queries. With coalescing or a lease, the first request refills the entry and the others wait until it lands at three seconds: 1 query.](../assets/how-caches-work/stampede-with-and-without.svg)

*The 30 is the paper's example. Applying one refill to it is ours.*

Two mechanisms hold it to one refill. They differ in who decides.

- **Coalescing: whoever fetches decides.** The Amazon article's rule is
  that the servers, or an external cache, make sure only one request is
  pending for each uncached key. A second request for that key starts no
  fetch of its own: it waits and is given the first one's result. MDN's web
  documentation describes a shared HTTP cache doing this for every client
  waiting. It works inside one process or one cache: twenty
  servers that each coalesce can still send twenty queries.
- **A lease: the cache server decides.** This is the token of the stale
  set, with a limit added: Facebook's server gives one out for a key at
  most once every 10 seconds by default. A reader that misses and gets no
  token is told to wait briefly and retry, by which time the value is
  usually back. On a set of keys prone to stampedes,
  over one week, the peak rate of database queries was 17,000 a second
  without leases and 1,300 with: 17 ÷ 1.3 is about 13 times fewer.

### The cache hides that the store can no longer carry the load

A store behind a good cache gets sized for the trickle of misses. In
the Amazon article's telling, latency falls, the database is scaled down,
and then a cold or unavailable cache sends a surge it cannot take.

Marc Brooker, in a 2021 post, explains why it does not heal. With the cache empty the store
is overloaded. An overloaded store answers slowly or not at all, so the
cache cannot refill, and it stays empty.

Slack's account of an incident in February 2022 shows it. An
upgrade at the day's peak led to cache servers being replaced by empty
spares. Queries timed out, and the cache could not refill.

## Going deeper

**Latency cache or capacity cache.** Google's book names the two states. A
latency cache is one the service could run without. A capacity cache is
one it could not, and a cache added for speed can become the second kind
unnoticed.

**Sources differ on how much the eviction rule matters.** The TinyLFU authors
say that on many workloads LRU needs a much larger cache than LFU for the
same hit ratio. Twitter's study found that at reasonable cache sizes FIFO
(first in, first out, which ignores use) often matches LRU. We could not
see the charts behind either claim.

**How TinyLFU counts cheaply, and whom it shuts out.** Its counts live in a
compact table of counters that keys share, which keeps memory low. Each key
is hashed several ways, and each hash picks one counter. The smallest of
them is the key's estimate, and a request raises only the smallest. All
counters are halved after a set number of requests, so old popularity
fades. Another key can push a shared counter up, which is why the smallest
is taken. The TinyLFU paper found traces where items arriving in sparse bursts
did not build the count to stay in. Caffeine, a cache library, therefore
puts a small LRU window in front that admits everything.

**HTTP can check a stale copy and not refetch it.** The cache sends the
origin a conditional request naming the version it holds. The origin
answers 304 Not Modified, and the copy is reused, or sends a new response.
MDN gives the limit of expiry times: once a cache between you and the user
holds a response with a long lifetime, the server cannot take it back.

## Check yourself

<details>
<summary>1. Why does a cache work at all, and what does it trade?</summary>

Skew and recency: a few items draw most requests, and an item requested
recently is likely to be requested again. It trades freshness for speed: a copy can be out of
date.

</details>

<details>
<summary>2. A cache takes 2,000 requests a second at a 95% hit ratio. The ratio falls to 80%. What does the store behind see, before and after?</summary>

Before: 2,000 × (1 − 0.95) = 100 a second. After: 2,000 × (1 − 0.80) = 400
a second. A fall of fifteen points is four times the load.

</details>

<details>
<summary>3. Every ten minutes the database's query rate jumps for a few seconds. One popular entry expires every ten minutes and takes two seconds to rebuild. What is happening, and what stops it?</summary>

A stampede. Every request that arrives during the two-second rebuild
misses and runs the same query. Coalescing where the fetch is made, or a
lease from the cache server, lets one request refill it while the others
wait.

</details>

## Read or watch next

- **"Scaling Memcache at Facebook"** (paper, 14 pages). One cache grown
  into a fleet: leases, cold clusters, measurements. Read in part.
  [Read](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf)
- **Redis documentation, "Key eviction"** (about 2,500 words). Sampled LRU
  and counted LFU, by the people who run them. Read in full.
  [Read](https://redis.io/docs/latest/develop/reference/eviction/)
- **Dormando, "Replacing the cache replacement algorithm in memcached"**
  (about 2,100 words). Why a textbook LRU list had to change. Read in full.
  [Read](https://memcached.org/blog/modern-lru/)

## Sources

What each source was used for, and how much of it we read. We watched no
video. Pictures and charts inside the sources were not seen.

| Source | Access | Used for |
|---|---|---|
| Redis, [Key eviction](https://redis.io/docs/latest/develop/reference/eviction/), documentation as served December 2026 | full text read; the comparison chart not seen | Entries as copies that are safe to discard; the hit ratio formula; no true LRU because of memory; sampling and the idle-longest victim; older keys evicted only probabilistically; a sample of 10 close to true LRU |
| Dormando, [Replacing the cache replacement algorithm in memcached](https://memcached.org/blog/modern-lru/), 2018 | full text read; diagrams not seen | The textbook build of LRU as a linked list |
| The kernel development community, [Concepts overview](https://docs.kernel.org/admin-guide/mm/concepts.html), Linux kernel documentation | full text read | The processor's cache of address translations; the page cache for reads and for writes |
| Fielding, Nottingham and Reschke, [RFC 9111: HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111.txt), 2022 | partial read: sections 1, 2, 4.2 with 4.2.1, 4.2.2 and 4.2.4, 4.3 with 4.3.1 and 4.3.3, 4.4, and seven directives in 5.2.2 | Private and shared caches; the conditional request and 304 |
| MDN contributors, [HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching), last modified August 2026 | partial read: the introduction through request collapse and the start of the common patterns; the part on Vary and the end of the patterns skipped | A content delivery network as a shared cache a service deploys; a shared cache forwarding one request for all who wait; the conditional request; no way to take back a stored response |
| Einziger, Friedman and Manes, [TinyLFU: A Highly Efficient Cache Admission Policy](https://arxiv.org/pdf/1512.00727), 2015 | partial read: abstract, section 1, the start of 2.1, 3.1 to 3.3, 3.6, section 4, the first paragraph of 5.3.2, section 6; the opening of 3.4.1 (read by the fact checker, 2026-12-24); 2.2 (read by the fact checker, round 2, 2026-12-24); experiments and charts not read | The two patterns and the quotation; the hit ratio defined; LRU adapting to shifts; LFU's best case and its two weaknesses; LRU needing a larger cache; admission against the victim; the shared counters, the minimum, raising only the smallest, and the halving; sparse bursts and Caffeine's window |
| Breslau, Cao, Fan, Phillips and Shenker, [Web Caching and Zipf-like Distributions](https://pages.cs.wisc.edu/~cao/papers/zipf-implications.html), IEEE INFOCOM 1999. The copy read is the paper file `zipf-like.ps.gz` in an author's own directory beside that page. The page's own link points at the department's main host. The researcher reports that on 2026-12-24 that host answered a plain request with a bot challenge; it was not retried, and the fact checker did not request it | partial read: the abstract page; from the paper, the abstract, section I, section II through the six traces and main observations, one paragraph of section IV; section II.A (read by the fact checker, 2026-12-24) | α from 0.64 to 0.83 in six traces; the rule at α = 1 and a larger α concentrating requests; 25% to 40% of documents for 70% of requests; the chance of a repeat proportional to 1/k, and skew alone producing it |
| Jas Chhabra, [Caching challenges and strategies](https://aws.amazon.com/builders-library/caching-challenges-and-strategies/), Amazon Builders' Library, 2019 | full text read | No gain when every result is unique; a cache inside the program, one copy for each server, empty on a new server; a shared cache server; modal behaviour; the helpful addition that becomes necessary; the servers or an external cache keeping one pending request for each key; the database scaled down and the surge |
| Vattani, Chierichetti and Lowenstein, [Optimal Probabilistic Cache Stampede Prevention](https://www.vldb.org/pvldb/vol8/p886-vattani.pdf), VLDB 2015 | partial read: abstract, section 1, the pseudocode of figures 1 and 3 | The stampede, and the example of 10 a second and 3 seconds |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), NSDI 2013 | partial read: sections 2, 3.2.1, 3.2.2, 3.3 on Gutter, 4.3, 6.2, 6.3 and the opening of 7; charts not seen | Delete on write; the stale set and the lease; the lease against stampedes, 10 seconds, waiting and retrying, and 17,000 and 1,300; a cold cluster's poor hit rates; the trip times |
| Yang, Yue and Rashmi, [A large scale analysis of hundreds of in-memory cache clusters at Twitter](https://www.usenix.org/system/files/osdi20-yang.pdf), OSDI 2020 | partial read: abstract, section 1, 2.1 to 2.3, 3.2, 4.1, 3.1 (read by the fact checker, round 2, 2026-12-24), 4.3.2, 4.4 with 4.4.1 and 4.4.2, 4.5, 4.6.1; sections 6 and 7 by keyword only; figures not seen | α from 1 to 2.5; miss ratios; sizing for the highest miss ratio; 49 bytes and the small values; FIFO against LRU |
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), 2016 | partial read: the section "Slow Startup and Cold Caching" | The empty cache and 100% of requests; adding load slowly as one defence; latency cache and capacity cache |
| Marc Brooker, [Caches, Modes, and Unstable Systems](https://brooker.co.za/blog/2021/08/27/caches.html), 2021 | full text read; four pictures not seen (completed by the fact checker, 2026-12-24) | The empty cache that cannot refill |
| Amazon Web Services, [Caching strategies for Memcached](https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html), ElastiCache user guide | full text read; pseudocode skimmed | The expiry time and what it does not guarantee; three trips for a miss; writing through and two of its costs |
| Cloudflare, [Default cache behavior](https://developers.cloudflare.com/cache/concepts/default-cache-behavior/), documentation updated December 2026 | partial read: the overview, "Request collapsing", the default file-extension list | Named only in the note below: it collapses requests within each data centre |
| Slack Engineering, [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22/), 2022 | partial read: from the start through "Scatter queries and datastore load"; the recovery and lessons not read | The incident |

**Our own reasoning, not taken from a source:**

- The formula for average response time, the example of 1 ms and 51 ms and
  its two results, leaving the third trip out of it, the sentence that the
  average hides the misses, and the 51 ms against 50 ms at a hit ratio of
  zero.
- The load on the store as request rate × (1 − h), with its figures: 100
  and 10 a second, ten times, doubling, the chart, the factor of 100 at a
  1% miss ratio, and the second self-check answer. Twitter's study says in
  words that the miss ratio and the request rate set what the store must be
  sized for; the numbers are ours.
- The example for α: the tenth page drawing a tenth of the requests at
  α = 1. The rule is the Breslau paper's: at α = 1 the share is
  proportional to 1/i, and a larger α concentrates requests. And the words
  "soonest is likeliest" for 1/k, which the paper calls temporal locality.
- The name "recency" for the TinyLFU paper's second pattern, and the clause
  that what was asked for lately is a better guide than what was popular
  long ago. The paper says the distribution changes over time.
- The wording of the sentence that Redis's victim may not be the oldest in
  the cache. The fact is Redis's: its page says the algorithm "will instead
  only probabilistically expire the older keys".
- The reason given for taking the smallest counter. That other keys raise a
  key's counters, the table, the minimum and the rule for raising are the
  TinyLFU paper's.
- The numbered trace of the stale set and of the lease refusing step 3,
  and the sentence that a lease does not keep an entry fresh. The race and
  the token are the Facebook paper's.
- Setting the two stampede defences side by side by who decides, the twenty
  servers that can still send twenty queries, applying one refill to the
  paper's 30 requests in the picture, and dividing 17 by 1.3. The parts are
  the sources': the Facebook paper says each cache server regulates the
  tokens it returns, the Amazon article says the servers or an external
  cache coalesce, and MDN, the Amazon article and Cloudflare's
  documentation each state the single request. Cloudflare's documentation
  also states one limit: it collapses requests within each data centre.
- The sentence on how a cold cache shows. The Facebook paper says a cold
  cluster has very poor hit rates; the rest is ours.
- The step "so the cache cannot refill" in the account of Brooker's post.
  His text gives the higher load, the lower output and a cache that "is
  empty, and stays empty"; the steps between are in diagrams we did not
  see. Slack's account states the step.
- The wording of the short version, the heading that caches sit at every
  layer, the grouping of three mechanisms against staleness, the lead that
  sources differ on the eviction rule (the two papers compare different
  pairs of rules), and the phrase "a dependency nobody chose".
- The three pictures, and the three self-check questions.

The address of the Amazon Builders' Library article may redirect to a copy
on another AWS site. We could not open Ulrich Drepper's paper on memory,
the usual free source on processor caches: its host and the one other copy
we found both refuse automated readers. Redis's page shows a sample size of
5 only as an example, and Slack's account does not say how long the
incident lasted, so the page gives neither. The research notes for this
page are kept in the project repository.
