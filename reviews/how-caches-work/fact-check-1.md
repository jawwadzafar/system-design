# Fact check 1: `how-caches-work`

Page: `content/blocks/how-caches-work.md` ("How does a cache work?"), with the two
pictures in `content/assets/how-caches-work/` and the Mermaid diagram in the page.
Checked 2026-12-24.

**Verdict: FAIL**

Four claims are `not supported`, from three findings. None is a wrong fact about caches.
All are about who said what in the stampede section and in the "Our own reasoning" list:

1. The label "Coalescing: the caller decides" (claim 86, repeated in self-check answer 3,
   claim 109). The Amazon article cited in the same bullet says "the servers or external
   cache" do the coalescing, and the MDN example in the same bullet is a cache doing it.
2. The "Our own reasoning" bullet on the stampede defences (claim 131). It lists the
   who-decides framing and the single query as ours with no credit. The Facebook paper
   states the lease half, and three listed sources state the single request.
3. The "Our own reasoning" bullet on Redis's victim (claim 129). Redis's own page states
   that fact.

Every fix is written out below as replacement wording. Fourteen more claims need a wording
fix. All arithmetic, every bar of the chart, both halves of the stampede timeline and the
Mermaid diagram were redone and hold. Every "no passage we read gives" sentence holds
against the texts I read. No claim rests on a source the notes mark `could not access` or
left out.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 82 |
| supported with a wording fix | 14 |
| not supported | 4 |
| could not verify | 1 |
| own inference (labelled or listed, reasoning holds) | 33 |
| Total | 134 |

The one `could not verify` (claim 121) is the ledger's statement that the department's
main host answered with a bot challenge. I was told not to request that host, so I did
not. It is a statement about the research, already worded as such, and does not block.

## How the check was done

All sixteen sources in the ledger were downloaded again with a plain command-line request
under the tool's default client name, and read as extracted text (`w3m` for pages,
`pdftotext` for PDFs, `ps2pdf` then `pdftotext` for the Breslau paper). No summarising
tool was used. The research notes were used only to find passages.

