# Talks, videos and incidents: "Should you add a cache, and which kind?"

Research notes for the exemplar page. Scope: conference talks, videos and first-party
incident write-ups. Books, papers and blogs are covered by a separate researcher.
Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I have no way to play media.
  YouTube refused transcript access (the watch page returned "Sign in to confirm
  you're not a bot"), and no transcript library could be installed (no pip in the
  sandbox). Every talk below was reached through slides, an official transcript, the
  speaker's own written version, an abstract, or not at all.
- Web pages were read in two ways, and the access log says which:
  - **raw**: I downloaded the page or PDF and read the extracted text myself.
  - **digest**: I read a machine-generated digest of the full page produced by the
    fetch tool (a small model summarises the page). For the sources that matter most
    I then downloaded the raw text and checked the key numbers and mechanism against
    it (marked **digest + raw check**). A digest can contain errors, so anything
    tagged only "digest" should be re-checked by the fact checker before it is
    printed on a page.
- Video lengths are given only where a page I fetched states them. YouTube's oEmbed
  endpoint confirmed titles and channels for some videos but does not expose length.
- Nothing here is quoted at length. Short quotes are under 25 words.

## 1. Source access log

| # | Title | Speaker / author | Event or publisher | Year | URL | Length | Access level | How |
|---|-------|------------------|--------------------|------|-----|--------|--------------|-----|
| T1 | Scaling Memcache at Facebook (conference presentation) | Rajesh Nishtala (presenter), 12 co-authors | USENIX NSDI '13 | 2013 | https://www.usenix.org/conference/nsdi13/technical-sessions/presentation/nishtala ; video https://www.youtube.com/watch?v=m4_7W4XzRgk (title and USENIX channel confirmed via oEmbed) | not stated on any page fetched | `slides read` | raw: all 28 slides, text extracted from the USENIX slide PDF. Diagrams did not survive extraction. Video and MP3 not accessed. |
| T1b | Third-party AI summary of the T1 video | videohighlight.com | n/a | n/a | https://videohighlight.com/v/m4_7W4XzRgk | n/a | `secondary summary read` | digest. The page itself says it is AI-generated. Used only as a cross-check, not as a source of claims. |
| T2 | Lecture 16: Cache Consistency: Memcached at Facebook | Robert Morris (MIT 6.824 / 6.5840) | MIT course lecture; notes are the lecturer's own written version | notes fetched are the current course-year copy; video is from the 2020 course run (year from memory) | notes https://pdos.csail.mit.edu/6.824/notes/l-memcached.txt ; video https://www.youtube.com/watch?v=Myp8z0ybdzM (title and channel confirmed via oEmbed) | not confirmed (about 80 min from memory) | `partial transcript / excerpt read` | digest of the lecturer's written lecture notes. These are notes, not a transcript. Video not accessed. |
| T3 | Ubiquitous Caching: a Journey of Building Efficient Distributed and In-Process Caches at Twitter | Juncheng Yang | QCon Plus (InfoQ) | recorded 2023 per page | https://www.infoq.com/presentations/trends-caches | 51:48 | `full transcript read` | digest + raw check (official InfoQ transcript, about 6,000 words downloaded; key numbers checked in raw text). Video not accessed. |
| T4 | In-Memory Caching: Curb Tail Latency with Pelikan | Yao Yue | QCon San Francisco 2016 (InfoQ) | 2016 | https://www.infoq.com/presentations/pelikan/ | 43:42 | `description or abstract only` | digest. Page has no transcript. |
| T5 | Yao Yue on Making Twitter's Pelikan Cache Fast And Reliable (interview) | Yao Yue, interviewed by Werner Schuster | InfoQ, Craft Conference 2016 | 2016 | https://www.infoq.com/interviews/yue-twitter-pelikan-cache/ | 15:46 | `description or abstract only` | digest. No transcript text in fetched page. |
| T6 | Caching at Twitter with Yao Yue (podcast) | Yao Yue, host Alex DeBrie | Software Engineering Daily | 2023-01-12 | https://softwareengineeringdaily.com/2023/01/12/caching-at-twitter-with-yao-yue/ | not stated | `description or abstract only` | digest. No transcript on page. |
| T7 | We're Still Down: A Metastable Failure Tale | Kyle Lexmond | USENIX SREcon23 Americas | 2023-03-21 | https://www.usenix.org/conference/srecon23americas/presentation/lexmond | 45-minute slot (11:00 to 11:45) | `slides read` | raw: all 50 slides, text extracted. Diagrams lost. Video not accessed. |
| T8 | It Is OK to Be Metastable | Aleksey Charapko | USENIX SREcon24 Americas | 2024-03-20 | https://www.usenix.org/conference/srecon24americas/presentation/charapko ; slides https://usenix.org/system/files/srecon24americas_slides-charapko.pdf | not stated | `slides read` | raw: roughly the first half read line by line, whole deck searched for "cache" (no hits). Video not accessed. |
| T9 | Managing the Risk of Cascading Failure | Laura Nolan | InfoQ Live | recorded 2021 per page | https://www.infoq.com/presentations/cascading-failure-risk | 40:19 | `full transcript read` | digest only (official transcript exists on page). The digest reports the talk does not discuss caches. |
| T10 | How Netflix Leverages AWS for Multi-Region Cache Replication (EVCache) | Prateek Sharma, Prudhviraj Karumanchi, Sriram Rangarajan | AWS re:Invent 2023 | 2023 | https://aws.amazon.com/video/watch/dc20cfe385b/ | not stated | `description or abstract only` | digest of AWS video page. Session code not shown. |
| T10b | Building a Global Caching System at Netflix: a Deep Dive to Global Replication (article by two of the T10 speakers) | Sriram Rangarajan, Prudhviraj Karumanchi | InfoQ article | 2024-10-11 | https://www.infoq.com/articles/netflix-global-cache | 11 min read | `partial transcript / excerpt read` | digest of full article. It is the speakers' written treatment of the same topic, not a transcript of T10. |
| T11 | Caching at Netflix: The Hidden Microservice | Scott Mansfield | Strange Loop (URL path says 2016) | 2016 | https://thestrangeloop.com/2016/caching-at-netflix-the-hidden-microservice.html | not stated | `description or abstract only` | digest. |
| T12 | ElastiCache Deep Dive: Design Patterns for In-Memory Data Stores (DAT302) | Michael Labib | AWS re:Invent 2018 | 2018 | attendee report: https://dev.classmethod.jp/articles/reinvent2018-dat302/ | not stated | `secondary summary read` | digest of a Japanese attendee's session report. Official video not located. |
| T13 | Try again: The tools and techniques behind resilient systems (ARC403) | Marc Brooker | AWS re:Invent 2024 | 2024 | no official video URL found | not stated | `could not access` | Existence supported only by search-result snippets (a blog post and a community slide summary). Not cache-specific as far as the snippets show. |
| T14 | Cache Systems Every Developer Should Know | ByteByteGo | YouTube | year not confirmed | https://www.youtube.com/watch?v=dGAgxozNWFE (title and channel confirmed via oEmbed) | not confirmed | `model memory only` | Existence verified; content not accessed. |
| T15 | Caching Pitfalls Every Developer Should Know | ByteByteGo | YouTube | year not confirmed | https://www.youtube.com/watch?v=wh98s0XhMmQ (title and channel confirmed via oEmbed) | not confirmed | `model memory only` | Existence verified; content not accessed. A third-party notes page 404'd. |
| T16 | Hussein Nasser caching videos (e.g. memcached architecture; "Caching is hard") | Hussein Nasser | YouTube / podcast | 2020 to 2022 per search snippets | no URL verified | n/a | `could not access` | Only search-result titles seen via aggregators. No specific video confirmed, so none is recommended. |
| I1 | More Details on Today's Outage | Robert Johnson | Facebook Engineering | 2010-09-23 | https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/ | about 800 words | `full transcript read` (full post) | digest + raw (whole post is short; read in raw text). |
| I2 | Slack's Incident on 2-22-22 | Laura Nolan, with Glen D. Sanford, Jamie Scheinblum, Chris Sullivan | Slack Engineering | 2022-04-26 | https://slack.engineering/slacks-incident-on-2-22-22/ | about 2,900 words | `full transcript read` (full post) | digest + raw (mechanism and recovery sections read in raw text). |
| I3 | A decade of major cache incidents at Twitter | Dan Luu, with Yao Yue | danluu.com (authors worked on the systems; drawn from Twitter's internal incident tracker) | date not shown on page; covers through 2022 | https://danluu.com/cache-incidents/ | about 7,500 words | `full transcript read` (full post) | digest + raw check (key numbers and the central thesis checked in raw text; not every incident re-read line by line). |
| I4 | Roblox Return to Service 10/28-10/31 2021 | Daniel Sturman, with Scott Delap, Max Ross and others | Roblox | 2022-01-20 | https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021 | long | `partial transcript / excerpt read` | digest focused on the cache-related parts. |
| I5 | Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region | AWS | AWS | 2020-11-25 event | https://aws.amazon.com/message/11201/ | medium | `partial transcript / excerpt read` | digest focused on the shard-map cache. |
| I6 | PoolCounter (the "Michael Jackson problem") | Wikimedia / MediaWiki docs | mediawiki.org | n/a | https://www.mediawiki.org/wiki/PoolCounter | short | `full transcript read` (docs page) | digest. The page names the problem but gives no incident date or narrative. |
| R1 | Caching challenges and strategies | Jas Chhabra | Amazon Builders' Library | 2019-12-05 | https://aws.amazon.com/builders-library/caching-challenges-and-strategies/ (redirects to builder.aws.com) | article | `full transcript read` (full article) | digest. Not a talk; listed because it is the written companion to most AWS caching talks. Likely also covered by the books/blogs researcher. |
| R2 | Caches, Modes, and Unstable Systems | Marc Brooker | brooker.co.za | 2021-08-27 (from URL) | https://brooker.co.za/blog/2021/08/27/caches.html | short post | `full transcript read` (full post) | digest. Blog, not a talk; stands in for "Marc Brooker on caches" since no cache talk of his could be confirmed. |
| R3 | Metastable Failures in the Wild | Lexiang Huang et al. (incl. Charapko) | USENIX ;login: online | 2022-06-20 | https://www.usenix.org/publications/loginonline/metastable-failures-wild | article | `full transcript read` (full article) | digest. |
| R4 | How Netflix Warms Petabytes of Cache Data | ByteByteGo newsletter | Substack | 2024-09-17 | https://blog.bytebytego.com/p/how-netflix-warms-petabytes-of-cache | article | `secondary summary read` | digest. It summarises the Netflix Tech Blog post "Cache warming: Agility for a stateful service". |

### Fetches that failed

- `https://www.infoq.com/presentations/netflix-cache-warming/`: HTTP 404. I guessed this URL; no such InfoQ talk was confirmed. Discarded.
- `https://netflixtechblog.com/cache-warming-agility-for-a-stateful-service-2d3b1da82642`: HTTP 403. The primary Netflix cache-warming post was not read; only the R4 secondary summary.
- `https://careersatdoordash.com/blog/avoiding-cache-stampede-at-doordash/`: HTTP 403. Not used.
- YouTube watch pages: bot wall, no captions obtainable.
- `https://wikitech.wikimedia.org/wiki/PoolCounter`: fetched but has no history; the mediawiki.org page (I6) was used instead.
- A third-party notes page for the ByteByteGo pitfalls video: redirect then 404.

### Candidates searched for and not confirmed (discarded)

- A Marc Brooker conference talk specifically about caches: none found. His written post (R2) is the usable source.
- Discord, GitHub or Cloudflare first-party post-mortems where a cache is the central mechanism: none found in the searches run. (Cloudflare's 2025 post-mortems that surfaced were not cache failures.)
- An SREcon talk specifically about a cache outage: none found. T7 and T8 are about metastable failure in general; T7 has a small but useful cache angle.
- A specific Hussein Nasser video suitable to recommend: titles surfaced only through aggregators, so none is listed as verified.

## 2. What each accessed source teaches

Tags: `[verified: slides]`, `[verified: transcript]`, `[verified: post]`,
`[verified: notes]` mean I saw it in the accessed material (see the "How" column for
raw vs digest). `[unverified: memory]` means it is from model memory only.

### T1. Scaling Memcache at Facebook, NSDI '13 presentation (slides)

- The cache exists to absorb reads: the workload has about two orders of magnitude more reads than writes, and the cache "insulates" the databases from that read rate. `[verified: slides]`
- The basic design is a demand-filled look-aside cache (what most people call cache-aside): the web server asks the cache, on a miss reads the database, then sets the value in the cache. `[verified: slides]`
- On a write, the application updates the database and then **deletes** the cache key rather than setting a new value. The slides give two reasons: deletes are idempotent, and the cache stays demand-filled. `[verified: slides]`
- Look-aside caching has two named problems:
  - **Stale sets**: a slow reader can write an old value into the cache after a newer write has invalidated it, leaving cache and database inconsistent. Fix: a "lease" token handed out on a miss; a delete invalidates the lease and the server refuses a set with an invalid lease. `[verified: slides]`
  - **Thundering herds**: many web servers miss on the same key at once and all go to the database. Fix: a small extension of leases so the cache server arbitrates who may refill; other clients can choose between waiting and taking a slightly stale value. `[verified: slides]`
- Growth is told as stages: no cache, a few servers, many servers in one cluster, many clusters, many regions. Each stage adds a new problem (consistent hashing and wide fan-out; incast congestion controlled with a sliding window on outstanding requests; cross-cluster invalidation; cross-region races). `[verified: slides]`
- With multiple clusters, invalidation is driven by the database: a daemon tails the MySQL commit log and issues deletes. This also lets caches be resynchronised after a problem. Batching deletes through routers cut packet rate by 18x. `[verified: slides]`
- Across regions, a read after a write can race database replication and re-cache a stale value; a "remote marker" flags the key so reads go to the master database until replication catches up. `[verified: slides]`
- Stated lessons: push complexity into the client where possible; operational efficiency matters as much as performance; keeping the cache separate from the persistent store lets each scale independently. `[verified: slides]`
- The paper's "gutter" pool for failed cache servers and "cold cluster warmup" do not appear in the slide text I extracted (they may be on diagram-only slides or only in the paper). They are covered in T2. `[verified: slides, by absence]`

### T2. MIT 6.824 lecture on the Facebook memcache paper (lecturer's notes)

- The main job of a cache at this scale is protecting the database from load, more than shaving user-visible latency. `[verified: notes, digest]`
- Hit-rate arithmetic: at roughly 99% hits the database sees about 100x fewer reads, so a small fall in hit rate multiplies database load (going from 99% to 98% doubles it). `[verified: notes, digest]`
- Why delete instead of update on write: two racing writers can apply cache updates in a different order from the database writes and leave the cache wrong indefinitely; deletes are safe in either order. `[verified: notes, digest]`
- Leases solve both the thundering herd (only the first misser may refill; others retry shortly) and the stale-set race. `[verified: notes, digest]`
- Gutter: when a cache server dies, clients do not fall through to the database or rehash onto the remaining cache servers (either could overload them); they use a small pool of spare cache servers. `[verified: notes, digest]`
- Cold cluster warm-up: a new cluster starts at 0% hit rate and would flood the databases, so its clients fill it from an existing warm cluster first. `[verified: notes, digest]`
- Sharding the cache is memory-efficient but exposes hot keys and wide fan-out; replicating it handles hot reads but costs memory. `[verified: notes, digest]`

### T3. Juncheng Yang, "Ubiquitous Caching" at Twitter (official transcript)

- Caches sit at many layers at once: distributed cache tier, in-process caches inside services, storage page cache, API gateway, CDN edge. `[verified: transcript, digest]`
- **Expiration and eviction are different things.** Expiration (TTL) is the user saying "this must not be served after time T". Eviction is the cache making room. Conflating them wastes memory on dead objects. `[verified: transcript, digest]`
- TTLs are used for more than staleness: bounding inconsistency, periodic refresh of computed data, implicit deletion (rate limiters, privacy compliance). `[verified: transcript, digest]`
- TTLs in production are short: for over 30% of Twitter cache clusters the smallest TTL is under 5 minutes. `[verified: transcript, raw]`
- Objects are small, so per-object metadata matters: Memcached uses 56 bytes of metadata per object while median object sizes across clusters are a few hundred bytes. `[verified: transcript, raw]`
- "A key-value cache is not a key-value store plus eviction": the design goals differ (speed and memory efficiency on skewed, short-lived data versus durability and consistency). `[verified: transcript, digest]`
- A small in-process (local) cache in front of a remote cache saves RPCs and CPU and protects against backend hot spots; the talk cites prior work that a front-end cache of roughly N log N objects (N = backend servers) is enough to prevent hot spots. `[verified: transcript, digest; the N log N phrase did not show up in my raw-text search, so treat the exact form as unverified]`
- In-process caches on the JVM have their own cost: garbage-collection pauses and heavy per-entry overhead; Twitter moved the cache off-heap and accepted serialization cost in exchange. `[verified: transcript, digest]`

### T7. Kyle Lexmond, "We're Still Down" (slides)

- Definition used: a trigger pushes the system into a bad state, the system is effectively unusable there, and a sustaining effect keeps it there after the trigger is gone. `[verified: slides]`
- The incident was a CDN that fell over during a disaster-recovery load test and stayed down after the test was reverted. Each region that recovered was hit by a thundering herd and failed again. `[verified: slides]`
- Power-cycling, tighter rate limits and extra servers did not break the loop. What did: making health checks "ignore reality" so load was spread across all machines instead of being focused on the few that had just come back. `[verified: slides]`
- **Cache angle:** under "what helped", the slides list that stale cached content continued to be served. Serving stale kept part of the product alive while the origin path was broken. `[verified: slides]`
- Design changes: load balancers that stop trusting health checks below a healthy-host threshold (the slides cite Envoy's panic threshold and AWS ALB behaviour), health checks exempt from load shedding, stronger isolation. `[verified: slides]`

### T8. Aleksey Charapko, "It Is OK to Be Metastable" (slides)

- Running in a "metastable vulnerable" state (normal load only survivable because some efficiency mechanism is working) is normal and economically sensible; the job is to understand the triggers and protect the weak points. `[verified: slides]`
- The worked example is a system with 1000 RPS capacity at 750 RPS load whose capacity drops under overload because of a feedback loop, so it stays overloaded after the spike; recovery needs offered load pushed below a lower threshold. `[verified: slides]`
- Warns against over-optimising the common path at the expense of the exception path. `[verified: slides]` This maps directly onto caches (hit path fast, miss path slow), but the slides do not mention caches at all (searched; no hits), so the mapping is my inference, not the speaker's.

### T9. Laura Nolan, "Managing the Risk of Cascading Failure" (transcript, digest only)

- Not about caches. Useful background for the "how it fails" section: retries compound across layers (three retries at each of three layers can mean 27 attempts), and long start-up work before serving is an anti-pattern. `[verified: transcript, digest]`

### T10b. Netflix EVCache global replication (article by the re:Invent speakers)

- Netflix treats its cache as a tier-0 service and replicates cache contents across regions so that a region taking over traffic starts warm, instead of missing to databases or recomputing expensive results. `[verified: post, digest]`
- This is the clearest public example of a cache that is openly a hard dependency and is engineered as one, rather than pretending it is optional. `[my framing, based on the above]`

### R4. Netflix cache warming (secondary summary)

- New or replaced cache nodes start cold, and the earlier approach (run old and new side by side until the old data's TTL passes) was costly and useless for data with no TTL. Netflix built a pipeline that dumps a warm replica and loads it into new nodes. `[verified: secondary summary, digest]`

### T12. re:Invent 2018 DAT302 ElastiCache deep dive (attendee report)

- Operational rules of thumb reported from the session: aim for a cache hit rate around 80% and revisit TTLs and strategy if lower; treat sustained evictions as a signal to scale. `[verified: secondary summary, digest]` These are one presenter's rules of thumb as relayed by an attendee, not measured results.

### R1. Amazon Builders' Library, "Caching challenges and strategies"

- A cache introduces modal behaviour: the service behaves differently depending on whether an item is cached, and over time downstream capacity gets sized for the cached mode. The author's phrase is that the service becomes "addicted to its cache". `[verified: post, digest]`
- Local in-process cache: cheap and simple, but each server has its own copy (inconsistent answers between servers), downstream load grows with fleet size, and every deploy or restart is a cold start. `[verified: post, digest]`
- External cache: shared and survives deploys, but it is another fleet to run, with its own availability, and if it fails the fallback traffic can brown out the dependency. Advice: load shed or cap the fallback, keep a small in-memory fallback, and load test with the cache disabled. `[verified: post, digest]`
- Inline caches (read-through / write-through, e.g. DAX, CDN, HTTP proxy cache) keep cache logic out of application code but make the cache part of the dependency's availability. Side caches (cache-aside) leave the application in control and able to handle cache failure, at the cost of cache logic in application code. `[verified: post, digest]`
- Soft TTL and hard TTL: refresh after the soft TTL, but keep serving the old value until the hard TTL if the dependency is failing. `[verified: post, digest]`
- Negative caching: cache errors and "not found" too, with their own TTL, or a missing item will be re-requested forever. `[verified: post, digest]`
- Request coalescing: allow only one in-flight fetch per missing key. `[verified: post, digest]`
- Cached data needs the same version discipline as stored data: old and new code must both be able to read it during a deploy. `[verified: post, digest]`

### R2. Marc Brooker, "Caches, Modes, and Unstable Systems"

- A read-through cache creates two stable loops. Full cache: fast, low database load, cache stays full. Empty cache: slow, overloaded database, refills fail, cache stays empty. The system does not leave the bad loop by itself. `[verified: post, digest]`
- Load tests rarely find this because they test the warm, high-load case, not the empty-cache case with real key skew. `[verified: post, digest]`
- CPU caches do not have this problem because the "client" naturally slows down when the cache misses; distributed callers do not, unless you add backpressure or bounded concurrency. `[verified: post, digest]`

### R3. "Metastable Failures in the Wild" (USENIX ;login:)

- Gives the cleanest toy arithmetic for a cache as hidden capacity: a database that can serve 300 RPS, fronted by a cache with a 90% hit rate, serves 3,000 RPS, and is then in a state where losing the cache means overload. `[verified: post, digest]`
- Across the public incidents studied, retries were the most common sustaining effect and load shedding the most common way out. `[verified: post, digest]`

### Not accessed (no claims made)

T4, T5, T6, T10, T11, T13, T14, T15, T16: only titles, speakers and abstracts were confirmed. From memory `[unverified: memory]`: the ByteByteGo videos (T14, T15) are short animated explainers, T14 surveying where caches sit in a system and T15 covering stampede, penetration (misses for keys that do not exist), avalanche (mass simultaneous expiry) and similar pitfalls. That description must be checked by someone who can watch them before they are recommended on the page.

## 3. Real incidents

### I1. Facebook, 23 September 2010 (first-party, full post read in raw text)

- **What happened:** the site was down or unreachable for many users for about 2.5 hours, described as the worst outage in over four years.
- **Mechanism:** an automated system verified cached configuration values and, when one looked invalid, fetched a fresh copy from the persistent store. A change made the persistent copy itself look invalid, so every client tried to "repair" its cache at once by querying one database cluster, at hundreds of thousands of queries per second. Worse, a database error was also treated as "invalid value", which made clients delete the cache key, which caused more queries. The loop kept going after the bad value was fixed.
- **Fix:** cut all traffic to the database cluster (in practice, take the site down), let the databases recover, then let users back in gradually. The self-correcting system was switched off.
- **Lesson for the page:** treating an error from the source of truth as a reason to invalidate the cache turns a brief fault into a self-sustaining stampede. Stale is usually safer than empty.
- URL: https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/

### I2. Slack, 22 February 2022 (first-party, mechanism section read in raw text)

- **What happened:** from shortly after 6 a.m. Pacific, many users could not connect; client start-up ("boot") requests failed.
- **Mechanism:** a routine rolling upgrade of the Consul agent restarted agents on memcached hosts. Each restart briefly removed the cache node from service discovery; the cache control plane replaced it with an empty spare and flushed the old node when it came back. Two earlier 25% steps had been harmless, but this 25% step overlapped with peak traffic and the hit rate fell. One start-up query was only cheap when cached: on a miss it had to query every database shard (a scatter query), so database load rose faster than linearly with the miss rate. Queries timed out, so the cache could not be refilled, so misses continued. Client retries added load.
- **Fix:** throttle client boot requests to cut database load (raised back in small steps, after a first step that was too big pushed load up again); change the query to fetch only the missing items; allow it to read from replicas. Later: move the query to a table sharded the right way, change the rollout process, make the cache control plane tolerate brief blips, audit other cache-fronted scatter queries.
- **Lesson for the page:** the cache was hiding a query the database could not actually afford. A cache hit rate is a capacity assumption, and a flush is a capacity cut. The post explicitly links this to the metastable-failure idea.
- URL: https://slack.engineering/slacks-incident-on-2-22-22/

### I3. Twitter, a decade of cache incidents (authors' own compilation; digest + raw check)

The post's central claim, verified in raw text: most of these incidents were not bugs in cache logic but an anomaly somewhere that fed an insufficiently damped positive feedback loop. Selected cases:

- **2016-07, mass node addition:** a config change made the cluster manager add 115 new (empty) cache instances at once instead of one every 20 minutes. Hit rate for the user-data cache fell from the normal 99.8% to 84%; the backing store saw a spike and long GC pauses, and requests that missed the cache had a 0% success rate against the database. Fix: stop and roll back the cluster manager; add deploy warnings and checklists. `[verified: raw]`
- **2014-01, connection storm:** a change removed a cap on cache connections; caches stopped accepting connections at around 160k; aggressive client retry behaviour kept them overloaded. Fixes included smaller listen backlogs and connection limits. `[verified: raw for the 160k figure; rest digest]`
- **2018-04, hot keys:** hot-key detection sampled 1% of events and missed hot keys with large values; a weak hash function (FNV1-32) concentrated those keys on a few shards, which saturated their network links. Fix: tune detection, upgrade NICs, change hash function on some caches. `[verified: raw for sampling and hash; rest digest]`
- **2013-01, death spiral below the cache:** new cache hosts lacked a kernel interrupt setting, tail latency rose at peak, the service calling the cache fell into a GC spiral, load shifted to the remaining shards. Site outage of about 3.5 hours. `[verified: digest]`
- **2011-08, inconsistent cache:** clients each decided on their own which cache hosts to eject, so the same key could live on several shards; user profile changes were intermittently reverted for weeks. About 0.2% of users were out of sync. `[verified: raw for 0.2%; rest digest]`
- **2012-07, cache hosts that could not restart:** after a power loss, 37 cache hosts failed to come back because of a start-up script dependency removed a month earlier. `[verified: digest]`
- **Lesson for the page:** client behaviour (retries, connection counts, ejection rules, timeouts) decides whether a cache wobble becomes an outage; and a 15-point drop in hit rate (99.8% to 84%) was enough to take down the store behind it, because that is an 80x increase in misses.
  (Arithmetic is mine: miss rate 0.2% to 16%.)
- URL: https://danluu.com/cache-incidents/

### I4. Roblox, 28 to 31 October 2021 (first-party; digest of cache-related parts)

- **What happened:** a 73-hour outage whose root cause was in Consul (not a cache). Included here for the recovery phase.
- **Cache mechanism:** the caching tier had become unhealthy during the outage and was redeployed from scratch. That was slow because the deployment tooling assumed incremental changes to a running system, not a build-up from zero. With caches empty, the team did not open the doors at once: DNS steering admitted players in roughly 10% steps while watching database load and cache performance.
- **Fix / follow-up:** redesign cache deployment so the cache tier can be brought up from a cold start.
- **Lesson for the page:** "can we start this system with an empty cache?" is a design requirement, and gradual re-admission is the standard way to refill safely.
- URL: https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021

### I5. AWS Kinesis, US-EAST-1, 25 November 2020 (first-party; digest)

- **What happened:** adding front-end capacity pushed every front-end server over an operating-system thread limit; servers could no longer build their in-memory "shard map" (a local cache of routing data) and could not route requests.
- **Cache mechanism:** recovery was slow because each server has to rebuild that local cache on restart, and rebuilding competes with serving. Restarting too many at once would have starved the fleet, so servers were brought back at a few hundred per hour in a fleet of many thousands. Errors began at 5:15 AM PST; full recovery was 10:23 PM PST.
- **Fix / follow-up:** bigger servers (fewer of them), thread alarms, and moving the front-end cache to a dedicated fleet so cold starts are faster.
- **Lesson for the page:** a local cache that must be warm before a server is useful turns every restart into a slow, rate-limited operation.
- URL: https://aws.amazon.com/message/11201/

### I6. Wikipedia, the "Michael Jackson problem" (first-party docs, no narrative; digest)

- MediaWiki's PoolCounter service exists because, when a very popular article's cached rendering is invalidated, many servers start re-rendering the same page at once and exhaust CPU. PoolCounter lets one worker do the work while the others wait for its result, and if the queue is full they fall back to a stale cached copy or an error. `[verified: post, digest]`
- The docs name the problem but give no date or outage account. The usual story that this followed Michael Jackson's death in June 2009 is `[unverified: memory]`.
- URL: https://www.mediawiki.org/wiki/PoolCounter

### T7 as an incident

Kyle Lexmond's SREcon talk (section 2) is also a first-hand incident account, of an unnamed CDN, from slides only. No company, date or numbers are given in the slides.

## 4. Numbers stated in these sources

All figures are the source's own, for its own system at its own date. None should be presented as a general benchmark.

| Number | Context | Source | Date of source | Verified how |
|--------|---------|--------|----------------|--------------|
| Over 1 billion reads per second; trillions of items | Facebook memcache deployment | T1 slides | 2013 | raw |
| Two orders of magnitude more reads than writes | Facebook workload that motivated the cache | T1 slides | 2013 | raw |
| 18x fewer packets | Effect of batching cache invalidation deletes through routers | T1 slides | 2013 | raw |
| About 99% hit rate means about 100x fewer database reads | Teaching illustration | T2 lecture notes | current course copy | digest |
| About 100,000 simple queries/s for a MySQL server versus about 1,000,000 gets/s for a memcached server | Lecturer's rough figures | T2 lecture notes | current course copy | digest |
| Database of 300 RPS + cache with 90% hit rate = 3,000 RPS served | Toy example of hidden capacity | R3 | 2022 | digest |
| Over 30% of cache clusters have a smallest TTL under 5 minutes; over 70% under 6 hours | Twitter production caches | T3 transcript | 2023 talk | raw (30%), digest (70%) |
| 56 bytes of metadata per object in Memcached; 5 bytes in Segcache | Per-object overhead | T3 transcript | 2023 talk | raw |
| Median of mean object size about 300 bytes across 100+ clusters | Twitter production caches | T3 transcript | 2023 talk | raw (300 bytes), digest (rest) |
| Caffeine cache entry: 88 or 152 bytes of overhead | JVM in-process cache | T3 transcript | 2023 talk | raw |
| Hit rate 99.8% to 84% after 115 empty nodes added at once | Twitter user-data cache incident, 2016-07 | I3 | n/a | raw |
| Caches stopped accepting connections at about 160k | Twitter incident, 2014-01 | I3 | n/a | raw |
| Hot-key detector sampled 1% of events | Twitter incident, 2018-04 | I3 | n/a | raw |
| About 0.2% of users out of sync between cache and database | Twitter incident, 2011-08 | I3 | n/a | raw |
| 6 SEV-0 and 6 SEV-1 cache-attributed incidents, plus 38 lesser ones, 2012 to 2022 | Twitter incident tracker | I3 | n/a | raw |
| About 2.5 hours down; hundreds of thousands of queries per second on one database cluster | Facebook outage | I1 | 2010-09-23 | raw |
| 25% of fleet per rollout step; two earlier 25% steps were uneventful | Slack Consul agent rollout | I2 | 2022-04-26 | raw |
| 73 hours total; traffic re-admitted in roughly 10% steps; cache tier normally about 1 billion requests/s | Roblox outage and recovery | I4 | 2022-01-20 | digest |
| Restart rate of a few hundred servers per hour in a fleet of many thousands; errors from 5:15 AM, recovered 10:23 PM PST | AWS Kinesis event | I5 | 2020-11 | digest |
| 4 regions, 200 clusters, 22,000 server instances, 400 million ops/s, about 2 trillion items, 14.3 PB | Netflix EVCache | T10b | 2024-10-11 | digest |
| 2 new replicas warmed from about 500 million items / 12 TB in about 2 hours; one replaced instance (about 2.2 GB, 15 million items) in under 15 minutes | Netflix cache warmer | R4 (secondary) | 2024-09-17 | digest of secondary; re-verify against Netflix post |
| Target hit rate about 80% | ElastiCache presenter's rule of thumb | T12 (attendee report) | 2018 | digest of secondary |
| 3 retries at each of 3 layers can compound to 27 attempts | Retry amplification example | T9 | 2021 | digest |

Numbers to treat with extra care: the Netflix warm-up figures and the 80% hit-rate target come through secondary reports; the AWS video page for T10 states "30 million requests per second with P90 latencies under 2 seconds", which is ambiguous (the article says 30 million replication events and 400 million operations per second) and should not be used.

## 5. Watch / read next

Lengths are given only where a fetched page states them. None of the videos was watched by this researcher; recommendations for videos rest on their slides, transcripts or notes as logged above.

### Beginner friendly

1. **"More Details on Today's Outage"**, Facebook, 2010. About 800 words, 4 minutes. The shortest real story of a cache turning a small fault into a self-sustaining outage. Read in full.
2. **"Scaling Memcache at Facebook" NSDI '13 talk** (Rajesh Nishtala). Conference slot talk, 28 slides; length not confirmed. Walks from "no cache" to "global cache" one problem at a time, and names stale sets and thundering herds with their fixes. Slides read; video not watched.
3. **ByteByteGo, "Caching Pitfalls Every Developer Should Know"** (YouTube). Length not confirmed. Proposed as the short visual primer on stampede and friends, **but its content is unverified here** (existence confirmed only). Someone must watch it before it goes on the page; otherwise substitute the Amazon Builders' Library article "Caching challenges and strategies" (read via digest), which covers the same ground in writing.

### Senior

1. **"Slack's Incident on 2-22-22"**, Laura Nolan, 2022. About 2,900 words, 12 minutes. The best modern account of a cache hiding an unaffordable query, with the feedback loop and the recovery explained step by step. Mechanism read in raw text.
2. **"A decade of major cache incidents at Twitter"**, Dan Luu with Yao Yue. About 7,500 words, 30 minutes. A dozen real incidents; shows that the cache's clients and the layers under it cause most of the trouble. Read via digest with raw checks.
3. **Juncheng Yang, "Ubiquitous Caching"**, QCon Plus, 51:48, with full official transcript on InfoQ. For expiration versus eviction, real TTL distributions, and the case for a small in-process cache in front of a remote one. Transcript read via digest with raw checks.
4. **MIT 6.824 Lecture 16, "Cache Consistency: Memcached at Facebook"** (Robert Morris). Lecture-length video (not confirmed; about 80 minutes from memory). The most careful explanation of why delete-on-write beats update-on-write, plus leases, gutter and cold-cluster warm-up. Lecturer's notes read via digest; video not watched.
5. **Marc Brooker, "Caches, Modes, and Unstable Systems"** (blog, 5 minutes). The two-stable-loops model in one page; pairs with the Slack post. Read via digest.

## Open items for the fact checker

- Re-verify every `digest`-only number against the primary page before printing it.
- Read the primary Netflix cache-warming post (fetch was blocked) before using its figures.
- Have a human or a tool with media access confirm length and content of T14, T15 and the T1 and T2 videos.
- The date of the "Michael Jackson problem" is from memory only.
- T2's "2020" video year and all `[unverified: memory]` items need a source or should be dropped.
