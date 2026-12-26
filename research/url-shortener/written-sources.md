# URL shortener: written sources

Researched 2026-12-26. Brief: design a URL shortener; in scope: codes,
redirect semantics, read path, storage, click counts, abuse, link life;
out of scope: billing, accounts, QR codes.

All pages were fetched with curl (default client name) and read as extracted
text. Search-tool digests were used only to find addresses.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Flickr, *Ticket Servers: Distributed Unique Primary Keys on the Cheap*, 2010. https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/ | full text read | Whole post |
| W2 | Twitter, *Snowflake* README, branch `snowflake-2010`. https://raw.githubusercontent.com/twitter-archive/snowflake/snowflake-2010/README.mkd | full text read | Whole file (authors' repository; an archived project) |
| W3 | IETF, RFC 9110 *HTTP Semantics*, 2022. https://www.rfc-editor.org/rfc/rfc9110.html | partial read | 15.1 (heuristic caching), 15.4.2 to 15.4.4, 15.4.8, 15.4.9 |
| W4 | IETF, RFC 9111 *HTTP Caching*, 2022. https://www.rfc-editor.org/rfc/rfc9111.html | partial read | 4.2.2 |
| W5 | Georgiev and Shmatikov, *Gone in Six Characters*, 2016. https://arxiv.org/pdf/1604.02734v1 | partial read | Abstract, 2.1, 3, start of 4, 6, 8, 9 |
| W6 | Zhang et al. (Fudan), *Misdirection of Trust*, NDSS 2025. https://www.ndss-symposium.org/wp-content/uploads/2025-927-paper.pdf | partial read | Abstract, start of introduction, one statistics passage, conclusion |
| W7 | Nishtala et al., *Scaling Memcache at Facebook*, NSDI 2013. https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | partial read | Leases (3.2.1), the hot-key passage on Gutter |
| W8 | Vattani, Chierichetti, Lowenstein, *Optimal Probabilistic Cache Stampede Prevention*, VLDB 2015, author's copy. https://cseweb.ucsd.edu/~avattani/papers/cache_stampede.pdf | partial read | Abstract, start of introduction, XFetch pseudocode, conclusion |
| W9 | Cloudflare docs, *How KV works*. https://developers.cloudflare.com/kv/concepts/how-kv-works/ (page dated 2026-04-21) | full text read | Whole page |
| W10 | Cloudflare docs, *KV limits* (dated 2026-10-30) and *Read key-value pairs*. https://developers.cloudflare.com/kv/platform/limits/ , https://developers.cloudflare.com/kv/api/read-key-value-pairs/ | full text read (limits); partial read (read API: cacheTtl, staleness note) | |
| W11 | Cloudflare docs, *Default cache behavior*. https://developers.cloudflare.com/cache/concepts/default-cache-behavior/ | partial read | Cache-Control rules, Edge TTL table |
| W12 | AWS docs, *How CloudFront processes HTTP 3xx status codes*. https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/http-3xx-status-codes.html | full text read | Whole page |
| W13 | AWS docs, *Manage how long content stays in the cache*. https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/Expiration.html | partial read | Default TTL, Cache-Control, invalidation passages |
| W14 | AWS docs, *Partition key design* (DynamoDB). https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html | full text read | Whole page |
| W15 | AWS docs, *Burst and adaptive capacity*. https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/burst-adaptive-capacity.html | partial read | Adaptive capacity |
| W16 | AWS docs, *Condition expression CLI example*. https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Expressions.ConditionExpressions.html | partial read | Conditional put |
| W17 | PostgreSQL docs, *Sequence manipulation functions*. https://www.postgresql.org/docs/current/functions-sequence.html | partial read | currval, lastval, the gaps caution |
| W18 | Sqids, *FAQ*. https://sqids.org/faq | partial read | Passages on secrecy and decoding |
| W19 | Fastly docs, *Request collapsing*. https://www.fastly.com/documentation/guides/concepts/cache/request-collapsing/ | partial read | Definition, scenario table, uncacheable warning, clustering and shielding |
| W20 | Amazon Builders' Library, *Caching challenges and strategies* (now served from builder.aws.com). https://aws.amazon.com/builders-library/caching-challenges-and-strategies/ | partial read | Paragraphs on cold cache, cache outage, soft and hard TTL, negative caching, coalescing |
| W21 | Google, *Web Risk overview* and *Safe Browsing*. https://cloud.google.com/web-risk/docs/overview , https://developers.google.com/safe-browsing | partial read | Overview, Lookup API, non-commercial notice |
| W22 | Dub, source code: `apps/web/lib/middleware/link.ts` and `apps/web/lib/api/links/cache.ts`, branch `main`. https://github.com/dubinc/dub | full text read (cache.ts); partial read (link.ts) | Branch read on 2026-12-26; may differ from what is deployed |
| W23 | Bitly, company pages: *About* https://bitly.com/pages/about/ , *URL shortener* https://bitly.com/pages/products/url-shortener/ , press release of 2026-02-03 https://bitly.com/pages/press/bitly-connection-layer-links-qr-codes-2026/ | partial read | About: headline counters, read from HTML attributes. Product page: redirect paragraph. Release: reliability and safety paragraphs |
| W24 | Archive Team, *URLTeam* wiki. https://wiki.archiveteam.org/index.php/URLTeam | partial read | Introduction, sequential-versus-random note, goo.gl and a few shortener entries. Volunteer wiki: leads only |

