FAIL

# Fact check: rate-limiting, round 1 (2026-12-26)

Two items are not supported: the GitHub "read and write in the same place" lesson (claim 38) and one ledger entry (claim 62). Both are small fixes. No number on the page is wrong.

Sources were downloaded again and their extracted text read. "Own" means the project's own reasoning.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Token bucket, per account or key, shared one-step store, as the default | Short answer, summary | own inference | Holds. Stripe and Amazon describe the parts | Add "token bucket as default" to the own-reasoning list |
| 2 | On store failure let through, limit roughly per server, alert | Short answer | supported | Stripe, implementation advice: fail open, alerts. Local backstop is own, and listed | none |
| 3 | Tell a refused caller when to retry | Short answer | supported | RFC 6585 s4 (MAY); GitHub Docs | none |
| 4 | Advice flips where the limit "guards against abuse" | Short answer, summary, SVG, alt text | supported with a wording fix | Own, but too broad. Stripe calls its request limiter the most important one for preventing abuse and still says fail open. The page's runaway script is abuse in this sense too | Say "where each uncounted request does harm, such as password guessing or spending" in all four places |
| 5 | A limiter counts per key and refuses or delays | Plain words | supported | NGINX module; Stripe | none |
| 6 | Tokens refill at a rate up to a burst; quiet caller bursts, steady caller gets the rate | Plain words, mermaid | supported | Amazon, "Local admission control" | none |
| 7 | Load shedding looks at system state, a limit at who asks; can refuse with spare capacity | Plain words | supported | Stripe, "Rate limiters and load shedders"; Amazon, "Load shedding plus fairness" | none |
| 8 | Shedding is the previous step on the path | Plain words | supported | `content/topic-map.json`, `overload` | none |
| 9 | Concurrency limit for slow or costly operations where callers retry; Stripe described it | What | supported | Stripe, "Concurrent requests limiter" | none |
| 10 | A costly request may take several tokens, or be debited afterwards | What | supported | Amazon, "Quota visibility and flexibility" | none |
| 11 | Table: token bucket, fixed window, sliding estimate, log, and when to choose | How | supported | Cloudflare, "Algorithms" and "Sliding windows". "Choose it when" is own, and listed | none |
| 12 | Fixed window is cheapest, allows two windows around the reset; log accurate and memory-heavy | How | supported | Cloudflare on both; "two windows" is arithmetic | none |
| 13 | NGINX leaky bucket delays excess requests to a steady pace | How | supported with a wording fix | NGINX: delays only up to the burst size, then refuses; the default burst is zero | "delays excess requests, up to a set burst, to a steady pace" |
| 14 | Key on account or API key, else address, loosely; gateway coarse, application fine | Which key | own inference | Holds. The address point is listed; the gateway and application sentence is not | List it |
| 15 | Local share needs no call and is right only with even spread | Where | supported | Amazon, "Distributed admission control" | none |
| 16 | A shared store adds a call and a new failure; default by limit type | Where | own inference | Holds; default listed | none |
| 17 | Read then write lets two take the last token; a Redis script runs as one step | Where | supported | Redis "Scripting with Lua": atomic execution. GitHub post: Lua for atomicity | none |
| 18 | The script: refill, take, wait in whole seconds | Script | own inference | Traced by hand, not run (no Redis here). A missing key gives a full bucket; wait is at least 1 when refused | Say it needs Redis 5 or later: it writes after calling `TIME` (Redis docs, "Script replication"; GitHub post says the same) |
| 19 | 0 allows, positive is seconds to wait, -1 is over capacity | After script | own inference | Matches the code | none |
| 20 | Store clock means differing server clocks cannot disagree; idle key expires once full, forgetting changes nothing | After script | own inference | Holds. TTL is `burst/rate` from the last call, never earlier than full | none |
| 21 | Fail open is the default; Stripe advises it | Store down | supported | Stripe: catch exceptions so errors fail open | none |
| 22 | Keep a loose local bucket behind fail open | Store down | own inference | Holds, listed | none |
| 23 | Fail closed for password guessing and spending | Store down | own inference | Labelled in the ledger. Reasoning is incomplete: refusing all sign-ins turns a store outage into a sign-in outage, and whoever can break the store can cause it. A strict local limit is a third choice the page does not weigh | State that cost; mention the strict local limit |
| 24 | Answer 503 when failing closed, because the fault is yours | Store down | own inference | Holds: RFC 9110 s15.6.4 (server unable to handle the request for now); Amazon (5xx server, 429 client) | none. Optionally add that 503 may carry `Retry-After` |
| 25 | Short timeout; a slow store is as bad as a dead one | Store down | own inference | Holds. Not in the own-reasoning list | List it |
| 26 | SVG and alt text: the four choices | Picture | supported with a wording fix | Matches the body; "abuse" as in claim 4 | As claim 4 |
| 27 | A limit refuses work you could have done | Costs | supported | Amazon: quotas also reduce availability | none |
| 28 | Network round trip, sized for the whole rate; no trustworthy latency figure | Costs | own inference | Holds | none |
| 29 | Needs monitoring, capacity, off switch | Costs | supported | Stripe: kill switches, alerts | none |
| 30 | Address may hide an office; many accounts, many budgets | Costs | own inference | Listed | none |
| 31 | Each 429 costs resources; may drop connections or absorb in front | Costs | supported | RFC 6585 s7.2; Amazon, layers | none |
| 32 | Limits become a contract; show what is left | Costs | own inference | Listed; visibility is in Amazon | none |
| 33 | burst + rate x t; 650; 5 seconds | Numbers | own inference | Arithmetic correct | none |
| 34 | 200 within seconds; 10 each, about 20 on 2 servers | Numbers | own inference | Arithmetic correct | none |
| 35 | GitHub: 60 an hour unauthenticated by address, 5,000 signed in, other limits on top | Numbers | supported | GitHub Docs, primary and secondary limits | none |
| 36 | NGINX: 1 MB holds about 16k 64-byte or 8k 128-byte states; 1M keys about 125 MB | Numbers | supported | NGINX, `limit_req_zone`; arithmetic correct | "there" means 64-bit; optional |
| 36a | Cloudflare 2017: 0.003% wrong over 400 million requests | Numbers | supported | "Sliding windows to the rescue" | none |
| 37 | Eviction from a shared cache gives a full budget again | Quietly wrong | supported | GitHub post, "The Problem" (fixed windows in Memcached) | none |
| 38 | GitHub replica read produced refusals with requests remaining. "Read and write in the same place." | Quietly wrong | not supported | The first sentence is right ("Fix 2"). The second is not GitHub's remedy: they kept reads on replicas, moved expiry into the application so stale data is ignored, and built refusal headers from the first read | Replace with that remedy, or mark the sentence as the page's own advice and say GitHub did otherwise |
| 39 | A replica taking over without the newest counts gives extra tokens; usually acceptable | Quietly wrong | own inference | Holds: lost takes or keys come back, capped at burst. It can be cited: Redis "Replication" docs say replication is asynchronous and writes can be lost in failover | Optionally cite it |
| 40 | GitHub Jan 2026: old emergency blocks refused some ordinary users; finding the layer took log work | Old limits | supported | "What we found", "Tracing through the stack" | none |
| 41 | Expiry date on temporary rules; name the rule in the log | Old limits | own inference | Expiry matches the post; the log line is own | none |
| 42 | PostHog, 24 October 2025: address limiter saw the balancer; header not trusted; 97%; 72 minutes; tested only direct; no alert | Key is wrong | supported | Post-mortem, October 24 root causes and timeline | none |
| 43 | Test behind real proxies, log the key, report-only first, alert | Defence | supported | PostHog; Stripe (dark launch). Logging the key is own | none |
| 44 | GitHub, 30 January 2025: cache hardware failed, no automatic failover, 26 minutes, up to 44% | Store | supported | Availability report, January 30 | none |
| 45 | 429, `Retry-After` in seconds, explanation; back off further; 503 for "we cannot" | Refused callers | supported | RFC 6585 s4; RFC 9110 s10.2.3; GitHub Docs; Amazon | none |
| 46 | Count locally and report in batches, accepting overshoot | Deeper | supported | Databricks, batch-reporting | none |
| 47 | Databricks: reports about every 100 ms, allows by default | Deeper | supported | Same | none |
| 48 | Cloudflare counts per site and off the request path | Deeper | supported | "Anycast" and "Sliding windows" | none |
| 49 | One owner per key; a busy key loads one server | Deeper | supported | Amazon, consistent hashing, "hot spot" | none |
| 50 | A local bucket in front absorbs the worst, a layering Envoy documents | Deeper | supported with a wording fix | The "absorb large bursts" passage is on Envoy's Global rate limiting page, not the cited Local page. Envoy puts it before a global limit service, not a single-owner design; Amazon is the source that suggests local control for hot keys | Cite the global page too; say Envoy documents it in front of a global limiter |
| 51 | GCRA behaves like a leaky bucket and stores one time | Deeper | supported | Brandur, "GCRA": theoretical arrival time | none |
| 52 | Cloudflare chose the estimate partly because its store could not update "a bucket" in one step | Deeper | supported with a wording fix | The source says this of the leaky bucket, under the memcached protocol; a footnote says compare-and-set exists but contends badly | "could not practically update a leaky bucket in one step" |
| 53 | Databricks moved all limits to token buckets | Deeper | supported | "converting all our ratelimits to token bucket" | none |
| 54 | Moore argues concurrency limiting is "often better" | Deeper | supported with a wording fix | Abstract says concurrency control "can be a superior way" | "can be better" |
| 55 | SRE book: clients fail calls locally when many are refused | Deeper | supported | "Client-Side Throttling" | none |
| 56 | Doorman, under the YouTube account: cooperating clients lease capacity; neither restrains the uncooperative | Deeper | supported | Design document, overview and lease. Last clause is own and holds | none |
| 57 | RateLimit headers still a draft; "if both appear, Retry-After wins" | Deeper | supported with a wording fix | Draft 12, November 2026. Precedence is between `Retry-After` and `RateLimit`. As written, "both" reads as `RateLimit` and `RateLimit-Policy` | "If `Retry-After` is sent with them, it wins" |
| 58 | Quiz 1: 20 served, 10 refused, wait at least a second | Quiz | supported with a wording fix | Arithmetic right. A token returns in 0.2 s; one second is only because the header counts whole seconds | Say so |
| 59 | Quiz 2: shared store; 125 each would refuse; fail open | Quiz | own inference | Holds | none |
| 60 | Quiz 3: suspect the key | Quiz | own inference | Holds, matches PostHog | none |
| 61 | Read next: authors, content, links | Read next | supported | All three open and match | none |
| 62 | Ledger: GitHub post used for "application middleware" | Sources | not supported | The post never mentions middleware. Stripe is the source that does | Remove from the GitHub row (add to Stripe if wanted) |
| 63 | Other ledger rows: what each was used for; no talk watched | Sources | supported | Checked above. Envoy row: see claim 50 | none |

## Counts

64 claims: supported 35, supported with a wording fix 8, not supported 2, could not verify 0, own inference 19.

## Ledger findings

- "Application middleware" in the GitHub row is wrong (claim 62).
- Envoy: add the Global rate limiting page, which the research log records as read (claim 50).
- Add to the own-reasoning list: token bucket as the default, gateway against application, the short store timeout, logging the key and naming the rule.
- Redis documentation now supports the atomic-script sentence, the Redis 5 condition and the failover point. If cited, add it as `partial read` (scripting intro: atomicity and replication sections; replication page: asynchronous replication passages), read by the fact checker.
- Access levels match the research log. No claim rests on memory or a summary. No long quotations or copied figures.

## Link findings

All external links returned 200 (Stripe, Amazon and the GitHub blog redirect to their current addresses). The three internal page links exist. The relative SVG path resolves.

## Not checked

- The Lua script was not executed.
- The SVG was read as source, not rendered; its labels match the text apart from claim 4.
- Reading times are labelled estimates.
