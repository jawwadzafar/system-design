# Research notes: "Should you add a cache, and which kind?" (written sources)

Researcher pass over written sources only (papers, engineering blogs, official docs). Talks and
videos are covered by a separate researcher. Date of access for every URL: 2026-12-24.

**How sources were read.** Web access was available. Each page or PDF was downloaded and its text
(converted with `pdftotext` / `w3m`) was read directly, not through a summarising tool. Where only
selected sections or keyword-matched passages of a document were read, the access level says
"partial" and the row states which parts. Nothing below is claimed as read unless it was.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked against a source.
- `[derived]` means simple arithmetic or logic of my own, no source needed.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Access level | Notes on what was actually read |
|----|-------|-----------|------|-----|--------------|---------------------------------|
| S1 | Caching challenges and strategies (Amazon Builders' Library) | Page byline currently shows Jas Chhabra only. Matt Brubaker as co-author is model memory, not shown on the fetched page. | 2019 (published 5 Dec 2019) | https://aws.amazon.com/builders-library/caching-challenges-and-strategies/ | full text read | Whole article body, intro to the closing best-practice list. |
| S2 | Caches, Modes, and Unstable Systems | Marc Brooker | 2021 (27 Aug) | https://brooker.co.za/blog/2021/08/27/caches.html | full text read | Whole post. Two diagrams are images and were not seen, only their alt text. |
| S3 | Cache-Aside pattern (Azure Architecture Center) | Microsoft | page last updated 2026-11-24 | https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside | full text read | Whole page including the code notes. Diagram seen only as its text description. |
| S4 | Scaling Memcache at Facebook (NSDI '13) | Nishtala, Fugal, Grimm, Kwiatkowski, Lee, Li, McElroy, Paleczny, Peek, Saab, Stafford, Tung, Venkataramani | 2013 | https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | full text read | All sections 1 to 9 as extracted text. Figures are graphs; only their captions and axis text came through, so figure-only values were not read. |
| S5 | Metastable Failures in Distributed Systems (HotOS '21) | Bronson, Aghayev, Charapko, Zhu | 2021 | https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf | full text read | Whole paper. Text extraction interleaved columns in places; meaning was still clear. |
| S6 | Optimal Probabilistic Cache Stampede Prevention (PVLDB 8(8)) | Vattani, Chierichetti, Lowenstein | 2015 | https://www.vldb.org/pvldb/vol8/p886-vattani.pdf | partial / excerpt read | Read abstract, introduction, model, statement of results (Theorems 6 to 8), and the XFetch pseudocode with implementation notes. Did NOT read the proofs, the experiments section in detail, or section 7. |
| S7 | Site Reliability Engineering, ch. 22 "Addressing Cascading Failures" | Mike Ulrich (chapter author); book ed. Beyer, Jones, Petoff, Murphy | 2016 | https://sre.google/sre-book/addressing-cascading-failures/ | partial / excerpt read | Read the "Slow Startup and Cold Caching" section in full plus every other passage mentioning caches (found by keyword search), including footnote 111. Did not read the rest of the chapter. |
| S8 | TAO: Facebook's Distributed Data Store for the Social Graph (USENIX ATC '13) | Bronson, Amsden, Cabrera, Chakka, Dimov, Ding, Ferris, Giardullo, Kulkarni, Li, Marchukov, Petrov, Puzar, Song, Venkataramani | 2013 | https://www.usenix.org/system/files/conference/atc13/atc13-bronson.pdf | partial / excerpt read | Read section 2.1 (problems with the lookaside architecture), the thundering-herd passage in the leader/follower section, and passages on hit rate, latency and consistency found by keyword search. Not read end to end. Author list is from memory plus the PDF header and may be imperfect. |
| S9 | Key eviction (Redis docs) | Redis | current docs | https://redis.io/docs/latest/develop/reference/eviction/ | partial / excerpt read | Read the policy list, the rules of thumb, hit-ratio monitoring, approximated LRU and LFU passages (keyword-matched lines, not the whole page). |
| S10 | Client-side caching reference (Redis docs) | Redis | current docs | https://redis.io/docs/latest/develop/reference/client-side-caching/ | partial / excerpt read | Read the introduction, the two tracking modes, the invalidation description and the race-condition / lost-connection notes (keyword-matched lines). |
| S11 | Redis benchmark (Redis docs) | Redis | current docs | https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/ | partial / excerpt read | Read the example outputs, the pipelining section, parts of "pitfalls" and the bare-metal test setup. The per-version result charts are images and were not seen. |
| S12 | Memcached documentation home (design philosophy) | memcached project | current docs | https://docs.memcached.org/ | partial / excerpt read | Read the "Design Philosophy" part of the page. |
| S13 | Memcached Meta Text Protocol | memcached project | current docs | https://docs.memcached.org/protocols/meta/ | partial / excerpt read | Read the "Atomic Stampeding Herd Handling", "Early Recache" and "Serve Stale" passages (keyword-matched). |
| S14 | Memcached Performance and Efficiency | memcached project | current docs | https://docs.memcached.org/serverguide/performance/ | partial / excerpt read | Read the throughput, latency, expiry-clock and eviction passages (keyword-matched). |
| S15 | Cache made consistent | Meta Engineering (author names not captured) | 2022 (8 Jun) | https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/ | partial / excerpt read | Read roughly the first half: definitions, the fill-versus-invalidation race example, why it is hard, and the Polaris measurement approach. Did not read the later debugging story. |
| S16 | Metastability and Distributed Systems | Marc Brooker | 2021 (24 May) | https://brooker.co.za/blog/2021/05/24/metastable.html | partial / excerpt read | Read the middle section responding to S5. |
| S17 | Caching strategies for ElastiCache (lazy loading, write-through, TTL) | AWS | current docs | https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html | partial / excerpt read | Read lazy loading, write-through and "Adding TTL" sections almost completely; skipped the last pseudocode block and "related topics". |
| S18 | Oracle Coherence, "Caching Data Sources" (ch. 14, Developing Applications, 14.1.1.0) | Oracle | 14.1.1.0 docs | https://docs.oracle.com/en/middleware/standalone/coherence/14.1.1.0/develop-applications/caching-data-sources.html | partial / excerpt read | Read the Read-Through, Write-Through, Write-Behind (with requirements) and Refresh-Ahead sections. Did not read the CacheStore implementation sections. |
| S19 | RFC 5861: HTTP Cache-Control Extensions for Stale Content | Mark Nottingham | 2010 | https://www.rfc-editor.org/rfc/rfc5861.txt | partial / excerpt read | Read sections 1, 3 and the start of 4. |
| S20 | Go package `golang.org/x/sync/singleflight` documentation | Go authors | current docs | https://pkg.go.dev/golang.org/x/sync/singleflight | partial / excerpt read | Read the package summary and the `Do` / `Group` descriptions. |
| S21 | Caffeine wiki: Refresh | Ben Manes | current wiki | https://github.com/ben-manes/caffeine/wiki/Refresh | partial / excerpt read | Read the refresh explanation paragraphs. |
| S22 | Timeouts, retries, and backoff with jitter (Amazon Builders' Library) | Marc Brooker (author from memory; page shows published 5 Dec 2019) | 2019 | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ | partial / excerpt read | Read only the "Jitter" section. |
| S23 | DynamoDB Accelerator (DAX) developer guide overview | AWS | current docs | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html | partial / excerpt read | Read the opening claims and the "not ideal for" list. Vendor marketing-adjacent; treat numbers as vendor claims. |
| B1 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 (2nd ed. later) | https://dataintensive.net/ | model memory only | Not opened. No ToC or excerpt fetched this session. |
| B2 | System Design Interview: An Insider's Guide | Alex Xu | 2020 | (publisher page not fetched) | model memory only | Not opened. |
| B3 | Release It! (2nd ed.) | Michael Nygard | 2018 | https://pragprog.com/titles/mnee2/release-it-second-edition/ | model memory only | Not opened. S5 cites the 2007 edition for the Circuit Breaker pattern; that citation is the only thing verified. |
| B4 | Database Internals | Alex Petrov | 2019 | (publisher page not fetched) | model memory only | Not opened. |

Fetched but not read, and therefore not cited anywhere below: Nathan Bronson's 2014 Facebook
engineering post on link imbalance (the incident is summarised in S5, which was read), and the
memcached "Use Cases" page. One memcached URL guessed from memory returned 404 and was replaced by
the correct page (S14). No source in the brief's list failed to load.

---

## 2. Findings

### 2.1 What a cache buys: latency versus capacity

- A cache is typically added for one of two reasons that look alike on a dashboard and behave very
  differently in an outage: answers come back faster, or the backend sees fewer requests. Google's
  SRE book names these a **latency cache** (the service can still carry its expected load with the
  cache empty) and a **capacity cache** (it cannot). It advises that any new cache be either a
  latency cache or engineered well enough to be safe as a capacity cache, and warns that caches
  added for performance can end up as hard dependencies. (S7) `[verified: read in source]`
- The same idea from Amazon: teams add a cache, latency and cost drop, the downstream fleet or
  database gets scaled down to match, and the service is now "addicted" to the cache. The cache has
  been promoted from an optimisation to something the service needs in order to work at all. The
  underlying issue is modal behaviour: the system does different work depending on whether an object
  is cached, and an unexpected shift in that mix can cause an outage. (S1) `[verified: read in source]`
- Bronson et al. give the capacity framing numbers in a worked (idealised, not measured) example:
  a database good for 300 QPS behind a look-aside cache with a 90% hit rate lets the application
  advertise 3,000 QPS, but everything above 300 QPS is a "vulnerable" state, because losing the
  cache contents sends up to 10 times the queries to the database. They call 300 QPS the "hidden
  capacity" and 3,000 QPS the "advertised capacity". (S5) `[verified: read in source]`
- When a cache is worth considering, per Amazon: a dependency is slow or expensive to scale, or
  request patterns are uneven enough to cause hot-key or hot-partition throttling; AND results can
  be reused across requests (a good hit ratio is plausible); AND the service and its clients can
  tolerate eventual consistency. If each request needs a unique result, the hit rate is negligible
  and the cache does no good. (S1) `[verified: read in source]`
- Azure's version of "when not to": most requests would miss (the lookup-and-fill overhead can
  outweigh the gain), or the data is sensitive and the cache is shared. Caching works best for data
  that is read often and changes rarely. (S3) `[verified: read in source]`
- Facebook's stated motivation is a read-dominated workload (users read roughly an order of
  magnitude more than they write) and data drawn from several kinds of backend, which is why they
  wanted a cache separate from the storage layer that could front all of them. (S4)
  `[verified: read in source]`
- Amazon's closing advice is notably cautious: be sceptical of the value a cache will bring and
  check that the benefit outweighs the added risk, because "the downsides can often outweigh the
  upsides". (S1) `[verified: read in source]`
- Caches rest on assumptions about the workload (locality of access, or a skewed key distribution)
  that nobody enforces and that can change in ways ordinary monitoring does not show. (S2)
  `[verified: read in source]`

### 2.2 The patterns and when each fits

Terminology first, because sources use the words differently (see section 4).

**Cache-aside / look-aside / lazy loading** (application talks to both cache and store)

- Read path: ask the cache; on a miss read the store, put the result in the cache, return it.
  Write path: write the store, then invalidate (delete) the cache entry. (S3, S4, S17)
  `[verified: read in source]`
- Fits when the cache product has no native read-through/write-through, and when demand is
  unpredictable so loading on demand beats guessing what to preload. (S3) `[verified: read in source]`
- Strengths: only data that is actually requested gets cached; a lost cache node is not fatal, the
  application keeps working, just slower and with more database load. (S17) `[verified: read in source]`
- Costs: every miss is three trips (cache lookup, store read, cache write), and entries go stale
  unless writes invalidate them or a TTL is set. (S17) `[verified: read in source]`
- Works with a generic object store (Memcached, Redis, or an in-process library such as Ehcache or
  Guava); Amazon calls these "side caches". (S1) `[verified: read in source]`
- Structural weakness: the control logic runs in many clients that do not talk to each other, which
  multiplies failure modes and makes thundering herds hard to prevent. This was one of Facebook's
  reasons for building TAO instead of continuing with memcache for the social graph. (S8)
  `[verified: read in source]`
- A second structural weakness: with look-aside, the application fills the cache, so if the
  application's database queries time out, the cache never fills. A look-aside cache cannot give
  "fill the cache" priority over "answer this user"; a read-through cache can. (S5)
  `[verified: read in source]`

**Read-through (an "inline" cache; the cache fetches on a miss)**

- The application asks only the cache. On a miss the cache layer itself loads from the data source,
  stores the value and returns it. (S18) `[verified: read in source]`
- Amazon groups read-through and write-through as "inline caches" and gives DynamoDB Accelerator and
  HTTP caching (a caching client library, or a proxy such as Nginx or Varnish) as examples. Benefit:
  one API for clients, caching can be added or tuned without touching client logic, and cache
  management bugs leave application code. Cost: the cache is now in the availability path. If an
  inline cache fleet is down, to the caller it looks as if the dependency itself is down, and the
  client has no way to work around it. It also has to exist for your protocol, or you build it.
  (S1) `[verified: read in source]`
- A read-through cache can keep waiting on a slow database query after the web request has given
  up, so the entry still gets filled and the hit rate climbs back. That makes recovery from an
  empty-cache overload possible where look-aside stays stuck. (S5) `[verified: read in source]`
- Because one component mediates misses, it is well placed to stop duplicate concurrent loads. TAO's
  leader cache makes sure it does not issue overlapping queries to the database and caps pending
  queries per shard. (S8) `[verified: read in source]`

**Write-through (writes go to cache and store synchronously)**

- In Coherence's definition the application writes to the cache and the call does not return until
  the cache layer has stored the data in the underlying source. It does not make writes faster.
  (S18) `[verified: read in source]`
- In the ElastiCache docs the name means application code that updates the cache whenever it writes
  the database. Claimed advantage: cached data is always current, and the extra latency lands on
  writes, which users tolerate better than slow reads. Disadvantages: a new or replaced node is
  missing data until it is written again (so pair it with lazy loading), and the cache fills with
  data nobody reads (so add a TTL). (S17) `[verified: read in source]`
- Azure positions write-through as the choice when read-heavy paths need read-after-write freshness,
  which plain cache-aside does not give. (S3) `[verified: read in source]`
- TAO moved in this direction: by restricting the data model it could update the local replica's
  cache at write time and use version numbers to sort out concurrent cache-maintenance messages.
  (S8) `[verified: read in source]`

**Write-behind / write-back (cache acknowledged first, store updated later)**

- Changed entries are queued and written to the data source asynchronously after a configured
  delay. Benefits claimed: the caller does not wait for the store; several updates to the same entry
  inside the interval collapse into one store write; the application can ride out a short database
  outage. (S18) `[verified: read in source]`
- Price: the store write happens outside the cache transaction, so it must not fail or you must
  handle rollback yourself; writes may be reordered, so referential-integrity constraints must
  tolerate that; other applications writing to the same database can conflict with queued writes;
  and until the queue is flushed the cache is effectively the system of record, so the business must
  accept durability that is only as good as the cache cluster. (S18) `[verified: read in source]`
- Practical reading for the page: write-behind is the only pattern here that can lose acknowledged
  writes, so it is a different class of decision from the read-side patterns. `[derived]` from S18.

**Refresh-ahead (a read-side add-on)**

- An entry accessed when it is close to expiry is returned immediately and reloaded in the
  background; if it is accessed after expiry the load is synchronous. Best for entries many users
  hit. (S18) `[verified: read in source]`
- Caffeine's `refreshAfterWrite` does the same in-process: the old value is served while the reload
  runs, the reload only starts when the entry is queried, and combining it with an expiry lets
  unread entries age out. (S21) `[verified: read in source]`

**Local in-process cache versus remote shared cache**

- Local (on-box, in process memory): quick to build, no extra fleet to run, so low risk to add. It
  is often the first thing tried. Downsides: each server holds its own copy, so two calls can return
  newer then older data depending on which server answers; downstream load scales with the number of
  servers; and every new server starts cold, which bites during deployments or any fleet-wide
  flush. (S1) `[verified: read in source]`
- Azure makes the same point: private caches drift apart, so they may need shorter expiry and more
  frequent refresh, or a shared cache instead. (S3) `[verified: read in source]`
- Remote (external fleet such as Memcached or Redis): one copy shared by all servers reduces the
  coherence problem (not to zero, because cache updates can fail), downstream load no longer scales
  with fleet size, the cache survives application deployments, and there is more room so fewer
  evictions. Downsides: another fleet to monitor, scale and patch; its availability differs from and
  may be worse than the thing it fronts; you need code for cache-node failure and get/put errors;
  adding nodes needs consistent hashing that actually works in your client; the stored format must
  be versioned like persistent data because old and new code read it during deployments. (S1)
  `[verified: read in source]`
- The SRE book notes the same trade: moving a cache out of the server into something like memcache
  lets servers share it and survive restarts, at the cost of one more RPC and slightly more latency.
  (S7) `[verified: read in source]`
- Using both tiers: Amazon prefers an external cache backed by an in-memory cache it can fall back
  to, or load shedding that caps the request rate to the downstream service. (S1)
  `[verified: read in source]`
- Redis "client-side caching" is a hybrid: the application keeps values in its own memory and the
  server tells it which keys to drop when they change (default mode: the server remembers which keys
  each client read; broadcast mode: clients subscribe to key prefixes and the server keeps no
  per-client state). (S10) `[verified: read in source]`
- TAO keeps a small client-side cache for the hottest items, driven by access-rate hints returned by
  the cache tier. (S8) `[verified: read in source]` (single passage only)

### 2.3 Invalidation and consistency

**TTL versus explicit invalidation**

- TTL is the common default. Pick it from how stale clients can tolerate and how fast the data
  changes; slow-changing data can be cached longer. Amazon warns against picking a cache size and a
  TTL arbitrarily at first implementation and never revisiting them, and says this has contributed
  to real outages. (S1) `[verified: read in source]`
- A TTL bounds staleness; it does not remove it. The ElastiCache docs put it plainly: a TTL does not
  guarantee a value is not stale, it stops it getting too stale. (S17) `[verified: read in source]`
- Too short a TTL makes the application keep reloading; too long makes data stale. (S3)
  `[verified: read in source]`
- Meta draws a hard line: a cache that relies only on TTL has no invalidation problem to solve.
  Invalidation means something outside the cache must tell it a change happened, and that is where
  the difficulty starts, because a dynamic cache is mutated on both the read path (fills) and the
  write path (invalidations). (S15) `[verified: read in source]`
- Facebook treats the chance of reading briefly stale data as a tunable, like responsiveness, and
  accepts slightly stale data to shield the backend from load. (S4) `[verified: read in source]`

**Delete versus update on write**

- Facebook deletes the cached entry after the database write instead of setting the new value,
  because "deletes are idempotent". (S4) `[verified: read in source]`
- Azure's cache-aside guidance is also write the store, then delete the cached item. (S3)
  `[verified: read in source]`
- The usual argument for delete over update is that two concurrent writers can apply their cache
  updates in the opposite order to their database writes, leaving the older value cached; deleting
  cannot leave a wrong value, only a missing one. `[unverified: memory]` (S4 states the idempotence
  reason only; the two-writer interleaving is standard folklore I did not find spelled out in a
  source read this session.)
- Updating on write is what the ElastiCache docs call write-through and present as "never stale".
  (S17) `[verified: read in source]` That claim ignores races; see section 4.

**Ordering: store first, then cache**

- Update the store before deleting the cache entry. If you delete first, a reader can miss, read the
  old row before the write lands, and put the old value back, where it stays. (S3)
  `[verified: read in source]`

**The race that remains even with the right order (stale set)**

- A fill and an invalidation can cross. Meta's example: the cache starts filling x from the
  database and reads 42; x is then changed to 43 and the invalidation reaches the cache first; then
  the delayed fill arrives and writes 42. The database says 43, the cache says 42, with nothing to
  correct it. (S15) `[verified: read in source]`
- Facebook calls this a "stale set": a web server sets a value that is no longer the latest because
  concurrent updates to the cache were reordered. (S4) `[verified: read in source]`
- Fixes seen in sources:
  - **Leases** (Facebook): on a miss the cache hands the client a token tied to that key; the client
    must present it to set the value; a delete for the key in the meantime invalidates the token, so
    the late set is rejected. They compare it to load-link/store-conditional. (S4)
    `[verified: read in source]`
  - **Version numbers** so older data never overwrites newer (TAO, Meta). Catch: caches evict, and
    if the newer versioned entry is evicted before the stale fill arrives, the cache has forgotten
    what it needed to reject it. (S15, S8) `[verified: read in source]`
  - **CAS on recache** in memcached's meta protocol: the client that wins the right to recache sets
    with the CAS value it was given, and the set fails if the item changed meanwhile. (S13)
    `[verified: read in source]`
  - **Hold-off on delete**: memcached deletes can reject `add` for a short period. Facebook uses a
    two-second hold-off during cold-cluster warmup to stop a stale value copied from a warm cluster
    being added after a delete. (S4) `[verified: read in source]`
  - **Placeholder before the read** for Redis client-side caching over two connections: mark the
    local entry as "fetch in progress" before sending the GET so an invalidation that overtakes the
    reply is not lost. (S10) `[verified: read in source]`
  - "Delayed double delete" (delete, write, wait, delete again) is commonly described in blog posts.
    `[unverified: memory]`
- A TTL on every entry, even when you also invalidate explicitly, is the cheap backstop that turns
  "wrong forever" into "wrong for at most the TTL". `[derived]` from S15 (permanent inconsistency
  needs no expiry) and S17 (TTL bounds staleness). Note S15 itself does not recommend this.

**Invalidating from the database log instead of from the application**

- Facebook moved invalidation into daemons that read each database's commit log and broadcast
  deletes to every frontend cluster, with the keys to invalidate attached to the SQL statement.
  Reasons given: better batching, and the log is a reliable record so lost or misrouted
  invalidations can be replayed. The writing web server still deletes in its own cluster so the
  user sees their own write. (S4) `[verified: read in source]`
- Most broadcast invalidations hit nothing: only 4% of deletes issued actually removed cached data.
  (S4) `[verified: read in source]`

**Replication lag makes it worse**

- With read replicas, a cache refill from a lagging replica can re-cache the old value right after
  an invalidation. Facebook's "remote marker" flags a key as possibly stale in the local replica so
  the next miss reads from the primary region instead, trading miss latency for a lower chance of
  stale reads. (S4) `[verified: read in source]`
- TAO calls read-after-write consistency "expensive" under the lookaside design for this reason.
  (S8) `[verified: read in source]`

**Measuring it**

- Meta's position is that you cannot fix cache consistency without measuring it, and built a
  checker that acts as a client, receives invalidation events, and queries replicas to see whether
  they converge within set timescales (one, five, ten minutes). (S15) `[verified: read in source]`
- Facebook sampled one in a million deletes and later checked whether the item was still cached.
  (S4) `[verified: read in source]`

**Cache-aside promises no consistency by construction**

- Any other process can change the store at any time and the cache will not know until the entry is
  reloaded. (S3) `[verified: read in source]`
- External caches generally lack conditional puts and transactions, so the code that updates them
  must be correct enough never to leave an invalid state. (S1) `[verified: read in source]`

### 2.4 Failure modes

**Stampede / thundering herd / dogpile**

- Definition (XFetch paper): a popular item expires, many requests see the miss at once and all
  recompute the same value. The number of duplicated recomputations is roughly request rate times
  recompute time; the paper's illustration is 10 requests per second times 3 seconds, so 30
  recomputations. It gets worse on its own: concurrent recomputations slow each other down, which
  pulls more requests into the pile. (S6) `[verified: read in source]`
- Amazon's definition is broader: many clients needing the same uncached downstream resource at
  about the same time, including a server joining the fleet with an empty local cache. (S1)
  `[verified: read in source]`
- Facebook's definition is narrower: a key under heavy read and write activity, where writes keep
  invalidating what reads just filled, so many reads fall through to the expensive path. (S4)
  `[verified: read in source]`

**Cold start / empty cache**

- Causes listed by the SRE book: turning up a new cluster, returning a cluster after maintenance
  (the cache may be stale), and restarts. With a warm cache few requests are expensive; with an
  empty one all of them are. (S7) `[verified: read in source]`
- Local caches go cold on every deployment. A fleet-wide flush is the bad case. (S1)
  `[verified: read in source]`
- Format changes can cause it by the back door: if new code detects an old serialisation format and
  throws the entries away, that is a mass refresh. (S1) `[verified: read in source]`
- Warm-up takes real time at scale. Facebook reports a memcached server reaching 90% of its peak
  hit rate in "a few hours", upgrades of a set of servers taking over 12 hours because database
  load had to be managed, and a cold cluster taking days to fill from the database (hours with
  warm-cluster assistance). (S4) `[verified: read in source]`

**The cache as a load-bearing dependency (metastable failure)**

- A cached system has two self-sustaining loops. Warm: hits keep load on the database low, so
  misses are served quickly and the cache stays full. Cold: every request goes to the database, the
  database slows or fails, fills do not complete, the cache stays empty. Both are stable; nothing
  inside the system moves it from the bad loop back to the good one. Brooker calls it probably the
  most common example of a metastable distributed system. (S2) `[verified: read in source]`
- Formal version: a metastable failure is a bad state that persists after the trigger is removed,
  kept alive by a feedback loop, and needing a strong push (restart, large load reduction) to
  leave. In the look-aside example the loop is: low hit rate, slow database, application timeouts,
  no fills, low hit rate. (S5) `[verified: read in source]`
- The root cause is the sustaining loop, not whatever triggered it. Many different triggers lead to
  the same stuck state, so fixing triggers one at a time does not prevent the next outage. (S5)
  `[verified: read in source]`
- Why it surprises teams: ordinary load tests do not reveal it. Caches behave better under heavy,
  regular load; the dangerous input is a different key distribution (heavier tail), not more
  traffic. (S2) `[verified: read in source]` Small-scale stress tests also give little confidence
  because loop strength depends on constants that change with scale. (S5) `[verified: read in source]`
- A system can sit in the vulnerable state for months or years with no load increase, then tip. (S5)
  `[verified: read in source]`
- "Caches extract cacheability": what gets past a cache is less cacheable than what it absorbed, so
  nobody puts a second cache behind it. When the first cache is empty, the highly repetitive traffic
  it used to absorb lands on systems with no protection. (S2) `[verified: read in source]`
- Incentives push the wrong way. A better eviction algorithm lowers average database load, which
  invites shrinking the database, which widens the gap between normal load and survivable-without-
  cache load. Bronson et al. call this a false economy if the system can no longer recover from
  cache loss. (S5) `[verified: read in source]`
- Falling back to the database when the cache is unavailable sounds safe and is the trap: in a long
  cache outage it produces an abnormal traffic spike on the downstream service, throttling or brown-
  out there, and lower availability overall. (S1) `[verified: read in source]`
- Facebook states it directly: being unable to fetch from memcache puts excessive load on backends
  and can cause cascading failures. (S4) `[verified: read in source]`
- A feedback path through memory, from the SRE book: load raises memory pressure in a frontend with
  a fixed allocation, leaving less RAM for its cache, so the hit rate falls, so more requests reach
  the backend. (S7) `[verified: read in source]`
- CPU caches do not have this problem because their load is closed-loop: a slow laptop makes its
  user ask for less. Service caches usually face open-loop load that keeps arriving regardless.
  Brooker's rule: good caches have feedback such as back pressure and limited concurrency. (S2)
  `[verified: read in source]`

**Hot keys**

- When a cache node dies, rehashing its keys onto the survivors can overload them, because access
  is not uniform: Facebook notes a single key can account for 20% of one server's requests. (S4)
  `[verified: read in source]`
- Adding more web servers makes popular items more popular per cache node, not less. (S4)
  `[verified: read in source]`
- Facebook's answer for small, very hot, multi-key data sets is to replicate the keys across several
  cache servers instead of splitting the key space, because splitting does not reduce per-server
  request counts when every request needs keys from both halves. (S4) `[verified: read in source]`
- A hot key is also the stampede key: its expiry or invalidation is when the herd forms. (S4, S6)
  `[verified: read in source]`

**Stale data**

- Guaranteed by design in every pattern except strict write-through under no races; the question is
  how stale and for how long. (S1, S3, S17) `[verified: read in source]`
- With local caches staleness is also inconsistent between servers, so a user can see a value go
  backwards between two requests. (S1) `[verified: read in source]`
- It can be more than cosmetic. Meta describes a stale routing entry sending two senders' messages
  for the same user to different regions, so neither had the full mailbox. They rate some cache
  inconsistencies as nearly as bad as database data loss. (S15) `[verified: read in source]`
- Sensitive or security data should not be served from a shared cache at all, per Azure. (S3)
  `[verified: read in source]` TAO offers "critical reads" that go to the primary region for cases
  like authentication. (S8) `[verified: read in source]`

**Negative caching (or the lack of it)**

- If errors and "not found" answers are not cached, every request for a failing or deleted resource
  goes downstream again, and the service keeps hammering a dependency that is already struggling.
  Amazon reports real incidents caused by this and recommends making sure something is in the cache
  in error cases, with a separate (typically different) TTL for negative entries. (S1)
  `[verified: read in source]`
- Note the Azure sample code explicitly avoids caching a null result, which is the opposite default.
  (S3) `[verified: read in source]`
- "Cache penetration" (requests for keys that can never exist, sometimes filtered with a Bloom
  filter) is a common framing in interview-prep material. `[unverified: memory]`

**Eviction churn and memory pressure**

- Mixed workloads in one pool interfere: Facebook saw still-useful low-churn keys evicted ahead of
  high-churn keys nobody was reading any more, and split them into separate pools sized by the cost
  of a miss. (S4) `[verified: read in source]`
- Expired-but-not-yet-reclaimed items waste memory when eviction is lazy; Facebook cut one key
  family's share of a pool from 6% to 0.3% by evicting short-lived items proactively, without
  changing the hit rate. (S4) `[verified: read in source]`
- Redis diagnostic: compute hits / (hits + misses) from `INFO`; if the ratio is below what your hot
  set should give and `evicted_keys` is high, the policy is probably evicting the wrong keys. (S9)
  `[verified: read in source]`
- Redis policy guidance: `allkeys-lru` when a subset of keys is much hotter than the rest (the usual
  case); `volatile-*` policies behave like `noeviction` if no keys carry a TTL; `noeviction` returns
  errors on writes when memory is full. Redis LRU and LFU are sampled approximations. (S9)
  `[verified: read in source]`

**Other failure modes found in sources**

- Poison pills: a cached object in a format the running code cannot parse. Version the format and
  make readers tolerant. (S1) `[verified: read in source]`
- Security: external cache fleets often lack encryption by default; cache poisoning amplifies an
  upstream vulnerability to every reader for the life of the entry; hit-versus-miss timing leaks
  what other tenants requested. (S1) `[verified: read in source]`
- Resizing the cache fleet without working consistent hashing causes mass invalidation. (S1)
  `[verified: read in source]`
- Lost invalidation channel: a Redis client that loses its invalidation connection must flush its
  local cache, and should ping that channel to detect the loss. (S10) `[verified: read in source]`
- Clock dependence: memcached expiry uses timestamps, so a clock jump expires items early or late.
  (S14) `[verified: read in source]`

### 2.5 Mitigation techniques

| Technique | What it does | Source and status |
|-----------|--------------|-------------------|
| Request coalescing / single-flight | Only one in-flight load per key; other callers wait and share the result. Amazon uses it for thundering herds and for cold local caches, and notes some libraries and inline caches (Nginx, Varnish) support it. Go's `singleflight.Do` is a direct implementation. In-process coalescing only dedupes within one server. | S1, S20 `[verified: read in source]`; last sentence `[derived]` |
| Leases | Server-side arbitration per key. Solves stale sets (token invalidated by a delete) and herds (token issued at most once per 10 s per key by default; other readers are told to retry shortly, by which time the value is usually back, typically within milliseconds). | S4 `[verified: read in source]` |
| Win flag / lock on miss | memcached meta commands tell exactly one client it has "won" the right to recache; others see that a recache is in progress and can use stale data or wait. | S13 `[verified: read in source]` |
| Plain locking | Works, but the XFetch authors list the costs: losers have nothing to return unless a stale copy is kept, an extra write per miss, a lock TTL to tune, and if the lock holder dies nothing is refreshed until the lock expires. | S6 `[verified: read in source]` |
| Probabilistic early expiry (XFetch) | Each reader independently decides to refresh slightly before expiry, with probability rising as expiry nears. Rule: recompute if `now - delta * beta * ln(rand()) >= expiry`, where `delta` is the last measured recompute time and `beta` defaults to 1. The exponential choice is proven optimal among rate-independent choices and needs no tuning to the request rate. No locks, no coordination. Does nothing for a key that is entirely absent (cold start). | S6 `[verified: read in source]`; last sentence `[derived]` |
| External recomputation | A background job refreshes entries so readers never miss. Prevents stampedes entirely, but adds a process to keep alive and may refresh entries nobody reads. | S6 `[verified: read in source]` |
| Refresh-ahead | Background reload for entries accessed near expiry; old value served meanwhile. | S18, S21 `[verified: read in source]` |
| Stale-while-revalidate | Serve the stale copy immediately and revalidate in the background, within a bounded extra window. HTTP form: `max-age=600, stale-while-revalidate=30`. The total staleness you must tolerate is the sum of the two. | S19 `[verified: read in source]` |
| Stale-if-error / serve stale on failure | Return the last good value when the origin errors. | S19, S1 `[verified: read in source]` |
| Soft TTL and hard TTL | Try to refresh at the soft TTL; if the downstream is down or slow, keep serving the cached value until the hard TTL. Amazon also combines it with a backpressure signal: a browning-out service tells callers to use cached data until hard TTL and only call for uncached items. | S1 `[verified: read in source]` |
| Serving recently deleted values | Facebook keeps just-deleted values briefly; a read can get the stale value (flagged) instead of waiting for the lease holder. Most applications could use it unchanged. | S4 `[verified: read in source]` |
| Negative caching | Cache errors and not-found with their own TTL. | S1 `[verified: read in source]` |
| TTL jitter | Add randomness to expiry times so entries written together do not expire together. Amazon's general rule is to consider jitter on all timers and periodic work to spread spikes; applying it to cache TTLs is the obvious extension but is not stated in the passages I read. | General jitter rule: S22 `[verified: read in source]`. Cache-TTL jitter specifically: `[unverified: memory]` |
| Gutter pool | A small spare pool (about 1% of cache servers at Facebook) that takes over for failed nodes with short-lived entries, instead of rehashing onto survivors. | S4 `[verified: read in source]` |
| Cold cluster warmup | Fill a cold cluster from a warm one instead of from the database. | S4 `[verified: read in source]` |
| Persist cache across restarts | Facebook kept memcached data in shared memory across upgrades. Memcached now documents a warm-restart feature. | S4 `[verified: read in source]`; the current feature appears in the S12 navigation only, its page was not read |
| Gradual traffic ramp | Add load slowly to a cold cluster so the cache warms before full traffic. | S7 `[verified: read in source]` |
| Load shedding / capping downstream calls | Bound the request rate to the dependency so a cache loss degrades instead of collapsing. TAO caps pending queries per shard. | S1, S7, S8 `[verified: read in source]` |
| Test with the cache off | Run load tests with caches disabled to confirm safeguards hold. Test both gradual and sudden load, since caching makes them differ. | S1, S7 `[verified: read in source]` |
| Provision for the cold case | Keep enough backend capacity to survive an empty cache (make it a latency cache), or engineer it properly as a capacity cache. | S7, S5 `[verified: read in source]` |
| Pool separation | Separate pools by churn and miss cost to stop interference. | S4 `[verified: read in source]` |
| Metrics | Emit hits, misses, cache size, evictions and downstream request counts; alarm on them. Cache hit rate is one of the "characteristic metrics" that reveal a metastable loop. | S1, S5, S9 `[verified: read in source]` |

### 2.6 Rough numbers (context in section 3)

- A remote in-memory cache answers in well under a millisecond on a local network: Facebook measured
  a 333 microsecond median and 1.135 ms p95 for a memcache round trip in production (2013). (S4)
  `[verified: read in source]`
- One cache node handles on the order of 10^5 simple operations per second without pipelining:
  Redis's own docs show example runs of roughly 72,000 to 180,000 SET per second; memcached docs say
  200,000+ per second on a fast machine. (S11, S14) `[verified: read in source]`
- Production hit rates at Facebook were in the 90s: TAO 96.4% overall for reads; memcache pool miss
  rates between 0.053% and 7.85% depending on the pool. (S8, S4) `[verified: read in source]`
- A local in-process lookup is a memory access, typically tens to hundreds of nanoseconds, versus a
  network round trip for a remote cache. `[unverified: memory]` (no source read this session gives
  an in-process figure)

---

## 3. Numbers

### 3.1 Sourced numbers

All are single-organisation or vendor figures. None is a benchmark you can transplant; use them for
order of magnitude only.

| # | Number | Context and caveats | Source |
|---|--------|---------------------|--------|
| N1 | memcache round-trip latency: median 333 µs, p75 475 µs, p95 1.135 ms | Facebook production, measured at web servers over 7 days, includes routing, network, deserialisation and decompression. Published 2013; hardware and network of that era. | S4, https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf |
| N2 | Same measure from an idle web server: median 178 µs, p75 219 µs, p95 374 µs | Shows how much of N1 is client-side scheduling, not the cache. 2013. | S4 |
| N3 | A popular page fetched on average 521 distinct items from memcache (p95 1,740) | Why per-lookup latency and batching mattered to them. 2013, one page type. | S4 |
| N4 | Leases cut peak database query rate for a herd-prone key set from 17K/s to 1.3K/s | One week of data on a chosen set of susceptible keys. Not a general expectation. 2013. | S4 |
| N5 | Lease token issued at most once per 10 seconds per key (default) | Facebook configuration, 2013. | S4 |
| N6 | Gutter pool is about 1% of memcached servers; cut client-visible failures by 99%; turns 10% to 25% of failures into hits; gutter hit rate above 35% within 4 minutes of a full server failure | Facebook, 2013. | S4 |
| N7 | A single key can be 20% of one server's requests | Stated as an example of non-uniform access. 2013. | S4 |
| N8 | Only 4% of deletes issued invalidated anything | Facebook regional invalidation pipeline, 2013. | S4 |
| N9 | Memcached server reaches 90% of peak hit rate in "a few hours"; upgrading a set took over 12 hours; cold cluster warm in a few hours instead of a few days with warm-cluster fill | Facebook scale, 2013. Warm-up time depends entirely on data size and traffic. | S4 |
| N10 | Pool miss rates: wildcard 1.76%, app 7.85%, replicated 0.053%, regional 6.35% | Per-pool averages over 7 days, Facebook, 2013. The table's column alignment was damaged in text extraction; the pairing of rates to pools follows the order given and should be re-checked against the PDF before publishing. | S4 |
| N11 | Invalidation reliability: within the primary region, four nines within 1 second and five nines after an hour; between replica regions, three nines within a second and four nines within 10 minutes | 30-day sample of one in a million deletes. 2013. | S4 |
| N12 | Fine-grained locking raised peak multiget hit rate from 600k to 1.8M items/s on one server (misses 2.7M to 4.5M) | Lab test, 12-core Xeon X5650, 1 GbE, 10-key multigets of 32-byte values, sub-millisecond average latency target. 2013 hardware. | S4 |
| N13 | TAO overall read hit rate 96.4% | Facebook production, 2013. | S8, https://www.usenix.org/system/files/conference/atc13/atc13-bronson.pdf |
| N14 | TAO average write latency 12.1 ms in the primary's region; 74.4 ms from a region 58.1 ms away | Shows write cost of a cache that writes through to a remote primary. 2013. | S8 |
| N15 | `redis-benchmark` example: SET about 180,000 requests/s, p50 0.143 ms | Illustrative output in the docs; hardware not stated for this run; default 50 clients, no pipelining; client and server presumably on one machine. Undated. | S11, https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/ |
| N16 | `redis-benchmark` example with random keys: 72,144 SET/s, 99.76% of requests within 1 ms | 50 parallel clients, 3-byte payload, 1M requests in 13.86 s. Hardware not stated. Undated. | S11 |
| N17 | With pipelining of 16: SET about 1.54M/s, GET about 1.81M/s, p50 around 0.4 to 0.5 ms | The docs say this was a MacBook Air 11". Pipelined numbers are not comparable with unpipelined ones. Undated. | S11 |
| N18 | Unix domain sockets about 50% more throughput than TCP loopback | Redis docs, Linux, shrinks with heavy pipelining. | S11 |
| N19 | Memcached: "200,000+ requests per second" on a fast machine; requests normally served in under a millisecond; under 1 ms even on slow machines | Project documentation claims, no test setup given. Undated. | S14 https://docs.memcached.org/serverguide/performance/ and S12 https://docs.memcached.org/ |
| N20 | DAX: reads go from single-digit milliseconds (DynamoDB) to microseconds; eventually consistent reads only | Vendor claim in product documentation, no methodology. | S23, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html |
| N21 | XFetch illustration: 10,000 requests per minute on an item that takes 1 minute to recompute. Uniform early expiry needs a 50-minute window to cut the stampede to 100; exponential (lambda = 1) cuts it to about 2.4 with expiry no more than about 9.2 minutes early | Theoretical example from the paper's analysis, not a measurement. 2015. | S6, https://www.vldb.org/pvldb/vol8/p886-vattani.pdf |
| N22 | XFetch illustration: 10 requests/s and a 3 s recompute means 30 recomputations per expiry with no protection | Illustrative arithmetic in the paper. | S6 |
| N23 | Metastability example: database limit 300 QPS, 90% hit rate, so 3,000 QPS advertised and 300 QPS safe | Idealised example, explicitly not a measurement. 2021. | S5, https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf |
| N24 | TAO: over one quadrillion queries a day; at a 99% hit rate that is still over 10 trillion fills a day | Meta, 2022, used to explain why logging every cache change is impractical. | S15, https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/ |
| N25 | TAO cache consistency improved from 99.9999% to 99.99999999% "by one measure" | Meta, 2022. The measure is their own (inconsistent writes within a time window); do not present as a general benchmark. | S15 |
| N26 | Redis default `maxmemory-samples` is 5; raising to 10 approximates true LRU more closely for more CPU | Redis docs. | S9, https://redis.io/docs/latest/develop/reference/eviction/ |

### 3.2 Derived arithmetic (no source needed)

Let `h` be the hit ratio, `Tc` the cache lookup time, `Td` the backend time, `Q` the request rate.

- **Mean latency (cache-aside):** `Tc + (1 - h) * Td`. Every request pays the cache lookup; misses
  also pay the backend. Example with assumed inputs `Tc = 1 ms`, `Td = 50 ms`: at `h = 0.9` the mean
  is 6 ms; at `h = 0.99` it is 1.5 ms; with no cache it is 50 ms. (Inputs are illustrative, not
  sourced.)
- **The cache does not help the tail.** A miss costs `Tc + Td`, slightly worse than no cache. If
  `1 - h` is larger than the percentile you care about (for example a 5% miss rate and p99), that
  percentile is a miss and the cache has made it marginally slower. A cache improves the mean and
  the median long before it improves p99.
- **Backend load:** `(1 - h) * Q`. At 90% the backend sees a tenth of the traffic.
- **Amplification when the cache is lost:** `1 / (1 - h)`. 90% gives 10 times, 95% gives 20 times,
  99% gives 100 times. The better the cache works, the bigger the cliff. (Matches the 10 times in
  S5.)
- **Small hit-ratio changes are large backend changes.** Going from 99% to 98% doubles backend load;
  99% to 95% multiplies it by five. Hit ratio is the wrong unit for alerting; miss rate times
  request rate is the backend's actual load.
- **Break-even:** a cache-aside cache lowers mean latency only if `h > Tc / Td`. With a fast backend
  or a low hit ratio it is a net loss before counting operational cost.
- **Local caches multiply misses:** with `N` servers each holding a private cache, an entry is
  loaded up to `N` times per TTL instead of once, and a fleet-wide deploy empties all `N`. (Follows
  from S1's point that downstream load scales with fleet size.)
- **Stampede size without protection:** about `request rate for the key * recompute time` duplicate
  loads per expiry (the S6 model).
- **Staleness bound with stale-while-revalidate:** `max-age + stale-while-revalidate` (S19 states
  this for its own example: 600 + 600 s is 20 minutes).

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **"Write-through" means two different things.** Oracle Coherence (S18) and the Builders' Library
   (S1) use it for an inline cache that itself writes to the store synchronously. The ElastiCache
   docs (S17) use it for application code that writes the database and then sets the cache. Azure
   (S3) describes it as updating store and cache "in the same write operation". The page must
   define its terms and should probably say which meaning it uses.
2. **"Data in the cache is never stale" (S17) versus the stale-set race (S4, S15).** The ElastiCache
   claim holds only without concurrent writers, failed cache writes, or fills racing invalidations.
   Facebook and Meta treat exactly those cases as the core problem. I would side with S4 and S15 and
   treat the S17 sentence as a simplification.
3. **Delete on write (S4, S3) versus update on write (S17, and TAO's refills in S8).** Facebook
   chose delete for idempotence. TAO later chose to update, but paid for it with version numbers and
   a restricted data model. Reasonable synthesis: delete is the safe default for a generic
   look-aside cache; update needs versioning.
4. **Falling back to the store when the cache fails.** Azure's reliability note (S3) and the
   ElastiCache docs (S17: node failures "aren't fatal") present fallback as a benefit. Amazon (S1),
   Bronson et al. (S5), Brooker (S2) and the SRE book (S7) present unbounded fallback as the cause of
   the worst outages. These are compatible only if the cache is a latency cache. The page should say
   so explicitly.
5. **Inline (read-through) versus side cache under failure.** S1 counts inline caches as an
   availability liability (the cache is in the path, the client cannot compensate). S5 counts
   read-through as an advantage in recovery (it can prioritise filling). Both are right about
   different failures: cache-fleet outage versus backend overload.
6. **Local cache risk.** S1 calls on-box caches low-risk and a sensible first step, then lists cold
   start on every deploy and downstream load proportional to fleet size. S3 steers towards shared
   caches for consistency. There is no single ranking; it depends on fleet size and deploy frequency.
7. **External caches and cold start.** S1 says cold-start problems during deployments "are not
   present" with an external cache. True for application deploys only; S4 spends several sections on
   what happens when the cache fleet itself is lost, restarted or resized.
8. **What a "thundering herd" is.** Expiry of a hot key (S6), any concurrent demand for one uncached
   item including cold servers (S1), or a hot key under read-plus-write churn (S4). The mitigations
   differ: early expiry helps the first, coalescing the second, leases the third.
9. **Locking versus probabilistic expiry.** S6 argues against locks (extra write, lock TTL, not
   fault tolerant). S4 and S13 are, in effect, well-engineered server-side locks combined with stale
   serving, and S4 has production results. S6's evaluation was not read in detail, so I cannot say
   how it compares in practice.
10. **Changing policy during overload.** S5 recommends it (disable retries, shed load, LIFO).
    Brooker (S16) objects that this adds more modal behaviour, which is the underlying disease.
11. **Caching null / not-found.** S1 says make sure something is cached in error cases. The S3
    sample code deliberately does not cache nulls.

**Could not verify this session**

- That adding random jitter specifically to cache TTLs is recommended by a primary source. S22
  recommends jitter on timers and periodic work in general; the cache-TTL application is widely
  repeated but I did not find it in the passages read.
- The standard two-writer interleaving argument for delete-over-update, and "delayed double delete".
  Memory only.
- "Cache penetration / breakdown / avalanche" vocabulary and Bloom-filter guards. Memory only; this
  vocabulary appears mostly in interview-prep material (B2), which was not opened.
- Any in-process cache latency figure (nanoseconds). Memory only.
- Authorship details: S1's co-author (Matt Brubaker) and S22's author (Marc Brooker) are from memory;
  the fetched pages showed only one name (S1) or none captured (S22). S15's authors were not
  captured. S8's author list should be checked against the PDF first page.
- N10's pool-to-value pairing (table damaged in text extraction).
- Values that appear only inside figures in S4, S6, S8 and S11 were not read and are not cited.
- The Redis per-version benchmark results (charts) were not seen.
- XFetch's experimental section and its section 7 (when the request rate is approximately known).

**What the non-free books are believed to cover (model memory only, not opened)**

- B1 Kleppmann, DDIA: caching appears mainly as an instance of derived data that must be kept in
  sync with a system of record, with discussion of dual-write races and change data capture as a
  way to keep caches and indexes consistent. Relevant to section 2.3. `[unverified: memory]`
- B2 Xu, System Design Interview: a short treatment of cache tier, read-through, expiry, eviction,
  consistency, and single point of failure, used inside larger design walkthroughs.
  `[unverified: memory]`
- B3 Nygard, Release It!: stability patterns and antipatterns relevant to cache failure (dogpile,
  circuit breaker, bulkheads, steady state), and advice to bound cache memory and monitor hit rates.
  `[unverified: memory]` The only verified fact is that S5 cites the book for Circuit Breaker.
- B4 Petrov, Database Internals: covers the database's own page cache / buffer management and
  eviction algorithms (LRU, CLOCK, LFU variants), which is a different layer from application
  caching. Probably of little use for this page. `[unverified: memory]`

None of these should be cited on the page as if read. If the writer wants to recommend them, phrase
it as a pointer, not a summary.

**Open questions for the writer and fact checker**

- Is the page about application caches only? HTTP/CDN caching supplies the cleanest vocabulary for
  stale-while-revalidate (S19) but is arguably a different decision.
- Most hard evidence here is from Facebook around 2013 and from hyperscalers generally. A reader with
  three application servers and one Postgres has a different risk profile: stampedes and stale-set
  races still apply, gutter pools and regional invalidation do not. The page should separate "applies
  at any size" from "applies at fleet scale".
- No source read gives a credible general rule for choosing a TTL value. S1 says be deliberate and
  empirical; that may be the honest answer.

---

## 5. Best further-reading picks

1. **Amazon Builders' Library, "Caching challenges and strategies"** (S1, about 15 minutes).
   The best single practitioner overview: local versus external, inline versus side, soft and hard
   TTL, negative caching, and a sober checklist. Free.
   https://aws.amazon.com/builders-library/caching-challenges-and-strategies/
2. **Marc Brooker, "Caches, Modes, and Unstable Systems"** (S2, 5 minutes). The shortest route to
   understanding why a cache can make a system less reliable, through the two-loops picture. Free.
   https://brooker.co.za/blog/2021/08/27/caches.html
3. **Nishtala et al., "Scaling Memcache at Facebook"** (S4, 45 to 60 minutes). Still the reference
   for what goes wrong with look-aside caching and the origin of leases, gutter pools and cold
   cluster warmup. Sections 2 and 3 alone repay the time. Free PDF.
   https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf
4. **Bronson et al., "Metastable Failures in Distributed Systems"** (S5, 20 minutes, 7 pages).
   Gives the vocabulary (trigger, sustaining effect, hidden capacity) and a worked cache example
   with numbers. Free PDF.
   https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf
5. **Google SRE book, "Addressing Cascading Failures", section "Slow Startup and Cold Caching"**
   (S7, 5 minutes for the section). Source of the latency-cache versus capacity-cache distinction,
   which is the most useful single question to ask before adding a cache. Free.
   https://sre.google/sre-book/addressing-cascading-failures/
6. **Meta Engineering, "Cache made consistent"** (S15, 15 minutes). For readers who choose explicit
   invalidation: a clear example of the fill-versus-invalidate race and the argument that you must
   measure consistency to fix it. Free.
   https://engineering.fb.com/2022/06/08/core-infra/cache-made-consistent/

For readers who want the algorithm: Vattani et al., "Optimal Probabilistic Cache Stampede
Prevention" (S6) is six pages and the pseudocode on its own is enough to implement XFetch.
https://www.vldb.org/pvldb/vol8/p886-vattani.pdf