Failed or refused:

- Instagram, *Sharding & IDs at Instagram*: not read. The host
  (instagram-engineering.com) timed out on robots.txt and is Medium-hosted;
  medium.com's robots file disallows ClaudeBot. `could not access`.
- word.bitly.com (Bitly's old engineering blog): robots file disallows
  ClaudeBot. Not opened.
- Twitter, *Announcing Snowflake* (blog.x.com): HTTP 403. Not retried. W2
  is a separate first-party file.
- support.bitly.com article on how a short link works: HTTP 403. Not used.
  A search digest showed text from it; that text supports nothing.
- Two guessed bitly.com press addresses returned 404; the release was then
  found from the press index.

## Findings

### Codes

- One database can issue integers for many: Flickr keeps a table with one row
  and uses MySQL `REPLACE INTO` to bump its auto-increment; two servers hand
  out odd and even numbers so neither is a single point of failure; the two
  drift apart and that was harmless. In production since January 2006. It
  rejected GUIDs mainly for index size. (W1) [verified: read in source]
- Twitter's alternative needs no coordination per ID: 41 bits of
  milliseconds, 10 bits of machine id, 12 bits of sequence (4,096 per ms per
  machine). The generator refuses to issue IDs if the clock goes backwards.
  Required under 64 bits and only roughly time-ordered. (W2)
  [verified: read in source]
- A 63-bit ID of that shape needs up to 11 base62 characters
  (62^10 = 8.4e17 < 2^63 = 9.2e18 < 62^11 = 5.2e19), so it is a poor code
  for a *short* link. [derived]
- Database sequences leave gaps (aborted transactions, crashes); they cannot
  be gapless. (W17) [verified: read in source] Block allocation (each app
  server takes a range of, say, 1,000 numbers) loses the rest of a block on
  restart, which is acceptable for codes. [derived; not from a source]
- A conditional write ("put only if this key does not exist") makes random
  codes and custom aliases safe in one round trip: DynamoDB
  `attribute_not_exists`. (W16) [verified: read in source]
- Short URLs may be issued sequentially, randomly, a mix, or by hashing the
  URL; sequential reveals usage and adds concurrency concerns; bit.ly used a
  mix (as of 2016). (W5) [verified: read in source]
- Encoding a counter is not secrecy: Sqids says its IDs are not hashes, can
  be decoded, are not encryption, and may reveal counts. (W18)
  [verified: read in source]
- Hashing: the same long URL gives the same code (deduplication), but two
  owners then share one link and its statistics, and truncated hashes collide
  so the uniqueness check is still needed. [derived; no source]

### Redirect status and caching

- 301: permanent; heuristically cacheable; a client may change POST to GET.
  302: temporary; client should keep using the original URI. 307 and 308
  are the same pair with the method preserved; 308 is heuristically
  cacheable. (W3) [verified: read in source]
- "Heuristically cacheable" means a cache may pick its own freshness when
  no explicit expiry is sent. A cache must not use heuristics when an
  explicit expiry is present. (W3, W4) [verified: read in source] So the
  design lever is an explicit `Cache-Control`, not the status code alone.
  [derived]
- CDNs do not follow the RFC defaults exactly. Cloudflare, with no
  Cache-Control or Expires, keeps 301 for 120 minutes and also 302 for 20
  minutes; 404 for 3 minutes. (W11) [verified: read in source] CloudFront
  caches 3xx by its distribution settings and headers, and 307/308 only when
  the origin sends Cache-Control; its default TTL without a cache policy is
  24 hours. A changed TTL does not affect objects already cached; use
  invalidation. (W12, W13) [verified: read in source]
- Bitly says it issues 301 and does not reuse or modify short links (W23).
  Dub's code redirects with 302 (301 only for a domain's root link) (W22).
  [verified: read in source] Two real operators, two choices.
