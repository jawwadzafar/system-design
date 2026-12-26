# Rate limiting (step 50): written sources

Question: how do you limit what one caller can do? In scope: the counting
algorithm, where to enforce, shared or local counters, what the caller is told.
Out of scope: overload and load shedding in general (step 49,
`research/overload/`) and the full limiter design (step 66).

Researched 2026-12-26. Pages were fetched with curl (default client name, after
a robots check of the named host) and the extracted text read. Figures and
graphs were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Tarjan, "Scaling your API with rate limiters", Stripe, 2017, https://stripe.com/blog/rate-limiters | full text read | Article body; linked code not opened |
| W2 | Desgats, "How we built rate limiting capable of scaling to millions of domains", Cloudflare, 7 June 2017, https://blog.cloudflare.com/counting-things-a-lot-of-different-things/ | full text read | Article; figures not seen |
| W3 | Yanacek, "Fairness in multi-tenant systems", Amazon Builders' Library, 13 November 2020, https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/ (redirects to builder.aws.com) | full text read | Article; diagrams not seen |
| W4 | Mosolgo, "How we scaled the GitHub API with a sharded, replicated rate limiter in Redis", 5 April 2021, updated 2023, https://github.blog/engineering/infrastructure/how-we-scaled-github-api-sharded-replicated-rate-limiter-redis/ | partial read | Problem, design, release, both bugs, start of scripts |
| W5 | Google, *Site Reliability Engineering*, "Handling Overload", https://sre.google/sre-book/handling-overload/ | partial read | Per-customer limits and client-side throttling |
| W6 | RFC 6585, sections 4 and 7.2, https://www.rfc-editor.org/rfc/rfc6585.txt | partial read | Those sections |
| W7 | RFC 9110, section 10.2.3, https://www.rfc-editor.org/rfc/rfc9110.txt | partial read | Retry-After |
| W8 | IETF draft-ietf-httpapi-ratelimit-headers-12, "RateLimit header fields for HTTP", November 2026, https://datatracker.ietf.org/doc/draft-ietf-httpapi-ratelimit-headers/ | partial read | Status, sections 2 to 2.1.2, start of 3, Retry-After precedence |
| W9 | NGINX, `ngx_http_limit_req_module`, https://nginx.org/en/docs/http/ngx_http_limit_req_module.html | full text read | Module page |
| W10 | Envoy, "Global rate limiting" and "Local rate limiting", https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting and .../local_rate_limiting | full text read | Both pages (development version of the docs) |
| W11 | Envoy, HTTP rate limit filter reference, https://www.envoyproxy.io/docs/envoy/latest/api-v3/extensions/filters/http/ratelimit/v3/rate_limit.proto | partial read | `timeout` and `failure_mode_deny` fields |
| W12 | AWS, "Throttle requests to your REST APIs", https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html | full text read | Whole page |
| W13 | GitHub Docs, "Rate limits for the REST API", https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api | partial read | Primary and secondary limits, headers, exceeding |
| W14 | Redis docs, `INCR`, "Pattern: rate limiter", https://redis.io/docs/latest/commands/incr/ | partial read | The rate limiter patterns |
| W15 | Brandur, "Rate Limiting, Cells, and GCRA", 2015, https://brandur.org/rate-limiting | partial read | Time-bucketed, leaky bucket and GCRA passages |
| W16 | Databricks, "High performance ratelimiting at Databricks", https://www.databricks.com/blog/high-performance-ratelimiting-databricks | partial read | Legacy design, batch reporting, accuracy, rebuild |
| - | Figma, "An alternative approach to rate limiting" | could not access | robots file refuses named AI clients; not opened |
| - | Uber, rate limiting posts on uber.com | could not access | Not requested: uber.com refused an agent in step 49 research. Search digests were not used |
| - | Google Cloud, "rate limiting strategies and techniques" | could not access | The address now redirects to a general load page; not used |

## Findings

### What it is and why

