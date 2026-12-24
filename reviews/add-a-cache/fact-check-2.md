# Fact check: add-a-cache, round 2

**Verdict: PASS**

No claim is `not supported`, nothing is `could not verify`, all fourteen links
resolve, and every access level in the ledger is honest. Six claims need a
wording fix, and the ledger has three small "used for" and labelling gaps.
None blocks the pass, but fix 1 below (the "a few at a time" defence) should
be made before release: as worded, it is what Slack was already doing when its
incident happened.

Checked on 2026-12-24. Page: `content/decisions/add-a-cache.md`. Images:
`content/assets/add-a-cache/three-questions.svg`,
`content/assets/add-a-cache/load-if-cache-empties.svg` and
`content/assets/add-a-cache/empty-cache-loop.svg`.

## Counts

| Verdict | Count |
|---|---|
| supported | 61 |
| supported with a wording fix | 6 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 11 |
| Total | 78 |

Of the 11 own inferences, 9 are labelled under the ledger and hold. Two are
not in that list (claims 4 and 61). One is labelled but needs a condition
(claim 52).

## How sources were opened

Every linked source was downloaded again in this round, in a temporary
directory outside the repository, and converted to text (`w3m` for HTML,
`pdftotext` for PDFs). I read the passages in the source text itself; no
summarising tool was used. Read in full as raw text this round: the Amazon
Builders' Library article, Brooker's post, the Microsoft Cache-Aside page, the
Slack post (including the closing "Learnings") and the Facebook 2010 post.
Read as passages: the memcache paper (section 2 "Query cache", 3.2.1 "Leases",
6.4 "Software Upgrades", 7.1 "Latency", and the related-work paragraph on
leases), Bronson et al. (sections 2.2 and the read-through paragraph of
section 3), the SRE chapter (the cold-caching section and every line
mentioning caches), Vattani et al. (introduction, Theorem 8 and its
discussion), Meta's "Cache made consistent" (the race example and the version
paragraph), the ElastiCache page (lazy loading, write-through, adding TTL) and
Oracle Coherence (the read-through, write-through, write-behind and
write-behind requirements sections). Figures inside sources were not seen. No
video was watched.

The round 1 report was used only as a list of findings to confirm.

## Round 1 findings: were they fixed?

| Round 1 finding | Status in this revision |
|---|---|
| Claim 34, Slack trigger (blocking) | Fixed. Now "a routine upgrade of another program on its cache servers caused them to be swapped for empty ones". Correct mechanism. One small overstatement remains: see claim 47 |
| Claim 38, Slack recovery also changed the query | Fixed |
| Claim 53, Amazon and Google are guidance, not outage accounts | Fixed, with the suggested wording |
| Claim 45, the 42 and 43 example is adapted; credit the stale set | Fixed, in the note under the ledger |
| Claim 47, "down or unreachable for many users" | Fixed |
| Claim 29, "typically" under a millisecond | Applied. See claim 35 for what still rests on one measurement |
| Claim 56, "another approach" | Fixed |
| Claim 57, say what "best" means for the 2015 paper | Fixed |
| The 5% sentence, "almost certainly" | Fixed |
| Claim 19, "almost never" is the project's judgement | Fixed: "in our judgement" in the table, and listed as own reasoning |
| Claims 3 and 12 not labelled as own reasoning | Fixed: both are in the list |
| Pointer from the pattern table to the second meaning of write-through | Fixed: the sentence now sits directly under the table |
| "Where leases ... come from" | Changed to "The source for leases in caches". This is still not right: see claim 76 |
| ElastiCache row: title and part read | Fixed |
| Slack row: widen the part read | Fixed |
| Microsoft row: "when not to cache" | Fixed: now "a low hit ratio" |
| ElastiCache and Microsoft rows: add fallback as resilience | Fixed |
| Nishtala row: add the stale-set race | Fixed ("the stale-entry race") |
| Amazon row: add "a cache in the request path" | Fixed |
| Amazon row: add "test with the cache off" | **Not applied.** See ledger findings |
| `minutes: 10` slightly low | Changed to 11. See "Reading time" |
| Optional: chart alt text names three of five bars | Not applied. Still accurate; still optional |
| Optional: a miss also adds a cache write | Not applied. The page's own cost list says a miss costs a lookup, a read and a write, while "Rough numbers" says "plus the cache lookup". Minor inconsistency |

## Claims

