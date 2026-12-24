# Research notes: "How should a call fail? Timeouts, retries and backoff" (written sources)

Researcher pass over written sources (papers, first-party engineering articles, official docs).
Talks and incident reports are in `talks-and-incidents.md` in the same folder. Date of access for
every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with an ordinary request and its text
(converted with `w3m` or `pdftotext`) was read directly, not through a summarising tool. Where only
some sections or keyword-matched passages were read, the access level is `partial read` and the row
says which parts. Figures and charts are images and were not seen; nothing below rests on a value
that appears only inside a chart.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Timeouts, retries, and backoff with jitter (Amazon Builders' Library) | Page byline shows only "Marc", AWS employee. Marc Brooker as the full name is model memory. | Published 5 Dec 2019 (page states it) | https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/ (redirects to builder.aws.com) | 1 | full text read | Whole article: introduction, Timeouts, Retries and backoff, Jitter, Conclusion. |
| S2 | Exponential Backoff And Jitter (AWS Architecture Blog) | Marc Brooker | 4 Mar 2015, with an update note dated May 2023 | https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/ | 1 | full text read | All prose. The 13 figures, including the sleep formulas and every result chart, are images and were NOT seen. |
| S3 | `backoff_simulator.py` in aws-samples/aws-arch-backoff-simulator (the simulator S2 links to) | AWS (file header says it was used for the S2 post) | undated file; S2 is 2015 | https://raw.githubusercontent.com/aws-samples/aws-arch-backoff-simulator/master/src/backoff_simulator.py | 1 | partial read | First 90 of 159 lines: the network model and all five backoff classes. Not read: the client and run loop. |
| S4 | Site Reliability Engineering, ch. 21 "Handling Overload" | Alejandro Forero Cuervo (chapter); eds. Beyer, Jones, Petoff, Murphy | 2016 (year from memory; page footer says copyright 2017) | https://sre.google/sre-book/handling-overload/ | 1 | full text read | Whole chapter. Figures 21-1 and 21-2 and the rejection-probability formula are images, not seen. |
| S5 | Site Reliability Engineering, ch. 22 "Addressing Cascading Failures" | Mike Ulrich (chapter author from memory, not re-checked this session) | 2016 (as S4) | https://sre.google/sre-book/addressing-cascading-failures/ | 1 | partial read | Read in full: "Retries" and all of "Latency and Deadlines" (picking a deadline, missing deadlines, deadline propagation, cancellation propagation, bimodal latency). Not read: the rest of the chapter. |
| S6 | gRPC guide: Deadlines | gRPC authors | current docs | https://grpc.io/docs/guides/deadlines/ | 1 | full text read | Overview, client deadlines, server deadlines, deadline propagation. The diagram came through as its text source. Language-support list skipped. |
| S7 | gRPC guide: Retry | gRPC authors | current docs | https://grpc.io/docs/guides/retry/ | 1 | full text read | Whole guide. The linked gRFC design documents were not opened. |
| S8 | gRPC guide: Request Hedging | gRPC authors | current docs | https://grpc.io/docs/guides/request-hedging/ | 1 | partial read | Overview, use cases, configuration, hedging policy, throttling. Not read: the tail of the page after the throttling section. |
| S9 | The Tail at Scale (CACM 56(2)) | Jeffrey Dean, Luiz André Barroso | Feb 2013 | https://www.barroso.org/publications/TheTailAtScale.pdf (co-author's own site) | 1 | partial read | Read: "Component-Level Variability Amplified By Scale", "Reducing Component Variability", "Living with Latency Variability", "Within Request Short-Term Adaptations" (hedged and tied requests) and Table 1. Not read: the opening sections in full, cross-request adaptations, large information-retrieval systems, conclusions. Table 2 not read. |
| S10 | Metastable Failures in Distributed Systems (HotOS '21) | Bronson, Aghayev, Charapko, Zhu | 2021 | https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf | 1 | partial read | Read this session: the request-retries case study, the end of the failover paragraph, the "Approaches to Handling Metastability" passages on trigger versus root cause, change of policy during overload, and prioritisation. Figure 2 not seen. (The add-a-cache notes log a full read by an earlier researcher; this session re-read only those parts.) |
| S11 | Fixing retries with token buckets and circuit breakers | Marc Brooker | 28 Feb 2022 (date from URL) | https://brooker.co.za/blog/2022/02/28/retries.html | 1 | full text read | Whole post. Three result graphs are images, not seen; only the prose descriptions of them were read. |
| S12 | Will circuit breakers solve my problems? | Marc Brooker | 16 Feb 2022 | https://brooker.co.za/blog/2022/02/16/circuit-breakers.html | 1 | full text read | Whole post including footnotes. One image not seen. |
| S13 | What is Backoff For? | Marc Brooker | 11 Aug 2022 | https://brooker.co.za/blog/2022/08/11/backoff.html | 1 | partial read | Everything up to and including footnote 3. The last footnote was cut off in my read. Two result graphs not seen. |
| S14 | AWS SDKs and Tools reference: Retry behavior | AWS | current docs (page describes behaviour that is opt-in "until it becomes the default") | https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html | 1 | partial read | Read: retry modes, settings, the retry flow, error classification, backoff formula and worked examples 1 and 2, the retry quota section up to "When does the quota block retries". Not read: the rest of example 3, long-polling and service-specific sections. |
| S15 | CircuitBreaker (bliki) | Martin Fowler | 6 Mar 2014 | https://martinfowler.com/bliki/CircuitBreaker.html | 2 | partial read | Opening explanation, the state logic of the two Ruby examples, the half-open description. Not read: the closing discussion after the second example. |
| S16 | Circuit Breaker pattern (Azure Architecture Center) | Microsoft | page says last updated 2025-03-21 | https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker | 1 | partial read | Keyword-matched passages: the note contrasting it with Retry, the three states, counters, the "inappropriate time-outs" consideration, "might not be suitable when". Not read end to end. |
| S17 | Retry pattern (Azure Architecture Center) | Microsoft | current docs | https://learn.microsoft.com/en-us/azure/architecture/patterns/retry | 1 | partial read | Retry strategies (cancel, retry immediately, retry after delay), the aggressive-policy warning, idempotency paragraph, the nested-retry consideration. Not read end to end. |
| S18 | Finagle user guide: Clients (Retries module) | Twitter / Finagle authors | current docs | https://twitter.github.io/finagle/guide/Clients.html | 1 | partial read | The "Retries" section only (retry budget defaults, the `RetryBudget` factory arguments, non-retryable failures). |
| B1 | Release It! Second Edition | Michael Nygard | 2018 | https://pragprog.com/titles/mnee2/release-it-second-edition/ | 2 | model memory | Not opened. Supports no claim. S15 and S12 both credit it for popularising the circuit breaker; that attribution is all that was verified. |
| B2 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |
| B3 | Building Resilient Distributed Systems (early access) | Sam Newman | forthcoming | (not fetched) | 2 | model memory | Not opened. Known only because the author mentions it in his talk transcript (see talks file). Supports no claim. |
| X1 | Envoy docs: Circuit breaking | Envoy authors | current docs | https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/upstream/circuit_breaking | 1 | abstract only | Fetched; only one keyword-matched line was looked at (it recommends retry budgets over a static active-retry cap). Not cited for anything else. |
| X2 | Linkerd blog post on retry budgets | Buoyant | 2016 (memory) | URL guessed from memory | 1 | could not access | The guessed URL returned 404. Not searched further. |

Gate: seven tier 1 sources at `full text read` (S1, S2, S4, S6, S7, S11, S12) and five more at
`partial read` with the relevant sections read in full (S5, S9, S10, S13, S14). The gate of three is met.

---

## 2. Findings

### 2.1 What the decision is, and why a call needs a time limit

- A remote call can fail in ways a local call cannot: it can be slow, or never answer. While the
  caller waits it keeps holding whatever the request needed (S1 lists memory, threads, connections,
  ephemeral ports). Enough waiting callers and the caller itself runs out. A timeout is the longest
  the client will wait. (S1) `[verified: read in source]`
- Amazon's stated practice is a timeout on every remote call, and on any call across processes even
  on the same machine, covering both connecting and the request itself. (S1)
  `[verified: read in source]`
- gRPC sets no deadline by default, so a client can wait "effectively forever" unless the developer
  sets one. (S6) `[verified: read in source]`
- The SRE book's version: with no deadline or a very long one, a problem that ended long ago keeps
  consuming server resources until restart. (S5) `[verified: read in source]`
- Deadline versus timeout: a deadline is a point in time, a timeout is a duration. gRPC uses
  "deadline" throughout and converts a timeout into a deadline when the call starts. (S6)
  `[verified: read in source]`
- Tools described in S1 as the three basics: timeouts, retries, backoff, with jitter added to stop
  retries arriving together. (S1) `[verified: read in source]`

### 2.2 Choosing a timeout

- Too long and the timeout stops being useful, because resources are held while waiting. Too short
  has two costs: more traffic and latency from needless retries, and the risk that a small rise in
  backend latency makes every request time out and retry, which is a full outage. (S1)
  `[verified: read in source]`
- Amazon's method inside one region: decide what rate of false timeouts is acceptable (their
  example is 0.1%), then use the matching latency percentile of the downstream service (p99.9 in
  that example) as the timeout. (S1) `[verified: read in source]`
- Stated limits of that method: it does not work when clients are far away over the internet (add
  worst-case network latency); it does not work when p99.9 is close to p50 (add padding, or a small
  latency rise times out a lot of requests); and timeouts in some client libraries do not cover
  everything, for example DNS lookup or the TLS handshake. (S1) `[verified: read in source]`
- A worked story from S1: a dependency call had a timeout of about 20 ms. It timed out just after
  deployments because the timer included setting up a new secure connection, which took longer than
  20 ms. Fixed by opening connections at process start, before taking traffic. (S1)
  `[verified: read in source]`
- gRPC's advice is less precise: start from an educated guess based on network latency and server
  processing time, then validate with load testing. (S6) `[verified: read in source]`
- The SRE book calls it "something of an art": long deadlines move the damage up the stack when a
  lower layer is in trouble, short ones make expensive requests fail every time. (S5)
  `[verified: read in source]`
- The SRE book's thread-pool example shows why "long" is dangerous. Ten frontends with 100 threads
  each (1,000 threads), 1,000 QPS, 100 ms per request, so about 100 threads busy. If 5% of requests
  never complete and the deadline is 100 seconds, those 50 QPS need 5,000 threads. The frontend can
  then serve only 19.6% of requests, an 80.4% error rate, from a fault that touched 5%. The guidance
  that follows: deadlines several orders of magnitude above mean latency are usually bad, and look
  at the latency distribution, not the mean. (S5) `[verified: read in source]`
- Failing early beats waiting: if a backend is known to be unavailable, return an error at once
  instead of holding resources for the full deadline. (S5) `[verified: read in source]`

### 2.3 Deadlines passed down a chain of calls

- Without propagation each hop invents its own timeout and downstream servers work on requests the
  original caller has abandoned. The SRE book's example: A calls B with 10 s; B spends 8 s, then
  calls C with a hardcoded 20 s; C starts 5 s later and works on believing it has time, though A
  gave up already. (S5) `[verified: read in source]`
- With propagation the deadline is set once, high in the stack, and every call in the tree shares
  that absolute deadline. Example: A picks 30 s, spends 7 s, so B gets 23 s; B spends 4 s, so C
  gets 19 s. (S5) `[verified: read in source]`
- Refinements in S5: trim the outgoing deadline slightly (a few hundred milliseconds) for network
  transit and the client's own post-processing; consider an upper bound on outgoing deadlines for
  non-critical or normally fast backends, but know the traffic mix or some request types will
  always fail. (S5) `[verified: read in source]`
- A server should check the remaining deadline before each stage of work (S5's example stages are
  parsing, backend request, processing), and should not start a request that has already missed
  its deadline while queued. S5's example: a 10 s deadline, 11 s spent in a queue. (S5)
  `[verified: read in source]`
- gRPC specifics: propagation from an incoming call to outgoing calls is on by default in Java and
  Go and must be enabled in C++. gRPC sends the deadline over the wire as a remaining timeout so
  clock differences between machines do not matter. (S6) `[verified: read in source]`
- When the deadline passes, the gRPC client fails the call with `DEADLINE_EXCEEDED` and the gRPC
  server cancels the call, but the server application must itself stop any work it started; a
  long-running handler should check for cancellation periodically. (S6)
  `[verified: read in source]`
- Cancellation propagation goes further than deadlines: when a call fails for good or its result is
  no longer wanted (for example the other half of a hedged pair answered), cancel the whole call
  tree instead of letting it run to the deadline. (S5) `[verified: read in source]`
- S5 notes one exception: a server doing a long catch-up job with checkpoints may sensibly check
  the deadline only after writing a checkpoint. (S5) `[verified: read in source]`

### 2.4 When a retry helps

- Systems of this kind rarely fail all at once. They have partial failures (some fraction of
  requests fail) and transient failures (a request fails for a short time). Sending the same
  request again often succeeds. (S1) `[verified: read in source]`
- Google's frame: if only a small subset of backend tasks is overloaded, retry at once, since the
  retry will probably land on a different task; if a large subset is overloaded, do not retry and
  let the error reach the caller. (S4) `[verified: read in source]`
- Simple model from S11: with a downstream failure rate of x and N retries, the caller's failure
  rate falls sharply (the post writes x^N), while at 100% failure the system does 1 + N times the
  work. (S11) `[verified: read in source]` Strictly, N retries is N + 1 attempts, so independent
  failures give x^(N+1). `[derived]`
- Azure's three choices on a failure: cancel (the fault is not transient), retry immediately (a
  rare fault such as a corrupted packet), retry after a delay (busy or connectivity faults). (S17)
  `[verified: read in source]`

