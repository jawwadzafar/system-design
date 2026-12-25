# Fact check 2: `how-caches-work`

Page: `content/blocks/how-caches-work.md` ("How does a cache work?"), as revised after
round 1. Checked 2026-12-24 by a second checker.

**Verdict: PASS**

No claim is `not supported`. The one `could not verify` is already labelled on the page
as the researcher's report. Two claims need a wording fix; neither blocks.

Scope: only what `reviews/how-caches-work/changes-after-round-1.diff` changed, plus the
ledger and the "Our own reasoning" list. Unchanged text was not re-checked.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 39 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify (labelled on the page) | 1 |
| own inference (labelled or listed, reasoning holds) | 10 |
| Total | 52 |

## The fixes that remain

Both are wording fixes. Each replacement is no longer than what it replaces.

**1. Claim 14, the content delivery network.** In the layer list, replace

> a shared cache its owner deploys.

with

> a shared cache a service deploys.

and in the MDN ledger row replace "a shared cache its owner deploys" with "a shared
cache a service deploys".

Reason: MDN's point is who deploys it: managed caches "are explicitly deployed by
service developers". Round 1's text said "the service's owner". After the trim, "its
owner" reads as the cache's own owner, which is true of every cache and drops the
condition the source gives.

**2. Claim 48, the "Our own reasoning" bullet on the counters.** Replace

> - The sentence that another key can push a shared counter up, which is why the
>   smallest is taken. The table, the minimum and the rule for raising are the TinyLFU
>   paper's.

with

> - The reason given for taking the smallest counter. That other keys raise a key's
>   counters, the table, the minimum and the rule for raising are the TinyLFU paper's.

Reason: the first half of the sentence is the paper's. Section 3.2 says the counters of
high frequency items "are less likely to be incremented by the majority of low frequency
items", so the paper states that one item's requests raise another's counters. The paper
gives no reason for returning the minimum; that step is ours, and it holds (a shared
counter can only be pushed up, so the smallest is the least inflated).

## How the check was done

Fourteen of the sixteen ledger sources were downloaded again with a plain command-line
request under the tool's default client name, into a new scratch folder, and read as
extracted text (`w3m` for pages, `pdftotext` for PDFs, `ps2pdf` then `pdftotext` for the
Breslau paper). No summarising tool was used. Nothing about this project was in any
request. The research notes and round 1's report were used only to find passages.