"Where" uses the page's section headings. ABL is the Amazon Builders' Library
article.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A cache keeps a second copy, which can be out of date and can vanish | Short answer | supported | ABL: cached data "necessarily grows inconsistent with the source over time"; introduction describes "a cold or otherwise unavailable cache" | none |
| 2 | Add one when answers are read far more often than they change and slightly old answers are acceptable | Short answer, First: whether, self-check 1 | supported | ABL, "When we use caching": results usable "across multiple requests"; tolerance of eventual consistency; rate of change of the source | none |
| 3 | Fix the slowness first; "often the real problem is a wasteful query, or a missing index" | Short answer, First: whether | own inference | No source says this. Listed as own reasoning. "Often" is still an unsourced frequency word, now covered by the label | none required |
| 4 | Start with cache-aside ("Default"), with an expiry on every entry | Short answer, pattern table, diagram | own inference | The page's recommendation. Microsoft says to use cache-aside when the cache has no native read-through; no source calls it the default. Not in the own-reasoning list | Add "cache-aside as the default" to the list |
| 5 | If the database cannot carry the full load with the cache empty, the cache holds the system up | Short answer, diagram | supported | SRE book, "Slow Startup and Cold Caching": a service using a capacity cache "cannot sustain its expected load under an empty cache" | none |
| 6 | Zero to Prod chapter gives the mechanics with code you can run | Before you read | supported | Link returns 200; chapter "6.7 Redis & caching" says it teaches caching on a function "you can run on your laptop" | none |
| 7 | Hit, miss, fill on a miss, entry; the flowchart | In plain words | supported | Microsoft, "Solution" steps 1 to 3; Brooker ("check the cache, if it's not there, you go to the database ... stash it into the cache") | none |
| 8 | Hit ratio is the share of requests that are hits, and is the number to judge the cache by | In plain words | supported | ABL uses "cache hit ratio" this way and says to "emit metrics on cache utilization and hit rate to ensure the cache is tuned" | none |
| 9 | Two copies; the database holds the truth | In plain words | supported | Memcache paper, section 2: "Memcache is not the authoritative source of the data"; Microsoft, "Context and problem" | none |
| 10 | Leave it out when each request needs its own unique answer | First: whether | supported | ABL: unique-per-request results give "a negligible hit rate and the cache does no good" | none |
| 11 | Leave it out when a wrong answer is costly (a bank balance, a permission check) | First: whether | own inference | Listed as own reasoning. Holds | none |
| 12 | An index is a lookup structure that lets a database find rows without reading them all | First: whether | supported | General knowledge, not from a ledger source. Checked against the PostgreSQL manual, chapter 11.1: without an index the system would "scan the entire ... table, row by row" | none. A definition this standard needs no ledger row |
| 13 | A cache earns its place when the thing behind it is still slow, or expensive to make bigger | First: whether | supported | ABL introduction: calls "are slow or ... the database is expensive to scale out" | none |
| 14 | Cache-aside: code checks the cache, on a miss reads the database and saves a copy; works with any cache | Pattern table | supported | Microsoft, "Solution" and "When to use this pattern" | none |
| 15 | Read-through: code asks only the cache; the cache fetches on a miss; caching logic stays out of your code | Pattern table | supported | Oracle, "Read-Through Caching"; ABL: an inline cache "pulls cache management logic out of application code" | none |
| 16 | Write-through: the cache writes the database before replying; choose it when a read straight after a write must be fresh | Pattern table | supported | Oracle: "the put does not return" until the data is stored; Microsoft, "Staleness after writes": "If read-heavy paths need read-after-write freshness, consider write-through caching instead" | none |
| 17 | Write-behind: the cache replies at once and writes the database later | Pattern table | supported | Oracle: entries are "asynchronously written to the data source after a configured delay" | none |
| 18 | Write-behind: "Almost never, in our judgement. Writes it has confirmed can be lost" | Pattern table | own inference | Labelled in the table and in the list. The loss risk follows from Oracle's "Write-Behind Requirements": the cache transaction completes before the database transaction, which "must never fail", and the cache is "effectively ... the system-of-record" until the queue is written. Oracle does not use the words "lost writes"; the page's note describes this fairly | none |
| 19 | Some documentation uses "write-through" to mean your code writes both | Under the table | supported | ElastiCache: write-through "adds data or updates data in the cache whenever data is written to the database"; its pseudocode has the application doing both | none |
| 20 | The pseudocode: fill on a miss with a TTL; write the database, then delete the key | Cache-aside in full | supported | Microsoft example code and note; memcache paper, section 2 | none. The code is the page's own |
| 21 | "Database first, then cache. If you clear the cache first, a read can arrive in between, fetch the old value from the database, and save it again" | Cache-aside in full | supported | Microsoft, closing note: "Update the data store before removing the item from the cache. If you remove the cached item first, there's a small window of time when a client might fetch the item before the data store is updated ... retrieve the outdated item from the data store and add it back to the cache". The ledger attribution to Microsoft is correct | none |
| 22 | Delete, do not replace: overlapping writes can update the cache in the opposite order to the database, leaving the older value | Cache-aside in full | own inference | Labelled, and the label correctly records that the memcache paper gives a different reason ("because deletes are idempotent"). The reasoning holds: two writers that each write the database and then set the cache can interleave so the earlier value is set last. The paper's stale-set definition ("concurrent updates to memcache get reordered") is consistent with it. "A deleted entry cannot be wrong" is true of the entry; a late fill can still put a wrong value back, which the page covers under "An entry is wrong and stays wrong" | none required |
| 23 | In each server's memory: fastest, nothing new to run, each server has its own copy, a new server starts empty, each release sends more load to the database | Where it lives | supported | ABL, "Local caches": "no additional operational overhead"; "inconsistent from server to server"; "cold start" during deployments. "Fastest" is supported only indirectly: SRE book says moving the cache to a separate binary costs "another RPC and slight additional latency" | none |
| 24 | Shared cache: one copy for all servers, survives releases, one more system to run and to fail; Redis and Memcached | Where it lives | supported | ABL, "External caches" | none |
| 25 | A TTL: after it the cache discards the entry; it does not make an entry correct, it limits how long it can be wrong | How entries stay fresh | supported | ElastiCache, "Adding TTL": "doesn't guarantee that a value isn't stale. However, it keeps data from getting too stale" | none |
| 26 | "We found no trustworthy rule for choosing the value. Start from how old an answer your readers can accept" | How entries stay fresh | supported | A statement about the project's research; it matches `research/add-a-cache/written-sources.md` ("No source read gives a credible general rule for choosing a TTL value"), and I found none in the sources either. ABL, "Cache expiration": the TTL "is chosen based on client requirements, such as how tolerant the client can be to stale data, and how static the data is". Microsoft says only not too short and not too long | Credit ABL for the second sentence in the ledger |
| 27 | The delete in `write` "is what lets people see their own changes straight away" | How entries stay fresh | supported with a wording fix | Microsoft, "Staleness after writes": with cache-aside, "Between the write and the next read, a reader can experience a cache miss or briefly see stale data"; write-through is what gives "read-after-write freshness". The page's own table sends readers to write-through when a read straight after a write "must be fresh", and its own race (42 and 43) shows the delete can be undone | "is what normally lets people see their own changes straight away" |
| 28 | `three-questions.svg`: its text, alt text and description | The decision in one picture | supported | Diagram text matches the page: questions 1 and 2 are the two conditions, question 3 is the short answer's question; "It is a speed-up" and "It holds you up" match the latency and capacity cases. Alt text and the SVG's own description say the same thing. No numbers | none |
| 29 | If the answer to question 3 is no: add capacity, or limit requests to the database, never empty the whole cache at once, refill gradually | The decision in one picture | supported | SRE book: "Overprovision the service"; "slowly increase the load". ABL: "cap the maximum rate of requests sent to the downstream service". "Never empty the whole cache at once" is the own-reasoning item in claim 52 | ABL caps a rate; the page says "at once". Fine as a paraphrase |
| 30 | Stale answers: you choose how old, not whether | What it costs | supported | ABL: cached data "necessarily grows inconsistent" | none |
| 31 | A miss costs a lookup, a database read and a cache write; a low hit ratio makes things slower | What it costs | supported | ElastiCache: "Each cache miss results in three trips"; Microsoft: overhead "might outweigh the benefits" | none |
| 32 | Two behaviours instead of one | What it costs | supported | ABL: "the modal behavior introduced by the cache". "Harder to reproduce" is the page's gloss | none |
| 33 | A shared cache needs monitoring, capacity and upgrades, and has failures of its own | What it costs | supported | ABL: "an additional fleet to monitor, manage, and scale"; "can often be less available" | none |
| 34 | Hidden dependency: tempting to shrink the database | What it costs | supported | ABL introduction: "the database is scaled down" | none |
| 35 | "A shared in-memory cache on the same network typically answers in under a millisecond" | Rough numbers | supported with a wording fix | The only evidence the page cites is one company's measurement from 2013 (claim 36), whose median and 75th percentile are under a millisecond. "Typically" turns that into a general fact. Nothing in the ledger supports the general statement | "can answer in under a millisecond", or keep "typically" and add a ledger row for a second source |
| 36 | Facebook: half of cache requests under 333 microseconds, slowest 5% over 1.135 ms; live systems; published 2013; includes time in the application's own code | Rough numbers | supported | Memcache paper, section 7 ("data from servers that are running in production") and 7.1, "Latency": the round trip "includes the cost of routing the request and receiving the reply, network transfer time, and the cost of deserialization and decompression. Over 7 days the median request latency is 333 microseconds while the 75th and 95th percentiles ... are 475μs and 1.135ms". Median and p95 are restated correctly. 333 microseconds is a third of a millisecond to three figures. The work listed is done on the web server by the client side, so "the application's own code" is a fair plain-words reading; it was a sample ("a small percentage of user requests") | Optional: "measured from the web server, so it includes routing and decoding the reply" is closer to the source |
| 37 | Average = cache time + miss share × database time; 6 ms at 90%; 1.5 ms at 99%; inputs illustrative | Rough numbers | own inference | Redone: 1 + 0.1 × 50 = 6; 1 + 0.01 × 50 = 1.5. Labelled illustrative and listed | none |
| 38 | 90% hits: the database sees a tenth of reads, ten times the load if the cache empties. Chart: 2×, 5×, 10×, 20×, 100× | Rough numbers, chart, alt text | supported | 1 ÷ (1 − h) redone for 50, 80, 90, 95, 99%: 2, 5, 10, 20, 100. Bar lengths in the SVG are 4.4, 11, 22, 44 and 220 units, which is 2.2 × the multiplier, as the file's comment says. The chart says "Derived ... Not measured". Bronson et al., section 2.2: "losing a cache with a 90% hit-rate causes a 10× query amplification". Alt text gives three of the five bars; the SVG description gives all five | none |
| 39 | 99% to 98% doubles database load; watch misses per second | Rough numbers | own inference | Misses go from 1% to 2%. Correct; covered by "the arithmetic". ABL supports the monitoring advice (metrics on hits, misses and requests downstream) | none |
| 40 | A miss is as slow as before, plus the cache lookup; with 5 in 100 missing, the slowest 1 in 100 are almost certainly misses | Rough numbers | own inference | Holds on the stated hedge. Covered loosely by "the arithmetic in Rough numbers". By the page's own cost list a miss also adds a cache write | Optional: "plus the cache lookup and write" |
| 41 | Stampede: a popular entry expires, every request misses and runs the same query | Many requests miss at once | supported | Vattani et al., introduction | none |
| 42 | 10 requests a second and a 3-second query: about 30 copies, each slowing the others | same | supported | Vattani et al., introduction: "accessed 10 times per second, and the recomputation of the item takes 3 seconds, then 30 requests will recompute the item"; concurrent recomputations "increase the time of" each | none |
| 43 | Defence: one request rebuilds while others wait, or serve the old value while one refreshes | same | supported | Memcache paper, 3.2.1: other clients are told "to wait a short amount of time"; "Stale values" paragraph. ABL: "request coalescing" | none |
| 44 | A request that waits too long gives up, and a request that gave up saves nothing; the loop; `empty-cache-loop.svg`, its alt text and description | The cache empties and cannot refill | supported | Bronson et al., section 2.2: "the cache will remain empty since the web application is responsible for populating the cache, but its timeout will cause all queries to be considered as failed". Brooker: "a sad loop, where the cache is empty, and stays empty". Diagram text, alt text and description agree with each other and with the page. "(a restart, release or fault)" in the diagram is consistent with ABL (deployments, cache fleet failure). The diagram is the page's own drawing, not a copy | none |
| 45 | The loop continues after the cause is gone and usually takes turning away traffic to break | same, diagram footer | supported | Brooker: "these are both stable loops". Slack: pausing the restarts "didn't make a difference"; such states do not return to stable "without a significant reduction in load or increase in capacity". Facebook 2010: queries continued "even after the original problem had been fixed" | Optional: Slack names added capacity as the other way out |
| 46 | "Slack described this in 2022" | same | supported | Post dated 26 April 2022 about 22 February 2022; describes the same loop and cites Bronson et al. | none |
| 47 | "A routine upgrade of another program on its cache servers caused them to be swapped for empty ones at a busy time, and the hit ratio fell" | same | supported with a wording fix | Slack, "What triggered the incident?": the Consul agent "which runs on each instance" was being upgraded and restarted; when that happens on a memcached node, the node "gets replaced by Mcrib. The new cache node will be empty"; returning nodes are flushed. "As we hit peak traffic for the day ... This caused the cache hit rate to drop." Mechanism, "routine" (third 25% step of a planned rollout) and "busy time" are all right. But "them" reads as all cache servers. It was the nodes in a 25% step, taken "sequentially"; Slack says "a significant portion of the cache" was unavailable | "caused many of them to be swapped for empty ones, one after another, at a busy time" |
| 48 | One query that was cheap when cached was very expensive on a miss | same | supported | "Scatter queries and datastore load": a miss "had to successfully run a query on every shard"; load rose "superlinearly" | none |
| 49 | The database overloaded, queries timed out, and the cache could not refill | same | supported | "The database was overwhelmed"; "Most queries ... were timing out, which meant that the cache could not be filled" | none |
| 50 | "To recover, Slack limited how many clients could connect and changed the query" | same | supported | "We reduced traffic to the datastores via the client boot throttle. The inefficient query was modified to read from Vitess only the data that was missing". The throttle was on client boot requests; Slack says users without a booted client "would be unlikely to be able to connect". The post lists a third action (reading from replicas), which the page omits without misleading | none |
| 51 | Defences: capacity for an empty cache, or limit requests to the database; bring traffic back gradually; test with the cache off | same | supported | SRE book: overprovision; "slowly increase the load". ABL: cap the rate downstream; "Run load tests with caches disabled". Facebook 2010: "slowly allowed more people back" | See ledger findings: the test claim rests on ABL, not on the SRE row that the ledger credits |
| 52 | "Empty or restart cache servers a few at a time" | same, self-check 2, "never empty the whole cache at once" | own inference | Labelled. The reasoning is sound as far as it goes, and two sources point the same way: the memcache paper, section 6.4, says an upgrade can take "over 12 hours ... as the resulting database load needs to be managed carefully", and Slack's restarts were sequential "to avoid a coordinated wave". **But the Slack story directly above this defence is a case where it was not enough**: the agent restarts were "sequential (and fairly slow)", a quarter of the fleet per step, and the incident happened anyway at peak traffic. The defence drops its condition | "Empty or restart cache servers a few at a time, slowly enough for each to refill before the next, and not at your busiest hour." The own-reasoning item can also cite section 6.4 of the memcache paper |
| 53 | The 42 and 43 race: a read fetches 42, a write changes it to 43 and deletes the entry, the late read saves 42; nothing corrects it | An entry is wrong and stays wrong | supported | Meta, "Cache made consistent": fill of x=42 races a change to 43, leaving "'x=43' in the database and 'x=42' in the cache indefinitely". In Meta's telling the invalidation sets the value; the page deletes. The delete form is the memcache paper's "stale set" (3.2.1): a set that "does not reflect the latest value", prevented when a delete invalidates the lease. The note under the ledger now says both things | none |
| 54 | Defence: a TTL turns "wrong forever" into "wrong until it expires" | same | own inference | Labelled. Holds | none |
| 55 | In 2010 Facebook was down or unreachable for many users for about two and a half hours | An error empties the cache | supported | Facebook, 23 September 2010: "down or unreachable for many of you for approximately 2.5 hours" | none |
| 56 | "Its software treated a database error as a sign that a cached value was bad. It deleted the value and asked the database again, which caused more errors" | same | supported | "every time a client got an error attempting to query one of the databases it interpreted it as an invalid value, and deleted the corresponding cache key ... As long as the databases failed to service some of the requests, they were causing even more requests to themselves." "Asked the database again" is the system's stated purpose: it replaces invalid cached values "with updated values from the persistent store" | Context the page leaves out, without being wrong: the first trigger was a bad configuration value in the database, and the cached item was that one configuration value |
| 57 | Heading: "An error empties the cache" | same | supported with a wording fix | The post describes clients deleting one key, "the corresponding cache key" for a configuration value. Nothing in it says the cache was emptied. The heading claims more than the incident shows, and blurs this failure with the previous section | "An error deletes good entries", or "An error is mistaken for a bad entry" |
| 58 | Defence: when the database is failing, keep serving the old value. "Stale is usually better than empty" | same | supported | ABL: soft and hard TTL; "reply to clients using the last cached good value"; "it is important that we ensure something is in the cache in error cases". ABL says the choice between stale data and errors "depends on the particulars of the service", so "usually" is the page's judgement | none required |
| 59 | The SRE book names latency cache and capacity cache, with the stated meanings | Going deeper | supported | SRE book, "Slow Startup and Cold Caching": "when a latency cache is employed, the service can sustain its expected load with an empty cache, but a service using a capacity cache cannot" | none |
| 60 | "Metastable Failures in Distributed Systems": an idealised example, 300 queries a second behind a 90% cache appears to serve 3,000; everything above 300 is at risk | Going deeper | supported | Bronson et al., section 2.2: "the web application can now handle 3,000 QPS ... However, loads above 300 QPS are in the vulnerable state". The paper's figure calls the application "idealized" | none |
| 61 | Vendor documentation presents fallback as resilience; guidance from Amazon and Google and Facebook's 2010 account present unlimited fallback as a cause of outages. Heading: a benefit "only for a latency cache". "Both are right; they describe different caches" | Going deeper | own inference | The two factual halves are supported. Microsoft: "If the cache malfunctions, the workload can fall back to the origin data store". ElastiCache: "Node failures aren't fatal for your application". ABL: falling back "will cause an atypical spike in traffic to the downstream service, leading to throttling or brownout". SRE book: a capacity-cache service cannot sustain load with an empty cache. Facebook 2010 as in claim 56. The heading and the reconciling sentence are the project's own synthesis; no source says it. They hold. Not in the own-reasoning list | Add to the list: "That fallback helps only a latency cache, and that both views are right" |
| 62 | With read-through the cache sits between your code and the database; if the cache is down your code sees the database as down and has no way round it | Going deeper | supported | ABL, "Inline vs. side caches": "There is no opportunity for the client to compensate for a temporarily unavailable cache ... it's as if the dependency itself went down" | none |
| 63 | "a read-through cache can keep filling an entry after the request that asked for it has given up, which is how a system climbs out of the empty-cache loop" | Going deeper | supported with a wording fix | Bronson et al., section 3: "A read-through cache can have a permissive timeout for database queries; although the web application will give up on the request, the cache will still be filled, which steadily increases the hit rate until the system is healthy again". "Can" is kept, correctly: it depends on the cache being given a longer timeout. But "which is how a system climbs out" presents this as the way out. The page's own Slack story is a cache-aside system that climbed out by cutting load | "which lets a system climb out of the empty-cache loop" |
| 64 | With cache-aside your code does the filling, so when its requests give up, nothing is filled | Going deeper | supported | Bronson et al., section 2.2, as in claim 44; section 3 says the priority "is unenforceable with a look-aside cache" | none |
| 65 | A lease: a token given to a reader that misses; it must be presented to save a value; a delete in the meantime cancels it; leases also limit stampedes | Going deeper | supported | Memcache paper, 3.2.1: "a 64-bit token"; "Verification can fail if memcached has invalidated the lease token due to receiving a delete request"; "A slight modification to leases also mitigates thundering herds" | none |
| 66 | On a set of keys prone to stampedes, peak database queries fell from 17,000 to 1,300 a second | Going deeper | supported | Same section: "a set of keys particularly susceptible to thundering herds for one week. Without leases ... a peak database query rate of 17K/s. With leases, the peak database query rate was 1.3K/s". The condition is carried. The figures are the paper's rounded values, and the comparison is without and with leases | Optional: "about 17,000 to about 1,300" |
| 67 | "Version numbers are another approach: the cache refuses to replace a newer version of an entry with an older one" | Going deeper | supported | Meta: "one of which involves maintaining a version field. This allows us to perform conflict resolution, as older data should never overwrite newer data". Meta adds a weakness the page omits: the version is lost if the entry is evicted | none required |
| 68 | Early random refresh: each reader may refresh slightly before expiry, with a chance that rises as expiry approaches; needs no waiting | Going deeper | supported | Vattani et al., introduction: "Each individual request may regenerate the item in cache before its expiration by making an independent probabilistic decision. The probability ... increases as the request time gets closer to the expiration". The paper contrasts this with locking, where other requests wait | none |
| 69 | A 2015 paper shows one simple formula gives the best trade-off between refreshing too early and letting a stampede form, among methods that need no knowledge of the request rate | Going deeper | supported | Vattani et al.: "a simple instantiation ... with the exponential function ... which we demonstrate to be optimal"; Theorem 8 covers "any distribution D that is independent of n", that is "if the algorithm cannot make any guess on the process rate"; it bounds stampede size against early expiration gap. The result is within the paper's model | none |
| 70 | Self-check 1 | Check yourself | supported | Restates claims 2 and 3 | none |
| 71 | Self-check 2: a 95% hit ratio means twenty times the read load; restart a few at a time or limit traffic | Check yourself | supported | 1 ÷ 0.05 = 20, matching the chart. The advice carries the caveat of claim 52 | Apply the claim 52 condition here too |
| 72 | Self-check 3: the empty-cache loop; reduce traffic until the cache refills | Check yourself | supported | Claims 44 and 45; Slack and Facebook both recovered by cutting traffic | none |
| 73 | Brooker post: about 5 minutes; why a cache can make a system less reliable | Read or watch next | supported | About 1,000 words of body. Content as described | none |
| 74 | Slack post: about 12 minutes; the loop in a real system and how they got out | Read or watch next | supported | About 2,900 words, so 12 to 15 minutes. Content as described | none |
| 75 | ABL: about 15 minutes; "the most complete practical overview" | Read or watch next | supported | About 3,300 words. "Most complete" is the project's judgement among the sources read | none |
| 76 | Memcache paper: "The source for leases in caches and much of today's practice" | Read or watch next | supported with a wording fix | The paper says "We introduce a new mechanism we call leases", but its related work says "Our use of leases [18] ... leverages prior research on cache consistency", and reference 18 is Gray and Cheriton's 1989 paper on leases for distributed file cache consistency. So leases in caches are older than this paper, by its own account | "The source for memcache's leases and much of today's practice" |
| 77 | The authors' talk is online; slides read, video not watched | Read or watch next, Sources | supported | The NSDI '13 page offers "View the slides" and a presentation video | none |
| 78 | `minutes: 11` | Front matter | supported | See "Reading time" | none |

