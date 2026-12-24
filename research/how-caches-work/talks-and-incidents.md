# Research notes: "How caches work" (talks, videos and incidents)

Step 16 of the path, a building block page (slug `how-caches-work`). Companion to
`written-sources.md`, which holds the papers and documentation. Date of access for every URL:
2026-12-24.

## How to read this file (honesty notes)

- **Nothing here was watched or listened to.** An agent cannot watch video. The strongest level a
  talk reaches below is a transcript or slides read as text.
- **How things were read.** Every page, transcript and slide deck below was downloaded with a
  plain `curl` request and read as raw text (converted with `w3m` or `pdftotext`). No row rests on
  a summarising tool's digest. One web search was run for incident leads; its result summaries are
  leads only and support nothing.
- **Slides lose their pictures.** Diagrams and charts did not survive extraction. A number that
  lives only in a chart was not read and is not cited.
- **Robots files** were read for every host before fetching. None of the hosts used here refuses
  AI clients. One personal site is used (danluu.com): its robots file contains only a sitemap
  line.
- **Reuse.** `research/add-a-cache/talks-and-incidents.md` already covers these talks and incidents
  for the question "should you add a cache". Each one reused here was opened again this session,
  and the row says what was re-read. Only what bears on mechanism and failure is noted.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written file.