### 2.5 When a retry harms

- "Retries are 'selfish'": the client spends more of the server's time to improve its own odds.
  Harmless when failures are rare. When the failures come from overload, retries add load, make it
  worse, and can keep load high after the original problem is gone. (S1)
  `[verified: read in source]`
- Amplification across layers. S1: a five-deep call stack ending at a database, three tries at
  each layer, raises database load 243 times when the database starts failing. S5: backend,
  frontend and JavaScript layers each making 3 retries (4 attempts) can turn one user action into
  64 database attempts. S4 calls it a "combinatorial explosion". (S1, S5, S4)
  `[verified: read in source]`
- Where to retry. S1: retry at a single point in the stack. S4: only the layer immediately above
  the one rejecting requests should retry; when that layer gives up it returns an "overloaded;
  don't retry" error (or a degraded response) so no layer above tries again. (S1, S4)
  `[verified: read in source]`
- The retry feedback loop, worked in S5: a backend limited to 10,000 QPS receives 10,100; the 100
  rejected are retried and added to the next second's traffic; the retry volume grows each second,
  fewer first attempts succeed, and the backend may crash, pushing its load to its neighbours. Even
  after incoming load drops below the limit, the problem may persist if failures are expensive to
  serve. Recovery then needs load cut sharply or the retries stopped. (S5)
  `[verified: read in source]`
