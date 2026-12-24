# Research notes: "How caches work" (written sources)

Step 16 of the path, a building block page (slug `how-caches-work`). Researcher pass over written
sources: papers, official documentation, first-party engineering articles. Talks and incident
reports are in `talks-and-incidents.md`. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain `curl` request (no
browser-like headers) and its text, converted with `pdftotext`, `ps2pdf` or `w3m`, was read
directly. No summarising tool's digest is the basis for any row below. Where only some sections
were read, the level is `partial read` and the row says which sections. Figures and charts did not
survive text extraction: any value that exists only inside a chart was not read and is not cited.

**Robots files.** Before fetching, the robots file of every host was read. Two candidate hosts
refuse and were not fetched: see "Refused or failed" under the log. One host needs an owner
ruling: see the note on W14.

**Relation to `research/add-a-cache/`.** That folder settles whether and when to add a cache.
Sources it already verified are reused here where they explain mechanism; each reused source was
opened again this session, and the row says what was re-read. Its findings on "should you" are not
repeated.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source this session.
- `[unverified: memory]`: from model memory, not checked. Supports no claim on the page.
- `[derived]`: arithmetic or logic of my own from stated inputs.

Lines beginning **Check quote** are short verbatim extracts for the fact checker to match against
the source. They are for checking, not for the page.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Access level | What was actually read |
|----|-------|-----------|------|-----|--------------|------------------------|
| W1 | Key eviction (Redis docs) | Redis | current docs, read 2026-12-24 | https://redis.io/docs/latest/develop/reference/eviction/ | `full text read` | Whole page: maxmemory, the policy list, rules of thumb, INFO hit and miss counters, approximated LRU, LFU, LRM, protected keys. The "LRU comparison" graph is an image and was not seen; only the prose describing it. |
| W2 | Replacing the cache replacement algorithm in memcached | Dormando (memcached maintainer) | 2018 (15 Oct) | https://memcached.org/blog/modern-lru/ | `full text read` | Whole post. Diagrams are images, not seen. |
| W3 | Memcached docs: Performance and Efficiency | memcached project | current docs | https://docs.memcached.org/serverguide/performance/ | `partial read` | Read "Expiration Times Should Be Accurate", "How Memory Gets Allocated For Items", "When Memory Is Reclaimed", "When Are Items Evicted", "How the LRU Decides What to Evict". Not the networking or tuning sections. |
| W4 | Memcached docs home | memcached project | current docs | https://docs.memcached.org/ | `partial read` | Only the lines on LRU and expiry in the design overview (keyword-matched). |
| W5 | Linux kernel docs: Concepts overview (memory management) | The kernel development community | current docs | https://docs.kernel.org/admin-guide/mm/concepts.html | `full text read` | Whole page, including "Huge Pages" (the TLB as a cache), "Page cache" and "Reclaim". |
| W6 | Linux kernel docs: Page Cache | The kernel development community | current docs | https://docs.kernel.org/mm/page_cache.html | `partial read` | The opening paragraph only. The page is a short stub; the rest is about folios. |
| W7 | RFC 9111: HTTP Caching | R. Fielding, M. Nottingham, J. Reschke (eds.) | 2022 (June) | https://www.rfc-editor.org/rfc/rfc9111.txt | `partial read` | Sections 1 (introduction), 2 (overview, cache key), 4.2 with 4.2.1 and 4.2.2 (freshness, lifetime, heuristic), 4.2.4 (serving stale), 4.3 with 4.3.1 and 4.3.3 (validation), 4.4 (invalidation), and in 5.2.2 the response directives max-age, must-revalidate, no-cache, no-store, public, proxy-revalidate, s-maxage. Not read: 3, 4.1, 4.2.3 (age calculation), 5.1, 5.3 to 9. |
| W8 | HTTP caching (MDN guide) | MDN contributors | page says last modified 14 Aug 2026 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Caching | `partial read` | Read: introduction, types of caches (private, shared, proxy, managed), heuristic caching, fresh and stale, validation (If-Modified-Since, ETag), force revalidation, don't cache, reload, deleting stored responses, request collapse, start of common patterns and cache busting. Skipped: Vary, the end of the patterns section. Diagrams seen only as alt text. This page does not mention stale-while-revalidate (checked by search). |
| W9 | Cache-Control header (MDN reference) | MDN contributors | page says last modified 16 Dec 2026 | https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Cache-Control | `partial read` | Only the `stale-while-revalidate` and `stale-if-error` entries. |
| W10 | RFC 5861: HTTP Cache-Control Extensions for Stale Content | M. Nottingham | 2010 (May) | https://www.rfc-editor.org/rfc/rfc5861.txt | `partial read` | Section 3 with its example. (Also row S19 in add-a-cache.) |
| W11 | Caffeine wiki: Efficiency | Ben Manes | page says edited 24 Feb 2019 | https://github.com/ben-manes/caffeine/wiki/Efficiency | `full text read` | Whole page prose. The hit-rate charts per trace are images and were not seen, so no hit-rate value from them is cited. |
| W12 | Caffeine wiki: Eviction | Ben Manes | page says edited 18 Jan 2025 | https://github.com/ben-manes/caffeine/wiki/Eviction | `full text read` | Whole page: size-based, time-based, reference-based. |
| W13 | TinyLFU: A Highly Efficient Cache Admission Policy | Gil Einziger, Roy Friedman, Ben Manes | 2015 (arXiv v2, 3 Dec 2015) | https://arxiv.org/pdf/1512.00727 | `partial read` | Abstract, section 1 (introduction and contributions), start of 2.1, sections 3.1 to 3.3 (overview, approximate counting, the reset), 3.6, section 4 (W-TinyLFU), first paragraph of 5.3.2, section 6. Not read: the rest of 2, 3.4 and 3.5, the experiments. Result charts not seen. |
| W14 | Web Caching and Zipf-like Distributions: Evidence and Implications | Lee Breslau, Pei Cao, Li Fan, Graham Phillips, Scott Shenker | 1999 (IEEE INFOCOM) | Author's page: https://pages.cs.wisc.edu/~cao/papers/zipf-implications.html ; the paper file sits beside it as `zipf-like.ps.gz` on the same host. This author-hosted copy is the copy read, not the IEEE address. | `partial read` | The abstract page in full. From the paper file: abstract, section I, section II up to and including the list of six traces and "main observations", and the paragraph in section IV defining Perfect-LFU and In-Cache-LFU. Not read: section III (the model), the rest of IV, V. **See the note below the table.** |
| W15 | Caching challenges and strategies (Amazon Builders' Library) | Jas Chhabra (byline on the fetched page) | 2019 (5 Dec) | https://aws.amazon.com/builders-library/caching-challenges-and-strategies/ | `full text read` | Whole body from the opening through "Other considerations" (thundering herd, request coalescing). The closing summary list was not re-read this session. (Also row S1 in add-a-cache.) |
| W16 | Optimal Probabilistic Cache Stampede Prevention (PVLDB 8(8)) | Andrea Vattani, Flavio Chierichetti, Keegan Lowenstein | 2015 | https://www.vldb.org/pvldb/vol8/p886-vattani.pdf | `partial read` | Abstract, section 1 (the stampede, the three countermeasures, Figure 1 pseudocode), and the XFetch pseudocode with its caption (Figure 3). Not the model, proofs or experiments. (Also row S6 in add-a-cache.) The host's robots address returned an error page, not a policy; the paper itself was served to a plain request. |
| W17 | Scaling Memcache at Facebook (NSDI '13) | Nishtala, Fugal, Grimm, Kwiatkowski, Lee, Li, McElroy, Paleczny, Peek, Saab, Stafford, Tung, Venkataramani | 2013 | https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | `partial read` | Re-read this session: section 2 (overview, look-aside read and write paths), 3.2.1 (leases, stale values), 3.2.2 (pools), 3.3 on Gutter, 4.3 (cold cluster warmup), 6.2 and 6.3 (slab allocator, transient item cache), the opening of section 7 (fan-out, sizes, latency). add-a-cache row S4 records a full read by an earlier researcher. |
| W18 | A large scale analysis of hundreds of in-memory cache clusters at Twitter (OSDI '20) | Juncheng Yang, Yao Yue, K. V. Rashmi | 2020 (Nov) | https://www.usenix.org/system/files/osdi20-yang.pdf | `partial read` | Abstract, section 1 with the five findings, 2.1 to 2.3, 3.2 (log overview), 4.1 (miss ratio), 4.3.2 (write ratio), 4.4 with 4.4.1 and 4.4.2 (TTL, working set), 4.5 (popularity), 4.6.1 (sizes). Section 6 (eviction comparison) and 7 only by keyword. Figure values not seen; only numbers stated in prose are cited. |
| W19 | Site Reliability Engineering, ch. 22 "Addressing Cascading Failures" | Mike Ulrich (chapter); Beyer, Jones, Petoff, Murphy (eds.) | 2016 | https://sre.google/sre-book/addressing-cascading-failures/ | `partial read` | The "Slow Startup and Cold Caching" section in full. Nothing else from the chapter this session. (Also row S7 in add-a-cache.) |
| W20 | Caches, Modes, and Unstable Systems | Marc Brooker | 2021 (27 Aug) | https://brooker.co.za/blog/2021/08/27/caches.html | `partial read` | From the top through "But aren't CPU caches good?". The closing section after that was not re-read. Two diagrams not seen. The host has no robots file (the address returns not-found). (Also row S2 in add-a-cache.) |
| W21 | Caching strategies for Memcached (ElastiCache user guide) | AWS | current docs | https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/Strategies.html | `full text read` | All prose: lazy loading, write-through, adding TTL. Pseudocode skimmed. (Also row S17 in add-a-cache.) |
| W22 | Oracle Coherence, Developing Applications, chapter "Caching Data Sources" | Oracle | product docs | Address as recorded in `research/add-a-cache/written-sources.md` row S18 (docs.oracle.com). Not repeated here because the path contains a four-part version number. | `partial read` | Read-Through, Write-Through, Write-Behind, Write-Behind Requirements, Refresh-Ahead (first three paragraphs). |
| W23 | Cloudflare docs: Default cache behavior | Cloudflare | page says last updated 22 Dec 2026 | https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ | `partial read` | The overview (when a resource is and is not cached), "Request collapsing", and the default file-extension list. |
| B1 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | `model memory` | Not opened. Supports no claim. |
| B2 | Computer Architecture: A Quantitative Approach | Hennessy, Patterson | various editions | (not fetched) | `model memory` | Not opened. Supports no claim. The usual textbook home of processor-cache hierarchy and average-access-time arithmetic. |
| B3 | Database Internals | Alex Petrov | 2019 | (not fetched) | `model memory` | Not opened. Supports no claim. |

**Note on W14 (needs an owner ruling).** The author's abstract page is on `pages.cs.wisc.edu`
(no robots file there: the address returns not-found). Its link to the paper points at the
department's main host, which answered the plain request with an empty reply and a bot challenge.
I did not retry that host. The same file is served, unchallenged, from the author's own directory
on `pages.cs.wisc.edu`, next to the abstract page, and that is the copy I read. I judge this to be
the author-hosted copy at its real home (the link on the page is a stale host name), not a route
around a refusal, but it is close enough to the rule that the owner should rule on it. If the
ruling goes against it, keep only what the abstract page itself supports: that the request
distribution at web proxies is "Zipf-like" with an exponent that varies by trace. The two figures
in 2.2 and section 3 tagged W14-paper would then be cut.

### Refused or failed

- **Ulrich Drepper, "What Every Programmer Should Know About Memory" (2007)**: the natural free
  source for processor caches. The author's host (`akkadia.org`) has a robots file that disallows
  everything, and the LWN copy sits on a host whose robots file disallows named AI clients. Neither
  was fetched. `could not access`. No claim rests on it.
- **Twitter OSDI '20 paper, author copy at Carnegie Mellon**: the `cs.cmu.edu` robots file
  disallows two named AI crawlers. Not fetched; not needed, since USENIX hosts the paper openly
  (W18).
- **Breslau paper via the department's main host**: bot challenge, as described above.
- **Linux kernel docs, multi-gen LRU admin page**: fetched, but the text I extracted was navigation
  only and I did not read the body. Not cited.

---

## 2. Findings

Grouped to match the building-block anatomy: what it is and why it works; how it works (where
caches sit, eviction, staleness, the ways a program uses a cache); what it costs; how it fails.
Numbers are collected again in section 3.

### 2.1 What a cache is

- A cache keeps a small share of the data in memory that is "faster and/or closer" to the program,
  for settings where all the data will not fit there (W13, section 1). `[verified: read in source]`
  **Check quote (W13):** "keeping a small percentage of the data items in a memory that is faster
  and/or closer to the application".
- The entries are copies. Redis states the consequence directly: because cache entries are copies
  of data stored durably elsewhere, it is usually safe to throw them out when memory runs short;
  they can be cached again later (W1). `[verified: read in source]`
  **Check quote (W1):** "cache entries are copies of persistently-stored data, it is usually safe
  to evict them when the cache runs out of memory".
- Facebook says the same of its own system: the cache is not the authority for the data and so may
  evict it (W17, section 2). `[verified: read in source]`
  **Check quote (W17):** "Memcache is not the authoritative source of the data and is therefore
  allowed to evict cached data."
- HTTP defines a cache as a local store of responses plus the subsystem that controls storing,
  retrieving and deleting them, used to cut response time and network use on later equivalent
  requests (W7, section 1). `[verified: read in source]`
- What gets cached is either the result of a fetch from storage or the result of a computation.
  Twitter's study lists three uses: caching for storage (the most common), caching for computation
  (growing), and transient data with no store behind it, such as rate limiters (W18, section 1 and
  2; also slides, see talks file). `[verified: read in source]`

### 2.2 Why it works at all: locality and skew

- TinyLFU's introduction gives the cleanest statement. Caching works because accesses show
  "locality": the probability distribution over items is highly skewed, so a small number of
  objects are much more likely to be asked for than the rest; and the distribution shifts over
  time, which the paper calls "time locality" (W13, section 1). `[verified: read in source]`
  **Check quote (W13):** "a small number of objects are much more likely to be accessed than other
  objects".
- Brooker names the same two assumptions: locality of access in time or space, or a key
  distribution that is not uniform. He adds that nothing enforces them, and they can change in ways
  monitoring does not show (W20). `[verified: read in source]`
  **Check quote (W20):** "These assumptions don't tend to be rigorous, or enforced in any way."
- Measured skew, web proxies, 1996 to 1998: across six proxy traces the request distribution is
  Zipf-like, with the relative probability of the i-th most popular page proportional to 1/i^α and
  α between 0.64 and 0.83 (W14-paper, section II). `[verified: read in source]`
- The same paper warns against the folk rule: the "10/90" rule seen in program execution does not
  hold for web requests at a proxy; it takes 25% to 40% of documents to draw 70% of accesses
  (W14-paper, section II). `[verified: read in source]`
  **Check quote (W14):** "it takes 25% to 40% of documents to draw 70% of web accesses".
- It also reports three properties earlier trace studies found, which it then explains from the
  Zipf-like model: hit ratio grows in a log-like way with cache size; hit ratio (infinite cache)
  grows in a log-like way with the number of clients and requests; and the chance a document is
  referenced again k requests after its last reference is roughly proportional to 1/k (W14-paper,
  section I). `[verified: read in source]` The practical reading for the page: each doubling of
  cache size buys a roughly constant step of hit ratio, not a proportional one. `[derived]` from
  "log-like"; the paper's footnote says the data cannot tell a logarithm from a small power.
- Measured skew, in-memory caches, 2020: Twitter's workloads mostly follow a Zipfian popularity
  distribution; 80% of workloads fit with R² above 0.8 and more than 50% above 0.9; most α values
  lie between 1 and 2.5 (W18, section 4.5). `[verified: read in source]`
  **Check quote (W18):** "most of the α values are in the range from 1 to 2.5, indicating the
  workloads are highly skewed".
- A single key can be a large share of one server's traffic: Facebook notes one key can account for
  20% of a server's requests (W17, section 3.3). `[verified: read in source]`
- Redis's own guidance leans on the same idea, loosely: it calls a small hot subset "a very common
  case according to the Pareto principle" (W1). `[verified: read in source]` This is a rule of
  thumb in documentation, not a measurement.
- When the assumption fails, the cache does no good: if every request needs a unique result, hit
  rate is negligible (W15). `[verified: read in source]`

### 2.3 Hit ratio and what it does to response time

- Definition: hits divided by total accesses (W13, section 1). Redis exposes the two counters
  `keyspace_hits` and `keyspace_misses` and gives the formula hits / (hits + misses) (W1).
  `[verified: read in source]`
- Redis's worked expectation: if a hot subset that fits in the cache should take about 75% of
  accesses, expect a hit percentage around 75%; if it is lower, look at `evicted_keys`, then at
  `expired_keys` (W1). `[verified: read in source]` Useful for the page as the diagnostic order:
  low hit ratio is either wrong eviction or expiry that is too short.
- A miss costs more than no cache at all. With read-first-then-fill, a miss is three trips: ask the
  cache, query the database, write the cache (W21). `[verified: read in source]`
  **Check quote (W21):** "Each cache miss results in three trips".
- The arithmetic the page needs is in 3.2, labelled derived. No source read this session states
  the average-time formula in so many words; it follows from the definition.
- Hit ratio decides the load on the store behind, not only the latency. Twitter: it is the highest
  miss ratio and request rate that set what the backend must be provisioned for, so a cache with a
  low but unstable miss ratio is worth less than one slightly higher and stable (W18, section 4.1).
  `[verified: read in source]`
  **Check quote (W18):** "extremely low miss ratios tend to be less robust, which means the
  corresponding backends have to be provisioned with more margins".

### 2.4 Where caches sit (outline)

- **Processor.** No first-party processor-cache source could be opened (see "Refused or failed").
  What the opened sources do support: the kernel docs describe the TLB as a cache of address
  translations kept by the CPU because translation needs several memory accesses, which are slow
  relative to CPU speed (W5). TinyLFU's footnote says exact LRU is too slow for hardware caches,
  which use approximations (W13). Brooker mentions "a hierarchy of cache sizes (like a CPU)" (W20).
  `[verified: read in source]` for those three statements only. Level names (L1, L2, L3), sizes and
  access times are `[unverified: memory]` and must not appear as sourced numbers.
- **Operating system page cache.** When a file is read, the data goes into the page cache so later
  reads avoid the disk. Writes also land in the page cache first, are marked dirty, and reach the
  device later; the kernel syncs a dirty page before reusing it (W5). Normal reads, writes and
  mmaps go through the page cache unless bypassed, for example with O_DIRECT (W6). Page cache pages
  are "reclaimable": under memory pressure the kernel frees them, in the background first (kswapd
  at the low watermark) and then by stalling the allocating task (direct reclaim at the min
  watermark) (W5). `[verified: read in source]`
  **Check quote (W5):** "Whenever a file is read, the data is put into the page cache to avoid
  expensive disk access on the subsequent reads."
  Note for the writer: the page cache is itself a write-behind cache (write to memory, store
  later). `[derived]` from the W5 description; a clean bridge to 2.7.
- **Inside the program.** An in-process hash table managed by application code or built into a
  client. Quick to add, no extra fleet. Its costs: each server has its own copy, so answers differ
  from server to server; load on the store grows with the number of servers; and each new server
  starts empty (W15). Caffeine is an example library; it bounds size by entry count or by a weight
  function and expires by time since write or since access (W12). `[verified: read in source]`
- **A shared cache server.** A separate fleet (Memcached, Redis) holding one copy all servers use;
  survives application deployments; adds a fleet to run and a failure mode when it is unavailable
  (W15). Facebook measured the cost of the hop: median round trip to memcache 333 microseconds from
  a production web server, 2013 (W17, section 7). `[verified: read in source]`
- **The browser.** HTTP calls this a private cache: tied to one client, so it may hold personalised
  responses (W7 section 1, W8). `[verified: read in source]`
- **Proxies and content delivery networks.** HTTP calls these shared caches: they store responses
  for reuse by more than one user (W7). MDN splits shared caches into proxy caches (not run by the
  service) and managed caches (reverse proxies, CDNs, service workers), which the service owner
  deploys and can purge by API or dashboard, something the HTTP caching standard itself gives no
  way to do (W8). With HTTPS widespread, proxy caches in the path mostly cannot see responses (W8).
  Cloudflare's defaults as one concrete CDN: it honours the origin's cache headers, does not cache
  responses marked private, no-store, no-cache or max-age=0, or carrying Set-Cookie, or for methods
  other than GET, and by default caches by file extension and not HTML or JSON (W23).
  `[verified: read in source]`
- The layers stack, and each one filters the traffic the next one sees. Brooker: load that misses a
  cache is less cacheable than the load that hit it (W20). Twitter notes layering changes the
  popularity distribution seen further in (W18, section 2.1). `[verified: read in source]`
  **Check quote (W20):** "the load that misses the cache is less cacheable than the load that hits
  the cache".

### 2.5 What to throw out when full

- **Least recently used (LRU).** Evict the item whose last access is oldest. It adapts on its own
  to shifts in what is popular and to bursts, and is cheap next to LFU, but on many workloads needs
  a much larger cache than LFU for the same hit ratio (W13, section 1). It does badly on full scans
  (W11). The textbook build is a doubly linked list: insert at the head, move to the head on
  access, evict from the tail; memcached up to the 1.4 series did exactly this (W2).
  `[verified: read in source]`
- **Least frequently used (LFU).** Keep the items with the highest access counts. With a popularity
  distribution that does not change, LFU gives the highest hit ratio (W13, section 1). Its two
  problems: the bookkeeping is large, and popularity changes, so an item that was hot last week
  holds its place on old counts (W13). Counting only items now in the cache ("In-Memory" or
  "In-Cache" LFU) is cheaper and reacts slowly; counting everything ever seen ("Perfect" LFU) is
  impractical (W13 section 2.1; W14-paper section IV). `[verified: read in source]`
  **Check quote (W13):** "LRU requires much larger caches than LFU in order to obtain the same
  hit-ratio."
- **Why real systems approximate.** Three reasons, each from a system's own documents:
  - *Memory.* Redis does not keep a true LRU order because it costs more memory. It samples a few
    keys at random and evicts the one idle longest; since version 3.0 it also keeps a pool of good
    candidates. The sample count is `maxmemory-samples`; the doc's example sets 5 and says 10 comes
    very close to true LRU at some extra CPU cost (W1). `[verified: read in source]`
    **Check quote (W1):** "The reason Redis does not use a true LRU implementation is because it
    costs more memory."
    Caution: the page shows `maxmemory-samples 5` as an example. It does not use the word
    "default" for 5. Do not write "the default is 5" on this source alone.
  - *Lock contention.* Moving an item to the head of a shared list on every read needs a lock.
    Memcached's original LRU bumped an item at most once every 60 seconds to limit this, and still
    found scaling past 8 worker threads hard. Its 1.5.0 design (2018) splits the list into HOT,
    WARM and COLD segments (plus an optional TEMP), never bumps on a direct fetch, and moves items
    between segments in a background thread; evictions come from the tail of COLD (W2).
    `[verified: read in source]`
    **Check quote (W2):** "With the original LRU, scaling beyond 8 worker threads was difficult."
  - *Speed at the lowest layers.* Exact LRU is considered too slow for hardware caches and for the
    operating system's page cache, which use approximations (W13, footnote 1). Caffeine's wiki
    mentions Clock-based policies as the family that trades worst-case time for being easier to
    run concurrently (W11). `[verified: read in source]`
- **Approximate LFU.** Redis (since 4.0) estimates frequency with a probabilistic "Morris" counter
  of a few bits per object, range 0 to 255, plus a decay period so that old popularity fades; by
  default the counter saturates at around one million requests and decays every one minute, and
  candidates are found by the same sampling as LRU (W1). `[verified: read in source]`
- **Admission by frequency (TinyLFU).** A different lever: when the cache is full and a new item
  arrives, the eviction policy names a victim, and an admission policy decides whether the newcomer
  is worth more than the victim, judged by recent access frequency. Frequency is kept in a compact
  sketch (a counting Bloom filter or count-min sketch): hash the key several ways, increment those
  counters, and read the minimum as the estimate. To forget old popularity, every time the number
  of recorded accesses reaches the sample size W, all counters are halved (the "reset") (W13,
  sections 3.1 to 3.3). `[verified: read in source]`
  **Check quote (W13):** "TinyLFU decides if replacing the cache victim with the new item is
  expected to increase the hit-ratio."
- **W-TinyLFU, as shipped in Caffeine.** Pure TinyLFU does badly when a new item arrives in a
  sparse burst and never builds enough count to get in. The fix is a small LRU "window" that admits
  everything, in front of a large main area (a segmented LRU) guarded by TinyLFU. In Caffeine 2.0
  the window was 1% of the cache and the main area 99%, with the main area split 80% hot and 20%
  probation; overhead 8 bytes per entry (W13, section 4). The wiki, later, says the window size is
  now tuned adaptively by hill climbing, uses a 4-bit count-min sketch, and keeps no evicted keys,
  unlike ARC and LIRS, which need the cache doubled or tripled in bookkeeping to remember evicted
  keys (W11). `[verified: read in source]`
- **Memory is cut into classes before eviction even starts.** Memcached assigns 1 MB pages to slab
  classes by item size; each class has its own LRU. An item is evicted when its class has no free
  chunk and no free page can be assigned, even if another class holds colder data. The docs put it
  as: memcached "is actually many smaller individual caches" (W3; W17 section 6.2).
  `[verified: read in source]`
- **Simple policies do well more often than expected.** Twitter's simulations over production
  traces: at reasonable cache sizes FIFO often matches LRU; LRU shows an advantage mainly when the
  cache is severely limited (W18, finding 5). TinyLFU makes a related claim: with frequency-based
  admission in front, the choice of eviction policy matters much less (W13, contributions).
  `[verified: read in source]` for the statements; the supporting charts were not seen.

### 2.6 How an entry goes stale, and the ways to bound that

- The cause: a cached entry is a copy taken at one moment. When the store changes and nothing
  tells the cache, the copy is wrong. AWS: cached data "necessarily grows inconsistent with the
  source over time" (W15); lazy loading alone never updates the cache when the database changes
  (W21). `[verified: read in source]`
- **Expiry time (TTL).** A number of seconds set when the entry is written; after it, a read is
  treated as a miss and the entry is refetched. It does not make data correct, it caps how old a
  wrong answer can be (W21). `[verified: read in source]`
  **Check quote (W21):** "This approach doesn't guarantee that a value isn't stale."
  HTTP's version: a response is fresh while its age is below its freshness lifetime, taken from
  `s-maxage` (shared caches), else `max-age`, else `Expires` minus `Date`; with none of these a
  cache may guess from `Last-Modified`, and the RFC mentions 10% of the time since last
  modification as a typical setting (W7, section 4.2). `[verified: read in source]`
  **Check quote (W7):** "response_is_fresh = (freshness_lifetime > current_age)".
- **Expiry does not free memory by itself.** In memcached before 1.5.0 an expired item stayed in
  memory until something touched it or it reached the tail; from 1.5.0 a background crawler walks
  the lists and reclaims expired items (W2, W3). Facebook saw short-lived keys wasting memory the
  same way and built a per-second expiry buffer (W17, section 6.3). Twitter's study concludes that
  removing expired objects matters more than eviction for its workloads, because short TTLs bound
  the set of live objects (W18, finding 2 and section 4.4.2). `[verified: read in source]`
  Memcached's clock ticks once a second, so an expiry can be a second early or late (W3).
- **Checking with the origin (validation).** HTTP's second tool. A stale response is not thrown
  away: the cache sends a conditional request carrying the stored `ETag` (in `If-None-Match`) or
  `Last-Modified` date (in `If-Modified-Since`); the origin answers 304 Not Modified, and the
  stored copy is reused and refreshed, or sends a full new response (W7, section 4.3; W8).
  `no-cache` means store it but validate before every reuse; `no-store` means do not store it at
  all (W7 section 5.2.2; W8). `[verified: read in source]`
  **Check quote (W8):** "The no-cache directive does not prevent the storing of responses but
  instead prevents the reuse of responses without revalidation."
- **Serving stale on purpose.** `stale-while-revalidate=N` lets a cache keep serving a response for
  up to N seconds past its lifetime while it revalidates in the background, so no request waits on
  the refresh (W10 section 3; W9). RFC 5861's example: `max-age=600, stale-while-revalidate=30`
  (W10). Without such permission a cache must not serve stale unless disconnected (W7, section
  4.2.4). `[verified: read in source]`
- **Deleting on write (invalidation).** After the store is updated, the writer deletes the cached
  entry; the next read misses and refills. Facebook deletes and does not overwrite, "because
  deletes are idempotent" (W17, section 2). HTTP has the same rule built in: a cache must
  invalidate the target address when it sees a successful response to an unsafe method such as PUT,
  POST or DELETE, but only caches the request passes through learn of it (W7, section 4.4).
  `[verified: read in source]`
  **Check quote (W7):** "a state-changing request would only invalidate responses in the caches it
  travels through".
- **Delete-on-write still has a race.** A reader that missed before the write can put the old value
  back after the delete (a "stale set"). Facebook's fix is the lease: on a miss the cache server
  hands the client a 64-bit token tied to the key; a later delete invalidates the token; the set is
  refused if the token is no longer valid (W17, section 3.2.1). `[verified: read in source]`
- **Writing through.** Update the cache as part of every write to the store, so the cached copy is
  current (W21). `[verified: read in source]` See 2.7 for its costs.
- **Changing the key.** For content that never changes under a given name, put a version or content
  hash in the address and cache it for a very long time; a new version gets a new address, so there
  is nothing to invalidate (MDN's "cache busting", W8). `[verified: read in source]`
- **You cannot recall what you handed out.** Once an intermediate cache holds a response with a
  long `max-age`, the origin has no standard way to delete it (W8). `[verified: read in source]`
  **Check quote (W8):** "there is nothing the server can do once the response is stored".

### 2.7 The ways a program uses a cache (mechanisms only)

Names vary by source. The mechanism is what matters; the decision between them belongs to the
published decision page.

- **Read it first, fill on a miss** (lazy loading, look-aside, cache-aside, "demand-filled
  look-aside"). The application asks the cache; on a hit it returns; on a miss it queries the
  store, writes the result to the cache and returns (W21; W17 section 2 and Figure 1 caption).
  Only requested data is cached, and a lost cache node is not fatal, only slower (W21). AWS calls
  this arrangement a side cache: application code touches the cache before and after the call to
  the data source (W15). `[verified: read in source]`
- **Read-through** (an inline cache). Same sequence, but the cache does the loading: the
  application asks the cache for key X; if absent the cache calls its loader, stores the result and
  returns it (W22). HTTP caching is the everyday example (W15). The price of the tidy interface: if
  the caching layer is down, to the caller the dependency is down (W15).
  `[verified: read in source]`
- **Write-through.** A write goes to the cache and the store together, and does not return until
  the store has it. Coherence: the `put` does not complete until the data is stored in the data
  source, and so write-through does nothing for write speed (W22). AWS frames it as every write
  being two trips, and lists the costs: a new or replaced node is missing data until that data is
  next written, and the cache fills with data nobody reads ("cache churn"), which is why it is
  paired with lazy loading and a TTL (W21). `[verified: read in source]`
  **Check quote (W22):** "the put does not return) until Coherence has gone through the cache
  store and successfully stored the data".
- **Write-behind** (write-back). The write lands in the cache and returns; the cache queues it and
  writes to the store later, after a configured delay. Several changes to one entry inside the
  delay collapse into one store write, and several entries can go in one batch. The cost is stated
  plainly by Oracle: until the queue is flushed the cache is the system of record, the store's
  update must never fail or rollbacks must be handled, and updates may be reordered (W22).
  `[verified: read in source]`
  **Check quote (W22):** "write-behind effectively makes the cache the system-of-record (until the
  write-behind queue has been written to disk)".
  The Linux page cache works this way for file writes (W5). `[derived]` comparison.
- **Refresh ahead.** Reload an entry in the background when it is read close to its expiry, so
  frequently read keys never produce a blocking miss. Coherence example: 60-second expiry, factor
  0.5, a read between 30 and 60 seconds returns the current value and schedules a reload (W22).
  Same idea as HTTP's stale-while-revalidate (W10) and as XFetch's early expiry (W16).
  `[verified: read in source]` for each; the equivalence is `[derived]`.

### 2.8 What it costs

- Memory spent on bookkeeping, not data. Twitter: 49 bytes of metadata per object in Twemcache,
  against a median mean-value size around 230 bytes and 25% of workloads under 100 bytes (W18,
  sections 2.3 and 4.6.1). Caffeine's policy: 8 bytes per entry for the frequency sketch (W11,
  W13). Redis: setting an expiry on a key costs memory (W1). `[verified: read in source]`
- A second copy that can disagree with the first (2.6), and code to keep them in step.
- A slower miss than having no cache (W21, three trips).
- A second mode of operation. With a cache the system behaves one way for cached keys and another
  for uncached; a shift in the mix is where trouble starts (W15, "modal behavior"; W20).
  `[verified: read in source]`
  **Check quote (W15):** "The cache has been inadvertently elevated from a helpful addition to the
  service to a necessary and critical part of its ability to operate."

### 2.9 How caches fail

- **Cold cache after a restart or a new node.** An empty cache turns every request into a miss.
  Google: in steady state only a few requests miss, "but when the cache is completely empty, 100%
  of requests are costly"; causes listed are a new cluster, a cluster returning from maintenance,
  and restarts (W19). In-process caches are cold after every deployment (W15). Facebook: a cluster
  brought online or back from maintenance has very poor hit rates; its "Cold Cluster Warmup" lets
  the cold cluster fill from a warm cluster's cache and not from the database, bringing a cluster
  to full capacity "in a few hours instead of a few days" (W17, section 4.3). Google's defence:
  add load slowly so the small early traffic warms the cache (W19). `[verified: read in source]`
- **Many requests missing at once for one key** (stampede, dog-pile, thundering herd). When a
  popular entry expires or is deleted, every request that arrives before the first refill finishes
  sees a miss and recomputes the same thing. The count grows with both request rate and the time
  to recompute: 10 requests a second and a 3-second recompute means 30 recomputations (W16, section
  1). The extra load slows each recompute, which pulls in more requests (W16).
  `[verified: read in source]`
  **Check quote (W16):** "if the cache item is accessed 10 times per second, and the recomputation
  of the item takes 3 seconds, then 30 requests will recompute the item".
  Mechanisms that bound it, each as its source describes it:
  - *One refill at a time, decided by the cache server.* Facebook's lease, second use: the server
    hands out a refill token for a key at most once every 10 seconds; other clients are told to
    wait briefly and retry, by which time the value is usually back, or may take a slightly stale
    value. Measured on a set of stampede-prone keys over one week: peak database query rate 17K/s
    without leases, 1.3K/s with (W17, section 3.2.1). `[verified: read in source]`
  - *One refill at a time, decided by the client or proxy* (request coalescing, request collapse,
    a cache lock). AWS: only one pending request per uncached resource (W15). MDN: a shared cache
    forwards a single request and reuses the result for all waiting clients (W8). Cloudflare does
    this per data centre with a cache lock (W23). `[verified: read in source]`
  - *Refresh before expiry, at random.* XFetch: each read recomputes early if
    `now − Δ·β·log(rand()) ≥ expiry`, where Δ is how long the last recompute took and β defaults to
    1. Slow-to-compute entries are refreshed earlier; requests do not coordinate (W16, Figure 3).
    `[verified: read in source]` The formula was read from extracted text; the fact checker should
    confirm the symbols against the PDF.
  - *Scatter the expiry times.* Some Twitter clients deliberately spread TTLs over a range so
    objects do not expire together; the paper names this "TTL jitter" (W18, section 4.4.1; the
    sentence runs across a page break and was confirmed on both sides of it).
    `[verified: read in source]`
    **Check quote (W18):** "This technique is called TTL jitter."
  - *Lock, with its own costs.* XFetch's survey: a lock per key needs an extra write, a lifetime
    for the lock, and leaves the other requests with nothing to return unless a stale copy is kept
    (W16, section 1). `[verified: read in source]`
- **The cache hides that the store can no longer carry the load.** Over time the store behind a
  good cache is sized for the trickle of misses, not the full traffic. AWS tells it as a story:
  latency falls, the database is scaled down, "no one can remember life before the cache", and then
  a cold or unavailable cache sends a surge the dependency cannot take (W15). Google's terms: a
  latency cache is one the service could run without; a capacity cache is one it could not, and a
  cache added for speed can quietly become the second kind (W19). Brooker explains why it does not
  heal: with the cache empty the store is overloaded, overloaded stores answer slowly or not at
  all, so the cache cannot refill, and the system sits in a second stable state (W20).
  `[verified: read in source]`
  **Check quote (W19):** "Sometimes caches are added to a service to improve performance, but
  actually wind up being hard dependencies."
  **Check quote (W20):** "The other is a sad loop, where the cache is empty, and stays empty".
  Load tests tend not to find this, because steady heavy load keeps a cache warm (W20).
  Incidents that show it are in `talks-and-incidents.md`.
- **Falling back to the store when the cache is down** turns a cache outage into a store overload.
  AWS prefers a second, in-process cache to fall back to, or a cap on the rate sent to the store
  (W15). Facebook's Gutter pool, about 1% of the memcached servers in a cluster, takes over for
  failed servers so that their misses do not all reach the database (W17, section 3.3).
  `[verified: read in source]`
- **Errors that are not cached get retried forever.** If a failing lookup leaves nothing in the
  cache, every request repeats it; AWS caches the error for a short time (a negative cache) (W15).
  `[verified: read in source]`
- **Low hit ratio from the wrong things sharing one cache.** Items that churn fast push out items
  that are still wanted; Facebook separates them into pools (W17, section 3.2.2).
  `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

| # | Number | What it measures | Source, date | Conditions |
|---|--------|------------------|--------------|------------|
| N1 | α from 0.64 to 0.83 | Exponent of the Zipf-like request distribution | W14-paper, published 1999 | Six web proxy traces from 1996 to 1998 (DEC, UC Berkeley, Pisa, Questnet, NLANR, FuNet), each 1.8 to 4.8 million requests |
| N2 | 25% to 40% of documents draw 70% of accesses | Concentration of requests | W14-paper, 1999 | Same six proxy traces. The paper says the 10/90 rule does not apply to them |
| N3 | α mostly from 1 to 2.5 | Zipf parameter of key popularity | W18, 2020 | Twitter Twemcache clusters; 54 largest clusters analysed of 153; week-long traces |
| N4 | 80% of workloads R² > 0.8; more than 50% R² > 0.9 | Goodness of Zipf fit | W18, 2020 | Same |
| N5 | 8 of the top 10 clusters under 5% miss ratio; 6 of them close to or under 1%; one write-heavy cluster around 70% | Production miss ratio, mean over a week | W18, 2020 | Top ten Twemcache clusters by request rate |
| N6 | Max/min miss ratio over a week under 1.5 for most caches | Stability of miss ratio | W18, 2020 | Same study |
| N7 | More than 25% of workloads have mean TTL under 20 minutes; fewer than 25% over 2 days; 66% have mean TTL of 12 hours or less | TTL in use | W18, 2020 | Twemcache clusters |
| N8 | Only 20% of workloads use a single TTL; over 30% use more than ten | TTL variety | W18, 2020 | Same |
| N9 | Mean key size under 50 bytes for about 85% of clusters; mean value size median about 230 bytes, 25% of workloads under 100 bytes | Object sizes | W18, 2020 | Same |
| N10 | 49 bytes | Per-object metadata in Twemcache | W18, 2020 | Twitter's memcached fork |
| N11 | More than 35% of clusters write-heavy (over 30% writes); average get ratio close to 90% | Read and write mix | W18, 2020 | 153 clusters |
| N12 | About 700 billion requests, 80 TB raw, 306 instances of 153 clusters | Size of the study | W18, 2020 | Clusters above 1000 requests a second per instance |
| N13 | 17K/s without leases, 1.3K/s with | Peak database query rate from cache misses | W17, 2013 | A set of keys prone to thundering herds, one week, Facebook production |
| N14 | A lease token at most once every 10 seconds per key | Lease rate limit | W17, 2013 | Facebook default |
| N15 | Median 333 µs, p75 475 µs, p95 1.135 ms | Round-trip time to fetch from memcache at a web server, incl. routing, network, deserialising | W17, 2013 | Over 7 days, production. From an idle web server: median 178 µs |
| N16 | Median 135 bytes, mean 954 bytes | Size of values fetched | W17, 2013 | Facebook memcache |
| N17 | One key can account for 20% of a server's requests | Hot key | W17, 2013 | Stated as an example, not a measured distribution |
| N18 | Gutter is about 1% of memcached servers in a cluster; cuts client-visible failures by 99%; gutter hit rate over 35% in under 4 minutes after a server fails | Spare-pool behaviour | W17, 2013 | Facebook production |
| N19 | Cold cluster to full capacity in "a few hours instead of a few days" | Warm-up time with and without filling from a warm cluster | W17, 2013 | Facebook; no finer figure given |
| N20 | Memory share of one key family fell from 6% to 0.3% | Effect of proactively expiring short-lived keys | W17, 2013 | One heavily used key family; hit rate unaffected |
| N21 | 10 requests/s × 3 s recompute = 30 recomputations | Size of a stampede | W16, 2015 | The paper's illustrative example, not a measurement |
| N22 | Sample of 5 in the example; 10 "very close" to true LRU | Redis eviction sample size | W1, read 2026-12-24 | Redis 3.0 and later per the doc's prose; the comparison chart was not seen |
| N23 | LFU counter range 0 to 255; saturates around one million requests; decays every one minute; `lfu-log-factor 10`, `lfu-decay-time 1` | Redis approximate LFU defaults | W1 | Redis 4.0 and later |
| N24 | Item bumped at most once every 60 seconds; scaling beyond 8 worker threads was difficult | Memcached's original LRU | W2, 2018 | Versions up to the 1.4 series |
| N25 | Window 1%, main 99%; main split 80% hot, 20% probation; 8 bytes per entry | W-TinyLFU layout and overhead | W13, 2015 | Caffeine 2.0. The wiki (W11, 2019) says the window is now sized adaptively |
| N26 | 10% of the time since Last-Modified | Typical heuristic freshness fraction | W7, 2022 | "A typical setting of this fraction might be 10%": guidance, not a rule |
| N27 | 1 MB pages; slab class 1 chunk 80 bytes | Memcached memory layout | W3 | Current docs' example output |
| N28 | About 75% | Hit percentage to expect if a hot subset draws 75% of accesses | W1 | Redis docs' worked example, not a measurement |

### 3.2 Derived arithmetic (no source; label as derived on the page)

Let `h` be the hit ratio, `t_hit` the time to answer from the cache, `t_miss` the time to answer
on a miss (cache lookup, then the store, then the write back).

- Average response time = `h × t_hit + (1 − h) × t_miss`. `[derived]`
- Illustration with round numbers chosen for the arithmetic, not measured: `t_hit` 1 ms, `t_miss`
  51 ms (1 ms wasted lookup plus a 50 ms query).
  - h = 0.50: 0.5 × 1 + 0.5 × 51 = 26 ms.
  - h = 0.90: 0.9 × 1 + 0.1 × 51 = 6 ms.
  - h = 0.99: 0.99 × 1 + 0.01 × 51 = 1.5 ms.
  - h = 0: 51 ms, worse than the 50 ms with no cache at all.
  `[derived]`
- The average hides the misses: at h = 0.99 one request in a hundred still takes 51 ms, so the
  slowest percentiles do not move until the hit ratio passes the percentile in question.
  `[derived]`
- Load on the store = request rate × (1 − h). Going from h = 0.99 to h = 0.98 looks like one point
  and doubles the store's load. From 0.99 to 0.90 is ten times. `[derived]`
- With the Twitter incident figures in the talks file (hit rate 99.8% falling to 84%): misses go
  from 0.2% to 16% of requests, an 80-fold rise in load on the store. `[derived]` from sourced
  inputs.
- Facebook's lease figures: 17K/s to 1.3K/s is roughly a 13-fold cut in peak query rate (17 ÷ 1.3
  ≈ 13.1). `[derived]`
- RFC 5861's example: `max-age=600, stale-while-revalidate=30` means a client can be served a copy
  up to 630 seconds old. `[derived]` from W10's own description.

---

## 4. Disagreements and open questions

- **How skewed is "skewed"?** Web proxy traces from the 1990s give α below 1 and reject the 10/90
  rule (W14). Twitter's in-memory caches in 2020 give α mostly above 1, far more skewed (W18).
  Redis's docs wave at the Pareto principle (W1). These are different layers and different decades,
  not a contradiction: a page should say skew is measured and varies, give both, and not quote
  "80/20" as fact.
- **LRU or LFU, or does it matter?** TinyLFU: LRU needs much larger caches than LFU on many
  workloads (W13). Twitter: FIFO often matches LRU at reasonable sizes (W18). Redis: LRU is a good
  default (W1). Caffeine: LRU is poor on scans and W-TinyLFU beats it across traces (W11, charts
  not seen). The honest summary is that the answer depends on workload and cache size, and that
  the systems' authors disagree on how much policy matters once the cache is large.
- **Expiry or eviction: which matters more?** Twitter argues expiry, for its short-TTL workloads
  (W18). Most teaching material centres eviction. Both are in the sources; neither is general.
- **Is 5 Redis's default sample size?** The docs page shows 5 in an example and does not say
  "default" (W1). `[unverified: memory]` says the shipped default is 5. Check the `redis.conf` in
  the source distribution before stating it.
- **Names.** "Read-through" means the cache loads on a miss (W22), but AWS groups
  "read-through/write-through" as "inline" and calls application-managed caches "side caches"
  (W15); AWS's ElastiCache guide calls the application-managed read path "lazy loading" (W21);
  Facebook says "demand-filled look-aside" (W17). The page should pick one name per mechanism and
  give the others once.
- **"Thundering herd" means two things.** Facebook uses it for a key under heavy read and write,
  where writes keep invalidating it (W17). AWS and XFetch use it, or "stampede", for many requests
  missing the same key at once, typically after expiry or a cold start (W15, W16). Same shape,
  different trigger.
- **Write-through and speed.** AWS presents write-through as costing two trips per write (W21);
  Oracle says it does not improve write performance at all (W22). Consistent, but note neither
  says it slows reads.
- **Could not verify this session:** any processor-cache figure; the current Linux page-cache
  eviction algorithm (the admin page for the multi-gen LRU was not read); the Redis comparison
  chart; every hit-rate chart in W11, W13 and W18.

## 5. Further reading picks

1. **Nishtala et al., "Scaling Memcache at Facebook" (W17).** 14 pages. The one paper that walks
   from a single look-aside cache to leases, cold clusters and spare pools, with measurements.
2. **Dormando, "Replacing the cache replacement algorithm in memcached" (W2).** About 2,100 words.
   Shows why a textbook LRU list had to change in a real server, in plain language.
3. **Redis docs, "Key eviction" (W1).** About 2,500 words. Sampling-based LRU and counter-based LFU
   explained by the people who run them, with the knobs.
4. **MDN, "HTTP caching" (W8).** Long guide; the first third is enough. Freshness, validation and
   the browser, proxy and CDN layers in one place.
5. **Yang, Yue, Rashmi, "A large scale analysis of hundreds of in-memory cache clusters at Twitter"
   (W18).** 18 pages. Measured miss ratios, TTLs, sizes and skew from production.
6. **Einziger, Friedman, Manes, "TinyLFU" (W13).** Sections 1, 3 and 4 only, about 8 pages.
   Admission by frequency, and the clearest two paragraphs on LRU against LFU.

## Could not source

- **Processor caches from a first-party or author-hosted source.** Drepper's paper is refused by
  robots at both hosts tried. No vendor document was opened. Level names, sizes and access times
  are `model memory` only; the page may describe the idea (W5 on the TLB, W13's footnote, W20's
  aside) but must not print numbers for it.
- **The average-response-time formula stated in a source.** Derived here (3.2). The usual home is
  a paid textbook (B2), `model memory`.
- **A sourced statement of the Linux page cache's eviction algorithm.** W5 covers what the page
  cache is and when reclaim runs, not which pages it picks.
- **Redis's default `maxmemory-samples` as a stated default.** See section 4.
- **Hit-ratio comparisons between eviction policies as numbers.** They exist only in charts (W11,
  W13, W18) that were not seen.
- **A measured hit ratio for a browser or CDN cache.** None in the sources read. W18 says only that
  in-memory caches usually have lower miss ratios than CDN caches, citing another paper not opened.
- **The full Breslau paper via the publisher.** IEEE's copy is paid and was not tried. The author
  copy was read, subject to the ruling requested in the note on W14.
- **Paid books (B1, B2, B3).** Not opened; `model memory`; support nothing.
