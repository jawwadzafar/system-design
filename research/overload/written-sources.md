# Overload (step 49): written sources

Researched 2026-12-26. Scope: load shedding, backpressure, queue limits,
priorities, autoscaling limits. Out of scope: timeouts, retry budgets,
backoff and jitter (published page `timeouts-and-retries`) and per-caller
rate limiting (step 50).

Method: pages fetched with curl (default client name), tags stripped, the raw
text read. robots.txt was checked for the hosts used; none refused these
paths to AI clients. Charts and figures are images and were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | Yanacek, "Using load shedding to avoid overload", Amazon Builders' Library, 2019, https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/ | full text read | Whole article; graphs not seen |
| S2 | Yanacek, "Avoiding insurmountable queue backlogs", same, 2019, https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/ | full text read | Whole article |
| S3 | Forero Cuervo, "Handling Overload", Google SRE book ch. 21, https://sre.google/sre-book/handling-overload/ | full text read | Whole chapter; printed formula and figures not seen |
| S4 | "Addressing Cascading Failures", SRE book ch. 22, https://sre.google/sre-book/addressing-cascading-failures/ | partial read | Resource exhaustion (from the thread and memory passages), preventing overload, queue management, load shedding, retries, the start of deadlines, immediate steps, slow startup |
| S5 | SRE Workbook, "Managing Load", https://sre.google/workbook/managing-load/ | partial read | The load shedding case study and the advice on combining autoscaling, shedding and deadlines |
| S6 | Zhou and others, "Overload Control for Scaling WeChat Microservices", SoCC 2018, https://arxiv.org/pdf/1806.04075 | partial read | Abstract, introduction, architecture, overload detection, part of business priority, evaluation of detection and control, related work |
| S7 | RFC 8289, Controlled Delay, 2018, https://www.rfc-editor.org/rfc/rfc8289.txt | partial read | Abstract and passages on TARGET and INTERVAL |
| S8 | Hebert, "Queues Don't Fix Overload", 2014, https://ferd.ca/queues-don-t-fix-overload.html | full text read | Whole post; drawings not seen |
| S9 | Kubernetes, "Horizontal Pod Autoscaling", read December 2026, https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/ | partial read | Control loop, algorithm, pod readiness, stabilization window, tolerance |
| S10 | Tarjan, "Scaling your API with rate limiters", Stripe, 2017, https://stripe.com/blog/rate-limiters | partial read | Introduction, request and concurrency limiters, both load shedders |
| S11 | RFC 9110, section 15.6.4 (503), https://www.rfc-editor.org/rfc/rfc9110.txt | partial read | That section only |
| S12 | RFC 6585, section 4 (429) and 7.2, https://www.rfc-editor.org/rfc/rfc6585.txt | partial read | Those sections |
| S13 | Reactive Streams for the JVM, README, https://raw.githubusercontent.com/reactive-streams/reactive-streams-jvm/master/README.md | partial read | Goals and the passages on back-pressure |
| S14 | AWS, default instance warmup, https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-default-instance-warmup.html | partial read | The opening explanation |
| S15 | RFC 9293 (TCP), https://www.rfc-editor.org/rfc/rfc9293.txt | partial read | Zero-window probing only |
| F1 | Maurer, "Fail at Scale", ACM Queue 2015, https://queue.acm.org/detail.cfm?id=2839461 | could not access | HTTP 403. Not retried. Known here only as S4 cites it |
| F2 | Netflix, "Keeping Netflix reliable using prioritized load shedding", netflixtechblog.com | could not access | HTTP 403 |
| F3 | Netflix, "Performance Under Load", netflixtechblog.medium.com | could not access | HTTP 403 |
| F4 | Netflix, "... service-level prioritized load shedding", netflixtechblog.com | could not access | HTTP 403 |
| F5 | Uber, "From static rate limiting to intelligent load management", uber.com/blog | could not access | HTTP 406. A search tool returned a summary; nothing from it is used |

Envoy overload manager and Kubernetes API priority and fairness pages were
fetched and only skimmed; no claim rests on them.

## Findings

### What it is and why

- Overload is more work than the resources can do. Throughput falls, not just
  levels off, because the machine spends effort on contention and switching
  (S1) [verified: read in source].
- Goodput is the part of the traffic answered without error and soon enough to
  be used (S1) [verified].
- Once latency passes the client's timeout, work done is wasted, clients
  retry, and overload can hold itself in place (S1, S4) [verified].
- Resource exhaustion shows as queues, memory growth, failed health checks and
  crashes; losing servers moves load to the rest (S4) [verified].

### Load shedding

- Reject excess early and cheaply so accepted requests finish in time (S1, S4)
  [verified]. Rejection is not free, so enough excess still sinks the server
  (S1, S3) [verified]. A cheap request can cost as much to reject as to serve
  (S3) [verified].
- Ways to decide: in-flight count with an HTTP 503 (S4); CPU or active threads
  per task (S3); latency against a target (talks file, T1);
  time waiting in the queue (S6) [verified].
- WeChat measures queueing time rather than response time, because response
  time includes slow downstreams, and rather than CPU, because a busy server
  that keeps up is not overloaded (S6) [verified].
- "Queries per second" is a poor capacity measure since request costs differ
  (S3) [verified].
- Drop doomed work: check the deadline or age when taking from a queue (S1)
  [verified].
- Protect in layers: load balancer or proxy far out, finer decisions in the
  server (S1) [verified]. S1 advises setting proxy connection limits high and
  letting the server shed [verified].