- The same loop as a "metastable" failure, worked in S10: a database is fast below 300 QPS; the
  application sends 280 QPS and retries once after 1 s; a 10 s network outage causes a surge;
  latency rises; every query now times out and is retried, so the database sees 560 QPS and never
  recovers, though the trigger has gone. The system was "vulnerable" from 150 QPS upward. Recovery
  needs load under 150 QPS or retries limited to under 20 QPS. The paper treats the feedback loop,
  not the trigger, as the root cause. (S10) `[verified: read in source]`
- S10 calls request retries one of the most common mechanisms that keep such a failure going, and
  reports one geo-distributed system whose added retries and failover targets gave a worst-case
  work amplification of over 100 times. (S10) `[verified: read in source]`
- Only retry what can succeed. Do not retry permanent errors or malformed requests; give overload
  its own status so callers back off instead of retrying. (S5) HTTP's split between client errors
  (do not retry unchanged) and server errors (may succeed later) is the usual guide, though S1 notes
  eventual consistency blurs it: a client error now can be a success a moment later. (S1, S5)
  `[verified: read in source]`
- Only retry what is safe to repeat. A timeout or failure does not mean the side effect did not
  happen. Read-only calls are typically safe; calls that create things may not be unless the API
  provides idempotency. (S1, S17) `[verified: read in source]` Mechanics belong to the
  `idempotency` page.