Lines beginning **Check quote** are short verbatim extracts for the fact checker, not for the
page.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length | Access level | How it was read |
|----|-------|------------------|--------------------|------|-----|--------|--------------|-----------------|
| T1 | A large scale analysis of hundreds of in-memory cache clusters at Twitter (conference talk) | Juncheng Yang (with Yao Yue, K. V. Rashmi) | USENIX OSDI '20 | 2020 (4 to 6 Nov) | https://www.usenix.org/conference/osdi20/presentation/yang ; slides linked from that page as `osdi20_slides_yang.pdf` | not stated on the page | `slides read` | Raw text of all 16 slides. Charts lost. The presentation page's abstract also read. Video not accessed. |
| T2 | Scaling Memcache at Facebook (conference talk) | Rajesh Nishtala, 12 co-authors | USENIX NSDI '13 | 2013 | https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala ; slides linked from that page as `nishtala_nsdi13_slides.pdf` | not stated | `slides read` | Raw text of the whole deck. Diagrams lost; arrows and step numbers came through as loose words. Video not accessed. |
| T3 | Ubiquitous Caching: a Journey of Building Efficient Distributed and In-Process Caches at Twitter | Juncheng Yang | QCon (InfoQ) | recorded 2023 per add-a-cache notes; the year was not re-confirmed on the page this session | https://www.infoq.com/presentations/trends-caches | 51:48 (stated on the page) | `partial read` | Official InfoQ transcript, raw text, from the start through the first staging experiment of the in-process cache section. Not read: the second staging experiment, the conclusion, questions and answers. Would be `transcript read` if the tail were read. Video not accessed. |
| I1 | More Details on Today's Outage | Robert Johnson | Facebook Engineering | 2010 (23 Sep) | https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/ | about 400 words of body | `full text read` | Whole post, raw text. |
| I2 | Slack's Incident on 2-22-22 | Laura Nolan, with Glen D. Sanford, Jamie Scheinblum, Chris Sullivan | Slack Engineering | 2022 (26 Apr; updated 27 Apr) | https://slack.engineering/slacks-incident-on-2-22-22/ | about 2,900 words | `partial read` | Raw text from the start through "Scatter queries and datastore load" (conditions, throttling, trigger, cache control plane, the query). Not read this session: the later recovery and lessons sections. |
| I3 | A decade of major cache incidents at Twitter | Dan Luu, co-authored with Yao Yue | danluu.com (authors worked on the systems; drawn from Twitter's incident tracker) | no date on the page; covers 2012 to 2022 | https://danluu.com/cache-incidents/ | about 7,500 words | `partial read` | Raw text of the introduction, the quoted "war stories" passage, the 2013 power-loss incident paragraph, and the 2016-07 incident in full. The other incidents were not re-read this session. |
| R1 | Caching challenges and strategies | Jas Chhabra | Amazon Builders' Library | 2019 (5 Dec) | https://aws.amazon.com/builders-library/caching-challenges-and-strategies/ | article | `full text read` | Same reading as row W15 of the written file. Listed here because it is the written companion to AWS's caching talks. |

### Fetches that failed

- `https://www.honeycomb.io/blog/anatomy-of-a-cascading-failure`: not found (404). A search
  summary described it as a first-party incident involving cache fills and delayed deletes. Not
  read, not used, not retried at another address.
- YouTube: not tried. The add-a-cache notes record a bot wall and no captions; nothing has changed
  that would make a retry honest.

### Candidates considered and discarded

- **A talk on TinyLFU or Caffeine by its authors.** None confirmed with an official page. A guest
  article on a third-party site ("Design of a Modern Cache") is by the authors but hosted by
  someone else; not fetched. The paper and the project wiki (written file, W11 to W13) carry the
  material.
- **A first-party Cloudflare, GitHub or Discord report where a cache is the central mechanism.**
  One search found none. The add-a-cache researcher also found none. Not claimed to exist.
- **Educational channel videos on caching** (titles confirmed in the add-a-cache notes): tier 3,
  content not accessed, so not recommended here.
- **Roblox (Oct 2021) and AWS Kinesis (Nov 2020) reports**: in the add-a-cache notes at digest
  level. Not re-opened; a cache is a contributing detail in each, not the mechanism this page
  teaches. Not used.

---

## 2. What each accessed source teaches

### T1. Twitter cache workload analysis, OSDI '20 slides

- The talk's framing of why caches exist: to reduce latency, increase throughput and reduce
  backend load. `[verified: read in source]`
- Scale given on the slides, in round terms: hundreds of cache clusters, on the order of a billion
  requests a second, hundreds of terabytes of memory. `[verified: read in source]` (slide text;
  round figures as printed: "100s cache clusters", "1s billion QPS", "100s TB DRAM").
- Three uses of a cache: in front of storage (most common, most resources), in front of
  computation (growing; machine learning, stream processing), and transient data with no backing
  store (rate limiters, negative caches). `[verified: read in source]`
- Why a TTL is set, three reasons on one slide: to bound inconsistency, because cache updates are
  best-effort; for periodic refresh of computed results; and for implicit deletion.
  `[verified: read in source]`
  **Check quote (T1):** "Bounding inconsistency ... Cache updates are best-effort".
- Short TTLs bound the working set: no need for a huge cache if expired objects are removed in
  time; hence the claim that proactive expiry matters more than eviction.
  `[verified: read in source]`
- Summary slide: popularity is mostly Zipfian with a large parameter; eviction results are highly
  workload dependent; FIFO achieves miss ratios similar to LRU. `[verified: read in source]`
  The charts behind these were not seen.
- Slide figures that differ slightly from the paper's prose: "24% cluster mean object size < 100
  bytes" on the slide against "25% of workloads show value size smaller than 100 bytes" in the
  paper; memcached per-object metadata "56 bytes" on the slide against 49 bytes for Twemcache in
  the paper (different systems). Use the paper's wording (written file, N9 and N10).

### T2. Scaling Memcache at Facebook, NSDI '13 slides

- The read path, as numbered on the slide: get, miss, database lookup, set. Named a
  "demand-filled look-aside cache". `[verified: read in source]`
- The write path: update the database, then delete from the cache. "Prefer deletes to sets",
  because deletes are idempotent; the application decides which keys to invalidate.
  `[verified: read in source]`
- Two named problems with look-aside caching: stale sets and thundering herds. Leases answer both:
  a lease id is returned with every miss and invalidated inside the server on a delete; a set with
  an invalid lease id is refused. For herds, the cache server arbitrates access to the database and
  clients choose between a slightly stale value and waiting. `[verified: read in source]`
  **Check quote (T2):** "Clients given a choice of using a slightly stale value or waiting".
- Scale figures on the slides: over 1 billion reads a second; two orders of magnitude more reads
  than writes. `[verified: read in source]` Note the paper's prose says users consume "an order of
  magnitude more content than they create"; the two statements measure different things (reads
  against writes; content consumed against created). Do not merge them.