Robots files were read first for every host. None refuses AI clients. Marc Brooker's
site and the Wisconsin pages host answer the robots address with not-found, which is
not a refusal. Redis's and Cloudflare's files name AI uses only to allow them. The
Builders' Library address redirected to a copy on another AWS host; that host's robots
file disallows only a profile path. One robots request (Slack's engineering site) got no
answer the first time and answered on the one plain retry, with no rule against the
path. No request for a source was refused, so nothing was worked around.

The department's main host of the Breslau paper was not requested, as instructed. The
paper was read from the file in the author's own directory beside the abstract page, as
in round 1.

Not re-requested, because nothing resting on them changed except cuts: Dormando's post
and the Vattani paper. The VLDB host's robots address still answers with a 403 error
page; I did not request the paper.

Short names: RED (Redis, Key eviction), KER (kernel Concepts overview), RFC (RFC 9111),
MDN, TLF (TinyLFU paper), BRE (Breslau and others), ABL (Amazon Builders' Library
article), FB (Scaling Memcache at Facebook), TW (Twitter cache study), SRE (Google's
book), BRO (Brooker), AEC (ElastiCache guide), CF (Cloudflare), SLK (Slack).

## (a) Round 1 findings, one by one

| Round 1 claim | Finding | Now | Status |
|---|---|---|---|
| 86 | Label "the caller decides" | "whoever fetches decides" | Resolved; see claim 25 |
| 109 | Self-check answer 3, "in the caller" | "Coalescing where the fetch is made" | Resolved; claim 30 |
| 131 | Stampede bullet in the list of ours credited no source | Credits FB, ABL, MDN and CF | Resolved; each credit checked, claim 49 |
| 129 | Redis's victim listed as ours | Wording ours, fact Redis's, quotation exact; ledger row has the use | Resolved; claims 39 and 47 |
| 121 | Bot challenge on the department host | Given as the researcher's report, dated, with the checker not requesting it | Labelled; claim 41 |
| 73 | Caption "the single query is our reading" | "Applying one refill to it is ours." | Resolved; claim 24 |
| 20, 26 | "Both have been measured"; 1/k and skew | Both replacement sentences taken | Resolved; claims 5 and 6 |
| 45, 46 | Counters: which is raised, when halved | Round 1's wording taken, moved to "Going deeper" | Resolved; claims 34 and 35 |
| 6 | Memory against drive | "by that page's figures, a random read" | Resolved; claim 1 |
| 78 | "the values were under 100 bytes" | "the mean value was under 100 bytes" | Resolved; claim 19 |
| 83 | Conditions of the trip times | Round 1's cell taken | Resolved; claim 21 |
| 92 | "Google's defence is" | "One of Google's defences is" | Resolved; claim 23 |
| 110 | "so the cache cannot refill" not in Brooker's text | Bullet added to the list of ours | Resolved; claim 50 |
| 113 | "is disputed" | "Sources differ on how much the eviction rule matters." | Resolved; claim 32 |
| 116 | "never builds the count" | "found traces where items arriving in sparse bursts did not build the count to stay in" | Resolved; claim 37 |
| 128 | α and 1/k bullet credited nothing | Round 1's bullet taken | Resolved; claim 45 |
| 133, 63 | Two framings missing from the list | Both added | Resolved; claim 51 |
| 134 | Closing note rested on the notes | Rests on the sources | Resolved; claim 52 |

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | By that page's figures, a random read from memory is over a thousand times faster than one from a solid-state drive | Before you read | supported | `content/blocks/one-machine.md`: 150 nanoseconds against 200 microseconds, "about 1,300 times" | |
| 2 | A file write waits in the operating system's cache | Before you read | supported | `content/blocks/how-databases-work.md`: the data first sits in caches, the operating system's among them, until a flush | |
| 3 | Step 14, on replication: a copy can lag its original | Before you read | supported | `content/blocks/replication.md`: "A follower is a moment behind"; "replication lag" | |
| 4 | The favourites change over time, "so what was asked for lately is a better guide than what was popular long ago. This page calls that recency" | How it works 1 | own inference | Listed as ours, with the paper's half credited. TLF section 1: the distribution "change[s] over time. This phenomenon is also known as 'time locality'". The clause and the name are the page's and are said to be. Holds: TLF says LRU "relies on the 'time locality' property" | |
| 5 | Skew has been measured, and so has how soon repeats come | How it works 1 | supported | BRE section II for skew; section I for the 1/k property, observed by Rizzo and others and Cao and others | |
| 6 | The paper shows that skew alone can produce this | How it works 1 | supported | BRE section I: "if one assumes that web page requests are independent and the probability that a page is accessed follows a Zipf-like distribution then the three asymptotic properties listed above all follow"; 1/k is the third. Section III gives d(k) ≈ 1/(k ln N) at α = 1, and "qualitatively similar" behaviour below 1. "Can" is the right strength | |
| 7 | The hit ratio is hits ÷ (hits + misses) | How it works 2 | supported | RED: `keyspace_hits / (keyspace_hits + keyspace_misses) * 100`. The sentence on Redis's two counters was cut from the page and from the ledger row | |
| 8 | The two worked lines; a miss is 51 ms: 1 ms lookup plus a 50 ms query; "Saving the copy is a third trip, which we do not count" | How it works 2 | own inference | Listed as ours ("leaving the third trip out of it"). Redone: 0.9 + 5.1 = 6; 0.99 + 0.51 = 1.5. The third trip is AEC's: "Each cache miss results in three trips", the third "Writing the data to the cache" | |
| 9 | At a hit ratio of zero the example averages 51 ms before the third trip is counted, against 50 ms with no cache | What it costs | own inference | Listed as ours. 0 × 1 + 1 × 51 = 51. Now agrees with the three trips in the same bullet: the figure for a miss is reconciled | |
| 10 | The processor: the kernel's documentation describes its cache of memory address translations | How it works 3 | supported | KER: "CPUs maintain a cache of such translations called Translation Lookaside Buffer" | |
| 11 | The databases step met the page cache under writes | How it works 3 | supported | As claim 2; KER for reads | |
| 12 | Inside the program: a table in its own memory, one copy for each server, empty on a new server | How it works 3 | supported | ABL: "a new server launches with a completely empty cache"; round 1 claim 43 for the rest, wording only changed | |
| 13 | The browser: a private cache, serving one user | How it works 3 | supported | RFC section 1: a private cache "is dedicated to a single user". MDN: "tied to a specific client — typically a browser cache". The credit to the standard was cut; the ledger row still names the use | |
| 14 | A content delivery network: a shared cache its owner deploys | How it works 3 | supported with a wording fix | MDN, "Managed caches": "explicitly deployed by service developers ... Examples include reverse proxies, CDNs". "Its owner" no longer says whose | Fix 1 above |
| 15 | TinyLFU's counts are approximate and fade over time | How it works 4 | supported | TLF section 3.1: it "approximates them in a highly efficient manner"; "a freshness mechanism in order to keep the history recent and remove old events" | |
| 16 | A TTL in seconds; after it a read is treated as a miss | How it works 5 | supported | AEC: "an integer value that specifies the number of seconds until the key expires"; "treated as though the key is not found". The comparison with DNS answers is gone from the page | |
| 17 | Writing through: the Amazon guide lists two costs, entries nobody reads and a new server lacking an entry until next written | How it works 5 | supported | AEC, "The disadvantages of write-through", lists exactly two: "Missing data" and "Cache churn". The two trips for a write sit under its advantages; the page and the ledger no longer mention them | |
| 18 | "Choosing among them is a decision page", with its link | How it works 5 | supported | `content/decisions/add-a-cache.md` exists and covers the expiry, the delete on write and write-through | |
| 19 | A 2020 study of Twitter's in-memory caches: its cache server kept 49 bytes of metadata for each entry; in a quarter of workloads the mean value was under 100 bytes | What it costs | supported | TW, OSDI 2020, section 2.3: "In Twemcache, this per-object metadata is 49 bytes"; section 4.6.1: "25% of workloads show value size smaller than 100 bytes", of each cluster's mean | |
| 20 | Skew in in-memory caches: α mostly 1 to 2.5; Twitter, 2020; week-long traces of 54 clusters | Rough numbers | supported | TW section 4.5: "most of the α values are in the range from 1 to 2.5"; section 3.1: "week-long unsampled traces from two instances of each Twemcache cluster"; section 3.2: "we focused on the 54 largest caches" | Ledger: see the Twitter row below |
| 21 | One trip to a shared cache; Facebook, 2013; at production web servers, over 7 days; includes decoding the reply | Rough numbers | supported | FB section 7: "data from servers that are running in production"; 7.1 "Measurements at the Web Server": the latency "includes ... the cost of deserialization and decompression. Over 7 days the median request latency is 333 microseconds ... 1.135ms" | |
| 22 | Google's book: when a cache is completely empty, 100% of requests are costly | How it fails 1 | supported | SRE: "when the cache is completely empty, 100% of requests are costly". The sentence on a restart was cut from the page and the ledger | |
| 23 | One of Google's defences is to add load slowly | How it fails 1 | supported | SRE lists three strategies; the third: "slowly increase the load. The initially small request rate warms up the cache". Facebook's warm-up of a cold cluster is gone from the page and the ledger | |
| 24 | Caption: the 30 is the paper's example; applying one refill to it is ours | Stampede picture | own inference | Listed as ours. The paper's sentence on load slowing each recomputation was cut from the page and from the Vattani row | |
| 25 | "Coalescing: whoever fetches decides" | How it fails 2 | own inference | A fair summary, and listed as ours ("Setting the two stampede defences side by side by who decides"), with ABL credited there for its half. ABL: "the servers or external cache ensure that only one pending request is out", and it names "caching libraries" and "external inline caches (such as Nginx or Varnish)". In both cases the party that holds requests back is the one that makes the fetch: the server's own process, or a cache that stands in the path. MDN's cache "will forward a single request on behalf of itself to the origin". No source uses the words; the page does not say one does | |
| 26 | The Amazon article's rule is that the servers, or an external cache, make sure only one request is pending for each uncached key | How it fails 2 | supported | ABL, "Other considerations": "we use request coalescing, where the servers or external cache ensure that only one pending request is out for uncached resources", said of "requests that need the same uncached downstream resource" | |
| 27 | A second request for that key starts no fetch of its own: it waits and is given the first one's result | How it fails 2 | supported | Not in ABL, and the page does not say it is: the next sentence gives it to MDN. MDN: "the intermediate cache will forward a single request ... which can then reuse the result for all clients". CF states the waiting outright: "The remaining requests wait for the first request to complete, after which the response is streamed to all waiting requests" | |
| 28 | MDN's web documentation describes a shared HTTP cache doing this for every client waiting | How it fails 2 | supported | MDN, section "Request collapse": "if multiple identical requests arrive at a shared cache at the same time, the intermediate cache will forward a single request on behalf of itself to the origin, which can then reuse the result for all clients. This is called request collapse." It is said of a shared cache, "primarily located before the origin server"; not of a private (browser) cache. The picture's alt text: the cache "shares back to all clients" | |
| 29 | A lease: this is the token of the stale set, with a limit added; one for a key at most once every 10 seconds by default | How it fails 2 | supported | FB section 3.2.1: "A slight modification to leases also mitigates thundering herds. Each memcached server regulates the rate at which it returns tokens. By default ... only once every 10 seconds per key" | |
| 30 | Self-check 3: "Coalescing where the fetch is made, or a lease from the cache server, lets one request refill it while the others wait" | Check yourself | supported | Agrees with claims 25 to 29. CF and FB both state the waiting | |
| 31 | Reworded only: "In the Amazon article's telling"; "Marc Brooker, in a 2021 post"; "Slack's account ... shows it"; "Queries timed out" | How it fails 3 | supported | ABL: "the database is scaled down ... a cold or otherwise unavailable cache ... a surge of traffic to downstream services". BRO is dated 27 Aug 2021. SLK: "Most queries ... were timing out, which meant that the cache could not be filled" | |
| 32 | "Sources differ on how much the eviction rule matters." | Going deeper | own inference | Listed as ours, with the reason (the two papers compare different pairs of rules) | |
| 33 | TinyLFU's counts live in a compact table of counters that keys share, which keeps memory low | Going deeper | supported | TLF abstract: "TinyLFU is very compact and light-weight as it builds upon Bloom filter theory". Section 1: the meta-data "can fit in a single memory page". Section 3.2: a counting Bloom filter, where a popular item's counters can be "incremented by the majority of low frequency items", so items share counters. Section 2.2 (outside the ledger's read list; I read it): such sketches "consume a compact size" and "there is no need to store keys in the frequency histogram" | Ledger: see the TinyLFU row below |
| 34 | Each key is hashed several ways, and each hash picks one counter. The smallest is the key's estimate, and a request raises only the smallest | Going deeper | supported | TLF section 3.2: Estimate calculates "k different hash values for the key. Each hash value is treated as an index ... The minimal value of these counters is the returned value". Add "reads all k counters and only increments the minimal counters"; with {2, 2, 5} both 2s rise | |
| 35 | All counters are halved after a set number of requests, so old popularity fades | Going deeper | supported | TLF section 3.3: "Every time we add an item ... we increment a counter. Once this counter reaches the sample size (W), we divide it and all other counters in the approximation sketch by 2" | |
| 36 | Another key can push a shared counter up, which is why the smallest is taken | Going deeper | own inference | Listed as ours. The reasoning holds. The first half is in the paper (section 3.2); the list should say so | Fix 2 above |
| 37 | The paper found traces where items arriving in sparse bursts did not build the count to stay in; Caffeine therefore puts a small LRU window in front that admits everything | Going deeper | supported | TLF section 4: "traces that include 'sparse bursts' ... items belonging to new bursts do not manage to build enough frequency to remain in the cache"; "Any arriving item is always admitted to the window cache" | |
| 38 | Self-check 1: "Skew and recency" | Check yourself | supported | Uses the two names as the page defines them (claim 4) | |
| 39 | Ledger, Redis row: "the hit ratio formula"; "older keys evicted only probabilistically" | Sources | supported | RED: "The Redis LRU algorithm will instead only probabilistically expire the older keys" | |
| 40 | Ledger, TinyLFU row: uses reworded; the opening of 3.4.1 "read by the fact checker, 2026-12-24" | Sources | supported | Matches round 1's report. Every use in the row is in a section the row lists | |
| 41 | Ledger, Breslau row: "The researcher reports that on 2026-12-24 that host answered a plain request with a bot challenge; it was not retried, and the fact checker did not request it" | Sources | could not verify | I did not request that host, as instructed. The wording matches the research log (date of access 2026-12-24; "answered the plain request with an empty reply and a bot challenge. I did not retry that host"). The abstract page's one link does point at the department's main host. It is given as the researcher's observation, with its date | Keep as worded |
| 42 | Ledger, Breslau row: section II.A read by the fact checker; uses "the rule at α = 1 and a larger α concentrating requests" and "skew alone producing it" | Sources | supported | BRE section II.A: "a larger α increases Ψ(k), meaning more requests are concentrated on a few hot documents"; section I for the rest (claim 6) | |
| 43 | Ledger, other changed rows: ABL "the servers or an external cache keeping one pending request for each key"; Vattani "The stampede, and the example"; FB "a cold cluster's poor hit rates"; SRE "adding load slowly as one defence"; Brooker "full text read; four pictures not seen (completed by the fact checker, 2026-12-24)"; AEC "writing through and two of its costs" | Sources | supported | Each matches the page as it now stands and the source. FB section 4.3: "the caches will have very poor hit rates". I read Brooker's whole text too: about 1,200 words, four pictures | |
| 44 | Own list, bullet 1: adds "leaving the third trip out of it" | Our own reasoning | own inference | Ours. AEC states the trip; leaving it out of the example is the page's choice | |
| 45 | Own list, α bullet: the example is ours; the rule and "temporal locality" are the Breslau paper's | Our own reasoning | supported | BRE section I: "web traces exhibit excellent temporal locality"; the strict law is "proportional to 1/i" with α = 1; section II.A as claim 42 | |
| 46 | Own list, recency bullet: the name and the clause are ours; "The paper says the distribution changes over time" | Our own reasoning | own inference | As claim 4. The credit is right | |
| 47 | Own list, Redis bullet: the wording is ours, the fact Redis's, with a quotation | Our own reasoning | supported | The eight quoted words match RED exactly | |
| 48 | Own list, counter bullet: the whole sentence listed as ours | Our own reasoning | supported with a wording fix | TLF section 3.2 states that other items increment an item's counters. Only the reason for taking the minimum is ours | Fix 2 above |
| 49 | Own list, stampede bullet: the side-by-side, the twenty servers, one refill applied to the 30, and 17 ÷ 1.3 are ours; FB, ABL, MDN and CF credited for the parts | Our own reasoning | supported | FB: "Each memcached server regulates the rate at which it returns tokens". ABL: "the servers or external cache". Single request: MDN "forward a single request"; ABL "only one pending request"; CF "Only the first request is forwarded to the origin". CF's limit: "at a single Cloudflare data center". 17 ÷ 1.3 = 13.08 | |
| 50 | Own list, Brooker bullet: "so the cache cannot refill" is ours; his text gives the higher load, the lower output and a cache that "is empty, and stays empty"; Slack states the step | Our own reasoning | supported | BRO: "load on the backend database is higher ... goodput may be lower"; "a sad loop, where the cache is empty, and stays empty", followed by a picture with no alt text. SLK as claim 31 | |
| 51 | Own list, wording bullet: adds the grouping of three mechanisms and the lead on the eviction rule | Our own reasoning | own inference | Both are the page's own framings and are now listed | |
| 52 | Closing note: Redis's page shows a sample size of 5 only as an example; Slack's account does not say how long the incident lasted | Sources, closing note | supported | RED: `maxmemory-samples 5` once, as the directive's example, and "5 samples" in the comparison of versions; never called the default. SLK: the whole text has no duration and no clock time. The Builders' Library address did redirect to a copy on another AWS host | |

## The "Our own reasoning" list, both directions

**Listed as ours, but stated by a listed source.** One part of one bullet: that another
key can push a shared counter up (claim 48). The paper says it in section 3.2. Wording
fix 2; not a blocker, because the bullet already credits the table, the minimum and the
rule for raising to the paper, and the reason for the minimum is ours.

The three points the brief named are now credited to their sources and each credit
holds: the server regulating lease tokens (FB), the single request (MDN, ABL, CF), and
Redis's victim not being the oldest (RED).

**On the page as the page's own, but not in the list.** Nothing new. The heading
"whoever fetches decides" is covered by the bullet on who decides. The unattributed
sentence that a second request waits and is given the first one's result is not ours:
MDN and CF state it, and the page gives it to MDN in the next sentence. The Cloudflare
ledger row ("Named only in the note below") stays true.

**Listed as ours, and nothing I read states it.** The third trip left out of the
example, the name "recency" and its clause, the reason for taking the smallest counter,
the side-by-side of the two defences, the twenty servers, one refill applied to the 30,
and the step in Brooker's loop.

## Ledger findings

- **Nothing cut is still listed.** Searched the page for each: the warm-up of a cold
  cluster from a warm one (gone from the text and from the Facebook row, which now has
  "a cold cluster's poor hit rates" for the sentence that remains), the comparison with
  DNS answers and any pointer to step 9 (gone), the "two trips" for a write (gone from
  the text; the AEC row now says "two of its costs"), a restart as a cause (gone from
  text and SRE row), load slowing each recomputation (gone from text and Vattani row),
  Redis's two counters (gone from text and row). The "Read next" line for the Facebook
  paper still says "cold clusters", which is a description of the paper, not a claim.
- **Access levels** match the research log and round 1's report for every changed row.
  No claim rests on `model memory` or `secondary summary`. No talk or video is implied
  to have been watched.
- **Twitter row.** The new condition "week-long traces" is in section 3.1, which the
  row's list of parts read does not name (it names 3.2, which gives the 54 clusters).
  I read 3.1. The row may add "3.1 (read by the fact checker, round 2, 2026-12-24)".
- **TinyLFU row.** I also read section 2.2, which gives the plainest support for the
  compact table (claim 33). The row may add "2.2 (read by the fact checker, round 2,
  2026-12-24)". Claim 33 stands without it, on the abstract and sections 1 and 3.2.
- **MDN row.** Change "a shared cache its owner deploys" with fix 1. The rest holds;
  the page is still "last modified on Aug 14, 2026".
- **Breslau row.** Honest as worded (claim 41). It names the copy read and reports the
  linked host's answer as the researcher's observation with its date.
- **Honesty rules.** No new quotation beyond the eight words of Redis's and the five of
  Brooker's, both marked and exact. No new number without its conditions: the new row
  for α carries the year, the trace length and the count of clusters.

## Link findings

- The fourteen source links I requested resolve (status 200) and lead to the work
  named. The Builders' Library link redirects to a copy on another AWS host, as the
  closing note says. The Twitter paper's link redirects to the publisher's file host.
- The links to Dormando's post and the Vattani paper were not requested again; they are
  unchanged since round 1, which found them resolving on the same day.
- Internal links resolve: `one-machine.md`, `how-databases-work.md`,
  `../decisions/add-a-cache.md`, and `content/blocks/replication.md` exists for the
  unlinked "Step 14".

## What could not be checked, and why

- Whether the department's main host answers with a bot challenge (claim 41): not
  requested, by instruction. The page labels it as the researcher's report.
- Anything that exists only in a picture: Brooker's two loop diagrams and the charts in
  the TinyLFU, Twitter and Breslau papers. The page says so and no changed claim rests
  on one.
- Unchanged text, by the scope of this round.