- Answer health checks first (S1) [verified].
- Degrade: cheaper, lower quality answers (S3, S4) [verified]. A degraded path
  rarely run often does not work (S4) [verified].

### Queue limits

- A queue only helps when arrivals are briefly above the rate of work. With
  steady traffic keep it small, for example 50% of the thread pool or less;
  bursty load may need more (S4) [verified].
- A queue in front of a long overload only delays failure and makes it bigger;
  choose between blocking input and dropping (S8) [verified].
- Bound both length and waiting time (S1) [verified].
- LIFO serves fresh requests that can still succeed (S1, S4) [verified].
- CoDel acts when queue delay stays above a target for a whole interval;
  defaults for networks are 5 ms and 100 ms (S7) [verified]. S4 suggests
  CoDel-like methods for request queues [verified]. The network values are not
  request-queue advice [derived].
- Hidden queues exist in sockets, frameworks and load balancers (S1)
  [verified].

### Backpressure

- The receiver signals demand so the sender cannot make it buffer without
  bound (S13) [verified]. TCP does the same with a window of zero (S15)
  [verified].
- Amazon rejects more at the producer as a backlog grows, but prefers to keep
  accepting shop orders (S2) [verified].
- Backlogged asynchronous systems: measure message age; separate queues,
  spillover queues, shuffle sharding, drop old messages where safe (S2)
  [verified].
- Client-side adaptive throttling: a client that sees many rejections rejects
  some calls locally; Google starts when requests reach 2 times accepts (S3)
  [verified]. Weak for clients that send rarely (S3) [verified].

### Priorities

- Label requests and shed the least important first. Google uses four levels
  and passes the label down the call chain (S3); WeChat fixes a business and a
  user priority at entry so a user request is admitted or refused consistently
  across services (S6) [verified].
- Independent random shedding at many services compounds: a request needing K
  services each rejecting with probability p succeeds with (1-p)^K (S6)
  [verified].
- Finish work already started: "end" before "start", later pages before first
  (S1) [verified].
- Stripe reserves part of the fleet for critical methods; its worker shedder
  has four classes and restores traffic slowly to avoid flapping (S10)
  [verified].

### Autoscaling limits

- Kubernetes checks every 15 seconds by default, ignores changes within 10%,
  holds scale-down for 5 minutes, and discounts CPU of starting pods (S9)
  [verified].
- New instances may not count until warmed up (S14); new processes are slow
  (cold caches, connections) (S4) [verified].
- Shedding at a threshold near the scaling target can stop scaling from ever
  triggering (S1); scale before you shed (S5) [verified].
- A load balancer that reads CPU may see a shedding region as efficient and
  send it more (S5, a fictional teaching case) [verified].
- Adding capacity may not end a death spiral; then drop traffic hard, let
  servers become healthy, ramp up (S4) [verified].

### Signals to the caller

- 503 means temporarily unable, may carry Retry-After (S11); 429 means this
  client sent too many (S12) [verified]. Retry behaviour belongs to the
  timeouts page.

## Numbers

| Number | Source, date | Conditions |
|---|---|---|
| Queue 10 times the threads, 100 ms work, full queue: 1.1 s | S4 | Worked example |
| Healthy at 10,000 QPS, crashing at 11,000; needs about 1,000 to recover | S4 | Illustration with 10% of servers healthy |
| Rejection starts when requests reach 2 times accepts | S3 | Google adaptive throttling, 2 minute window |
| Overload if average queueing above 20 ms, timeout 500 ms | S6, 2018 | WeChat's own settings |
| CoDel target 5 ms, interval 100 ms | S7, 2018 | Network packet queues |
| 1 hour outage: double capacity for 1 hour to catch up | S2, 2019 | Arrival rate unchanged |
| Backlog 10 times consumer capacity over 30 minutes: 300 minutes | S2, 2019 | Article's example |
| 15 s sync, 10% tolerance, 5 min scale-down window | S9, 2026 | Kubernetes defaults |

Derived arithmetic (not measured):

- Little's Law (S2): 100 requests/s times 0.1 s is 10 in progress; at 10 s it
  is 1,000.
- Arrivals 1,200/s, capacity 1,000/s: a queue grows 200/s, 12,000 after one
  minute, and the last in line waits 12 s.
- Draining: backlog divided by (capacity minus arrivals). With 12,000 waiting
  and 100/s spare, 120 s.

## Disagreements and open questions

- Overload signal: CPU or active threads (S3), queueing time and not CPU (S6),
  CPU for itself plus latency for dependencies (talks file).
- Queue or none: Gmail servers often queueless (S4); bursty load may queue
  (S4); Amazon accepts orders into a backlog (S2); Hebert against queues as a
  cure (S8).
- Retrying an overload error: S3 retries at once when only a few tasks are
  overloaded and not at all when many are.
- S2's 300 minutes: check what it assumes about new arrivals before using it.
  Prefer the derived drain formula.
- Not verified: Facebook's adaptive LIFO and CoDel details (F1). No measured
  figure found comparing shedding with none in a real outage.

## Further reading picks

1. S1 (about 25 minutes): the best single article on shedding.
2. S8 (about 8 minutes): why a bigger queue does not help.
3. S3 (about 25 minutes): priorities and client throttling.
4. S2 (about 25 minutes): queue backlogs.
5. S6: a paper, for priority-based shedding across services.

Times are estimates.
