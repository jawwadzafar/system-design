# Research notes: "Do you need an API gateway?" (written sources)

Date of access for every URL: 2026-12-26. Brief: when to add a gateway, what it
costs, how it fails. Out of scope: choosing a vendor, service mesh in depth.

Pages were downloaded with an ordinary request (default client name) after a
look at each host's robots file, turned into text with `w3m`, and read
directly. Mostly the article body was read with a filter dropping short lines,
so levels are `partial read`. Diagrams were not seen. Incidents and talks are
in `talks-and-incidents.md`.

## 1. Source access log

| ID | Title, author | Year | URL | Tier | Access | What was read |
|----|---------------|------|-----|------|--------|---------------|
| W1 | Pattern: API Gateway / Backends for Frontends, Chris Richardson | undated | https://microservices.io/patterns/apigateway.html | 1 | partial read | Context, forces, solution, variation, benefits and drawbacks, related patterns |
| W2 | Use API gateways in microservices, Azure Architecture Center | living page | https://learn.microsoft.com/en-us/azure/architecture/microservices/design/gateway | 1 | partial read | Opening through technology choice and deployment considerations |
| W3 | Gateway Offloading pattern, Azure | living page | https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-offloading | 1 | partial read | Problem, solution, benefits, most of the considerations |
| W4 | Gateway Aggregation pattern, Azure | living page | https://learn.microsoft.com/en-us/azure/architecture/patterns/gateway-aggregation | 1 | partial read | Problem, solution, considerations, when to use |
| W5 | Backends for Frontends pattern, Azure | living page | https://learn.microsoft.com/en-us/azure/architecture/patterns/backends-for-frontends | 1 | partial read | Problem, solution, considerations, when to use |
| W6 | Overambitious API gateways, Thoughtworks Technology Radar | several editions, dates not captured | https://www.thoughtworks.com/radar/platforms/overambitious-api-gateways | 2 | partial read | The blip texts of the editions on the page |
| W7 | Backends For Frontends, Sam Newman | undated here | https://samnewman.io/patterns/architectural/bff/ | 2 | partial read | Only keyword-matched passages on team ownership and BFF count |
| W8 | Service Architecture at SoundCloud, part 1: Backends for Frontends | 2021 (per text) | https://developers.soundcloud.com/blog/service-architecture-1/ | 1 | partial read | Keyword-matched passages only |
| W9 | Microservices, Lewis and Fowler | 2014 | https://martinfowler.com/articles/microservices.html | 2 | partial read | The "smart endpoints and dumb pipes" passages (keyword-matched) |
| W10 | Quotas for HTTP APIs, AWS docs | living page | https://docs.aws.amazon.com/apigateway/latest/developerguide/http-api-quotas.html | 1 | full text read | The quota table |
| W11 | REST API quotas, AWS docs | living page | https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-execution-service-limits-table.html | 1 | partial read | Timeout, header and payload rows |
| W12 | API Gateway pricing, AWS | living page | https://aws.amazon.com/api-gateway/pricing/ | 1 | partial read | Free tier and worked examples only; rate table not extracted |
| W13 | API Gateway SLA, AWS | living page | https://aws.amazon.com/api-gateway/sla/ | 1 | partial read | Commitment, credit tiers, uptime definition |
| W14 | Throttle requests to REST APIs, AWS docs | living page | https://docs.aws.amazon.com/apigateway/latest/developerguide/api-gateway-request-throttling.html | 1 | partial read | Introduction and types of throttle |
| W15 | Kong Gateway performance benchmarks, Kong | living page | https://developer.konghq.com/gateway/performance/benchmarks/ | 1 (vendor) | partial read | Method summary and first result table |
| W16 | How fast is Envoy?, Envoy FAQ | living page | https://www.envoyproxy.io/docs/envoy/latest/faq/performance/how_fast_is_envoy | 1 | full text read | Whole answer |

Not opened: Netflix Tech Blog (its robots file disallows ClaudeBot), logged as
`could not access`; nothing here rests on it. Paid books (Richardson,
*Microservices Patterns*; Newman, *Building Microservices*) not opened.

Gate: well over three tier 1 or 2 sources at full or partial read.

## 2. Findings

### What it is and why

- A single entry point that acts as a reverse proxy: routes requests to
  services, and may also authenticate, terminate TLS and rate-limit.
  [verified: W2]
- Three distinct jobs, worth separating on the page: routing, aggregation
  (one client call fans out to several services) and offloading shared
  concerns. [verified: W2]
- Without it, clients track many endpoints, are coupled to how services are
  split, make more round trips, and every public service repeats auth, TLS
  and rate limiting; there is also more exposed surface. [verified: W2, W1]