- Invalidation at scale: deletes are issued by tailing the database's commit log, and batching
  them cuts the packet rate by 18 times. `[verified: read in source]` Beyond this page's scope;
  recorded so it is not rediscovered.
- Stated lesson: separating cache from persistent store lets each be scaled independently.
  `[verified: read in source]`

### T3. Juncheng Yang, "Ubiquitous Caching" (official transcript, partial)

- "Caching is everywhere": walking one request path, he points to a cache at each box: the CDN
  edge for static objects, a cache in the API gateway, in-process caches inside stateless services,
  the distributed cache, and the page cache under the storage service. `[verified: read in source]`
  A spoken, single-source version of the "where caches sit" outline.
- Expiry and eviction are different things. Expiry removes objects that cannot be used again;
  eviction removes objects that might still be used, to make room. `[verified: read in source]`
  **Check quote (T3):** "expiration removes objects that cannot be used in the future, and
  eviction removes objects that may potentially be used in the future".
- A cache runs full by design: every new object means evicting one, so the allocator and the
  per-object bookkeeping matter. `[verified: read in source]`
- Why TTLs are used, four reasons in the talk: to stop stale data staying long, for periodic
  refresh, for implicit deletion (rate limiters, data-retention rules), and to signal a short
  object lifetime. `[verified: read in source]`
- How existing systems remove expired objects, in his words: memcached scans periodically, which
  is thorough but costs CPU; Redis samples, which is neither thorough nor cheap.
  `[verified: read in source]` This is the speaker's assessment of other systems, not those
  projects' own description; attribute it.
- Popularity decay: in a 2021 workload, objects around one day old drew about ten times fewer
  requests than at five minutes old; a 2007 workload showed little decay. He concludes LRU may no
  longer be the best choice. `[verified: read in source]` The figure is on a slide not seen; the
  number is from the spoken transcript.
- Why an in-process cache in front of a shared one: a remote call is "thousands of times slower"
  than a memory access, and a small local cache of hot keys also evens out load on the backend.
  `[verified: read in source]` The "thousands of times" is the speaker's round figure, not a
  measurement with conditions.
- In-process caching on the JVM has its own cost: garbage collection work and large per-entry
  overhead. He quotes 88 or 152 bytes per Caffeine cache entry. `[verified: read in source]` as
  said in the talk; not checked against Caffeine's own documents. Do not use as a number.

### R1. Amazon Builders' Library, "Caching challenges and strategies"

Findings are in the written file under W15. One point belongs here because it is an operating
practice told as experience: the team tests the service with caching disabled, to prove the
safeguards for a missing cache work. `[verified: read in source]`

---

## 3. Real incidents

### I1. Facebook, 23 September 2010: a cache that kept deleting its own entries

- **What happened.** The site was down or unreachable for many users for about 2.5 hours; the post
  calls it the worst outage in over four years. `[verified: read in source]`
- **Mechanism.** An automated system checked cached configuration values and, on finding one
  invalid, replaced it from the persistent store. A change made the persistent copy itself look
  invalid. Every client saw the invalid value and tried to fix it by querying a database cluster,
  which was overwhelmed by "hundreds of thousands of queries a second". Then the loop: a client
  that got a database error treated that as an invalid value too and deleted the cache key, so the
  queries continued even after the original value was fixed. `[verified: read in source]`
  **Check quote (I1):** "As long as the databases failed to service some of the requests, they
  were causing even more requests to themselves."
- **Fix.** Stop all traffic to the database cluster, which meant turning the site off, let the
  databases recover, then let users back slowly. The correcting system was switched off.
  `[verified: read in source]`
- **What it shows for this page.** Many clients missing the same key at once, and a store that
  cannot refill the cache because the misses themselves keep it overloaded. Also: an error was
  handled as a reason to delete, which is the opposite of caching the error (written file, 2.9).
  `[derived]` reading; the post does not use the words "stampede" or "negative cache".