## The "Our own reasoning" list

Is everything that is the project's own inference listed?

- Listed and correctly own: the arithmetic; "make the slow thing fast first"
  and the costly-answer examples; delete instead of replace; "almost never"
  for write-behind; the TTL backstop; the 42 and 43 adaptation.
- **Not listed** (claims 4 and 61): cache-aside as the default choice; and the
  synthesis in "Going deeper" that fallback is a benefit only for a latency
  cache and that "both are right".
- Smaller unlisted judgements, which I would not insist on: "Stale is usually
  better than empty" (ABL says it depends on the service); "Fastest" for an
  in-process cache (indirectly supported by the SRE book); "the most complete
  practical overview".

Is anything listed there really from a source?

- "Empty or restart cache servers a few at a time" is partly sourced. The
  memcache paper, section 6.4, describes staged upgrades because of database
  load, and Slack describes sequential restarts as its practice. The item can
  stay in the list, since no source gives it as advice in these words, but it
  should name those two passages, and it needs the condition in claim 52.
- "A TTL as the backstop for the stale-entry race": own. Microsoft's example
  sets an expiry "to prevent it from becoming stale if another service or
  process updates it", which is a neighbouring point, not this one.
- The delete-instead-of-replace reason: own, and honestly described. The
  paper's stated reason (idempotent deletes) is recorded next to it.