- No cache of any kind can be recalled from browsers. A 301 cached in a
  browser cannot be withdrawn when the link turns out to be malicious.
  [derived from W3; no source states it in these words]

### Read path

- A real layered read path (Dub, code): an in-process LRU (10,000 entries,
  5 s), then Redis (24 h expiry), then the database (MySQL via PlanetScale).
  The in-process layer exists to take load off Redis in spikes. If Redis
  errors, it falls back to a regional cache (5 min) then the database, and
  **stops recording clicks** to avoid timeouts. (W22)
  [verified: read in source]
- Click recording runs after the response (`ev.waitUntil`). (W22)
  [verified: read in source]
- Edge key-value store: Workers KV writes go to central stores and are not
  pushed to every location; reads are cached where they happen; changes can
  take 60 seconds or more to appear elsewhere; "not found" is cached too, so
  a just-created link can look missing. No atomic read-then-write. (W9)
  [verified: read in source] Limits: 1 write per second to the same key
  (not a place for click counters); key up to 512 bytes; value up to 25 MiB;
  cacheTtl default 60 s, minimum 30 s. (W10) [verified: read in source]
- DynamoDB: each partition is designed for up to 3,000 read units and 1,000
  write units a second; a read unit is one strongly consistent or two
  eventually consistent reads a second up to 4 KB; a write unit is one write
  a second up to 1 KB. So one item read with eventual consistency tops out
  around 6,000 reads a second. Adaptive capacity helps hot partitions but
  not beyond the partition maximum. (W14, W15) [verified: read in source;
  the 6,000 is derived]

### Stampedes and hot links

- Combining concurrent misses for one object into one origin request
  (request collapsing) is on by default in Fastly for cacheable misses. If
  the response is uncacheable, queued requests can be served one after
  another, in bad cases for minutes. So a redirect sent `no-store` gets no
  protection from the CDN. (W19) [verified: read in source; the last
  sentence is derived]
- Facebook's leases: the cache hands one client a token to refill a key and
  tells the rest to wait; by default one token per key per 10 s. For a set
  of herd-prone keys, peak database queries fell from 17K/s to 1.3K/s. (W7)
  [verified: read in source]
- XFetch: each request may refresh early, with a probability that rises as
  expiry approaches: refresh if `now - delta * beta * ln(rand()) >= expiry`,
  delta being the last recompute time, beta default 1. (W8)
  [verified: read in source]
- Amazon's guidance: coalesce requests; keep a soft and a hard TTL so stale
  data serves when the source is down; cache negative results; test with the
  cache off; shed load rather than pass a cold cache's full traffic to the
  database. (W20) [verified: read in source]
- Scanners and typos ask for codes that do not exist, so misses must be
  cached briefly (negative caching), which conflicts with "a new link works
  at once" (W9, W20). [derived]

### Guessing and enumeration

- 62^6 is about 5.7e10. A random sample (paper published 2016; scans earlier) of 100 million 6-character
  bit.ly codes found 42,229,055 live (42% full); one simple client sustained
  2.6 lookups a second against bit.ly's rate-limited API. (W5)
  [verified: read in source]
