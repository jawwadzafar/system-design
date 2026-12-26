# api-style: written sources

Question: REST, gRPC or GraphQL? In scope: when each wins, what it costs, how it
fails. Out: server push (next page), gateways, idempotency, timeouts in general.
Accessed 2026-12-26. Pages were fetched as raw text and tags stripped; no
summarising tool.

## 1. Source access log

| ID | Source | Year | URL | Access | What was read |
|---|---|---|---|---|---|
| W1 | IETF, RFC 9110 HTTP Semantics | 2022 | https://www.rfc-editor.org/rfc/rfc9110.txt | partial read | 9.2.1 to 9.2.3 and start of 9.3.1 |
| W2 | gRPC, Core concepts | n.d. | https://grpc.io/docs/what-is-grpc/core-concepts/ | partial read | Opening: IDL, four call types |
| W3 | G. Sheerin, gRPC and Deadlines | 2018 | https://grpc.io/blog/deadlines/ | full text read | Whole post |
| W4 | gRPC Load Balancing | 2017 | https://grpc.io/blog/grpc-load-balancing/ | full text read | Whole post, not pictures |
| W5 | J. Brandhorst, The state of gRPC in the browser | 2019 | https://grpc.io/blog/state-of-grpc-web/ | full text read | Whole post; old, current support not checked |
| W6 | gRPC, Performance Best Practices | 2024 rev. | https://grpc.io/docs/guides/performance/ | full text read | General, C++, Java, Python |
| W7 | Protocol Buffers, proto3 guide | n.d. | https://protobuf.dev/programming-guides/proto3/ | partial read | Field numbers, reserved fields, start of wire-unsafe changes |
| W8 | GraphQL, Performance | 2026 rev. | https://graphql.org/learn/performance/ | full text read | Whole page |
| W9 | GraphQL, Security | 2026 rev. | https://graphql.org/learn/security/ | full text read | Whole page |
| W10 | GraphQL, Serving over HTTP | n.d. | https://graphql.org/learn/serving-over-http/ | partial read | Passages on GET, caching, status codes (keyword search) |
| W11 | GitHub, rate and query limits for the GraphQL API | n.d. | https://docs.github.com/en/graphql/overview/rate-limits-and-query-limits-for-the-graphql-api | partial read | Primary and secondary limits, node limit, timeouts |
| W12 | M. Nally, gRPC vs REST (Google Cloud blog) | 2020 | https://cloud.google.com/blog/products/api-management/understanding-grpc-openapi-and-rest-and-when-to-use-them | full text read | Whole post (a few lines cut by the reader tool's line limit) |
| W13 | L. Byron, GraphQL: A data query language (Facebook) | 2015 | https://engineering.fb.com/2015/09/14/core-infra/graphql-a-data-query-language/ | full text read | Whole post |
| W14 | Stripe, API versioning | 2017 | https://stripe.com/blog/api-versioning | partial read | Prose up to "upgrades should be first-class / fixed-cost" |
| - | R. Fielding, dissertation, REST chapter | 2000 | https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm | could not access | Site robots file refuses AI clients. Fetched before the check; text deleted unread, nothing used |
| - | Netflix Tech Blog, GraphQL federation | 2020 | netflixtechblog.com | could not access | HTTP 403 |
| - | Shopify Engineering, N+1 and batching | 2018 | shopify.engineering | could not access | HTTP 403 |
| - | LinkedIn Engineering, Protobuf in Rest.li | 2023 | linkedin.com | could not access | Robots file refuses AI clients. Fetched before the check; text deleted unread |

## 2. Findings

### What the three are
- gRPC is RPC: you define services and methods in an interface file (protobuf by
  default), generate client and server code, and call over HTTP/2. Calls can be
  single request/response or streaming in either or both directions. W2, W12
  [verified: read in source]
- HTTP's model addresses resources and gives methods defined meanings: safe
  methods are read-only; PUT, DELETE and safe methods are idempotent. W1
  [verified: read in source]
- Much of what is called REST is not REST in the strict hypermedia sense; most
  "REST" APIs are URL templates described with OpenAPI, which Nally argues is
  RPC with a custom HTTP mapping. W12 [verified: read in source; his opinion]
- GraphQL: one typed schema; the client sends a query naming the fields it
  wants and the response mirrors it. Built at Facebook from 2012 for native
  mobile apps frustrated by the gap between endpoint data and screen data. W13
  [verified: read in source]

