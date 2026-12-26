FAIL

# Fact check, url-shortener, round 1

Checked 2026-12-26 against freshly downloaded sources (public pages, default curl client). Derived numbers recomputed in python3, including SVG values. The staff review was not read.

## Count by verdict

- supported: 18
- supported with a wording fix: 9
- not supported: 1
- own inference: 35
- could not verify: 0
- total rows: 63 (related claims are grouped)

One row marked own inference (the shared cache size) does not hold.

## Fixes that matter most

1. Row 8 (blocks the pass): the bit.ly sampling was not done in 2016; that is the publication year.
2. Cloudflare default lifetimes: add the eligibility condition.
3. 301/302: state that RFC 9110 does not let a cache choose a lifetime for a 302.
4. Bitly: the same page advertises changing link destinations.
5. Shared cache bound: it also holds newly created links and not-found entries.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Brief inputs: 100M links/month, 100 clicks, 5x peak, 5 years, 1 minute | Brief | own inference | labelled in ledger | - |
| 2 | Assumptions: public link, 99.9% of clicks, no reuse, approximate counts | Step 1 | own inference | labelled 'we add these' | - |
| 3 | 39/s creation, 190 peak; 10B clicks; 3,860/s; 19,300 peak | Step 2 | own inference | python: 38.6, 192.9, 3858, 19290 | - |
| 4 | 6B links; 3 TB at 500 B; 9.7 MB/s out | Step 2 | own inference | python: 3.0 TB, 9.65 MB/s | - |
| 5 | 62 symbols, unique key, redraw; random identifier | Step 3 | own inference | consistent with choose-ids | - |
| 6 | Table: 57 billion/9; 3.5 trillion/590; 218 trillion/36,000; 62^8/6e9 = 36,400 | Step 3 table | own inference | python: 9.47, 587, 36,390 | - |
| 7 | At 1,000 guesses/s: 86.4M/day; 146,000 live links at 7 characters; 2,400 at 8 | Step 3 | supported with a wording fix | python: 147,205 and 2,374. 146,000 comes from dividing by the rounded 590 | Write 'about 147,000'. |
| 8 | Georgiev and Shmatikov sampled 6-character bit.ly links in 2016 | Step 3 | not supported | arXiv 1604.02734v1: 2016 is the publication date (10 Apr 2016). Section 9 reports disclosures from May and September 2015 that rest on the scans; section 4 says the traversal method worked October 2014 to February 2016 | 'In a paper published in 2016, ... reported sampling 6-character bit.ly links ...'. research/url-shortener/written-sources.md carries the same slip. |
| 9 | They found private documents; advised 10 characters or more | Step 3 | supported | Sections 4, 6: 'tokens of 10 characters or more would make it difficult to scan the entire token space' | - |
| 10 | 82,000 colliding pairs; retry at most once in 36,400; one every three minutes | Step 3 | own inference | python: 82,440; 36,390/190 = 192 s | - |
| 11 | Custom names, reserved words, retry handling, idempotency | Step 3 | own inference | reasoning holds | - |
| 12 | Flickr's 2010 ticket server: one database whose only job was issuing numbers | Step 3, ledger | supported with a wording fix | Flickr post: 'A Flickr ticket server is a dedicated database server'; it runs two, handing out odd and even numbers | 'a dedicated database (Flickr ran two, for safety) whose only job ...'. |
| 13 | Sqids authors say such encoding is not encryption | Step 3 | supported | sqids.org/faq: 'There is no encryption of any kind'; IDs 'could be decoded' | - |
| 14 | Sequential codes can be walked; hash and scrambled-counter trade-offs | Step 3 | own inference | reasoning holds | - |
| 15 | Schema; relational default; 190 writes/s; 190 pages; replicas; restore time | Step 4 | own inference | which-database, choose-ids agree | - |
| 16 | DynamoDB documents 'put only if absent' | Step 4 | supported | AWS CLI example, 'Conditional put': attribute_not_exists | - |
| 17 | Such a store splits codes across machines by itself | Step 4 | supported | DynamoDB 'Partitions and data distribution': partition management handled entirely by DynamoDB. Page not in ledger | Optional: add to ledger. |
| 18 | 301 'moved for good', 302 'for now' | Step 5 | supported | RFC 9110 15.4.2, 15.4.3 | - |
| 19 | The difference is not cached or not cached; a cache may keep a 301 for its own time when none is stated, and must not when one is stated | Step 5 | supported with a wording fix | RFC 9110 15.1: 301 is heuristically cacheable, 302 is NOT; RFC 9111 4.2.2: heuristics only for such codes or responses marked public; never over an explicit expiry. The page gives the 301 half only, so the actual difference is missing | Add: 'and may not choose one for a 302 (unless it is marked public); either can be cached when you state a lifetime'. |
| 20 | Cloudflare: with no caching header keeps 301 120 min, 302 20 min, 404 3 min | Step 5, ledger | supported with a wording fix | Default cache behavior, Edge TTL table: figures correct. Same page: 'Cloudflare only caches based on file extension ... does not cache HTML or JSON by default'; the cache-status page: ineligible requests are DYNAMIC, no lookup. A short link has no extension, so by default it is probably not cached at all (that last step is inference) | Add the condition: 'for responses it treats as cacheable (by default chosen by file extension; a rule can widen that)'. |
| 21 | no-store: keep nothing; private: no shared caches; check CDN overrides | Step 5 | supported | RFC 9111 5.2.2 (item 5), 5.2.2 (item 7); Cloudflare cache-control docs: Edge Cache TTL rules override | - |
| 22 | No copy you cannot reach; every click reaches you | Step 5 | own inference | holds | - |
| 23 | Bitly's product page says it uses 301 and does not reuse or change links | Step 5, ledger | supported with a wording fix | FAQ: 'Bitly issue a 301 ... doesn't reuse or modify shortened links'. The SAME page also says 'Change where your links lead, or set them to expire automatically'. Page then uses 301 as the choice for 'destinations never change' | Say 'Bitly's FAQ says ..., though the same page also advertises changing where links lead'. |
| 24 | Dub's code answers 302 | Step 5 | supported | link.ts: status 302 (301 only for the _root key) | - |
| 25 | s-maxage=30 alternative: shared caches 30 s, browsers revalidate | Step 5 | own inference | RFC 9111; Cloudflare cache-control page says s-maxage overrides max-age for shared caches | - |
| 26 | 5,000 clicks/s per server (supposed); 4 needed, 8 run | Step 6 | own inference | 3.86 | - |
| 27 | Cache-aside; 5 s and 50 s lifetimes counted from the database read | Step 6, figure | own inference | holds | - |
| 28 | Shared cache holds ONLY links read in the last 50 s, at most 965,000 entries, under 0.5 GB | Step 6 | own inference | Arithmetic right (19,300 x 50; 0.48 GB) but premise does not hold: the same section also writes new links on creation and caches 'not found' entries, which a scanner can multiply | Say 'links read or created in the last 50 seconds, plus short-lived not-found entries'; drop 'only' and 'at most'. |
| 29 | Hot link 4,800/s; 1.6 shared reads/s; at most 8 replica reads | Step 6 | own inference | 4,825; 8/5 = 1.6 | - |
| 30 | Not-found cache 5 s; creation writes cache; refill only if absent | Step 6 | own inference | holds | - |
| 31 | Empty cache: 19,300 lookups/s, 9,650 each | Step 6 | own inference | 9,650 | - |
| 32 | Long lifetimes plus delete can leave stale for a day | Step 6 | own inference | holds | - |
| 33 | Workers KV: change can take 60 s or more; 'not found' cached; read near users | Step 6 | supported | How KV works, Consistency | - |
| 34 | Expiry, delete, takedown; never remove the row | Step 7 | own inference | holds | - |
| 35 | Worst case 5 + 50 + 5 = 60 s; CDN and browser 0; replica rule; outage exception | Step 7, staleness-budget.svg (title, bar, ticks 0/5/55/60, legend) | own inference | sum and bar geometry checked | - |
| 36 | Counting: answer first, event to log, worker; loses or double counts | Step 8 | own inference | holds | - |
| 37 | 200 B events; 2 TB a month; 3.9 MB/s | Step 8 | own inference | 2.0 TB; 3.86 | - |
| 38 | Dub records clicks after the response, stops when its cache fails | Step 8 | supported | link.ts: ev.waitUntil(recordClick); no-op when redisFailOver | - |
| 39 | Column counter: 19,300 writes/s vs 190 | Step 8 | own inference | holds | - |
| 40 | 22 of 88 company brand shorteners could be made to point elsewhere through flawed address checks (2025, Fudan) | Step 9, ledger | supported with a wording fix | NDSS 2025: 'We discover 22 vulnerable DUSSs out of 88'. But only 50 link-shortening APIs were found and tested, so 88 is the number located, not tested; flaw classes include domain assets, not only address checks | 'the researchers found flaws in 22 of the 88 they located (they could test APIs for only some of them)'. |
| 41 | Web Risk is for commercial use; Lookup gives no response-time promise | Step 9 | supported | Safe Browsing: non-commercial only; Web Risk overview: 'don't provide guarantees on lookup response time' | - |
| 42 | 69,000 lookups/s; 20M a day = 230/s | Step 9 | own inference | 69,444; 231 | - |
| 43 | Bitly says it checks links at creation and at click | Step 9 | supported | Press release 3 Feb 2026 | - |
| 44 | Second region design and both-region write alternative | Step 10 | own inference | holds | - |
| 45 | Whole design drawing and alt text | figure, whole-design.svg | own inference | matches text | - |
| 46 | Redirect path drawing, alt, desc: 5 s, 50 s, replica, 302 no-store | figure, redirect-path.svg | own inference | matches text | - |
| 47 | goo.gl: said 2024 all links would stop; over 99% no activity in previous month | Pitfalls | supported with a wording fix | Original notice excepts goo.gl links generated by Google apps (Maps sharing); the 99% is verbatim | 'all links made with its shortener' or note the Google-app exception. |
| 48 | August 2025: kept the ones with recent activity | Pitfalls | supported with a wording fix | Update: only links with no activity in late 2024 are deactivated | 'dropped only those with no activity in late 2024'. |
| 49 | git.io: end announced 2022, told links were in papers and print, kept read-only | Pitfalls, ledger | supported | GitHub changelog, 27 April 2022 update | Framing: git.io was ended for security, not for being quiet, so it does not illustrate the bullet's heading. Separate the two. |
| 50 | Failure modes: empty cache, primary fails, slow cache, scanner | Production | own inference | holds | - |
| 51 | Cloudflare 12 June 2025: KV's central store failed 2 h 28 min; cached served, the rest failed | Production | supported | Post: 2 h 28 min; 90.22% of requests failed; uncached keys returned 503/500 | - |
| 52 | Buttondown July 2026: most custom-domain tracking links broken over six hours after migration; monitoring misconfigured; users reported | Production | supported | incident-0032: 15:13 to 21:29 UTC | - |
| 53 | Bitly May 2025: public API down 22 minutes, existing links worked | Production | supported | status page: 18:12Z to 18:34Z | - |
| 54 | 10x: 38,600 / 193,000 / 1,930; 60B; 30 TB; 20 TB; 39 servers; 3,600 guesses | Going deeper | own inference | 38,580 / 192,901 / 1,929; 38.6; 3,639 | - |
| 55 | 100x: 1.9M/s; 600B; 300 TB; 200 TB; hundreds of servers; 1 GB/s | Going deeper | own inference | 1.93M; 386 servers; 0.97 GB/s | - |
| 56 | 62^9 = 13.5 quadrillion; 22,600 guesses; 10 characters 1.4 million | Going deeper | own inference | 22,562; 1,398,832 | - |
| 57 | Fastly documents that requests queued for an uncacheable response can be served one at a time | Senior | supported with a wording fix | Request collapsing WARNING: consecutive only when the response is not cacheable AND no hit-for-pass marker can be made; the advice is to pass such requests around the cache | Add 'unless the service is set to pass them around the cache'. |
| 58 | Facebook's memcache paper: leases | Senior | supported | NSDI 2013, 3.2.1 | - |
| 59 | Check yourself 1 | Check yourself | own inference | holds | - |
| 60 | Check yourself 2: 5 + 600 + 5; failed delete leaves up to 10 minutes | Check yourself | own inference | 610 s; with the lag and memory layers a failed delete leaves up to 10 minutes 10 seconds | 'about 10 minutes'. |
| 61 | Check yourself 3: second cache cluster | Check yourself | own inference | holds | - |
| 62 | Read next: Flickr ran in production; Gone in Six Characters sections 3 and 6; Amazon caching; goo.gl notice and update | Read next | supported | Flickr: 'in production since ... January 2006'; section titles match; all open | Reading times are estimates. |
| 63 | Ledger: access levels and uses; own-reasoning paragraph | Sources | supported | levels match the research logs | - |

## Ledger findings

- Every row's access level matches the research log. Nothing rests on model memory or a secondary summary. No talk or video is implied to be watched.
- The DynamoDB partitioning behaviour has no ledger row (row 17); optional.
- No copied text or figures; incidents are first-party.

## Link findings

- All external links returned 200. The Amazon caching article redirects to builder.aws.com; Web Risk to docs.cloud.google.com; github.com/dubinc/dub now redirects to github.com/dubinc/dub.link (consider updating; the raw files still served from dubinc/dub main).
- All internal links resolve to tracked pages with status published. All three images exist.

## Outside the fact check

- The production bullet headed 'The check is on the wrong thing' does not match its content (an outage of a backing store).

## Not checked

- Behaviour of a live Cloudflare zone on an extensionless redirect was not tested.
- Reading-time estimates.