- goo.gl/maps used 5 characters; 63,970,000 tried, 23,965,718 live. After
  the report (September 2015) Google moved new Maps links to 11 or 12
  characters. (W5) [verified: read in source]
- The authors found private cloud documents, writable folders and map
  directions this way, and conclude that a short link is effectively public.
  Their advice: longer codes (10 or more), warn users, detect and block
  scanners, CAPTCHAs. (W5) [verified: read in source]

### Abuse

- Bitly states it checks links at creation and again at click, and that in
  2025 it blocked about one million malicious URLs and protected nearly one
  billion clicks with warnings. Company claim. (W23)
  [verified: read in source]
- A 2025 study found 22 of 88 company-run shorteners could be made to point
  off-brand, because their URL checks were flawed. (W6)
  [verified: read in source] Lesson: parse the URL properly before any
  allow-list check. [derived]
- Safe Browsing API is for non-commercial use; commercial services are sent
  to Web Risk. Web Risk's Lookup API gives no response-time guarantee and
  sees the URLs you ask about. (W21) [verified: read in source] So check at
  creation, re-check later in the background, not inside the redirect.
  [derived]

### Link life

See `talks-and-incidents.md` (goo.gl, git.io).

## Numbers

Sourced:

| Number | Conditions | Source |
|---|---|---|
| 2B+ links and QR codes created a year; 100B+ clicks and scans a year | Bitly's marketing counters, read 2026-12-26, no method or year stated; includes QR | W23 |
| "Hundreds of millions" of links and QR codes a month | Bitly release, Feb 2026. Conflicts in scale with 2B+ a year | W23 |
| 600M shortens and 6B clicks a month | Bitly talk, 2014, read only in a third-party write-up | talks T1 |
| 60+ photo uploads a second | Flickr, 2010 | W1 |
| 42% density of 6-character bit.ly codes; 2.6 queries/s per client | Paper published 2016; scans earlier | W5 |

Derived (recompute on the page):

- Bitly counters: 100e9 / 31,536,000 = about 3,200 redirects a second on
  average; 2e9 / 31,536,000 = about 63 creates a second; 50 reads per write.
  Order of magnitude only.
- 62^6 = 56,800,235,584; 62^7 = 3,521,614,606,208; 62^8 = 2.18e14.
- At 2e9 links a year, ten years is 2e10. In 62^7 that fills 0.57%: a random
  new code collides about 1 time in 176, and a random guess hits a live
  link about 1 time in 176. In 62^8: 0.0092%, about 1 in 10,900.
- Expected colliding pairs if 2e10 random 7-character codes are drawn with
  no check: n^2 / (2N) = about 57 million. The check is not optional.
- A counter would take about 1,760 years to use up 62^7 at 2e9 a year.
- Storage, say 500 bytes a link (assumption): 2e10 x 500 B = 10 TB.

## Disagreements and open questions

- 301 (Bitly) against 302 (Dub). The page should decide by need: editability,
  takedown and per-click counts favour 302 (or 301 with an explicit short
  max-age). The claim "302 is not cached" is false at CDNs (W11).
- Bitly's "never modifies links" (product page) may not cover paid
  destination editing; not checked.
- Bitly's monthly and annual figures do not agree (see table).
- Not found: a first-party post by any large shortener on its current
  storage engine, cache hit rate or latency. Do not invent these.
- Not found: a source for a typical cache hit rate or a read:write ratio
  beyond the derivation above. Treat 100:1 as "suppose".
- Block or range allocation of counters has no source here.

## Further reading picks

1. W1, Flickr ticket servers: about 5 minutes; the simplest real ID issuer.
2. W5, *Gone in Six Characters*: sections 3 and 6, about 20 minutes; why
   code length is a security decision.
3. W20, Amazon's caching article: about 25 minutes; what a cache does to
   you when it fails.
4. W9, How Workers KV works: about 5 minutes; edge reads and their
   staleness.
5. W7, leases section: about 10 minutes; senior level.