- gRPC's default position reflects this: with no retry policy configured it only performs
  "transparent" retries, where it is certain the server application never saw the request, and once
  response headers arrive the call is committed and never retried. (S7)
  `[verified: read in source]`
- Timeouts and retries interact: a too-short timeout produces retries of requests that would have
  succeeded, and the abandoned first attempts may still be running on the server. (S1, S5)
  `[verified: read in source]`
- Retries hide in dashboards. S5 warns that a graph of retry rates can be read as a symptom when it
  is a compounding cause. (S5) `[verified: read in source]`

### 2.6 Backoff and jitter

- Backoff: wait between tries instead of retrying at once. Exponential backoff multiplies the wait
  after each attempt. Because that grows fast, implementations cap it ("capped exponential
  backoff"), which leaves the problem that every client then retries forever at the capped rate, so
  the number of retries is limited too. (S1) `[verified: read in source]`
- Why backoff alone disappoints: clients that failed together back off by the same amounts and
  return together. S2's simulation of many clients contending for one row showed backoff without
  jitter leaving calls in clusters with idle gaps between, so contention was barely reduced. (S1,
  S2) `[verified: read in source]` (prose only; the charts were not seen)
- Jitter adds randomness to the wait so retries spread out to a roughly constant rate. In S2's
  simulation with 100 contending clients, adding jitter cut the number of calls by more than half
  and also shortened time to completion compared with un-jittered backoff. (S2)
  `[verified: read in source]`
- The three variants compared in S2, with the formulas as implemented in the linked simulator
  (S3), where `v = min(cap, base * 2^attempt)`:
  - Full jitter: sleep a uniform random time between 0 and `v`.
  - Equal jitter: sleep `v/2` plus a uniform random time between 0 and `v/2`.
  - Decorrelated jitter: sleep `min(cap, uniform(base, previous_sleep * 3))`.
  (S3) `[verified: read in source]` The formulas in the blog post itself are images I did not see;
  the code is the evidence.
- S2's verdict: no-jitter exponential backoff is "the clear loser" (more work and more time).
  Equal jitter does slightly more work than full jitter and takes much longer. Between full and
  decorrelated it is less clear: full jitter uses less work but slightly more time. (S2)
  `[verified: read in source]`
- S2's own caveat: none of the approaches changes the basic N-squared growth of work under
  contention; they reduce it at reasonable contention levels. (S2) `[verified: read in source]`
- The SRE book gives the same rule without numbers: always use randomised exponential backoff, or a
  small disturbance makes retries line up and amplify themselves. It cites S2. (S5)
  `[verified: read in source]`
- What backoff does not do (S13). Backoff helps short spikes by spreading them out. In a long
  overload it only reduces total work if clients are few and serial (a worker polling a queue waits
  before its next request). With a large or effectively unlimited set of independent clients, each
  new arrival has not heard the bad news, so backoff defers work without reducing it. "Backoff is
  not a substitute for a good retry policy." (S13) `[verified: read in source]`
- Jitter is not only for retries. S1 recommends considering jitter on all timers, periodic jobs and
  delayed work, because clients on a regular interval line up (first seconds of a minute, just
  after midnight). For scheduled work S1 prefers jitter that is consistent per host, not freshly
  random each time, so that an overload repeats in a pattern people can spot. (S1)
  `[verified: read in source]`
- Real defaults:
  - AWS SDKs (new behaviour, see section 4): full jitter, `delay = random(0,1) * min(20 s, base *
    2^retry)`, base 50 ms for transient errors and 1,000 ms for throttling errors, 3 attempts by
    default. (S14) `[verified: read in source]`
  - gRPC: backoff per the configured policy (example: 4 attempts, 0.1 s initial, 1 s max,
    multiplier 2) with jitter of plus or minus 20%, so a 100 ms backoff becomes 80 to 120 ms. (S7)
    `[verified: read in source]`

### 2.7 Capping retries: per-request limits, budgets and token buckets

- Per-request limit: never retry indefinitely (S5). Google uses up to three attempts per request,
  on the reasoning that three landings on overloaded tasks means the whole datacentre is probably
  overloaded. (S4) `[verified: read in source]`
- A per-request limit alone still lets traffic grow to just under 3 times in the worst case. (S4)
  `[verified: read in source]`
- Per-client retry budget: each client tracks what share of its requests are retries and only
  retries while that share is under 10%. This cuts the worst-case growth to about 1.1 times. (S4)
  `[verified: read in source]`
- A cruder form from S5: a process-wide budget, for example 60 retries a minute; beyond it, fail
  the request. S5 says this can be the difference between some dropped queries and a global
  cascading failure. (S5) `[verified: read in source]`
- Server-assisted form from S4: clients put the attempt number in the request; a backend that sees
  many retries in recent history concludes its peers are overloaded too and answers "overloaded;
  don't retry". (S4) `[verified: read in source]`
- Token bucket ("adaptive retry"): each success adds part of a token to a bucket of limited size,
  each retry spends a whole token. With 0.1 token per success it behaves like N retries when the
  failure rate is well below 10% and like "0.1 retries" well above it. (S11)
  `[verified: read in source]`
- S1 says Amazon limits retries locally with a token bucket and that AWS added this to the AWS SDK
  in 2016. (S1) `[verified: read in source]`
- Implementations and their numbers:
  - AWS SDK retry quota: bucket of 500 tokens; a retry after a transient error costs 14, after a
    throttling error 5; a first-try success restores 1; a successful retry restores its own cost.
    The first attempt is never blocked. With 3 attempts the quota starts draining above roughly 22%
    sustained transient failures or 32% throttling. (S14) `[verified: read in source]`
  - gRPC retry throttling (example config): `maxTokens` 10, `tokenRatio` 0.1; each failure takes 1,
    each success adds 0.1; retries pause when the count drops below half. (S7)
    `[verified: read in source]`
  - Finagle: automatic retries come from a budget of about 20% of requests, plus 10 retries per
    second as a floor for new or low-rate clients. (S18) `[verified: read in source]`
- Limits of any per-client budget: each client only sees its own sample of the failure rate. In
  S11's simulation, with the same traffic split across more clients (10, 100, 1,000), the token
  bucket drained too slowly and drifted towards plain N retries, while a retry circuit breaker
  tripped too early. (S11) `[verified: read in source]` (prose; graphs not seen)
- A policy needs coordination it does not have: retry decisions are made per client, the best
  decisions need global information, and distributing that information is itself a possible
  failure loop. (S10) `[verified: read in source]`

### 2.8 Circuit breakers

- What it is: a wrapper around a call that counts failures; past a threshold it "opens" and further
  calls fail at once without being made. After an interval it goes "half open" and lets a trial
  call through; success closes it, failure reopens it. (S15, S16) `[verified: read in source]`
- What it is for, per its proponents: stop many callers piling onto an unresponsive supplier and
  exhausting their own resources (S15); stop wasting work on calls likely to fail and let a
  recovering service come back without being flooded (S16). Both credit or echo Nygard's
  *Release It!*. (S15, S16) `[verified: read in source]`
- Different job from a retry: retry expects the operation to succeed soon; a breaker prevents an
  operation that is likely to fail. If combined, the retry logic should stop when the breaker says
  the fault is not transient. (S16) `[verified: read in source]`
- A breaker does not replace timeouts: with long timeouts, many threads can block before the
  breaker has counted enough failures to open. (S16) `[verified: read in source]`
- Azure itself lists a case against: if well-known retry algorithms are sufficient and the
  dependency is designed for them, a breaker may be unnecessary complexity. (S16)
  `[verified: read in source]`
- Amazon's reservation: breakers add modal behaviour that is hard to test and can add significant
  time to recovery; Amazon prefers the token bucket. (S1) `[verified: read in source]`
- Brooker's sharper objection: real services fail partially (one shard, one cell). A client-side
  breaker that sees failures for one shard must either open, and so fail requests that would have
  worked, or stay closed and be useless. "Circuit breakers are designed to turn partial failures
  into complete failures." Fixes he lists (client knows the sharding, server tells the client what
  is overloaded, statistical inference) all cost coupling or complexity. (S12)
  `[verified: read in source]`