The robots file of every host was read first. None refuses AI clients for the paths used.
Redis's and Cloudflare's files name AI uses only to allow them. Three hosts (the kernel
documentation, the Wisconsin pages host, Marc Brooker's site) answer the robots address
with not-found. The VLDB host answers its robots address with a 403 error page, which is
not a policy; the paper itself was served to the plain request. The Builders' Library
address redirected to a copy on another AWS host, whose robots file has no rule against
the path. No request for a source was refused, so nothing was worked around.

The Breslau paper was read from the file `zipf-like.ps.gz` in the author's own directory
on the Wisconsin pages host, beside the abstract page. The abstract page's own link points
at the department's main host. I did not request that host.

Not fetched: Drepper's paper on memory, the personal-site account of the 2016 Twitter
incident, the conference talk of unconfirmed year, the paid books. I read only the robots
files of the two hosts the ledger says refuse Drepper's paper: the author's host disallows
everything, and the other copy's host disallows named AI clients. Both statements hold.

Short names used below: RED (Redis, Key eviction), DOR (Dormando), KER (kernel Concepts
overview), RFC (RFC 9111), MDN, TLF (TinyLFU paper), BRE (Breslau and others), ABL (Amazon
Builders' Library article), VAT (Vattani and others), FB (Scaling Memcache at Facebook),
TW (Twitter cache study), SRE (Google's book, the chapter on cascading failures), BRO
(Brooker), AEC (ElastiCache guide), CF (Cloudflare), SLK (Slack).

## The fixes that matter most

**1. Claim 86, blocker. The coalescing label.** Replace

> - **Coalescing: the caller decides.**

with

> - **Coalescing: whoever fetches decides.**

Reason: ABL, cited in that bullet for the rule, says "we use request coalescing, where the
servers or external cache ensure that only one pending request is out for uncached
resources". MDN's example in the same bullet is a shared cache collapsing requests. The
page's own next sentence says "one process or one cache". "The caller" covers only half of
what the bullet's two sources describe.

**2. Claim 109, same blocker in self-check answer 3.** Replace

> Coalescing in the caller, or a lease from the cache server, lets one request refill it
> while the others wait.

with

> Coalescing where the fetch is made, or a lease from the cache server, lets one request
> refill it while the others wait.

**3. Claim 131, blocker. The "Our own reasoning" bullet on the stampede.** Replace the
bullet that begins "Sorting the two stampede defences by who decides" with

> - Setting the two stampede defences side by side by who decides, the twenty servers
>   that can still send twenty queries, applying one refill to the paper's 30 requests in
>   the picture, and dividing 17 by 1.3. The parts are the sources': the Facebook paper
>   says each cache server regulates the tokens it returns, the Amazon article says the
>   servers or an external cache coalesce, and MDN, the Amazon article and Cloudflare's
>   documentation each state the single request. Cloudflare's documentation also states
>   one limit: it collapses requests within each data centre.

Reason: FB section 3.2.1 says "Each memcached server regulates the rate at which it
returns tokens", which is "the cache server decides". MDN says the cache "will forward a
single request"; CF says "Only the first request is forwarded to the origin"; ABL says
"only one pending request". Only the comparison, the twenty servers, the application to
the 30 and the division are ours.

**4. Claim 129, blocker. The "Our own reasoning" bullet on Redis.** Replace

> - The sentence that Redis's victim may not be the oldest in the cache.

with

> - The wording of the sentence that Redis's victim may not be the oldest in the cache.
>   The fact is Redis's: its page says the algorithm "will instead only probabilistically
>   expire the older keys".

And in the Redis ledger row, add to "Used for": "older keys evicted only
probabilistically".

**5. Claim 73, the caption under the stampede picture.** Replace

> *The 30 is the paper's example. The single query is our reading.*

with

> *The 30 is the paper's example. Applying one refill to it is ours.*

**6. Claims 20 and 26, the two patterns.** Replace "Both have been measured." with

> Skew has been measured, and so has how soon repeats come.

and after "Soonest is likeliest." add

> The paper shows that skew alone can produce this.

Reason: the second pattern the page takes from TLF is that favourites change over time.
The 1/k finding does not measure that. BRE section I says that if requests "are
independent" and follow a Zipf-like distribution "then the three asymptotic properties
listed above all follow", and 1/k is the third. So the page's evidence for recency is,
by its own source, a consequence of skew.

**7. Claims 45 and 46, the TinyLFU counters.** Replace

> Each key is hashed several ways, each hash picks one counter to raise, and the smallest
> of a key's counters is its estimate. Every counter is halved at intervals, so old
> popularity fades.

with

> Each key is hashed several ways, and each hash picks one counter. The smallest of them
> is the key's estimate, and a request raises only the smallest. All counters are halved
> after a set number of requests, so old popularity fades.

Reason: TLF section 3.2 describes the add as one that "reads all k counters and only
increments the minimal counters". Section 3.3 halves when a count of added items "reaches
the sample size (W)": a number of requests, not a length of time.

The remaining wording fixes are in the claims table.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A cache trades freshness for speed; a smaller, faster copy of answers dear to fetch | Summary, short version | own inference | Listed as ours (wording of the short version). Holds: TLF section 1 "a memory that is faster and/or closer"; ABL "Cached data necessarily grows inconsistent with the source over time" | |
| 2 | It works because a few items draw most requests and an item asked for a moment ago is likely to be asked again | Short version | own inference | Wording listed as ours. Holds: TLF section 1; BRE section I; BRO states the same two assumptions ("temporal or spatial locality", "key distribution isn't uniform") | |
| 3 | Being small it must choose what to throw out; being a copy it can be out of date | Short version | own inference | Wording listed as ours. Holds from TLF and AEC ("data in the cache can become stale") | |
| 4 | The share of requests it answers is its hit ratio | Short version | supported | TLF section 1: "The ratio between the number of cache hits and the total number of data accesses" | |
| 5 | Every hit is work the store no longer does, and may no longer be able to do | Short version | own inference | Wording listed as ours. Holds: ABL "the database is scaled down"; SRE on capacity caches | |
| 6 | One-machine page: a read from memory is over a thousand times faster than a random read from a solid-state drive | Before you read | supported with a wording fix | `content/blocks/one-machine.md`: 150 nanoseconds on average for 64 bytes against 200 microseconds for the slowest 1 in 100 for 8 KiB, "about 1,300 times". Both reads are random, and the two figures are an average against a slow tail | Replace with "by that page's figures, a random read from memory is over a thousand times faster than one from a solid-state drive." |
| 7 | Databases page: a query costs page reads, and a file write sits in the operating system's cache until flushed | Before you read | supported | `content/blocks/how-databases-work.md`: "the data first sits in caches: the operating system's ..."; B-tree page reads | |
| 8 | Step 14, on replication: a copy can be behind its original | Before you read | supported | `docs/topic-map.md` row 14; `content/blocks/replication.md` "A follower is a moment behind" | |
| 9 | A cache keeps copies of answers somewhere smaller and faster, usually in memory; the store behind is most often a database | In plain words | supported | TLF section 1; BRO: "The most common use of caches in distributed systems is to reduce load on a data store, like a database" | |
| 10 | Entry, key, hit, miss; on a miss the answer is fetched and a copy saved | In plain words | supported | FB section 2: on a miss the web server "retrieves the data from the database ... and populates the cache"; TLF section 1 for hit and miss | |
| 11 | Mermaid diagram: read, entry check, hit returns the copy; miss asks the store, saves a copy, returns | In plain words | supported | Matches claim 10 and FB section 2. Walked both branches: every node has a way out, and the labels agree with the text | |
| 12 | Redis says entries are copies of data stored durably elsewhere, so usually safe to discard when memory runs short | In plain words | supported | RED: "Since cache entries are copies of persistently-stored data, it is usually safe to evict them when the cache runs out of memory" | |
| 13 | Redis is a widely used cache server | In plain words | supported | RED: "Redis is commonly used as a cache" | |
| 14 | Builders' Library is Amazon's engineering articles; it says if every request needs a unique result the hit rate is negligible | In plain words | supported | ABL: "unique-per-request results, then a cache would have a negligible hit rate and the cache does no good" | |
| 15 | A 2015 paper on TinyLFU names two patterns | How it works 1 | supported | TLF, arXiv version 2 dated 3 Dec 2015, section 1 | |
| 16 | Quotation: "a small number of objects are much more likely to be accessed than other objects" | How it works 1 | supported | TLF section 1, exact | |
| 17 | The other is that the favourites change over time | How it works 1 | supported | TLF section 1: the distribution "change[s] over time. This phenomenon is also known as 'time locality'" | |
| 18 | Heading: a few items draw most requests, and recent ones come back | How it works 1 | supported | TLF section 1; BRE section I; BRO | |
| 19 | A 1999 paper by Lee Breslau and colleagues studied six traces at web proxies from 1996 to 1998 | How it works 1 | supported | BRE section II lists six traces. Five carry dates, from 29 August 1996 to mid June 1998. The Pisa trace is undated in the passage | |
| 20 | Both have been measured | How it works 1 | supported with a wording fix | Skew is measured (claim 21). The second measurement is of how soon repeats come, not of favourites changing, and BRE says it follows from skew | Fix 6 above |
| 21 | Rank i requested in proportion to 1/i^α, α between 0.64 and 0.83 | How it works 1 | supported | BRE section II: "ranging from 0.64 to 0.83"; Table I: 0.77, 0.78, 0.83, 0.69, 0.73, 0.64. Fitted "excluding the top 100 documents" | |
| 22 | At α = 1 the tenth page draws a tenth of the requests of the first | How it works 1 | own inference | Listed as ours. Redone: 1 ÷ 10¹ = 0.1. BRE states the rule: Zipf's law is "proportional to 1/i", "for which α = 1" | See claim 128 |
| 23 | A larger α falls faster | How it works 1 | supported | BRE section II.A: "a larger α increases Ψ(k), meaning more requests are concentrated on a few hot documents". Not in the ledger row or the list of ours | See claim 128 |
| 24 | A 2020 study of Twitter's in-memory caches found α mostly between 1 and 2.5 | How it works 1 | supported | TW section 4.5: "most of the α values are in the range from 1 to 2.5". Same meaning of α as BRE: the slope of the frequency-rank curve | |
| 25 | The 1999 paper reports from earlier studies that the chance of a repeat k requests after the last is roughly proportional to 1/k | How it works 1 | supported | BRE section I: "The probability that a document will be referenced k requests after it was last referenced is roughly proportional to 1/k", from Rizzo and others and Cao and others | |
| 26 | Soonest is likeliest | How it works 1 | own inference | Listed as ours. Holds: 1/k is largest at the smallest k. BRE's own gloss is "web traces exhibit excellent temporal locality". BRE also derives 1/k from skew with independent requests | Fix 6 above; see claim 128 |
| 27 | Hit ratio is hits ÷ (hits + misses); Redis reports both counters | How it works 2 | supported | RED: `keyspace_hits / (keyspace_hits + keyspace_misses) * 100`, both from `INFO stats` | |
| 28 | No passage we read states the formula for the average | How it works 2 | supported | Searched all sixteen texts. Nearest: SRE footnote, a cache lowers "the average response time when the query is servable from cache". No formula | |
| 29 | average = h × hit time + (1 − h) × miss time | How it works 2 | own inference | Labelled "the arithmetic is ours" and listed. Follows from the definition | |
| 30 | A hit 1 ms; a miss 51 ms: 1 ms lookup plus a 50 ms query | How it works 2 | own inference | Listed as ours. Introduced with "Suppose". 1 + 50 = 51 | |
| 31 | h = 0.90: 0.9 × 1 + 0.1 × 51 = 6 ms | How it works 2 | own inference | Redone: 0.9 + 5.1 = 6.0 | |
| 32 | h = 0.99: 0.99 × 1 + 0.01 × 51 = 1.5 ms | How it works 2 | own inference | Redone: 0.99 + 0.51 = 1.50 | |
| 33 | The average hides the misses: at 99% hits one request in a hundred still takes 51 ms | How it works 2 | own inference | Listed as ours. Holds | |
| 34 | The store sees only the misses: load is request rate × (1 − h) | How it works 2 | own inference | Listed as ours, with TW credited for the idea in words. TW section 4.1: "it is the highest miss ratio (and request rate) that decides the QPS requirement of the backend" | |
| 35 | At 1,000 a second, 90% hits leave 100 and 99% leave 10 | How it works 2 | own inference | Redone: 1,000 × 0.10 = 100; 1,000 × 0.01 = 10 | |
| 36 | Nine more points cut the store's work ten times | How it works 2 | own inference | 100 ÷ 10 = 10 | |
| 37 | A fall from 99% to 98% doubles it | How it works 2 | own inference | 1,000 × 0.02 = 20; 20 ÷ 10 = 2 | |
| 38 | Chart alt text and bars: 1,000 at 0%, 500 at 50%, 100 at 90%, 50 at 95%, 10 at 99% | Chart, alt text, SVG `desc` | own inference | Each recomputed as 1,000 × (1 − hit ratio): 1,000, 500, 100, 50, 10. Bar widths at 0.21 units a request: 210, 105, 21, 10.5, 2.1; the SVG draws 206 + 4, 101 + 4, 17 + 4, 6.5 + 4 (rounded end of radius 4) and a 2.1 rectangle. All five match their labels | |
| 39 | Chart note "From 90% to 99%: a tenth of the work"; footer "Derived: 1,000 × (1 − hit ratio). Not measured."; caption "Our arithmetic, not a measurement" | Chart | own inference | 10 ÷ 100 = a tenth. Labelled as derived three times. The bracket spans the 90% to 99% rows | |
| 40 | Heading: caches sit at every layer between the processor and the user | How it works 3 | own inference | Listed as ours. Each layer below has its own source | |
| 41 | The Linux kernel's documentation describes a processor cache of memory address translations | How it works 3 | supported | KER: "CPUs maintain a cache of such translations called Translation Lookaside Buffer" | |
| 42 | File data that has been read stays in the page cache so later reads avoid the disk; step 12 met it under writes | How it works 3 | supported | KER: "Whenever a file is read, the data is put into the page cache to avoid expensive disk access on the subsequent reads". Step 12 is the databases page | |
| 43 | Inside the program: a table in its own memory; each server has its own copy; a new server starts empty | How it works 3 | supported | ABL: "an in-memory hash table"; "inconsistent from server to server"; "a new server launches with a completely empty cache" | |
| 44 | A shared cache server such as Redis or Memcached: one copy for all servers, a network trip away | How it works 3 | supported | ABL: "a separate fleet, for example using Memcached or Redis"; "holds the value used by all servers in the fleet" | |
| 45 | TinyLFU counters: each hash picks one counter to raise; the smallest is the estimate | How it works 4 | supported with a wording fix | TLF section 3.2. The estimate is right ("The minimal value of these counters is the returned value"). The add is not: it "reads all k counters and only increments the minimal counters" | Fix 7 above |
| 46 | Every counter is halved at intervals, so old popularity fades | How it works 4 | supported with a wording fix | TLF section 3.3: "Once this counter reaches the sample size (W), we divide it and all other counters in the approximation sketch by 2". The interval is a count of requests, not time. "Every counter" is right. The division rounds down (3 becomes 1) | Fix 7 above |
| 47 | The browser is a private cache in the HTTP standard's words: it serves one user | How it works 3 | supported | RFC section 1: a private cache "is dedicated to a single user; often ... deployed as a component of a user agent" | |
| 48 | A content delivery network is a shared cache of responses that the service's owner deploys; a later step | How it works 3 | supported | MDN: managed caches "are explicitly deployed by service developers", "Examples include reverse proxies, CDNs". Topic map step 31 | |
| 49 | A cache is smaller than the data, so it fills; admitting an entry means removing one: eviction | How it works 4 | supported | TLF section 1: "when the memory reserved for the cache becomes full, deciding which items should be evicted" | |
| 50 | LRU evicts the entry whose last use is oldest | How it works 4 | supported | TLF section 1: "the least recently accessed item is evicted" | |
| 51 | The textbook build is a linked list: to the head when added or read, victim off the tail | How it works 4 | supported | DOR: "a standard doubly linked list ... New items are inserted into the head, evictions are popped from the tail. If an item is accessed, it is ... re-linked into the head" | |
| 52 | The TinyLFU paper says LRU adapts by itself when the favourites shift | How it works 4 | supported | TLF section 1: LRU "automatically adapts to temporal changes in the data access patterns" | |
| 53 | LFU counts uses and evicts the lowest count | How it works 4 | supported | TLF section 1: "the n most frequently used items thus far are kept in the cache" | |
| 54 | While popularity stays put, LFU gives the highest hit ratio | How it works 4 | supported | TLF section 1: "When the probability distribution ... is constant over time, it is easy to show that ... LFU yields the highest cache hit ratio" | |
| 55 | LFU's weaknesses: counts cost memory; an entry popular last week keeps its place | How it works 4 | supported | TLF section 1: "large and complex meta-data"; the video "extremely popular on a given day" and not accessed "a few days later". "Last week" is the page's example | |
| 56 | Redis keeps no true LRU order because it costs more memory | How it works 4 | supported | RED: "The reason Redis does not use a true LRU implementation is because it costs more memory" | |
| 57 | To evict, Redis takes a few keys at random and removes the one idle longest | How it works 4 | supported | RED: "It samples a small number of keys at random and then evicts the ones with the longest time since last access". From version 3.0 it "also tracks a pool of good candidates"; the page leaves that out, which is a fair simplification | |
| 58 | A sample of 10, it says, comes very close to true LRU | How it works 4 | supported | RED: "Using a sample size of 10 in Redis 3.0 the approximation is very close to the theoretical performance"; "raise the sample size to 10 at the cost of some additional CPU usage to closely approximate true LRU" | |
| 59 | The victim is the oldest of a sample, so it may not be the oldest in the cache | How it works 4 | supported | RED: "The Redis LRU algorithm will instead only probabilistically expire the older keys". The fact is Redis's, not ours | See claim 129 |
| 60 | No default sample size is stated on the page | How it works 4 | supported | RED shows `maxmemory-samples 5` once, as the directive's example. The word "default" is on three lines of the page, never about the sample size. The page is right to give none | |
| 61 | In TinyLFU the eviction rule names a victim as usual; the newcomer replaces it only if requested more often lately | How it works 4 | supported | TLF section 3.1: "the cache eviction policy picks a cache victim, while TinyLFU decides if replacing the cache victim with the new item is expected to increase the hit-ratio"; section 3.4.1: "whether a potential cache replacement victim ... is more popular than the item currently being accessed" | |
| 62 | The counts live in a small table of counters | How it works 4 | supported | TLF section 1: the meta-data "can fit in a single memory page" | |
| 63 | Heading: a copy goes stale when the store changes and nothing tells the cache; three mechanisms bound how long | How it works 5 | own inference | AEC: "there are no updates to the cache when data is changed in the database". The grouping into three is the page's and is not in the list of ours | Add to the list: see claim 133 |
| 64 | A TTL in seconds, like the DNS answers of step 9; after it a read is treated as a miss and fetched again | How it works 5 | supported | AEC: "an integer value that specifies the number of seconds until the key expires"; "it is treated as though the key is not found. The database is queried". Step 9 is `one-request` | |
| 65 | The guide says this does not guarantee a fresh value; it caps how old a wrong answer can be | How it works 5 | supported | AEC: "This approach doesn't guarantee that a value isn't stale. However, it keeps data from getting too stale" | |
| 66 | Deleting on write: the writer updates the store, then deletes the entry; the next read misses and refills | How it works 5 | supported | FB section 2: "issues SQL statements to the database and then sends a delete request to memcache" | |
| 67 | A 2013 Facebook paper calls the race a stale set | How it works 5 | supported | FB section 3.2.1: "A stale set occurs when a web server sets a value in memcache that does not reflect the latest value that should be cached. This can occur when concurrent updates to memcache get reordered" | |
| 68 | The three numbered steps of the stale set | How it works 5 | own inference | Listed as ours, with the race credited to FB. Walked: the read holds the old value from before step 2, the delete finds nothing, the late save puts the old value back. One case of FB's reordered updates | |
| 69 | The lease: on a miss the server gives a token tied to the key; a delete cancels it; a save with a cancelled token is refused | How it works 5 | supported | FB section 3.2.1: "a 64-bit token bound to the specific key"; "Verification can fail if memcached has invalidated the lease token due to receiving a delete request for that item" | |
| 70 | Step 2 cancels the token, so step 3 is refused and the next read refills | How it works 5 | own inference | Listed as ours. Follows from claim 69 | |
| 71 | A lease does not keep an entry fresh; it stops an old value being saved after a newer delete | How it works 5 | own inference | Listed as ours. Holds | |
| 72 | Writing through: every write also updates the cache; costs are two trips a write, entries nobody reads, a new server lacks an entry until next written | How it works 5 | supported | AEC: "Every write involves two trips"; "Cache churn. Most data is never read"; "Missing data ... continues to be missing until it's added or updated on the database" | |
| 73 | Caption: the 30 is the paper's example; the single query is our reading | Stampede picture | supported with a wording fix | The 30 is VAT's. The single request is stated by MDN ("forward a single request"), CF ("Only the first request is forwarded") and ABL ("only one pending request"). What is ours is applying it to the 30 | Fix 5 above |
| 74 | Freshness: an expiry time sets how old an answer can be, not whether it happens | What it costs | supported | AEC, as claim 65 | |
| 75 | The Amazon guide counts three trips for a miss: ask the cache, query the store, write the cache | What it costs | supported | AEC: "Each cache miss results in three trips", then the three | |
| 76 | At a hit ratio of zero the example averages 51 ms against 50 ms with no cache | What it costs | own inference | Listed as ours. 0 × 1 + 1 × 51 = 51 | |
| 77 | Twitter's cache server kept 49 bytes of metadata for each entry | What it costs | supported | TW section 2.3: "In Twemcache, this per-object metadata is 49 bytes" | |
| 78 | In a quarter of its workloads the values were under 100 bytes | What it costs | supported with a wording fix | TW section 4.6.1: the mean value size of each cluster; "25% of workloads show value size smaller than 100 bytes". It is the workload's mean, not every value | Replace "the values were under 100 bytes" with "the mean value was under 100 bytes" |
| 79 | Modal behaviour: one kind of work for cached keys, another for the rest; trouble when the mix shifts | What it costs | supported | ABL: "the modal behavior introduced by the cache, with differing behavior depending on whether a given object is cached. An unanticipated shift in the distribution of this modal behavior can potentially lead to disaster" | |
| 80 | A cache that begins as a helpful addition and ends as a part the service cannot operate without; the phrase "a dependency nobody chose" | What it costs | supported | ABL: "elevated from a helpful addition to the service to a necessary and critical part of its ability to operate". The phrase is listed as ours | |
| 81 | 25% to 40% of documents drew 70% of requests; six proxy traces, 1996 to 1998 | Rough numbers | supported | BRE section II: "it takes 25% to 40% of documents to draw 70% of web accesses" | |
| 82 | Miss ratio under 5% in 8 of the 10 busiest clusters, close to or under 1% in 6 of those; mean over a week | Rough numbers | supported | TW section 4.1: top ten clusters "ranked by request rates"; "the mean miss ratio over a week"; "Eight out of the ten ... lower than 5%, and six of them ... close to or lower than 1%" | |
| 83 | One trip to a shared cache: half under 333 microseconds, slowest 5% over 1.135 ms; from a production web server, over 7 days | Rough numbers | supported with a wording fix | FB section 7.1: "Over 7 days the median request latency is 333 microseconds while the 75th and 95th percentiles ... are 475μs and 1.135ms". Measured at web servers in production, for a sample of user requests, and it "includes the cost of routing the request and receiving the reply, network transfer time, and the cost of deserialization and decompression" | Replace the last cell with "Facebook, 2013; at production web servers, over 7 days; includes decoding the reply" |
| 84 | A 1% miss ratio: the store sees 1 in 100, and an empty cache multiplies its load by 100; "that arithmetic is ours" | Rough numbers | own inference | Labelled and listed. 100% ÷ 1% = 100 | |
| 85 | Twitter's study says the store has to be sized for the highest miss ratio it will meet | Rough numbers | supported | TW section 4.1, quoted at claim 34 | |
| 86 | Coalescing: the caller decides | How it fails 2 | not supported | ABL: "the servers or external cache ensure that only one pending request is out". MDN: the shared cache does it. The label names one of the two places the bullet's own sources give | Fix 1 above |
| 87 | No sizes or timings for processor caches, because no source could be opened | Rough numbers | supported | The page gives none. The two hosts' robots files refuse, as the ledger says | |
| 88 | No passage we read gives a measured hit ratio for a browser or a content delivery network | Rough numbers | supported | Searched all sixteen texts. TW says only that "Compared to CDN caching, in-memory caching usually has a lower miss ratio", with no figure. BRE has hit ratios for web proxies, which are neither | |
| 89 | A cache that has lost its entries is cold; Google's book: in the steady state only a few requests miss, but when completely empty 100% of requests are costly | How it fails 1 | supported | SRE, "Slow Startup and Cold Caching": "only a few cache misses occur, but when the cache is completely empty, 100% of requests are costly" | |
| 90 | A restart is enough to cause it | How it fails 1 | supported | SRE lists "Restarts" among the causes | |
| 91 | It shows as a hit ratio near zero and a store at many times its usual load | How it fails 1 | own inference | Listed as ours, with FB credited for the hit rate. FB section 4.3: "very poor hit rates diminishing the ability to insulate backend services". Holds | |
| 92 | Google's defence is to add load slowly so a little traffic warms the cache first | How it fails 1 | supported with a wording fix | SRE gives three strategies: overprovision, general prevention of cascading failure, and "slowly increase the load. The initially small request rate warms up the cache". This is one of three | Replace "Google's defence is" with "One of Google's defences is" |
| 93 | Facebook fills a cold cluster from a warm cluster's cache, not from the database | How it fails 1 | supported | FB section 4.3: clients in the cold cluster "retrieve data from the 'warm cluster' ... rather than the persistent storage" | |
| 94 | A popular entry expires or is deleted; every request before the first refill finishes misses and starts the same work: a cache stampede | How it fails 2 | supported | VAT section 1: "a popular cache item expires, leading to multiple requests seeing a cache miss and regenerating that same item at the same time". "Or is deleted" is FB's case, where writes "repeatedly" invalidate a key | |
| 95 | A 2015 paper by Andrea Vattani and colleagues: at 10 a second and 3 seconds to recompute, 30 requests recompute | How it fails 2 | supported | VAT section 1: "accessed 10 times per second, and the recomputation of the item takes 3 seconds, then 30 requests will recompute the item". 10 × 3 = 30 | |
| 96 | The extra load slows each recomputation, which lets in more | How it fails 2 | supported | VAT abstract and section 1: concurrent recomputations "increase the time of each individual recomputation ..., in turn causing even more requests to be part of the stampede" | |
| 97 | Stampede picture, upper half: entry expires at 0 s, refill takes 3 s, every fifth request drawn, all 30 in the first 3 s query the store | SVG | supported | Walked. Scale is 48 units a second from x = 40. Bars start at 40, 64, 88, 112, 136, 160: 0, 0.5, 1, 1.5, 2 and 2.5 s. At 10 a second every fifth request is 0.5 s apart, so six bars stand for 30 requests (0.0 to 2.9 s). Each bar is 144 units, 3 s. Axis ticks 0 to 6 s are 48 apart. It holds the refill at 3 s, where VAT says it would stretch; 30 is the paper's own figure | |
| 98 | Stampede picture, lower half: one refill bar from 0 to 3 s, five waiting requests reach the answer at 3 s; "30 requests, 1 query to the store"; "Illustrative: 10 requests a second, as in the text" | SVG | own inference | Walked. Bar from x = 40, width 144: 0 to 3 s. Dots at 64 to 160 (0.5 to 2.5 s), each line ends at the dashed 3 s mark at x = 184. One query. For a lease, FB's default of one token per key every 10 seconds covers a 3 s refill, so one query holds there too. FB's waiters retry after a short wait; drawing them as waiting is a fair simplification | |
| 99 | Alt text and SVG `desc` of the stampede picture: 30 queries without a fix, 1 with | Alt text | supported | Agree with the picture and with claims 95 and 98 | |
| 100 | Two mechanisms hold it to one refill; they differ in who decides | How it fails 2 | own inference | Listed as ours. The comparison is ours; its two halves are the sources' | See claim 131 |
| 101 | The Amazon article's rule is one pending request for each uncached key | How it fails 2 | supported | ABL, as claim 86 | |
| 102 | MDN, the web documentation site, describes a shared HTTP cache forwarding a single request and giving the result to every client waiting | How it fails 2 | supported | MDN, "Request collapse": "the intermediate cache will forward a single request on behalf of itself to the origin, which can then reuse the result for all clients" | |
| 103 | It works inside one process or one cache: twenty servers that each coalesce can still send twenty queries | How it fails 2 | own inference | Listed as ours, with CF credited for one limit. CF: "from a single location in Cloudflare's network". ABL makes the neighbouring point for in-memory caches: "the downstream load is now proportional to the service's fleet size". Holds | |
| 104 | A lease: the cache server decides. The server gives out the token for a key at most once every 10 seconds by default | How it fails 2 | supported | FB section 3.2.1: "Each memcached server regulates the rate at which it returns tokens. By default, we configure these servers to return a token only once every 10 seconds per key". The paper states the "decides" | See claim 131 |
| 105 | A reader that gets no token is told to wait briefly and retry, by which time the value is usually back | How it fails 2 | supported | FB: "a special notification telling the client to wait a short amount of time ... when waiting clients retry the request, the data is often present in cache" | |
| 106 | Keys prone to stampedes, one week: peak database query rate 17,000 a second without leases, 1,300 with | How it fails 2 | supported | FB: "a set of keys particularly susceptible to thundering herds for one week ... 17K/s ... 1.3K/s". The paper prints two figures each, 17K and 1.3K | |
| 107 | 17 ÷ 1.3 is about 13 times fewer | How it fails 2 | own inference | Listed as ours. Redone: 17 ÷ 1.3 = 13.08 | |
| 108 | A store behind a good cache gets sized for the trickle of misses; the Amazon story: latency falls, the database is scaled down, then a cold or unavailable cache sends a surge | How it fails 3 | supported | ABL: "request latency is down ... the database is scaled down ... a cold or otherwise unavailable cache. This in turn could cause a surge of traffic to downstream services" | |
| 109 | Self-check 3: a stampede; "Coalescing in the caller, or a lease from the cache server" | Check yourself | not supported | The first two sentences hold (claim 94). "In the caller" repeats claim 86 | Fix 2 above |
| 110 | Marc Brooker, 2021: with the cache empty the store is overloaded; it answers slowly or not at all, so the cache cannot refill and stays empty | How it fails 3 | supported with a wording fix | BRO, dated 27 Aug 2021: "What happens when the cache is empty? Well, latency is higher, and load on the backend database is higher ... goodput may be lower"; "a sad loop, where the cache is empty, and stays empty". The step "so the cache cannot refill" is not in his text. The loop's steps are in two diagrams that have no alt text | Add to the list of ours: "The step 'so the cache cannot refill' in the account of Brooker's post. His text gives the higher load, the lower output and a cache that 'is empty, and stays empty'; the steps between are in diagrams we did not see. Slack's account states the step." |
| 111 | Slack, incident of February 2022: an upgrade at the day's peak led to cache servers being replaced by empty spares; queries timed out and the cache could not refill | How it fails 3 | supported | SLK: "as we hit peak traffic for the day"; "Mcrib assigns a spare instance ... The new cache node will be empty"; "Most queries ... were timing out, which meant that the cache could not be filled" | |
| 112 | Google's book names a latency cache (the service could run without) and a capacity cache (it could not); a cache added for speed can become the second kind unnoticed | Going deeper | supported | SRE: "the distinction between a latency cache versus a capacity cache"; "Sometimes caches are added to a service to improve performance, but actually wind up being hard dependencies" | |
| 113 | Whether the eviction rule matters much is disputed | Going deeper | supported with a wording fix | The two papers do not dispute each other: TLF compares LRU with LFU, TW compares FIFO with LRU. Neither names the other on this point. The page's framing, and not in the list of ours | Replace the bold lead with "**Sources differ on how much the eviction rule matters.**"; see claim 133 |
| 114 | TinyLFU authors: on many workloads LRU needs a much larger cache than LFU for the same hit ratio | Going deeper | supported | TLF section 1: "under many workloads, LRU requires much larger caches than LFU in order to obtain the same hit-ratio" | |
| 115 | Twitter's study: at reasonable cache sizes FIFO often matches LRU; the charts behind either claim were not seen | Going deeper | supported | TW section 1, finding 5: "Under reasonable cache sizes, FIFO often shows similar performance as LRU, and LRU often exhibits advantages only when the cache size is severely limited" | |
| 116 | The TinyLFU paper says an item whose first requests are sparse never builds the count to get in | Going deeper | supported with a wording fix | TLF section 4: on "a few workloads", "mainly with traces that include 'sparse bursts' ... items belonging to new bursts do not manage to build enough frequency to remain in the cache". "Never", for any item, overstates it | Replace with "The TinyLFU paper found traces where items arriving in sparse bursts did not build the count to stay in." |
| 117 | Caffeine, a cache library, puts a small LRU window in front that admits everything | Going deeper | supported | TLF section 4: "the window cache employs an LRU eviction policy without any admission policy"; "Any arriving item is always admitted to the window cache"; 1% of the cache in Caffeine 2.0 | |
| 118 | HTTP: a conditional request naming the version held; the origin answers 304 Not Modified and the copy is reused, or sends a new response | Going deeper | supported | RFC section 4.3.3: a 304 "indicates that the stored response can be updated and reused"; a full response is used otherwise. MDN: "a conditional request that includes an If-Modified-Since or If-None-Match request header" | |
| 119 | MDN: once a cache between you and the user holds a response with a long lifetime, the server cannot take it back | Going deeper | supported | MDN: "There is no way to delete responses on an intermediate server that have been stored with a long max-age"; "there is nothing the server can do once the response is stored" | |
| 120 | Self-check 1 and 2: the two patterns and the trade; 2,000 × 0.05 = 100, 2,000 × 0.20 = 400, four times, fifteen points | Check yourself | own inference | Listed as ours. Redone: 100 and 400; 400 ÷ 100 = 4; 95 − 80 = 15 | |
| 121 | The department's main host answered with a bot challenge and was not retried | Ledger, Breslau row | could not verify | I did not request that host, as instructed. The abstract page's link does point at the department's main host, and the file does sit in the author's directory beside the page | Keep; it is worded as the researcher's own report |
| 122 | Read next: Facebook paper, 14 pages, read in part | Read next | supported | The PDF has 14 pages. Matches the ledger | |
| 123 | Read next: Redis "Key eviction", about 2,500 words, sampled LRU and counted LFU, read in full | Read next | supported | I count about 2,800 words of body with the table and code lines, so "about 2,500" is fair. LFU uses "a probabilistic counter, called a Morris counter" | |
| 124 | Read next: Dormando, about 2,100 words, why a textbook LRU list had to change, read in full | Read next | supported | About 2,100 words by my count. Dated October 15, 2018 | |
| 125 | Ledger: authors, titles, years and venues of all sixteen rows | Sources | supported | Each checked on the source: RFC 9111 June 2022, three editors; TLF 2015; BRE header "IEEE INFOCOM ... 1999"; ABL by Jas Chhabra, Dec 5, 2019; VAT in the VLDB proceedings volume 8, 2015; FB at NSDI '13; TW at OSDI 2020; BRO 2021; SLK April 2022; MDN "last modified on Aug 14, 2026"; CF "Last updated Dec 22, 2026" | |
| 126 | Ledger: we watched no video; pictures and charts inside the sources were not seen | Sources | supported | No talk is in the ledger. No claim on the page rests on a chart | |
| 127 | Own list, bullets 1 and 2: the average formula and its figures; the load on the store and its figures, with Twitter credited | Our own reasoning | own inference | Both directions checked. No listed source states either formula or any of the figures. TW is credited for the idea in words, correctly | |
| 128 | Own list, bullet 3: reading α, and reading 1/k as "soonest is likeliest" | Our own reasoning | supported with a wording fix | The worked example and the three words are ours. The rule at α = 1, the effect of a larger α, and the name for 1/k are BRE's and are not credited here | Replace the bullet with: "The example for α: the tenth page drawing a tenth of the requests at α = 1. The rule is the Breslau paper's: at α = 1 the share is proportional to 1/i, and a larger α concentrates requests. And the words 'soonest is likeliest' for 1/k, which the paper calls temporal locality." |
| 129 | Own list, bullet 4: the sentence that Redis's victim may not be the oldest in the cache | Our own reasoning | not supported | RED states the fact: "In a theoretical LRU implementation we expect that, among the old keys, the first half will be expired. The Redis LRU algorithm will instead only probabilistically expire the older keys" | Fix 4 above |
| 130 | Own list, bullet 5: the numbered traces and the sentence that a lease does not keep an entry fresh; the race and the token are the Facebook paper's | Our own reasoning | own inference | Both directions checked. FB gives no numbered trace and no such sentence. The credit is right | |
| 131 | Own list, bullet 6: sorting the two defences by who decides, the twenty servers, the single query in the picture, dividing 17 by 1.3; Cloudflare states one limit | Our own reasoning | not supported | FB states the lease half ("Each memcached server regulates the rate at which it returns tokens"). ABL places coalescing in "the servers or external cache". MDN, CF and ABL each state the single request. The bullet credits none of them. The twenty servers, the division and the Cloudflare credit hold | Fix 3 above |
| 132 | Own list, bullet 7: how a cold cache shows; the Facebook paper says a cold cluster has very poor hit rates | Our own reasoning | own inference | Credit is right (claim 91) | |
| 133 | Own list, bullets 8 and 9: the wording of the short version, the heading that caches sit at every layer, "a dependency nobody chose"; the three pictures and three questions | Our own reasoning | supported with a wording fix | All hold as ours. Two framings on the page are ours and missing here: the grouping of three mechanisms against staleness (claim 63) and the lead on the eviction rule (claim 113) | Replace bullet 8 with: "The wording of the short version, the heading that caches sit at every layer, the grouping of three mechanisms against staleness, the lead that sources differ on the eviction rule (the two papers compare different pairs of rules), and the phrase 'a dependency nobody chose'." |
| 134 | Closing note: the Builders' Library address may redirect; Drepper's paper could not be opened, both hosts refuse automated readers; the notes do not confirm Redis's default sample size or the length of the Slack incident | Sources, closing note | supported with a wording fix | The address redirects to a copy on another AWS host. Both robots files refuse (read today). The last sentence rests on the notes, where it can rest on the sources: RED shows 5 only as an example, and the whole of SLK's text gives no duration | Replace "The research notes do not confirm Redis's default sample size or how long the Slack incident lasted, so the page gives neither." with "Redis's page shows a sample size of 5 only as an example, and Slack's account does not say how long the incident lasted, so the page gives neither." |

## The "Our own reasoning" list, both directions

**Listed as ours, but stated by a listed source.**

- Bullet 4, Redis's victim (claim 129). Redis states it. Blocker; fix 4.
- Bullet 6, who decides and the single query (claim 131). Facebook states that the server
  regulates the tokens. The Amazon article says the servers or an external cache
  coalesce. MDN, Cloudflare and the Amazon article state the single request. Blocker;
  fix 3. What stays ours: putting the two side by side, the twenty servers, applying one
  refill to the 30, and 17 ÷ 1.3.
- Bullet 3, α and 1/k (claim 128). The example and the three words are ours. The rule
  and the name "temporal locality" are the paper's. Wording fix, given.

"Works inside one process or one cache" is fairly ours, and Cloudflare is fairly credited
with one such limit. The Cloudflare ledger row ("Named only in the note below") stays
true after fix 3. The Amazon article's sentence that load from in-memory caches is
"proportional to the service's fleet size" is a neighbouring point, not the same one; no
change needed.

**Listed as ours, and nothing I read states it.** Bullets 1, 2, 5, 7, 8 and 9. For bullet
1, the nearest passage is a footnote in Google's chapter that a cache lowers the average
response time; it has no formula and is outside the part the ledger says was read.

**On the page as the page's own, but not in the list.**

- The step "so the cache cannot refill" in the account of Brooker (claim 110).
- The grouping of three mechanisms against staleness (claim 63).
- "Whether the eviction rule matters much is disputed" (claim 113).
- "A larger α falls faster" (claim 23) is the Breslau paper's, from a passage past the
  part the ledger records; fix under claim 128 credits it.

## Ledger findings

- **Access levels match the research log** for all sixteen rows. No claim rests on a
  source at `model memory` or `secondary summary`. No talk or video is implied to have
  been watched. Nothing on the page comes from the notes' unlisted sources: I searched
  the page for the 2016 incident's figures, the talk's figures and the Facebook outage of
  2010, and found none.
- **Breslau row.** It names the copy read (`zipf-like.ps.gz` in an author's own directory
  beside the abstract page) and says the department's main host answered with a bot
  challenge and was not retried. That is what `docs/sources.md` asks for. I read the same
  file, and further than the row records: all of section II.A with Table I and the
  cumulative figures (top 1% of documents 20% to 35% of requests, top 10% 45% to 55%).
  The row may add "section II.A, read by the fact checker, 2026-12-24" if the fix under
  claim 128 is taken.
- **Brooker row** can be raised from `partial read` to `full text read; four pictures
  not seen` (fact checker, 2026-12-24). The closing section is three short paragraphs
  and adds nothing the page uses. Two of the four pictures are the loop diagrams and have
  no alt text; see claim 110.
- **Builders' Library row.** The log says the closing summary list was not re-read. I
  read it; `full text read` stands.
- **TinyLFU row.** I also read the opening of section 3.4.1, which gives the plainest
  support for claim 61. The row may add it (fact checker, 2026-12-24).
- **Redis row.** Add "older keys evicted only probabilistically" to "Used for" (fix 4).
  The row's "the comparison chart not seen" is right, and the 10-sample claim rests on
  prose, not the chart.
- **Slack row.** The facts used are all inside the part the row says was read.
- **Honesty rules.** One marked quotation, of 15 words, matches its source exactly. No
  copied figure: both pictures are the page's own. No invented number: every figure is
  either sourced with its conditions or labelled as derived. The one incident (Slack) is
  first-party. Three numbers lost a condition and have fixes: claims 6, 78 and 83.

## Link findings

- All sixteen source links resolve (status 200) and lead to the work named. The
  Builders' Library link redirects to a copy on another AWS host, as the closing note
  says. The Twitter paper's link redirects to the publisher's file host.
- The three "Read" links in "Read or watch next" are the same addresses as their ledger
  rows and resolve.
- Internal links resolve: `one-machine.md`, `how-databases-work.md`,
  `../decisions/add-a-cache.md`, and both picture files. "Step 14, on replication" has no
  link although `content/blocks/replication.md` is published; the partitioning page does
  the same, so this may be house style.
- The Breslau link is an address with a tilde and a person's user name in its path.
  `docs/leak-protection.md` lists "home paths with a user name" as personal data. This
  one is a public author's web directory, not a machine path, but the writer should
  confirm the leak check does not trip on it. It is the only address that reaches the
  source.

## What could not be checked, and why

- Whether the department's main host answers with a bot challenge (claim 121): not
  requested, by instruction.
- Anything that exists only in a chart: the Redis comparison chart, the result charts in
  the TinyLFU and Twitter papers, the six trace plots in the Breslau paper, Brooker's two
  loop diagrams. The page says so, and no claim rests on one, except the step in claim
  110, which has a fix.
- The date range of the Pisa trace in the Breslau paper: the passage gives none. The
  other five traces run from August 1996 to June 1998, so "1996 to 1998" stands.
- The year 2016 for Google's book: the chapter page I fetched prints only "Copyright
  2017 Google". 2016 is the book's year of publication as the ledger has it; I did not
  confirm it on a page I read.