- Richardson presents the need as arising from a microservices architecture.
  [verified: W1] So with one service, a load balancer or reverse proxy covers
  routing and TLS, and the case is weak. [derived]

### Options and when each fits

- Nothing new: a plain reverse proxy or load balancer (nginx, HAProxy) does
  routing, TLS and load balancing. [verified: W2]
- Azure advises preferring the platform's built-in ingress and using a custom
  one only if it lacks needed flexibility. [verified: W2]
- Managed gateway or API management: for publishing APIs to outside users
  with keys, limits and auth; less to operate. [verified: W2]
- Mesh ingress gateway if a mesh already runs; weaker at WAF, API products
  and transformation. [verified: W2]
- Backends for frontends: one gateway per client type. [verified: W1, W5]
  Fits when client needs diverge; not when interfaces ask for much the same
  or there is only one. [verified: W5] Newman ties the number of BFFs to team
  ownership. [verified: W7] SoundCloud runs dozens of BFFs that also do
  gateway duties. [verified: W8]
- Aggregation is for high-latency clients (mobile); it is unnecessary when the
  caller sits near the services; for many calls to one service, a batch
  operation may be better. [verified: W4]
- Aggregation can live in a separate service behind the gateway, since its
  resource needs differ. [verified: W4]

### Costs

- One more component to build, deploy and run, plus an extra hop. Richardson
  judges the hop insignificant for most applications. [verified: W1]
- Every offloaded function adds latency. [verified: W3]
- Route rules, certificates and allow lists must change as services change,
  so put them in code with automation. [verified: W2]
- BFFs add services to run and tend to duplicate code. [verified: W5]
- It must be sized for peak bursts; under-sizing slows every service behind
  it. [verified: W3]

### Failure modes

- Single point of failure and bottleneck. [verified: W3, W4]
- Business logic creeps in: hard to test and deploy, a single point of
  control. Thoughtworks: generic concerns such as auth and rate limiting are
  fine, domain logic belongs in services. [verified: W6] Azure says never to
  offload business logic. [verified: W3] Fowler and Lewis describe the older
  Enterprise Service Bus version of this and prefer "dumb pipes".
  [verified: W9]
- Hard limits surface as errors: a slow or large request that the service
  would accept is cut off by the gateway. [derived from W10, W11]

### Defences

- Several instances, connection draining on restart. [verified: W3]
- Load test; timeouts, bulkheads, circuit breakers, retries; partial
  responses when one dependency is slow; async I/O; correlation IDs.
  [verified: W4]
- Throttle per client at the gateway. AWS uses a token bucket and returns
  429, and calls its limits best-effort targets, not guaranteed ceilings.
  [verified: W14]

## 3. Numbers

| Number | Conditions | Source |
|--------|-----------|--------|
| HTTP API: integration timeout 30 s max, not raisable; payload 10 MB | AWS default quotas, read 2026-12-26 | W10 |
| REST API: integration timeout 50 ms to 29 s; Regional and private can be raised, possibly at the cost of throttle quota; payload 10 MB | AWS, same date | W11 |
| HTTP API about $1.00 per million requests (first 300 million), then $0.90; REST example $3.50 per million | AWS worked examples; region not confirmed; data transfer extra | W12 |
| Monthly uptime commitment 99.95% per region | AWS SLA; remedy is service credit | W13 |
| Proxy, no plugins, 1 route: about 142,800 requests/s, P99 4.26 ms, P95 2.75 ms | Vendor benchmark; Kong on one dedicated c5.4xlarge on Kubernetes on AWS; first table on page, version tab not confirmed; not the latency added alone | W15 |
| Same, rate limit plus key auth: about 104,500 requests/s, P99 8.05 ms | As above | W15 |

- Envoy publishes no official benchmarks and says added latency depends on
  features and environment. [verified: W16]
- [derived] 100 requests/s all month is about 259 million requests (30 days),
  about $259 at $1.00 per million.
- [derived] 99.95% over 30 days allows about 21.6 minutes of downtime. A
  gateway in series with a service multiplies availabilities: two parts at
  99.95% give about 99.90%.

## 4. Disagreements and open questions

- Aggregation: W1 and W2 list it as a gateway job; W4 suggests it may belong
  in a service behind the gateway; W6 warns against logic in the gateway.
- BFF: W5 says GraphQL can remove the need; W8 runs many BFFs.
- Hop latency: W1 calls it insignificant; no neutral measurement of added
  latency was found. Do not state a per-hop figure.
- Not verified: AWS regional price table; Thoughtworks edition dates.

## 5. Further reading picks

- W1 (short): the pattern with benefits and drawbacks.
- W2 (10 minutes): options compared.
- W6 (2 minutes): the warning against logic in the gateway.
- W7 (20 minutes, estimate): when to split per client.