- A middle design: break only the retries, always send first attempts. In S11's simulation this
  gave no extra load at high failure rates but tripped at about half the expected failure rate,
  since each client judges alone, and it is modal (retrying or not). (S11)
  `[verified: read in source]`

### 2.9 Hedged requests, in brief

- A hedged request is sent to one replica; if no answer comes within a short delay, a second copy
  goes to another replica; the first answer wins and the rest are cancelled. It targets tail
  latency, not failure. (S9) `[verified: read in source]`
- Why the tail matters with fan-out: if one server is slow 1 time in 100, a request that needs 100
  servers is slow 63% of the time. (S9) `[verified: read in source]`
- Cost control: wait until the first request has been outstanding longer than the 95th-percentile
  expected latency before sending the second, which limits extra load to about 5%. (S9)
  `[verified: read in source]`
- "Tied requests" are a variant: enqueue on two servers at once, each told about the other, and the
  one that starts first cancels its twin. (S9) `[verified: read in source]`
- gRPC treats hedging as the second of its two retry policies: up to 5 attempts, an optional
  `hedgingDelay`, covered by the call's deadline and by the same token throttle as retries. (S8)
  `[verified: read in source]`
- Hedging is a retry sent before any failure, so the safe-to-repeat and added-load rules apply to
  it as well. gRPC says so directly: hedging "can be seen as retrying the original RPC before a
  failure is even received". (S8) `[verified: read in source]`