- A limiter counts what one key (user, account, IP address, endpoint) does and
  refuses or delays the excess. [verified: read in source, W1, W9]
- Purpose: one caller's spike, script or abuse should not take capacity from
  the rest. Amazon frames it as fairness: the unplanned part of one tenant's
  load is rejected and others stay predictable. [verified: W1, W3]
- It is different from load shedding, which decides on the state of the whole
  system, not on who is asking. [verified: W1, W3]
- A quota also lowers availability: a caller can be refused while capacity is
  free. [verified: W3]
- Google sets per-customer quotas from agreed usage, in CPU seconds, and lets
  them add up to more than capacity. [verified: W5]

### Options: what to count

- **Fixed window**: one counter per key per period. Cheap; allows spikes at the
  reset. [verified: W2, W14]
- **Log of timestamps**: accurate, costly in memory and processing.
  [verified: W2]
- **Sliding window estimate**: current window count plus the previous count
  weighted by the share of it still inside the window. Two numbers per key; it
  assumes the previous window was evenly spread. [verified: W2]
- **Token bucket**: a token per request, refilled at a set rate up to a cap (the
  burst). Used by Stripe and AWS API Gateway. [verified: W1, W3, W12]
- **Leaky bucket**: in NGINX, excess requests are delayed to the set rate until
  a burst size, then refused; `nodelay` skips the delay. Default burst is zero.
  [verified: W9]
- **GCRA**: a leaky-bucket form that stores one "theoretical arrival time"
  instead of refilling a counter. [verified: W15]
- **Concurrency limit**: at most N requests in progress per caller. Stripe uses
  it for expensive endpoints, where callers retry slow requests. [verified: W1]
- **Cost weighting**: count expensive requests as several, or debit after the
  true cost is known, even below zero. GitHub's secondary limits use points
  (most reads 1, most writes 5) and CPU time. [verified: W3, W13]
- Two buckets in series bound the burst rate while still allowing a large
  burst. [verified: W3]

### Options: where to enforce

- At a gateway, proxy or firewall in front, which also absorbs the rejected
  traffic. Amazon layers several. [verified: W3, W10, W12]
- In application middleware, where the caller and operation are known (Stripe,
  GitHub). [verified: W1, W4]
- In the client: Google's adaptive throttling fails requests locally once
  requests exceed K times accepts over two minutes, because rejecting also
  costs the server. [verified: W5]
- RFC 6585 notes that answering each request with 429 costs resources, and a
  server under attack may drop connections instead. [verified: W6]

### Options: shared or local counters

- **Local**: no extra network hop. Each server holds a share: limit divided by
  number of servers. Works only if traffic spreads evenly; connection-level
  balancing, several load balancers or DNS caching break that, mostly for small
  limits and few connections. [verified: W3]
- **NGINX limit_req** keeps state in a shared memory zone on one server; a
  `sync` parameter exists in the commercial product. [verified: W9]
- **Shared store** (Redis, memcached): one count for the fleet. Stripe keeps
  buckets in Redis. [verified: W1] GitHub sharded Redis by key, one primary and
  several replicas, with Lua scripts for atomicity. [verified: W4]
- **Key-owned servers**: consistent hashing sends each key to one tracker that
  counts in memory. A very busy key makes a hot spot. [verified: W3, W16]
- **Both**: a local token bucket absorbs big bursts before the global service.
  [verified: W10]
- **Asynchronous**: count locally, report periodically, accept some overshoot.
  Cloudflare increments off the request path and flags a client for mitigation;
  Databricks clients report about every 100 ms and allow by default.
  [verified: W2, W16]
- Cloudflare counts per point of presence, not globally. [verified: W2]

### Failure modes

- Separate read and write of a counter races; make it atomic (INCR in a
  transaction, or a script). Redis documents a leaked key when INCR and EXPIRE
  are split. [verified: W14, W4]
- A shared counter evicted from a cache that also serves other data gives the
  caller a fresh window. [verified: W4]