### I2. Slack, 22 February 2022: a cache emptied node by node at peak

- **What happened.** Many users could not connect. `[verified: read in source]` Duration is not
  in the part read this session.
- **Mechanism.** Slack reads through Memcached and fills from its Vitess (MySQL) store on a miss.
  A rolling upgrade of the service-discovery agent restarted the agent on cache hosts; each restart
  took the node out of the catalogue, the cache control plane replaced it with a spare, and the
  spare was empty. Nodes that left and rejoined were flushed. The same 25% step had run twice the
  week before without trouble; this one overlapped the day's peak. Hit rate dropped. One query
  behind the cache (members of a group conversation) had to ask every shard of the database when
  its cached answer was missing, so database load rose faster than the miss rate. Queries timed
  out, so the cache could not be refilled. `[verified: read in source]`
  **Check quote (I2):** "The database was overwhelmed as the read load increased superlinearly in
  relation to the percentage of cache misses."
  **Check quote (I2):** "an empty cache slot causes both increased latency and pressure on backing
  datastores as it fills".
- **Fix (the part read).** Throttle the client start-up requests that drive the query, so that
  fewer database queries time out and the cache can fill; then raise the limit in small steps. A
  first attempt to raise it too far overloaded the database again. `[verified: read in source]`
- **What it shows for this page.** A cold cache without any crash: routine maintenance was enough.
  And the hidden-load failure in its plain form: the query was known to be inefficient and was
  acceptable only because, with a long TTL, the answer was "almost always available via the cache".
  `[verified: read in source]`

### I3. Twitter, July 2016: too many empty cache nodes added at once

- **What happened.** A planned move of the user-data cache to a new platform degraded service in
  one data centre and slightly in another; new sign-ups failed for about half an hour.
  `[verified: read in source]`
- **Mechanism.** The cluster manager was meant to add one shard every 20 minutes. A configuration
  change made it add 115 new, empty instances as fast as it could. The cache hit rate for user
  data fell "from the normal 99.8% to 84%". The database behind saw a traffic spike that caused
  long pauses, and requests that missed the cache then failed against it. Rate limits protecting
  the database existed but were set too high to trigger. `[verified: read in source]`
  **Check quote (I3):** "Adding so many nodes at once reduced user data cache hit rate from the
  normal 99.8% to 84%."
- **Fix.** Stop the cluster manager and restore its old configuration (hit rate recovered at
  once); rolling restart of the database and strict rate limits. `[verified: read in source]`
- **What it shows for this page.** The cost of a small-looking drop in hit ratio. 99.8% to 84% is
  misses going from 0.2% to 16% of requests: 80 times the load on the store. `[derived]`
- Also from the same post, as colour and not as a dated incident: a quoted recollection of
  Twitter's early years, when restarting a single cache server was by itself a top-severity
  incident. `[verified: read in source]` It is an anecdote quoted in the post; treat as such.
- First-party status: the post is on a personal site, written by two people who worked on the
  systems, from the company's internal incident tracker. It is not a company publication. The
  ledger should say so.

### Incidents not used

- Roblox (2021) and AWS Kinesis (2020): see "Candidates considered and discarded".
- Honeycomb: fetch failed, see above.

---

## 4. Numbers