- Nothing else in the list is taken from a source.

## Ledger findings

Access levels compared with the research logs
(`research/add-a-cache/written-sources.md` and
`research/add-a-cache/talks-and-incidents.md`).

| Ledger row | Ledger level | Research log | Finding |
|---|---|---|---|
| Amazon Builders' Library, 2019 | full text read | S1 full text | Matches. I read it in full this round. Published 5 December 2019 |
| Brooker, 2021 | full text read | S2 full text | Matches. Read in full this round |
| Microsoft Cache-Aside | full text read | S3 full text | Matches. Read in full this round |
| Nishtala and others, NSDI 2013 | full text read; charts not seen | S4 full text, figures not read | Matches. Every figure the page uses is in running text |
| Bronson and others, HotOS 2021 | full text read | S5 full text | Matches |
| Google SRE book, 2016 | partial read: cold-caching section and other cache passages | S7 partial, same parts | Matches |
| Vattani and others, VLDB 2015 | partial read: introduction, model, results, pseudocode | S6 partial, same parts | Matches |
| Meta, Cache made consistent, 2022 | partial read: first half | S15 partial, first half | Matches. Both passages used are in the first half |
| AWS ElastiCache docs | partial read: lazy loading, write-through and TTL sections | S17 partial, same parts | Matches. The live title is "Caching strategies for Memcached", as the ledger now says |
| Oracle Coherence | partial read: the four pattern sections | S18 partial | Matches |
| Slack, 2022 | partial read: all but the closing lessons | I2 says "full transcript read", by digest plus raw text for two sections | The ledger is the cautious and honest one. **Can be raised**: see below |
| Facebook, 2010 | full text read | I1 full post, raw | Matches. Read in full this round |
| Nishtala, NSDI talk, 2013 | slides read | T1 slides read | Matches. No claim rests on it |