- S5 adds that hedged calls need cancellation to propagate through the whole call tree. (S5)
  `[verified: read in source]`

### 2.10 Failure modes (summary for the page)

| Failure mode | Mechanism | Source |
|---|---|---|
| A brief fault becomes a long outage | Retries keep load above capacity after the trigger is gone; needs load cut or retries stopped | S5, S10, S1 `[verified: read in source]` |
| Amplification across layers | Attempts multiply per layer (243 times, 64 times in the two examples) | S1, S5 `[verified: read in source]` |
| Timeout too long | Threads, connections held; a fault touching 5% of requests becomes an 80% error rate in S5's example | S5, S1 `[verified: read in source]` |
| Timeout too short | Healthy requests time out and are retried; a small latency rise makes everything retry | S1 `[verified: read in source]` |
| Timer covers more than expected | Connection setup inside a 20 ms timeout caused timeouts after each deployment | S1 `[verified: read in source]` |
| Work continues after the caller gave up | No deadline propagation or cancellation; servers process abandoned requests | S5, S6 `[verified: read in source]` |
| Synchronised retries | Same backoff schedule means clients return together; also periodic jobs lining up | S1, S2, S5 `[verified: read in source]` |
| Retrying what cannot succeed, or is unsafe to repeat | Permanent errors retried; side effects duplicated | S5, S1, S17 `[verified: read in source]` |
| Breaker turns partial failure into total | One shard's failures open the breaker for all keys | S12 `[verified: read in source]` |
| Per-client limits misjudge | Many small clients each see too few requests to estimate the failure rate | S11 `[verified: read in source]` |