| # | Number | What it measures | Source, date | Context | Verified how |
|---|--------|------------------|--------------|---------|--------------|
| TN1 | About 2.5 hours | Length of the Facebook outage | I1, 23 Sep 2010 | "down or unreachable for many of you" | Raw text |
| TN2 | "hundreds of thousands of queries a second" | Query rate that overwhelmed the database cluster | I1, 2010 | Not a measured figure with a method; the post's own phrase | Raw text |
| TN3 | 99.8% falling to 84% | Cache hit rate, Twitter user-data cache | I3, incident of July 2016 | 115 empty instances added at once | Raw text |
| TN4 | 115 instances; intended rate 1 shard every 20 minutes | Rate of adding empty cache nodes | I3, 2016 | Same incident | Raw text |
| TN5 | 25% of the fleet per step | Share of hosts in each rollout step | I2, Feb 2022 | Third such step; first to overlap peak traffic | Raw text |
| TN6 | 51:48 | Length of T3 | InfoQ page | Stated on the page | Raw text |
| TN7 | About ten times fewer requests at one day old than at five minutes old | Popularity decay of cached objects | T3, talk recorded about 2023, workload from 2021 | Spoken in the transcript; the chart was not seen; the conditions behind it are thin | Raw transcript; mark as a speaker's figure |
| TN8 | Over 1 billion reads a second; two orders of magnitude more reads than writes | Facebook memcache load | T2 slides, 2013 | Slide text, round figures | Raw slide text |
| TN9 | For more than 30% of Twitter cache clusters the smallest TTL is under 5 minutes; for more than 70% it is under 6 hours | Smallest TTL in use per cluster | T3 transcript | Matches the legend of the paper's Figure 6c, which was seen only as axis text | Raw transcript; re-check against the paper before use |

No number in this file was read only through a tool's digest.

Derived, labelled as such: TN3 implies misses rose from 0.2% to 16% of requests, an 80-fold rise
in load reaching the store (16 ÷ 0.2 = 80). `[derived]`

---

## 5. Watch or read next

None of these was watched. Recommendations rest on the transcript, slides or text read.

### Beginner friendly

- **Robert Johnson, "More Details on Today's Outage" (I1).** A two-minute read. The whole failure
  loop in six paragraphs, told by the company it happened to.
- **Slack, "Slack's Incident on 2-22-22" (I2).** About 2,900 words. The clearest first-party
  account of a cache going cold through ordinary maintenance. The first two thirds were read.

### Senior

- **Juncheng Yang, "Ubiquitous Caching" (T3).** 51:48 by the page. Not watched; transcript read to
  about four fifths. Worth it for expiry against eviction and for why Twitter rebuilt its cache
  storage around TTLs.
- **Rajesh Nishtala, "Scaling Memcache at Facebook" talk (T2).** Length not stated on the page.
  Not watched; slides read. The slides are a fair map of the paper; read the paper for the
  numbers.
- **Dan Luu and Yao Yue, "A decade of major cache incidents at Twitter" (I3).** About 7,500 words.
  Read in part. A catalogue of how a cache layer fails in practice, from people who ran one.

---

## 6. Open items for the fact checker

1. **T3 access level.** Recorded as `partial read` because the last part of the transcript was
   not read. Reading the tail would raise it to `transcript read`. Also confirm the recording
   year on the InfoQ page; it was carried over from the add-a-cache notes.
2. **I2 duration and recovery.** Not in the part read. Do not state how long the Slack incident
   lasted from these notes.
3. **I3 standing.** Personal site, insider authors. Decide whether the page calls it first-party;
   these notes describe it exactly and leave the label to the ledger.
4. **TN7 and TN9** come from speech, with the charts unseen. Use only with attribution to the
   talk, or re-check TN9 against the paper's figure.
5. **TN2** is a phrase, not a measurement. Quote it as the post's wording or leave it out.
6. **T1 against the paper.** Where slide and paper differ (object size share, metadata bytes), the
   paper's prose is the source to cite.
7. **I1 interpretation.** "Stampede" and "negative cache" are this researcher's reading of the
   mechanism, not words in the post.

## Could not source

- **A first-party Cloudflare, GitHub or Discord incident where a cache caused or hid the failure.**
  Searched once this session, and once by the add-a-cache researcher; none found.
- **A first-party report of an expiry storm** (many keys expiring together). None read. The
  mechanism is supported only by the papers (written file: XFetch, and Twitter's note on TTL
  jitter), not by an incident.
- **Any video content.** No captions or recordings were accessed for T1, T2 or T3.
- **A talk by the Caffeine or TinyLFU authors** with an official page and a transcript or slides.
- **The Honeycomb incident post** at the address a search returned: not found.
- **Length of T1 and T2.** No fetched page states it.
