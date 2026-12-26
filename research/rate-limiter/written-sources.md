# Written sources: a rate limiter (case study, step 66)

Researched 2026-12-26. Brief: design a limiter service many callers share. In
scope: where the check runs, how counts are shared and sharded, rule
configuration and rollout, failure and hot keys. Out of scope: re-teaching the
choice of algorithm, key and 429 behaviour, which `rate-limiting` already covers.

## Source access log

Pages were fetched as raw text with curl (default client name) after checking
each host's robots file, and converted to plain text by script. Figures and
diagrams were not seen.

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Envoy `ratelimit` service README, https://raw.githubusercontent.com/envoyproxy/ratelimit/main/README.md (`main` branch) | partial read | Configuration format, local cache, Redis modes, pipelining, timeouts, failover, health checks |
| W2 | Databricks, "High Performance Ratelimiting at Databricks", https://www.databricks.com/blog/high-performance-ratelimiting-databricks | full text read | Whole post |
| W3 | Raghavan et al., "Cloud Control with Distributed Rate Limiting", SIGCOMM 2007, authors' copy https://cseweb.ucsd.edu/~snoeren/papers/drl-sigcomm07.pdf | partial read | Abstract, introduction, section 2 to the start of 2.4, end of related work, conclusion. Algorithms and evaluation not read |
| W4 | Visser and Szopa, Doorman design document, https://raw.githubusercontent.com/youtube/doorman/master/doc/design.md | partial read | Passages on leases, server tree, master election, throughput estimate, learning mode |
| W5 | Grab, "How We Designed the Quotas Microservice to Prevent Resource Abuse", https://engineering.grab.com/quotas-service (date not on the extracted page) | full text read | Whole post |
| W6 | Redis, "Redis cluster specification", https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/ | partial read | Goals, write safety, replication, hash slots |
| W7 | Envoy, "Global rate limiting", https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_features/global_rate_limiting | full text read | Whole page (development version) |
| W8 | Envoy, "Rate Limit Quota" filter, https://www.envoyproxy.io/docs/envoy/latest/configuration/http/http_filters/rate_limit_quota_filter | partial read | Assignment, no-assignment, expiry and reporting passages |
| W9 | Stripe docs, "Rate limits", https://docs.stripe.com/rate-limits | partial read | Global, endpoint and concurrency limits |
| W10 | Discord docs, "Rate limits", https://docs.discord.com/developers/topics/rate-limits | partial read | Buckets, headers, global limit |
| W11 | Shopify, "API limits", https://shopify.dev/docs/api/usage/limits | partial read | Leaky bucket passage |
| - | Redis benchmark documentation | partial read, not used | Figures seen without their test conditions |
| - | Figma, rate limiting post | could not access | Robots file refuses named AI clients (checked during the rate-limiting research); not requested |
| - | uber.com rate limiting posts | could not access | uber.com refused an agent earlier; not requested, and news digests of it are not used |

## Findings

Sources already in the published `rate-limiting` ledger (Stripe blog, Amazon
fairness article, Cloudflare counting post) were not re-researched.

### Where the check runs

- Envoy offers two global designs: a call to a rate limit service for each new
  connection or request, and a quota design where each proxy reports load
  periodically and is assigned a share. (W7) [verified: read in source]
- A local token bucket in front of the global service absorbs bursts that could
  overwhelm it. (W7) [verified: read in source]
- The open reference service is written in Go with a Redis backend. Envoy's
  page says no open source reference server exists for the quota design. (W7)
  [verified: read in source]
- In the quota design, the proxy can be set to allow or deny while waiting for
  a first assignment, and to keep or replace an assignment after it expires.
  The server rebalances shares by each proxy's load. (W8) [verified: read in source]
- Databricks moved from gateway to service to one Redis, to clients that count
  locally and report in batches about every 100 ms, allow by default, and get
  back what to reject. The stated trade is some overshoot for no remote call on
  the request path. (W2) [verified: read in source]
- Grab's clients publish usage to Kafka; a central service aggregates and
  pushes decisions back, so the check reads local memory. (W5) [verified: read in source]