- **Nothing rests on `model memory` or `secondary summary` alone.** The one
  claim with no ledger source is the definition of an index (claim 12), which
  is standard and which I checked against the PostgreSQL manual.
- **No talk is implied to have been watched.** The page says so in two places.
- **Level that can be raised** (fact checker, round 2, 2026-12-24): Slack's
  post. I read the whole post as raw text, including "Learnings". It may be
  recorded as `full text read`.
- **"Used for" corrections:**
  - "Test with the cache switched off" (claim 51) rests on ABL ("We test
    service behavior with caching disabled"; "Run load tests with caches
    disabled"). The ABL row does not list it. The SRE row lists "testing", but
    the SRE passage is about testing gradual against sudden load "because of
    caching effects"; it does not say to test with the cache off. Add
    "testing with the cache off" to the ABL row. This was asked for in round 1
    and not done.
  - ABL row: add "choosing a TTL" (claim 26), "serving the old value on
    errors" (claim 58) and "limiting requests to the database" (claims 29 and
    51). These claims have no other row.
  - Nishtala row: add "stampede defences" (claim 43).
- **The research logs use labels that are not in `docs/sources.md`** ("full
  transcript read" for a blog post, "partial / excerpt read"). The page's
  ledger uses the correct labels, so this is a note for the research files,
  not a finding against the page.

## Honesty rules

- **Copied text:** none found. The page uses no quotation of source text. The
  pseudocode is its own and differs from the Microsoft and ElastiCache
  samples.
- **Copied figures:** none. All three SVGs and the mermaid chart are original
  drawings. The loop diagram shows the same idea as images in Brooker's and
  Slack's posts, which I could not see; the wording in it is the page's own.
- **Invented numbers:** none. The 1 ms and 50 ms inputs are labelled
  illustrative; the chart is labelled derived.
- **Numbers carry their conditions:** yes for the Facebook latency (company,
  year, live systems, percentile, what is included) and for the lease figure
  (a chosen set of keys). The general "typically under a millisecond" leans on
  one measurement (claim 35).
- **Incidents are first-party:** yes, both.

## Link findings

All fourteen distinct links returned HTTP 200 on 2026-12-24 and point to what
the page says.

| Link | Result |
|---|---|
| Zero to Prod, Redis and caching | 200. Chapter "6.7 Redis & caching" |
| Brooker, Caches, Modes, and Unstable Systems | 200 |
| Slack's Incident on 2-22-22 | 200 |
| Amazon Builders' Library, Caching challenges and strategies | 200 after a redirect to the AWS Builder Center copy; same article, author and date. The page now tells the reader about the redirect |
| Scaling Memcache at Facebook, PDF | 200, the paper |
| NSDI '13 talk page | 200. Offers slides and a video |
| Microsoft Cache-Aside pattern | 200 |
| Metastable Failures in Distributed Systems, PDF | 200, the paper |
| SRE book, Addressing Cascading Failures | 200 |
| Optimal Probabilistic Cache Stampede Prevention, PDF | 200, the paper |
| Meta, Cache made consistent | 200 |
| AWS, Caching strategies for Memcached | 200; title matches the ledger |
| Oracle Coherence, Caching Data Sources | 200 |
| Facebook, More Details on Today's Outage | 200 |

The three image paths resolve to files in `content/assets/add-a-cache/`.

## Reading time

The standard counts 200 words a minute and excludes the source ledger. It does
not say whether code, diagram source, alt text and link addresses count.

| What is counted | Words | At 200 a minute |
|---|---|---|
| Everything above "## Sources", as a plain word count | about 2,500 | 12.5 |
| The same, without the mermaid source, the pseudocode, image alt text, link addresses and HTML tags | about 2,290 | 11.4 |

`minutes: 11` is right on the second count, which is the text a reader reads,
and it is in line with the standard's own note that the exemplar is "about
2,250 words and 11 minutes". On the plain count it would be 12 or 13, and the
page would be over the 2,300-word budget. The figure is acceptable. The
standard should say which count is meant, so the number is reproducible.

## What I could not check, and why

- **Figures and diagrams inside the sources.** Text extraction does not show
  them. No claim on the page depends on one.
- **The NSDI talk video, and the slides.** Not watched; the slides were not
  re-read, because no claim rests on the talk.
- **The proofs and experiments in Vattani et al.** The page's claim rests on
  Theorem 8 as stated, which I read.
- **Whether the project's research really found no TTL rule anywhere.** I can
  confirm that the research notes say so and that none of the ledger sources
  gives one. I cannot prove a negative beyond those sources.
- **Whether the Zero to Prod chapter's code runs.** I confirmed the page
  exists and says so.

## Fixes that matter most

1. **Claim 52 (and self-check 2).** "Empty or restart cache servers a few at
   a time" sits directly under an incident in which the restarts were
   sequential and slow and the failure happened anyway. Add the condition:
   slowly enough for each server to refill, and not at the busiest hour.
2. **Claim 76.** The memcache paper is not the source of leases in caches; it
   credits earlier work on file cache consistency. Say "memcache's leases".
3. **Claim 57.** The heading "An error empties the cache" claims more than the
   Facebook post shows, which is clients deleting one key.
4. **Claim 47.** Not all of Slack's cache servers were swapped: "many of
   them", one after another.
5. **Claim 63.** "which lets a system climb out", not "which is how".
6. **Claims 27 and 35.** "normally" straight away; "can answer" in under a
   millisecond, or add a second source.
7. **Ledger.** Credit ABL for testing with the cache off, choosing a TTL,
   serving the old value on errors and limiting requests to the database. Add
   cache-aside as the default and the latency-cache synthesis to the
   own-reasoning list. Slack may be raised to `full text read`.