Defences named in sources, beyond those above: test the system's behaviour under overload (S5);
graph retry rates (S5); keep timeouts in mind as the thing to shorten when deadlines are orders of
magnitude above mean latency (S5); set retried requests to a lower priority than first attempts
(S10). `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

Every figure below is an example, a simulation result, a default or a single-organisation
measurement. None is a general benchmark.

| # | Number | Conditions and caveats | Source |
|---|--------|------------------------|--------|
| N1 | Timeout chosen as the p99.9 latency of the downstream service for an accepted false-timeout rate of 0.1% | Amazon's stated practice for calls inside one region; an example rate, not a rule. 2019. | S1 |
| N2 | A timeout "around 20 milliseconds" caused timeouts after deployments | One Amazon system, anecdote; the timer included secure connection setup. 2019. | S1 |
| N3 | 243 times load on a database | Worked example: five-deep stack, three tries per layer. Not a measurement. 2019. | S1 |
| N4 | 64 attempts on a database from one user action | Worked example: three layers each making 3 retries (4 attempts). Not a measurement. 2016. | S5 |
| N5 | Per-request budget of up to three attempts; per-client retry budget of 10% of requests; worst-case traffic growth just under 3 times with the first alone, about 1.1 times with both | Google's RPC practice as described in the SRE book. 2016. | S4 |
| N6 | Example process-wide retry budget of 60 retries per minute | Given as "for example". 2016. | S5 |
| N7 | 10,000 QPS backend limit, 10,100 QPS offered, retries growing by 100 QPS each second | Illustrative scenario with stated simplifying assumptions. 2016. | S5 |
| N8 | 5% of requests never completing, with a 100 s deadline against a 100 ms normal latency, gives 19.6% served and 80.4% errors | Worked example: 10 servers, 100 threads each, 1,000 QPS. Not a measurement. 2016. | S5 |
| N9 | Deadline propagation example: 30 s, then 23 s, then 19 s | Illustration. 2016. | S5 |
| N10 | Database fast under 300 QPS; 280 QPS load doubles to 560 QPS with one retry; vulnerable above 150 QPS; recovery needs load under 150 QPS or retries under 20 QPS | Idealised example in the paper, with a 1 s retry timeout and a 10 s network outage as trigger. Not a measurement. 2021. | S10 |
| N11 | Worst-case work amplification of over 100 times | One unnamed geo-distributed system, reported without detail. 2021. | S10 |
| N12 | With 100 contending clients, jitter cut the number of calls by more than half | Simulation of optimistic concurrency control on one row; network delay modelled with mean 10 ms and "variance" 4 ms. The exact values are in charts not seen. 2015. | S2 |
| N13 | AWS SDK backoff: base 50 ms (transient) or 1,000 ms (throttling), cap 20 s, default 3 attempts (4 for DynamoDB with a 25 ms base) | Current AWS documentation for behaviour that is opt-in at the time of reading. Accessed Dec 2026. | S14 |
| N14 | AWS SDK retry quota: 500 tokens; 14 per transient retry, 5 per throttling retry, 1 restored per first-try success; drains above about 22% sustained transient failures or 32% throttling failures at 3 attempts | Same page and caveat as N13. | S14 |
| N15 | gRPC retry: jitter of plus or minus 20%; example policy 4 attempts, 0.1 s initial backoff, 1 s max, multiplier 2; example throttle 10 tokens, ratio 0.1 | Current gRPC documentation; the policy values are an example, not defaults. Accessed Dec 2026. | S7 |
| N16 | gRPC hedging: `maxAttempts` above 5 is treated as 5 | Current gRPC documentation. | S8 |
| N17 | Finagle default retry budget: about 20% of requests plus 10 retries per second | Current Finagle documentation. | S18 |
| N18 | Token bucket example: 0.1 token deposited per success, 1 spent per retry; simulated with 100 clients, and with 10, 100 and 1,000 | Brooker's simulation of a service that fails calls at random; no overload or concurrency modelled (his footnote). 2022. | S11 |
| N19 | Fan-out: servers slow (1 s) 1 time in 100, request touching 100 servers, 63% of requests take over 1 s; at 1 in 10,000 and 2,000 servers, almost one in five | Hypothetical calculation in the paper. 2013. | S9 |
| N20 | Real Google service: p99 for one random leaf request 10 ms; p99 for all leaf requests to finish 140 ms; p99 for 95% of them to finish 70 ms | Measured at the root of a large fan-out tree; service not named. 2013. | S9 |
| N21 | Hedging after the 95th-percentile expected latency limits extra load to about 5% | Follows from the definition; stated in the paper. 2013. | S9 |
| N22 | Hedging after 10 ms cut p99.9 from 1,800 ms to 74 ms with 2% more requests | A Google benchmark reading 1,000 keys from a BigTable table spread over 100 servers. 2013. | S9 |
| N23 | Fowler's example breaker: failure threshold 5, invocation timeout 0.01 s, reset timeout 0.1 s | Values in illustrative Ruby code, not recommendations. 2014. | S15 |

### 3.2 Derived arithmetic

- **Layer amplification.** With `a` attempts at each of `k` layers, the bottom layer sees up to
  `a^k` attempts per user action. 3^5 = 243 (N3); 4^3 = 64 (N4). `[derived]`, matches both sources.
- **Retry budget ceiling.** If at most a fraction `b` of requests may be retries, load is at most
  `1 + b` times the first-attempt load: 1.1 times at 10% (N5), about 1.2 times at Finagle's 20%
  ignoring its per-second floor. `[derived]`
- **S5's thread example.** 50 QPS × 100 s = 5,000 threads wanted; 950 QPS × 0.1 s = 95 threads;
  1,000 / 5,095 = 19.6%. `[derived]`, matches the source.
- **S10's example.** One retry doubles load when every query times out: 2 × 280 = 560 QPS. The
  safe threshold is where doubled load still fits: 300 / 2 = 150 QPS. `[derived]`, matches.
- **Fan-out.** 1 − 0.99^100 ≈ 0.634; 1 − 0.9999^2000 ≈ 0.181. `[derived]`, matches N19.
- **Full jitter mean.** The mean of a uniform wait on 0 to `v` is `v/2`, so full jitter halves the
  average wait of plain capped backoff; equal jitter's mean is `3v/4`. `[derived]`
- **AWS SDK quota from full.** 500 / 14 ≈ 35 transient retries can be paid for with no successes
  in between before the bucket cannot cover another. `[derived]`
- **gRPC example throttle.** A failure costs 1 and a success returns 0.1, so the count falls
  whenever more than about 1 request in 11 (9%) fails. `[derived]`
- **Total wait under capped backoff.** With base `b` doubling each time and no jitter, `n` retries
  wait `b × (2^n − 1)` in total before the cap bites: 50 ms base, 2 retries, 150 ms worst case
  (S14's own example gives the full-jitter average of about 75 ms). `[derived]`

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **Circuit breakers.** Fowler (S15) and Azure (S16) present them as the standard defence against
   cascading failure. Amazon (S1) says they add modal behaviour and can slow recovery, and prefers
   a token bucket. Brooker (S12) argues they turn partial failures into complete ones in sharded or
   cell-based systems. S10 lists the breaker as one legitimate overload policy among several. A
   fair synthesis: a breaker protects the caller's own resources and helps when the dependency
   fails as a whole; it suits partial failure badly unless scoped to what actually fails.
2. **Is backoff the fix for retry storms?** S5 says always use randomised exponential backoff. S13
   says backoff only helps short spikes or a bounded set of serial clients, and that the long-term
   fix is a retry policy that caps the amount of retrying. Not a contradiction, but the page should
   not present backoff as sufficient.
3. **Which layer retries.** S1 says a single point in the stack, and notes that retrying only at
   the top wastes the work lower layers already did. S4 says the layer immediately above the one
   that rejected. Azure (S17) says the lower-level task should fail fast and let the higher-level
   task decide. All agree on "not every layer"; they differ on which one.
4. **Immediate retry versus backoff.** S4 prefers an immediate retry when only a few tasks are
   overloaded, relying on the retry landing elsewhere. S1 and S5 say back off. The difference is
   the failure assumed: a bad instance behind a load balancer, or an overloaded service.
5. **How to pick a timeout.** S1 gives a percentile rule. S6 says educated guess plus load test.
   S5 says it is an art. No source gives a rule for user-facing end-to-end deadlines.
6. **"Three retries" in S1.** The text says three retries per layer but the arithmetic (243 = 3^5,
   "first three tries, then nine tries") uses three tries. S5 is careful to say 3 retries are 4
   attempts. The page should state attempts, not retries.
7. **Which jitter.** S2 concludes full or decorrelated, with equal jitter the loser. gRPC (S7)
   uses plus or minus 20%, which is narrower than any of S2's variants. AWS SDKs (S14) use full
   jitter. No source read compares the gRPC choice with full jitter.
8. **gRPC throttle threshold wording.** S7 says retries pause when the count "falls below half";
   S8 says hedges are sent only while the count is greater than half. The edge case at exactly half
   differs between the two guides; the gRFC was not opened.
9. **x^N in S11.** The post writes the effective failure rate with N retries as x^N; N retries are
   N + 1 attempts. Minor, but do not copy the formula as written.

**Could not verify this session**

- The values in every chart of S2, S11 and S13, and Figure 2 of S10. Only prose was read.
- The jitter formulas as printed in S2 (images). The formulas given here are from the simulator
  code (S3), which S2 links to. S3's network model uses a mean and a standard deviation parameter,
  while S2's prose says "variance of 4ms"; which is meant was not resolved.
- Author names: S1's byline shows a first name only; S5's chapter author is from memory.
- S14 describes retry behaviour that requires an opt-in setting "until it becomes the default".
  What a given SDK does today without the setting was not read. The page should say "AWS's
  documented standard retry mode" and date it, not "what your SDK does".
- S1's statement that AWS added the token bucket to the SDK in 2016 is taken from S1 alone.
- The origin of the circuit breaker pattern. S15 says Nygard "popularized" it; S12 doubts he
  originated it. The book (B1) was not opened.
- Whether deadline propagation is common outside gRPC (plain HTTP has no standard header for it).
  `[unverified: memory]`; no source read addresses it.
- Envoy and Linkerd retry budgets: X1 barely read, X2 not reached.
- No source read gives a measured production figure for retry amplification in a named incident.
  The incident reports in `talks-and-incidents.md` describe the mechanism without a multiplier.

**What the non-free books are believed to cover (model memory, not opened)**

- B1 Nygard, *Release It!*: timeouts, circuit breaker, bulkheads, fail fast as "stability
  patterns", and cascading failures and blocked threads as antipatterns. `[unverified: memory]`
- B2 Kleppmann, *Designing Data-Intensive Applications*: timeouts as the only practical failure
  detector over an unreliable network, and the difficulty of choosing one. `[unverified: memory]`
- B3 Newman, *Building Resilient Distributed Systems*: per the author's talk, a long treatment of
  timeouts including passing budgets downstream. Not opened.

None of these may be cited on the page as if read.

**Open questions for the writer**

- How much of the page's advice applies to a small system? The per-request cap, timeouts on every
  call, jitter and "retry in one layer" apply at any size. Per-client budgets behave poorly with
  many low-traffic clients (S11), which includes small systems and serverless.
- The page needs a clear line with `overload`: client-side throttling in S4 (adaptive throttling
  with the 2 times multiplier) was read but left out here as it sits closer to load shedding.

---

## 5. Further reading picks

1. **Amazon Builders' Library, "Timeouts, retries, and backoff with jitter"** (S1, about 10
   minutes). The best single article on this decision: how to pick a timeout from percentiles, why
   retries are selfish, where to retry in a stack. Free.
   https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/
2. **Google SRE book, ch. 22, sections "Retries" and "Latency and Deadlines"** (S5, 15 minutes for
   the two sections). Worked numbers for the retry loop, deadline propagation and thread exhaustion
   from long deadlines. Free.
   https://sre.google/sre-book/addressing-cascading-failures/
3. **Marc Brooker, "Exponential Backoff And Jitter"** (S2, 5 minutes). The simulation that made
   jitter standard practice. Read the charts, which these notes could not.
   https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/
4. **Marc Brooker, "What is Backoff For?" and "Fixing retries with token buckets and circuit
   breakers"** (S13 and S11, 5 minutes each). The corrective to item 3: what backoff cannot do, and
   how a retry token bucket behaves.
   https://brooker.co.za/blog/2022/08/11/backoff.html and
   https://brooker.co.za/blog/2022/02/28/retries.html
5. **Google SRE book, ch. 21, section "Handling Overload Errors"** (S4, 10 minutes). Per-request
   and per-client retry budgets with the 3 times and 1.1 times arithmetic. Free.
   https://sre.google/sre-book/handling-overload/
6. **Dean and Barroso, "The Tail at Scale"** (S9, 30 minutes, 7 pages). For hedged and tied
   requests and why tail latency grows with fan-out.
   https://www.barroso.org/publications/TheTailAtScale.pdf