### When each fits
- Plain HTTP APIs need only general tools (browser, curl, basic library); this
  matters most for public APIs. W12 [verified]
- gRPC is attractive for internal APIs where you control every client and
  server. W12 [verified]
- GraphQL suits many client screens needing different shapes of related data:
  fewer round trips on mobile networks. W13 [verified]

### Costs
- gRPC needs special software and code generation in both builds; proxies and
  API management tools can do much less with it; no standard ETag/If-Match or
  partial update equivalent. W12 (2020) [verified]
- Browsers cannot speak native gRPC: gRPC-Web plus a translating proxy is
  required, and (as of 2019) no client-side or bidirectional streaming. W5
  [verified; dated, re-check]
- GraphQL moves caching work: the default is POST. GET with persisted queries
  restores HTTP and CDN caching; long query text can exceed URL limits. W8, W10
  [verified]
- GraphQL needs demand control: pagination, depth and breadth limits, alias and
  batch limits, cost analysis. Request-count rate limits are not enough. W9
  [verified]
- Trusted documents (an allow-list of queries) work for first-party clients
  only, not public APIs. W9 [verified]

### Failure modes
- gRPC load balancing: many requests share one long-lived HTTP/2 connection, so
  a connection-level (L4) balancer balances connections, not requests. Fix:
  request-level (L7) proxy or client-side balancing. W4 [verified]; the pinning
  itself is shown in talks notes T3, T4.
- Streams cannot be rebalanced once started and are hard to debug. W6 [verified]
- gRPC's default deadline is effectively very large; client and server can
  disagree about whether a call succeeded. W3 [verified]
- Protobuf: a field number must never change or be reused; deleted numbers
  should be reserved, or old and new code decode each other wrongly. W7
  [verified]
- GraphQL N+1: resolving a list field by field makes one backend call per item;
  batching (DataLoader) is the usual fix. W8 [verified]
- GraphQL over HTTP: a response with non-null data gets a 2xx even when it
  carries errors, so status-code dashboards can miss failures. W10 [verified]

### Defences and evolution
- Stripe keeps old clients working by adding only compatible changes freely and
  putting breaking ones behind date-named versions pinned per account; it says
  each version adds code to maintain. W14 [verified]
- GraphQL evolves by adding fields and deprecating old ones without version
  numbers. W13 [verified]

## 3. Numbers

| Number | Conditions | Source |
|---|---|---|
| 5,000 points per hour per user; 2,000 points per minute secondary limit on the GraphQL endpoint | GitHub.com; docs as read 2026-12-26; may change | W11 |
| first/last must be 1 to 100; at most 500,000 total nodes per call; requests over 10 seconds terminated | same | W11 |
| Example query (100 repositories, 50 issues each, 60 labels each) costs 51 points | GitHub's worked example | W11 |
| Hundreds of billions of GraphQL calls a day | Facebook, stated 2015 | W13 |
| Almost a hundred backwards-incompatible upgrades over six years | Stripe, 2017 | W14 |

Derived: 100 x 50 = 5,000 issues, each needing a label fetch; one short query can
demand thousands of backend lookups. [derived]

## 4. Disagreements and open questions
- GraphQL says it is as cacheable as a parameterised REST API (W8); that holds
  only with GET or persisted queries. The unqualified claim should not be used.
- Nally prefers hypermedia REST and calls it a minority style (W12).
- Not verified: any measured size or latency comparison of protobuf vs JSON
  or gRPC vs REST. Do not put a speed multiplier on the page.
- Not checked: current gRPC-Web streaming support; browser HTTP/2 limits.

## 5. Further reading
- Nally (W12), 15 min: the clearest comparison of the models.
- GraphQL Security page (W9), 10 min: what running a public graph requires.
- gRPC Load Balancing (W4), 8 min: the first operational surprise.
- Stripe versioning (W14), 10 min: evolving a REST-style public API.

## 6. Experiments

Scripts in `experiments/` are reruns written during revision 1, not the
originals. Node 24.16. `connections.mjs` (plain HTTP/2, no gRPC) printed
300 / 0 / 0 with one connection and 100 / 100 / 100 with three.
`field-reuse.mjs` (hand-encoded protobuf bytes, no library) read a value
written as `price_cents` back as `quantity: 4999`. The original field test
used protobufjs; its version was not recorded.
