# Fact check: add-a-cache, round 1

**Verdict: FAIL**

One claim is `not supported` (claim 34, the Slack trigger). Everything else is
supported, supported with a wording fix, or the project's own reasoning. The
fix for claim 34 is one sentence. All links resolve and the ledger is honest.

Checked on 2026-12-24. Page: `content/decisions/add-a-cache.md`. Images:
`content/assets/add-a-cache/three-questions.svg` and
`content/assets/add-a-cache/load-if-cache-empties.svg`.

## Counts

| Verdict | Count |
|---|---|
| supported | 42 |
| supported with a wording fix | 8 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 7 |
| Total | 58 |

Counts are of the 58 numbered rows. The grouped items listed after the table
add two more wording fixes (the "5% misses" sentence and "where leases come
from") that are not in these counts.

## How sources were opened

Every source in the ledger was downloaded again in this round, in a temporary
directory outside the repository, and converted to text (`w3m` for HTML,
`pdftotext` for PDFs). I read the passages myself; no machine digest was used.
Figures and diagrams in the sources were not seen, only their captions and alt
text. No video was watched.

## Claims

"Where" uses the page's section headings.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A cache keeps a second copy; the copy can be out of date and can disappear | Short answer | supported | Amazon Builders' Library (ABL): cached data "necessarily grows inconsistent with the source over time"; cold or unavailable cache scenario in the introduction | none |
| 2 | Add one when answers are read far more than they change and a slightly old answer is acceptable | Short answer, self-check 1, diagram | supported | ABL, "When we use caching": good hit ratio across requests; tolerance of eventual consistency; rate of change of the source | none |
| 3 | "you have already tried to make the slow thing fast"; "a missing index or a wasteful query is often the real problem" | Short answer, First: whether | own inference | No source in the ledger says this, and it is not in the research notes. Reasonable, but "often" is an unsourced frequency claim | Either label as our advice or soften "often" to "can be" |
| 4 | Start with cache-aside, expiry on every entry | Short answer, pattern table "Default" | own inference | The project's recommendation. Microsoft says use cache-aside when the cache has no native read-through or write-through; no source calls it "the default" | Acceptable as the page's own decision; no change needed |
| 5 | If the database cannot carry the full load with the cache empty, the cache is holding the system up | Short answer, diagram | supported | Google SRE book ch. 22, "Slow Startup and Cold Caching": latency cache versus capacity cache; ABL introduction ("addicted to its cache") | none |
| 6 | Zero to Prod page teaches caching mechanics with runnable code | Before you read | supported | Link returns 200; page is "6.7 Redis & caching" and says it teaches caching on a function "you can run on your laptop" | none |
| 7 | Hit, miss, fill on miss; the flowchart | In plain words | supported | Microsoft Cache-Aside; Brooker ("check the cache, if it's not there, you go to the database ... stash it into the cache") | none |
| 8 | Hit ratio is the share of requests that are hits | In plain words | supported | Standard definition; ABL uses "cache hit ratio" this way | none |
| 9 | Three conditions: slow or expensive to scale; same answers repeated; staleness tolerated | First: whether | supported | ABL intro ("calls ... are slow or ... the database is expensive to scale out") and "When we use caching" | none |
| 10 | Leave it out when most requests would miss | First: whether | supported | Microsoft: "Most requests don't experience a cache hit" | none |
| 11 | Leave it out when each request needs its own unique answer | First: whether | supported | ABL: unique-per-request results give "a negligible hit rate and the cache does no good" | none |
| 12 | Leave it out when a wrong answer is costly (a balance, a permission check) | First: whether | own inference | Microsoft's nearest item is "data is sensitive or security related", and its reason is exposure in a shared cache, not correctness. ABL says only that clients must tolerate inconsistency. The page's reason is its own | Fine as reasoning. The ledger credits Microsoft with "when not to cache"; that holds for claim 10 only |
| 13 | Cache-aside: code checks the cache, on a miss reads the database and saves a copy; "works with any cache" | Pattern table | supported | Microsoft, opening and "When to use" | none |
| 14 | Read-through: code asks only the cache, the cache fetches on a miss | Pattern table | supported | Oracle Coherence, "Read-Through Caching": Coherence delegates to the CacheStore, places the entry in the cache and returns it | none |
| 15 | Read-through: choose when the product offers it or many clients share one data source | Pattern table | own inference | ABL: inline cache gives "a uniform API model for clients"; needs to be built into the protocol. Oracle: decouples cache clients from database logic. The "choose when" is the page's synthesis and it holds | none |
| 16 | Write-through: a write goes to the cache, which writes the database before replying | Pattern table | supported | Oracle, "Write-Through Caching": the put "does not return" until the data is stored in the data source. This is the inline meaning; see claim 57 | Add a pointer from the table to the "used two ways" note, since the table silently picks one meaning |
| 17 | Write-through: choose when a read right after a write must see the new value | Pattern table | supported | Microsoft, "Staleness after writes": "If read-heavy paths need read-after-write freshness, consider write-through caching instead" | none |
| 18 | Write-behind: the cache replies at once and writes the database later | Pattern table | supported | Oracle, "Write-Behind Caching": entries are "asynchronously written to the data source after a configured delay" | none |
| 19 | Write-behind: "Almost never. It can lose writes it has already confirmed" | Pattern table | supported with a wording fix | The loss risk follows from Oracle's "Write-Behind Requirements": the cache transaction completes before the database transaction; the cache is effectively the system of record until the queue is written; database transactions "must never fail". But Oracle presents write-behind as a throughput and latency gain. "Almost never" is the project's judgement, not the source's | Keep the risk; mark "almost never" as our advice, or say "Only when losing recently confirmed writes is acceptable" |
| 20 | Write the database first, then the cache | Cache-aside in full | supported | Microsoft: "The order of the steps is important. Update the data store before removing the item from the cache" | none |
| 21 | Delete, do not overwrite; the next read refills; repeating a delete does no harm | Cache-aside in full | supported | Nishtala et al., section 2 and 3: delete rather than update "because deletes are idempotent"; Microsoft: invalidate on write, repopulate on next read | none |
| 22 | In-process cache: fastest, nothing new to run, each server has its own copy, new or restarted server starts empty | Where it lives | supported | ABL, "Local caches": no additional operational overhead, inconsistent from server to server, cold start. "Fastest" is not stated by ABL in those words; SRE book says moving the cache to a separate binary costs "another RPC and slight additional latency" | none |
| 23 | Shared cache: one copy for all servers, survives deployments, one more system to run and to fail; Redis and Memcached are common | Where it lives | supported | ABL, "External caches" | none |
| 24 | A TTL does not make an entry correct; it limits how long it can be wrong | How entries stay fresh | supported | AWS ElastiCache docs, "Adding TTL": TTL "doesn't guarantee that a value isn't stale" but "keeps data from getting too stale" | none |
| 25 | A miss costs a cache lookup, a database read and a cache write | What it costs | supported | ElastiCache docs: "Each cache miss results in three trips" | none |
| 26 | With a low hit ratio a cache makes things slower | What it costs | supported | Microsoft: overhead "might outweigh the benefits" when most requests miss; follows from claim 25 | none |
| 27 | Two behaviours instead of one | What it costs | supported | ABL: "the modal behavior introduced by the cache" | "makes problems harder to reproduce" is the page's own gloss; fine |
| 28 | Hidden dependency: tempting to shrink the database to match | What it costs | supported | ABL introduction: "Dependencies reduce their fleet sizes accordingly, and the database is scaled down" | none |
| 29 | A shared in-memory cache on the same network answers in under a millisecond | Rough numbers | supported with a wording fix | Supported for the typical request only. The same Facebook measurement has p95 at 1.135 ms, which is over a millisecond, and the next sentence on the page says so | "typically answers in under a millisecond" |
| 30 | Facebook: median 333 microseconds, p95 1.135 ms, production, published 2013, "including time spent in the client" | Rough numbers | supported | Nishtala et al., section 7.1 "Measurements at the Web Server", paragraph "Latency": "round-trip latency to request data from memcache, which includes the cost of routing the request and receiving the reply, network transfer time, and the cost of deserialization and decompression. Over 7 days the median request latency is 333 microseconds while the 75th and 95th percentiles ... are 475μs and 1.135ms". Deserialization and decompression are client work, and routing is done by the client library or a proxy, so the page's description is fair | Optional: say what is included ("routing, network, and decoding the reply") and that it was measured over seven days |
| 31 | Average = cache time + miss share × database time; 1 + 0.1 × 50 = 6 ms; 1.5 ms at 99%; inputs illustrative | Rough numbers | own inference | Redone: 1 + 0.1 × 50 = 6; 1 + 0.01 × 50 = 1.5. Correct, and labelled as illustrative. Ignores the cache write on a miss, which is acceptable for a rough figure | none |
| 32 | 90% hits means the database sees a tenth of reads; emptying the cache gives ten times the load. Chart: 2× at 50%, 5× at 80%, 10× at 90%, 20× at 95%, 100× at 99% | Rough numbers, chart, alt text | supported | 1 ÷ (1 − h) redone for all five values: 2, 5, 10, 20, 100. Bar widths in the SVG are 4.4, 11, 22, 44, 220 units, which is 2.2 × the multiplier, so the bars are in proportion. The chart says "Derived ... Not measured". Bronson et al., section 2.2: losing a cache with a 90% hit rate "causes a 10× query amplification" | The alt text names three of the five bars (50, 90, 99). Accurate, but 80% and 95% are omitted; the SVG's own description lists all five |
| 33 | 99% to 98% doubles database load | Rough numbers | own inference | Misses go from 1% to 2%. Correct | none |
| 34 | Slack: "A routine upgrade restarted cache servers at a busy time, and the hit ratio fell" | The cache empties and cannot refill | **not supported** | Slack post, section on the Consul rollout: the upgrade was of the Consul agent, which runs on every host, followed by a restart of the *agent*. The memcached servers were not restarted. When the agent on a cache host shut down, the host dropped out of service discovery; the cache control plane (Mcrib) promoted an empty spare in its place and flushed the old node when it rejoined. "This caused the cache hit rate to drop." "Busy time" is supported ("as we hit peak traffic for the day"). "Routine" is fair: it was the third 25% step of a planned rollout | "A routine upgrade of a service-discovery agent on the cache hosts caused cache nodes to be swapped for empty ones at a busy time, and the hit ratio fell." The research notes (I2) already describe this correctly |
| 35 | Slack described "exactly this" in 2022 | same | supported | Post dated 26 April 2022, incident 22 February 2022. It describes the low-hit-rate, overloaded-database, cannot-fill loop and cites Bronson et al. | none |
| 36 | One query that was cheap when cached was very expensive on a miss | same | supported | "Scatter queries and datastore load": a miss needed a query on every shard; "read load increased superlinearly in relation to the percentage of cache misses" | none |
| 37 | The database overloaded, queries timed out, and the cache could not refill | same | supported | "The database was overwhelmed"; "Most queries ... were timing out, which meant that the cache could not be filled" | none |
| 38 | Recovery required limiting how many clients could connect | same | supported with a wording fix | They throttled client boot requests, knowing users without a booted client "would be unlikely to be able to connect". But the post lists three recovery actions: the throttle, changing the query to fetch only what was missing from the cache, and reading from replicas | "Recovery took limiting how many clients could connect and changing the query." |
| 39 | The loop continues after the cause is gone and usually takes cutting traffic to break | same | supported | Brooker: both loops are stable. Slack: they paused the restarts and "it didn't make a difference"; such states do not return to stable "without a significant reduction in load or increase in capacity". Facebook 2010: queries continued "even after the original problem had been fixed" | Optional: Slack names added capacity as the other way out |
| 40 | Loop diagram: emptied cache, every request to the database, overload and timeouts, timed-out queries fill nothing | same, mermaid | supported | Bronson et al., section 2.2: the cache stays empty because the application's "timeout will cause all queries to be considered as failed" | none |
| 41 | Defences: capacity for an empty cache or a limit on requests to the database; bring traffic back gradually; test with the cache off | same | supported | SRE book (overprovision; slowly increase load); ABL (cap the rate to the downstream service; "Run load tests with caches disabled"); Facebook 2010 ("slowly allowed more people back") | none |
| 42 | Stampede: popular entry expires, every request misses and runs the same query | Many requests miss at once | supported | Vattani et al., abstract and introduction | none |
| 43 | 10 requests a second and a 3-second query gives about 30 copies, each slowing the others | same | supported | Vattani et al., introduction: "accessed 10 times per second, and the recomputation of the item takes 3 seconds, then 30 requests will recompute the item"; concurrent recomputations "increase the time of each individual recomputation". Arithmetic: 10 × 3 = 30 | none. The ledger credits the example; the page body does not. Consider naming the paper in the sentence |
| 44 | Defence: one request rebuilds while others wait, or serve the old value while one refreshes | same | supported | Nishtala et al., 3.2.1 (lease holder fills, others wait briefly or take a stale value); ABL "request coalescing" | none |
| 45 | The 42 and 43 race: a read fetches 42; a write changes the value to 43 and deletes the entry; the slow read saves 42; nothing corrects it | An entry is wrong and stays wrong | supported with a wording fix | Meta, "Cache made consistent", by Lu Pan: the cache fills x and before "x=42" arrives someone mutates x to 43; "The cache invalidation event for 'x=43' arrives ... first, setting x to 43. Finally, 'x=42' ... gets to the cache, setting x to 42." Result: 43 in the database and 42 in the cache "indefinitely". In Meta's telling the invalidation *sets* the entry to 43; on the page it *deletes* it. The page's variant is a true race in its own right: it is the "stale set" of Nishtala et al., section 3.2.1, which is what leases fix. So the mechanism is right and the numbers are Meta's, but the telling is an adaptation | Ledger: change "The 42 and 43 race" to "The 42 and 43 race (adapted to delete-on-write)" and add the stale-set race to the Nishtala row |
| 46 | Defence: a TTL turns "wrong forever" into "wrong until it expires" | same | own inference | Labelled as own inference in the note under the ledger. Reasoning holds. Meta's article sets TTL-only caches out of scope and does not recommend this | none |
| 47 | In 2010 Facebook was unreachable for about two and a half hours | An error empties the cache | supported with a wording fix | Facebook, "More Details on Today's Outage" (Robert Johnson, 23 September 2010): "down or unreachable for many of you for approximately 2.5 hours". The source says "many", not all | "was down or unreachable for many users for about two and a half hours" |
| 48 | Clients treated a database error as a bad cached value, deleted it and asked the database again, which caused more errors | same | supported | Same post: each client that got an error querying the database "interpreted it as an invalid value, and deleted the corresponding cache key"; failing databases "were causing even more requests to themselves" | Optional context the page omits: the cached item was a configuration value, and the trigger was a bad value in the persistent store. The error handling is what kept the outage going |
| 49 | Defence: when the database is failing, keep serving the old value | same | supported | ABL: soft and hard TTL; reply "using the last cached good" value on downstream errors | none |
| 50 | In-process caches are empty after each deployment or restart; many restarting together is the empty-cache failure | A new server starts cold | supported | ABL "cold start"; SRE book cold-cache scenarios | none |
| 51 | "Google's SRE book names" latency cache and capacity cache, with the stated meanings | Going deeper | supported | SRE book ch. 22 (written by Mike Ulrich), "Slow Startup and Cold Caching": "the distinction between a latency cache versus a capacity cache: when a latency cache is employed, the service can sustain its expected load with an empty cache, but a service using a capacity cache cannot" | none |
| 52 | "Metastable Failures in Distributed Systems": an idealised example, 300 queries a second behind a 90% cache appears to serve 3,000, everything above 300 at risk | Going deeper | supported | Bronson, Aghayev, Charapko and Zhu, HotOS 2021, sections 2.1 and 2.2: "the web application can now handle 3,000 QPS ... However, loads above 300 QPS are in the vulnerable state". The paper calls the application "idealized". Attribution is correct | none |
| 53 | Vendor documentation presents fallback as resilience; "Accounts of real outages from Amazon, Google and Facebook present unlimited fallback as the cause" | Going deeper | supported with a wording fix | Vendor half: supported. ElastiCache docs: "Node failures aren't fatal for your application"; Microsoft reliability note: "If the cache malfunctions, the workload can fall back to the origin data store". Amazon: says the thing, but the article is lessons learned, not an account of an outage ("we've learned that we need to be careful ... this will cause an atypical spike in traffic to the downstream service, leading to throttling or brownout"). Google: the SRE chapter is guidance, not an outage account; it says a cache-dependent service "cannot sustain its expected load under an empty cache" and describes misses falling through to an overloaded backend. Facebook: the 2010 post is a real outage account and the cause was repeated fallback to the database; the memcache paper also treats fallback load as the thing to guard against. So one of the three is an outage account, and two are engineering guidance drawn from experience | "Engineering guidance from Amazon and Google, and Facebook's account of its 2010 outage, present unlimited fallback as a cause of outages." Also add "fallback as resilience" to the ElastiCache and Microsoft ledger rows |
| 54 | A cache in the request path makes its own outage look like the data source's, and the caller cannot work around it; but it can keep filling after the caller gives up; with cache-aside, timed-out queries fill nothing | Going deeper | supported | First half is ABL, "Inline vs. side caches": "it's as if the dependency itself went down"; "no opportunity for the client to compensate". Second half is Bronson et al., section 3: a read-through cache "can have a permissive timeout ... the cache will still be filled" | Ledger: this claim is listed only under Bronson. Add it to the ABL row |
| 55 | Leases: a token given on a miss, presented to save, cancelled by a delete; on a set of keys prone to stampedes, peak database queries fell from 17,000 to 1,300 a second | Going deeper | supported | Nishtala et al., 3.2.1: 64-bit token; verification fails if a delete invalidated it. "for all cache misses of a set of keys particularly susceptible to thundering herds for one week. Without leases ... a peak database query rate of 17K/s. With leases, the peak database query rate was 1.3K/s." The page carries the condition (a selected set of keys) and describes it fairly. The figures are the paper's rounded values | Optional: "about 17,000 to about 1,300" and "over a week" |
| 56 | "Version numbers on entries are the other approach" | Going deeper | supported with a wording fix | Meta: "There are different ways to solve this problem, one of which involves maintaining a version field." Meta says "one of", and also notes its weakness (version lost on eviction). "The other" implies there are only two | "another approach" |
| 57 | Early random refresh: probability rises as expiry approaches; "A 2015 paper shows a simple formula for this is the best choice among those that need no knowledge of the request rate" | Going deeper | supported with a wording fix | Vattani et al.: the exponential function is "a simple instantiation ... which we demonstrate to be optimal"; Theorem 8 applies to "any distribution D that is independent of n", and the text adds that it holds "if the algorithm cannot make any guess on the process rate", with section 7 showing better results when the rate is known. So the restriction on the page is faithful. "Best" needs its meaning: the result is asymptotic and is about the trade-off between how early entries are refreshed and how large a stampede remains, in the paper's model. "Instead of locks" is supported by the introduction | "shows a simple formula gives the best trade-off, between refreshing too early and letting a stampede through, among those that need no knowledge of the request rate" |
| 58 | Load tests miss it: caches behave well under heavy, regular traffic; the dangerous change is which keys are requested | Going deeper | supported | Brooker: caches "behave better under high, predictable, well-behaved load"; the bad pattern is "a different (and heavier-tailed) key frequency distribution" | none |

Claims that are grouped into rows above and were also checked:

- **"The word write-through is used two ways"** (Going deeper): supported.
  Oracle and ABL use it for a cache that writes the store itself. The
  ElastiCache docs define it as adding or updating the cache "whenever data is
  written to the database", and their pseudocode has application code doing
  both writes. Not counted separately; see claim 16.
- **"With 5% misses, your slowest 1% of requests are all misses"** and "a miss
  is as slow as before, plus the cache lookup" (Rough numbers): own inference
  that needs a wording fix. It holds only
  if every miss is slower than every hit. That is the normal case but it is an
  assumption, and hits have a tail of their own (the Facebook p95 is over three
  times its median). Fix: "With 5% misses, your slowest 1% of requests are
  almost certainly all misses." Also, by the page's own cost list, a miss adds
  a cache write as well as the lookup.
- **Self-check answer 2**: 1 ÷ 0.05 = 20. Correct, and matches the chart.
  "Restart a part at a time" matches Nishtala et al., section 6.4 (upgrades
  staged over 12 hours because "the resulting database load needs to be
  managed carefully").
- **Self-check answers 1 and 3**: consistent with claims 2, 3 and 40.
- **`three-questions.svg`** and its alt text: match the page text (claims 2
  and 5). No numbers.
- **"Scaling Memcache ... Where leases and much of today's practice come
  from"** (Read or watch next): wording fix. The paper credits leases to
  earlier work (its reference 18, Gray and Cheriton) and says its use
  "leverages prior work". Fix: "Where leases for caches and much of today's
  practice come from."

## The pattern table and the two meanings of write-through

The four definitions are fair. The table uses the inline meaning throughout
(Oracle, ABL), which is internally consistent: write-through as "the cache
writes the database before replying" pairs correctly with write-behind as "the
cache replies at once and writes later". The "choose it when" for write-through
comes from Microsoft, which describes write-through as updating store and
cache "in the same write operation"; that is compatible with the table. The
second meaning is disclosed in "Going deeper". The only weakness is distance:
a reader who stops at the table does not learn that some documentation uses
the word differently. A short pointer under the table would close that.

## Ledger findings

Access levels compared with the research logs. The logs say "partial / excerpt
read" and "full transcript read (full post)" where `docs/sources.md` says
`partial read` and `full text read`; I judged the substance.

| Ledger row | Ledger level | Research log | Finding |
|---|---|---|---|
| Amazon Builders' Library, 2019 | full text read | S1 full text; R1 full article (digest) | Matches. Title and date (5 December 2019) confirmed. The page byline is Jas Chhabra; the ledger names the publisher only, which is acceptable. The ledger link redirects to the AWS Builder Center copy of the same article |
| Brooker, 2021 | full text read | S2 full text | Matches. Date 27 August 2021 confirmed |
| Microsoft Cache-Aside | full text read | S3 full text | Matches. No year in the ledger; the page shows "Last updated on 2026-11-24" |
| Nishtala and others, NSDI 2013 | full text read (figures not seen) | S4 full text, figures not read | Matches, and the caveat is honest. Neither figure used on the page comes from a graph; both are in running text |
| Bronson and others, HotOS 2021 | full text read | S5 full text | Matches. Four authors confirmed |
| Google SRE book, 2016 | partial read: cold-caching section and other cache passages | S7 partial | Matches |
| Vattani, Chierichetti and Lowenstein, VLDB 2015 | partial read: introduction, model, results, pseudocode | S6 partial, same parts | Matches. Published in PVLDB 8(8), presented at VLDB 2015 |
| Meta, Cache made consistent, 2022 | partial read: first half | S15 partial, first half | Matches. Date 8 June 2022 confirmed. The log did not capture the author; the page shows "By Lu Pan" |
| AWS ElastiCache docs | partial read | S17 partial | Matches. The live page title is "Caching strategies for Memcached" (Amazon ElastiCache User Guide), not "Caching strategies for ElastiCache". Fix the title. The row should also say which part was read, as the other partial rows do: lazy loading, write-through and adding TTL |
| Oracle Coherence | partial read: the four pattern sections | S18 partial: read-through, write-through, write-behind, refresh-ahead | Matches |
| Slack, 2022 | partial read: mechanism and recovery sections | I2: "full transcript read (full post)", by digest for the whole post and raw text for the mechanism and recovery sections | The ledger is more cautious than the log, which is the honest direction: only those sections were read as raw text. See below; this can be raised |
| Facebook, 2010 | full text read | I1 full post, raw | Matches |
| Nishtala, NSDI talk, 2013 | slides read | T1 slides read, all 28 slides | Matches. The talk page offers slides and a video; the page says the video was not watched |

Other ledger checks:

- **Nothing rests on `model memory` or `secondary summary` alone.** Every
  sourced claim traces to a row at `full text read` or `partial read`, and in
  each partial case the part read contains the passage.
- **No talk is implied to have been watched.** The page says so twice, and the
  talk row carries no claim.
- **Levels that can be raised on this round's reading** (fact checker, round
  1, 2026-12-24):
  - Facebook 2010: I read the whole post as raw text. `full text read`
    confirmed.
  - Slack 2022: I read as raw text the opening, "Throttling load to Slack",
    the cache and Consul section, "Scatter queries and datastore load", the
    cascading-failure section and the recovery paragraph, and only skimmed the
    closing lessons. That is more than the ledger records but not the whole
    post, so `partial read` stays; the described part can be widened to "all
    sections except the closing lessons".
  - Nishtala et al.: I read sections 2, 3.2.1, 6.4 and the latency paragraph of
    section 7.1 only. This does not change the level set by the researcher.
- **"Used for" corrections** (none changes a verdict):
  - Amazon row: add "a cache in the request path under failure" (claim 54)
    and "test with the cache off".
  - ElastiCache and Microsoft rows: add "fallback presented as resilience"
    (claim 53).
  - Nishtala row: add "the stale-set race" (claim 45) and "stampede defences".
  - Microsoft row: "when not to cache" supports only the low-hit-ratio case
    (claims 10 and 12).
  - Meta row: mark the 42 and 43 example as adapted (claim 45).
- **Unlabelled own reasoning.** The note under the ledger covers the
  arithmetic and the TTL backstop. It does not cover claim 3 (fix the query
  first), claim 12 (costly wrong answers) or the "almost never" in claim 19.
  Add them to that note or adjust the wording.

## Honesty rules

- **Copied text:** none found. The pseudocode is the page's own and differs
  from the Microsoft and ElastiCache samples. No quotation marks are used for
  source text, and I found no unmarked lifted sentence.
- **Copied figures:** none. Both SVGs are original. The loop diagram shows the
  same idea as diagrams in the Brooker and Slack posts, which I could not see,
  only read the alt text of; the mermaid chart is plainly the page's own.
- **Invented numbers:** none. The 1 ms and 50 ms inputs are labelled
  illustrative; the chart is labelled derived.
- **Numbers carry their conditions:** yes for the Facebook latency (year,
  production, percentile) and the leases figure (a chosen set of keys). The
  blanket "under a millisecond" needs "typically" (claim 29).
- **Incidents are first-party:** yes. Slack and Facebook are both written by
  the companies concerned.

## Link findings

All fourteen distinct links returned HTTP 200 on 2026-12-24 and point to what
the page says.

| Link | Result |
|---|---|
| Zero to Prod, Redis and caching | 200. Chapter "6.7 Redis & caching" |
| Brooker, Caches, Modes, and Unstable Systems | 200 |
| Slack's Incident on 2-22-22 | 200 |
| Amazon Builders' Library, Caching challenges and strategies | 200 after a redirect to the AWS Builder Center copy. Same article, same author and date. The old URL still works; consider whether to link the new one |
| Scaling Memcache at Facebook, PDF | 200, the paper |
| NSDI '13 talk page | 200. Lists the paper, slides and a presentation video |
| Microsoft Cache-Aside pattern | 200 |
| Metastable Failures in Distributed Systems, PDF | 200, the paper |
| SRE book, Addressing Cascading Failures | 200 |
| Optimal Probabilistic Cache Stampede Prevention, PDF | 200, the paper |
| Meta, Cache made consistent | 200 |
| AWS ElastiCache caching strategies | 200; page title differs from the ledger (see above) |
| Oracle Coherence, Caching Data Sources | 200 |
| Facebook, More Details on Today's Outage | 200 |

The two image paths in the page resolve to files in
`content/assets/add-a-cache/`.

## Reading-time estimates

Word counts are from the extracted text and include some page navigation, so
they run slightly high.

| Item | Page says | Length found | Plausible? |
|---|---|---|---|
| Brooker post | about 5 minutes | about 1,000 words of body | Yes |
| Slack post | about 12 minutes | about 2,900 words | Yes (12 to 14 minutes) |
| Amazon Builders' Library | about 15 minutes | about 3,300 words | Yes |
| Scaling Memcache paper | about an hour | about 10,600 words, 14 pages, dense | Yes; an hour is a fair lower figure for a careful read |
| The page itself (`minutes: 10`) | 10 | about 2,700 words including tables, code and ledger | Slightly low. 11 to 13 minutes is nearer if the ledger is counted |

The page says the times are estimates from length, which is accurate.

## What I could not check, and why

- **Figures and diagrams inside the sources.** Text extraction does not show
  them. No claim on the page depends on one.
- **The NSDI talk video and its length.** Not watched; no tool here can. The
  page makes no claim about its content or length.
- **The slides for the NSDI talk.** I confirmed the talk page offers them but
  did not re-read them, because the ledger says no claim rests on the talk.
- **The proofs and experiments in Vattani et al.** I read the abstract,
  introduction, the statement of Theorem 8 with its discussion, and the
  opening of section 7. The page's claim rests on the theorem as stated, not
  on my having checked the proof.
- **Whether the Zero to Prod chapter's code runs.** I confirmed the page
  exists and says so; I did not run anything.

## Fixes that matter most

1. **Claim 34 (blocks the pass).** The Slack upgrade did not restart cache
   servers. It restarted a service-discovery agent on the cache hosts, and the
   cache control plane then swapped nodes for empty ones and flushed returning
   ones.
2. **Claim 53.** Only Facebook's source is an account of an outage. Amazon's
   and Google's are engineering guidance. Reword so each party is described
   correctly.
3. **Claim 45.** The 42 and 43 example is adapted from Meta's (their
   invalidation sets the value; the page's deletes it). Say so in the ledger
   and credit the stale-set race to the memcache paper.
4. **Claim 47.** "Down or unreachable for many users", not simply unreachable.
5. **Claims 29, 38, 56, 57 and the 5% sentence.** Small wording changes:
   "typically" under a millisecond; Slack's recovery also changed the query;
   "another approach"; say what "best" means for the 2015 paper; "almost
   certainly all misses".
6. **Ledger.** Correct the ElastiCache page title, name the part read in that
   row, and apply the "used for" corrections listed above.