- GitHub: reading usage from a replica and then writing to the primary produced
  refusals whose headers said 5000 remaining; a reset time built from TTL plus
  application clock wobbled by a second. [verified: W4]
- The limiter is a new dependency. Stripe advises failing open on any error,
  with kill switches, alerts and dark launch first. [verified: W1]
- Envoy's `failure_mode_deny` is a boolean: true blocks traffic when the limit
  service does not answer, so the unset value lets it through [derived from
  proto boolean default]; the call timeout defaults to 20 ms. [verified: W11]
- A limit set too low or keyed wrongly refuses real users: see the incidents
  file.
- A single shared Redis was Databricks' single point of failure and added tail
  latency. [verified: W16]

### What the caller is told

- 429 Too Many Requests; the response should explain, and may carry
  Retry-After. The RFC leaves identification and counting open. [verified: W6]
- Retry-After is a number of seconds or an HTTP date. [verified: W7]
- 429 for "you exceeded your quota", 503 for "the service cannot"; some older
  AWS services return 503 for rate exceeded. [verified: W3, W1]
- NGINX returns 503 by default, changeable with `limit_req_status`.
  [verified: W9]
- GitHub sends x-ratelimit limit, remaining, used, reset and resource headers;
  answers 403 or 429; asks clients to wait, then back off exponentially; warns
  that continuing may get an integration banned. Values can differ between
  regions. [verified: W13]
- RateLimit and RateLimit-Policy headers are an Internet-Draft, not a standard.
  Retry-After takes precedence over them. [verified: W8]
- AWS calls its throttles and quotas best-effort targets, not guaranteed
  ceilings. [verified: W12]
- Callers need metrics showing how close they are to the quota. [verified: W3]
- Retrying a throttled call adds load; the AWS SDK's standard mode stops
  retrying when errors are frequent. Bulk APIs and change streams remove the
  need for many calls. [verified: W3]

## Numbers

| Number | Source, date | Conditions |
|---|---|---|
| Sliding window estimate: 0.003% of requests wrongly allowed or limited; 6% average difference from the real rate | W2, 2017 | 400 million requests from 270,000 sources, Cloudflare's analysis |
| GitHub REST: 60 requests an hour unauthenticated (per IP), 5,000 authenticated; 100 concurrent | W13, read 2026-12-26 | Primary and secondary limits; change over time |
| NGINX: 1 MB zone holds about 16 thousand 64-byte or 8 thousand 128-byte states | W9 | State size depends on 32 or 64 bit platform |

Derived arithmetic, not from a source:

- [derived] A token bucket with rate r and capacity b admits at most b + r*t
  requests in any interval of t seconds. At r = 10 and b = 50, one minute
  admits at most 650.
- [derived] A fixed window of 100 a minute admits 200 within a few seconds
  around a boundary.
- [derived] W2's example: 42 * (45/60) + 18 = 49.5 against a limit of 50.
- [derived] 100 a second split over 10 servers is 10 each; if one caller's
  connections reach only 2 servers, it gets about 20.

## Disagreements and open questions

- 429 or 503: the RFC and Amazon separate them; NGINX defaults to 503; GitHub
  also uses 403.
- Token bucket or sliding window: Cloudflare chose the window estimate partly
  because memcached could not do a bucket atomically and two parameters are
  hard to tune; Databricks moved all limits to token bucket. Both are
  constraint-driven.
- Fail open or closed: W1 says open. No source read argues closed in general;
  login and other abuse limits as a case for closed is [unverified: memory].
- Not verified: how common the per-server split is in practice; any latency
  figure for a Redis check.

## Further reading picks

1. W1, Stripe. Short; the four limiter kinds and the safety advice.
2. W3, Yanacek. Long; fairness, local against distributed, client side.
3. W2, Cloudflare. About 9 minutes; the sliding window and async counting.
4. W4, GitHub. About 8 minutes; bugs a shared limiter really has.