- Doorman leases capacity to cooperating clients through a tree of servers, so
  no single server is contacted by all. It needs callers you control. (W4)
  [verified: read in source]; the limit on use is [derived].

### Sharing and sharding the count

- The reference service supports one Redis, a second one for per-second limits,
  Sentinel and Cluster modes, pipelining, and a local cache of keys already over
  limit so they are not looked up again. (W1) [verified: read in source]
- Redis Cluster divides keys into 16,384 hash slots, replicates asynchronously,
  and can lose acknowledged writes around failover. (W6) [verified: read in source]
  For a limiter this means a short period of extra allowance. [derived]
- Databricks' single Redis was a single point of failure; it replaced it with
  in-memory counting on servers that each own a slice of the keys, using an
  auto-sharding system. (W2) [verified: read in source]
- A request with several limits can fan out to many owners; Databricks grouped
  entries bound for the same server. (W2) [verified: read in source]
- Grab aggregates locally and writes to Redis every 50 ms because a call per
  event made Redis the bottleneck; it spreads keys with consistent hashing.
  (W5) [verified: read in source]
- UCSD's paper frames the split problem: enforcing the full limit at every site
  multiplies it, a fixed share under-serves uneven traffic, and no distributed
  limiter can be both perfectly accurate and responsive because of the delay
  between limiters. (W3) [verified: read in source]

### Rules

- The reference service's rules are nested descriptors (domain, key, value,
  limit per second to day), with a shadow mode per rule or globally, and a rule
  can replace another. (W1) [verified: read in source]
- Published APIs layer limits: Stripe states a global limit, per-endpoint
  limits and a separate concurrency limit. (W9) Discord has a global limit plus
  per-route buckets named in a response header. (W10) Shopify uses a leaky
  bucket whose size and restore rate vary by API and plan. (W11)
  [verified: read in source]

### Failure

- The reference service's README says the calling proxy allows by default on
  deadline, with a setting to deny. (W1) [verified: read in source]
- A Redis that stops answering without closing connections can leave them
  blocked for about 15 minutes on default Linux settings; the README's remedies
  are an I/O timeout, a TCP user timeout and a readiness probe. It warns against
  failing liveness on Redis, since restarting cannot fix it. (W1) [verified: read in source]
- While Redis is slow, commands already sent still execute and count even if
  the caller gave up. (W1) [verified: read in source]
- Doorman has a learning mode after a new server takes over. (W4) [verified: read in source]

## Numbers

| Number | Source | Conditions |
|---|---|---|
| Quotas handles 200,000 peak requests a second; 12 application servers of 8 vCPU, 6 cache nodes of 2 vCPU; decisions lag up to 200 ms | W5 | Grab's production and internal benchmarks; post date unknown, instance types are old |
| Batch report about every 100 ms; up to 10 times lower tail latency; 99th percentile network latency 10 to 20 ms in one cloud | W2 | Databricks, starting early 2023 |
| Reference service default Redis timeout 10 s; README example for failover 1 s | W1 | `main` branch, December 2026 |
| 100 requests a second per account (live mode); 50 concurrent | W9 | Stripe defaults, read December 2026 |
| 50 requests a second per bot | W10 | Discord, read December 2026 |

Derived, not measured: 200,000 checks a second at one store round trip each is
200,000 store operations a second before counting multiple rules per request;
batching every 100 ms turns this into 10 reports a second per client process
(per destination server).

## Disagreements and open questions

- Central check per request (W7, W1), pushed decisions (W5), leased or assigned
  quota (W4, W8) and optimistic local counting (W2) are all used. They differ in
  added latency against accuracy.
- W2 says token buckets were too costly in Redis for them; the published page
  shows a short Redis script. The difference may be scale; not resolved.
- No trustworthy latency figure for a single limiter check was found.
- A version of the case with strict billing-grade limits needs a different
  design (see talks file, OpenAI).

## Further reading picks

- Databricks post (about 10 minutes): a redesign with its trade-offs.
- Envoy ratelimit README (skim, 15 minutes): a real rule format and failure settings.
- Grab Quotas (about 10 minutes): asynchronous decisions.
- Raghavan et al. (senior, long): the theory of splitting one limit.
