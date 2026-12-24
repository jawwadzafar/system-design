# Research notes: "Call it now or queue it for later?" (written sources)

Researcher pass over written sources (first-party engineering articles, official docs, a standard,
practitioner posts). Talks and incident reports are in `talks-and-incidents.md` in this folder; the
two files share one researcher and one session. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page was downloaded with an ordinary request and its text
(converted with `w3m`) was read directly, not through a summarising tool. Where only some sections
or keyword-matched passages were read, the access level is `partial read` and the row says which
parts. Diagrams and charts are images and were not seen; only their text descriptions or alt text
were. Nothing below is claimed as read unless it was. No site refused a request in this pass; two
guessed URLs returned 404 and are logged.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means simple arithmetic or logic of my own.

Scope reminder: queue versus log, delivery guarantees in depth, idempotency mechanics, retry timing
and event-driven architecture as a whole belong to other pages. They appear here only as one-line
costs.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Avoiding insurmountable queue backlogs (Amazon Builders' Library) | Page byline shows only "David", Sr. Principal Engineer at AWS. The surname Yanacek is model memory, not on the fetched page. | 2019 (published and last modified 5 Dec 2019) | https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/ | 1 | full text read | Whole article, introduction to further-reading list. |
| S2 | Site Reliability Engineering, ch. 22 "Addressing Cascading Failures" | Chapter author not re-checked this session (the add-a-cache notes record Mike Ulrich); book eds. Beyer, Jones, Petoff, Murphy | 2016 | https://sre.google/sre-book/addressing-cascading-failures/ | 1 | partial read | "Queue Management", "Load Shedding and Graceful Degradation", "Missing deadlines", "Deadline propagation", the CPU-exhaustion list item on queue length, and the "Test Popular Clients" list. Not the rest of the chapter. |
| S3 | Queue-Based Load Leveling pattern (Azure Architecture Center) | Microsoft | page says last updated 2026-06-12 | https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling | 1 | full text read | Whole page. Three diagrams seen only as their text descriptions. |
| S4 | Asynchronous Request-Reply pattern (Azure Architecture Center) | Microsoft | page says last updated 2026-03-30 | https://learn.microsoft.com/en-us/azure/architecture/patterns/async-request-reply | 1 | partial read | Context and problem, Solution, Problems and considerations, When to use. Did not read the Workload design table or the Example (code) section. |
| S5 | REL04-BP02 Implement loosely coupled dependencies (AWS Well-Architected, Reliability Pillar) | AWS | undated on page; page carries a banner that this whitepaper copy is "for historical reference only" | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_prevent_interaction_failure_loosely_coupled_system.html | 1 | full text read | Whole page. One figure not seen. |
| S6 | Availability (AWS Well-Architected, Reliability Pillar) | AWS | undated; same "historical reference" banner | https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html | 1 | full text read | Whole page. Two formulas are images; the worked numbers beside them are text and were read. |
| S7 | Using dead-letter queues in Amazon SQS (SQS Developer Guide) | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html | 1 | full text read | Whole page (it is short). |
| S8 | Available CloudWatch metrics for Amazon SQS (SQS Developer Guide) | AWS | current docs | https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-available-cloudwatch-metrics.html | 1 | partial read | Only the rows for `ApproximateAgeOfOldestMessage` and `ApproximateNumberOfMessagesVisible`, the DLQ metric recommendation and one alarm recommendation. Table columns were scrambled by text extraction. |
| S9 | Invoking a Lambda function asynchronously (Lambda Developer Guide) | AWS | current docs | https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html | 1 | full text read | Whole page (short). Diagram not seen. |
| S10 | RFC 9110, HTTP Semantics, section 15.3.3 "202 Accepted" | Fielding, Nottingham, Reschke (eds.; names from memory, not re-read) | June 2022 | https://www.rfc-editor.org/rfc/rfc9110.txt | 1 | partial read | Section 15.3.3 only. |
| S11 | Dead Letter Channel (Enterprise Integration Patterns site) | Gregor Hohpe, Bobby Woolf (page footer names Woolf; Hohpe from memory) | book 2003; page has later SQS and Kafka Connect examples | https://www.enterpriseintegrationpatterns.com/patterns/messaging/DeadLetterChannel.html | 2 | partial read | The free excerpt: problem, solution statement, first paragraph, and the two "NEW" examples. The page itself says the full pattern is only in the book. |
| S12 | Queues Don't Fix Overload | Fred Hebert | 2014 (19 Nov) | https://ferd.ca/queues-don-t-fix-overload.html | 2 | full text read | Whole post. Eight sketches are images and were not seen. |
| S13 | Latency Sneaks Up On You | Marc Brooker | 2021 (5 Aug, date taken from the URL path) | https://brooker.co.za/blog/2021/08/05/utilization.html | 2 | full text read | Whole post with footnotes. One graph not seen. |
| B1 | Designing Data-Intensive Applications | Martin Kleppmann | 2017 | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |
| B2 | Release It! (2nd ed.) | Michael Nygard | 2018 | https://pragprog.com/titles/mnee2/release-it-second-edition/ | 2 | model memory | Not opened. Supports no claim. |
| B3 | Enterprise Integration Patterns (the book) | Hohpe, Woolf | 2003 | https://www.enterpriseintegrationpatterns.com/ | 2 | model memory | Not opened beyond the S11 excerpt. |
| X1 | The Calculus of Service Availability (Google SRE / ACM Queue) | Treynor, Dahlin, Rau, Beyer (from memory) | 2017 | two guessed sre.google URLs | 1 | could not access | Both guessed URLs returned HTTP 404. Not searched for further; the ACM Queue host is known from the library survey to return 403. Nothing from it is used. |

Fetched but not read, and therefore cited nowhere: SRE book ch. 21 "Handling Overload"
(https://sre.google/sre-book/handling-overload/); a keyword search of it for "queue" found nothing
relevant and the chapter was left unread.

Incident reports and talks (IDs I1 to I3, T1 to T3) are logged in `talks-and-incidents.md`.

---

## 2. Findings

### 2.1 What a synchronous call couples together

- **Availability multiplies along hard dependencies.** AWS defines a hard dependency as one where an
  interruption in the called system directly becomes an interruption in the caller, as opposed to a
  soft dependency whose failure the application compensates for. With hard dependencies the
  caller's availability is the product of its own and its dependencies' availabilities. Their
  example: a system designed for 99.99% with hard dependencies on two independent systems each
  designed for 99.99% can theoretically reach 99.97%. (S6) `[verified: read in source]`
- **Latency adds, and slowness travels backwards.** When a callee slows down, the caller's request
  takes longer, so more requests are in flight at once, which consumes threads, memory, file
  descriptors and backend resources. (S2) `[verified: read in source]`
- **The arithmetic of that is Little's Law.** Concurrency equals arrival rate times average
  latency. Amazon's example: 100 messages per second at 100 ms occupies 10 threads on average; if
  latency jumps to 10 seconds it occupies 1,000, enough to exhaust a thread pool. (S1)
  `[verified: read in source]` The example is given for queue consumers but the law applies equally
  to a synchronous caller holding a thread per call. `[derived]`
- **Slowness in a synchronous system is implicit back-pressure.** Hebert's point: a call that takes
  longer slows the rate at which users can put work in, and that is often what is keeping the stack
  alive. Teams reach for a queue at exactly that moment, and the application feels fast again
  because the back-pressure has been removed, not because capacity was added. (S12)
  `[verified: read in source]`
- **Directly calling between tiers with no asynchronous option is listed as an anti-pattern** in the
  AWS reliability guidance, alongside "ignoring back pressure". Both appear in the same list, which
  is worth noting: AWS does not present queues as a replacement for back-pressure. (S5)
  `[verified: read in source]`
- **Work done after the caller gave up is wasted.** If a request waits in a server's queue longer
  than the client's deadline, the server then does work nobody will read. The SRE book's remedy is
  to check the remaining deadline at each stage and to propagate one absolute deadline down the call
  tree. (S2) `[verified: read in source]` This is a cost specific to waiting callers; queued
  background work has no waiting caller but has the same problem in the form of stale messages (see
  2.4).

### 2.2 What a queue buys

- **Burst absorption (load levelling).** The queue stores requests arriving at a variable rate and
  the service takes them at its own pace. The service can then be sized for average load instead of
  peak load, which Azure lists as a cost benefit. (S3) `[verified: read in source]`
- **The caller is isolated from the callee being slow or down.** Tasks can keep posting messages
  while the service is unavailable or not processing. (S3) `[verified: read in source]` AWS: a
  failure in one component is isolated from the others. (S5) `[verified: read in source]`
- **Work survives failures and is retried later.** A durable queue holds the message until it is
  fully processed, through long outages, server failures and dependency problems, and re-drives it
  instead of dropping it. Amazon's summary of the trade: more durability and availability "at the
  price of occasional increased latency due to retries". (S1) `[verified: read in source]`
- **The caller's availability becomes the queue's availability.** Seen from the producer, an
  asynchronous service is as available and as fast as the queue service it writes to. (S1)
  `[verified: read in source]` So the dependency has not gone away; it has been swapped for a
  dependency on the queue. `[derived]`
- **When it fits, per AWS:** any interaction that does not need an immediate response and where an
  acknowledgement that the request was registered is enough. (S5) `[verified: read in source]`
- **Typical uses Amazon gives:** long workflows involving the physical world (order fulfilment),
  multi-step coordination that takes non-trivial time (launching and configuring instances), and
  batching (metrics and log ingestion). (S1) `[verified: read in source]`

### 2.3 What a queue costs

- **No result in the response.** A queue is a one-way channel. If the task needs a reply, a second
  mechanism has to be built for it. (S3) `[verified: read in source]` Making the request
  asynchronous also makes the success notification asynchronous, which Azure calls extra
  complexity. (S4) `[verified: read in source]`
- **The interface has to be redesigned.** Interactions and failure reporting all become
  asynchronous; there are more places that can time out and new ways are needed to detect failure
  and tell the user. (S12) `[verified: read in source]` Azure says the same more mildly: a task that
  called a service directly may need its application logic redesigned. (S3)
  `[verified: read in source]`
- **"Accepted" is not "done".** HTTP 202 is "intentionally noncommittal": the request has been
  accepted, processing is not complete, and it might still be refused when processing actually
  happens. HTTP has no way to send a status later for that request. (S10)
  `[verified: read in source]`
- **Duplicates.** Most queue services deliver at least once, so a consumer can see the same message
  more than once and must be idempotent. (S3) `[verified: read in source]` SQS is described by
  Amazon as at-least-once. (S1) `[verified: read in source]` (Mechanics belong to other pages.)
- **Ordering.** A queue does not preserve submission order in all conditions, especially with
  several consumers in parallel. Azure's advice is to design consumers that accept any order unless
  strict ordering is truly required. (S3) `[verified: read in source]`
- **A queue that grows without bound.** If the average producer rate exceeds the consumer rate, the
  queue keeps growing and latency rises with it. (S3) `[verified: read in source]` Brooker's
  one-line version: if arrival exceeds completion for long, the queue grows without bound. (S13)
  `[verified: read in source]`
- **Loss if the queue is not durable.** If the broker does not persist messages, a crash or a
  capacity limit loses enqueued data. Check size quotas and retention limits. (S3)
  `[verified: read in source]`
- **Latency is still a requirement.** Amazon's experience is that even asynchronous systems are
  often expected to be sub-second, and that teams adding a queue for durability miss the latency
  cost under backlog. (S1) `[verified: read in source]`
- **Harder measurement.** Producer-side error rates show only the queue's health. Consumer-side
  error rates look worse than reality because failures are retried and then succeed. (S1)
  `[verified: read in source]`
- **Harder debugging.** Requests hop between servers and can be delayed outside any one system.
  Amazon propagates a request id inside queued messages and uses tracing to stitch the path
  together. (S1) `[verified: read in source]`
- **Queues do not add capacity.** Hebert's argument: a queue used to "fix" a slow system only
  enlarges the buffer in front of a bottleneck that is unchanged. Failures become rarer and larger.
  Somebody must still choose what gives under sustained overload: block input (back-pressure) or
  drop work (load shedding). (S12) `[verified: read in source]`

### 2.4 Failure modes

- **Bimodal behaviour and the backlog.** Amazon's central claim: a queue-based system has a fast
  mode (no backlog, low latency) and a bad mode it flips into when arrivals exceed processing. In
  the bad mode end-to-end latency keeps growing and returning to fast mode can take a long time.
  Queueing meant to improve availability "can backfire" and greatly lengthen recovery after an
  outage. (S1) `[verified: read in source]`
- **Asynchronous systems recover more slowly than synchronous ones.** Synchronous services drop
  requests during an outage and recover quickly; asynchronous services accumulate the requests and
  must then process them. After an hour-long processing outage, catching up in one further hour
  needs double the normal capacity. (S1) `[verified: read in source]` Two first-party incident
  reports show exactly this shape; see `talks-and-incidents.md` (I1, I3).
- **Work finished too late is the same as work not done.** A backlog can delay results until they
  are useless, which is the availability loss the queue was meant to prevent. (S1)
  `[verified: read in source]` AWS guidance: in most hard real-time systems, requests older than a
  threshold (often seconds) should be treated as stale and not processed, so newer requests get the
  capacity. (S5) `[verified: read in source]`
- **Draining the backlog overloads something else.** The systems a consumer calls may not be ready
  for the surge when the backlog is worked off, which lengthens recovery further. (S1)
  `[verified: read in source]` Azure: autoscaling consumers without bounding their combined
  downstream rate "only moves the overload" to downstream dependencies. (S3)
  `[verified: read in source]`
- **One tenant's spike becomes everyone's backlog.** In a shared queue it is hard to separate
  workloads once the work is enqueued. Amazon's illustration: an unthrottled spike runs for about 30
  minutes before an operator mitigates it; if the queued volume is 10 times what the consumer side
  is scaled for, clearing it takes 300 minutes. Short spikes can cause multi-hour outages. (S1)
  `[verified: read in source]`
- **Poison messages.** Some messages can never be processed (malformed data, missing references, a
  persistent error). Left alone they cycle forever and can block the queue. (S3)
  `[verified: read in source]` They also add to overload. (S1) `[verified: read in source]`
- **Processing slower than the redelivery timeout.** If a consumer keeps working past the queue's
  visibility timeout, the queue hands the same message to a second consumer, then a third. Latency
  tends to rise under overload, so crossing that threshold makes an overloaded service multiply its
  own work. Amazon likens it to the service fork-bombing itself. (S1) `[verified: read in source]`
- **Messages never deleted.** A bug that fails to delete a processed message (an uncaught
  exception, for instance) leaves it in flight until the timeout and can run into the queue
  service's in-flight limits. (S1) `[verified: read in source]`
- **No spare polling capacity.** If consumers are busy all the time in steady state there is no
  buffer, and a small spike produces a sustained backlog. (S1) `[verified: read in source]` This is
  the same non-linearity Brooker describes: in a simple single-server model the mean number of items
  in the system is utilisation divided by one minus utilisation, so 1 at 50% utilisation and 99 at
  99%. (S13) `[verified: read in source]`
- **In-process queues have the same costs.** In a thread-per-request server, queued requests use
  memory and add latency: with a queue 10 times the thread count and 100 ms per request, a request
  arriving at a full queue takes 1.1 seconds, mostly waiting. (S2) `[verified: read in source]`

### 2.5 Defences

| Defence | What it does | Source and status |
|---------|--------------|-------------------|
| Monitor message age, not only errors | Record now minus enqueue time each time a message is taken off the queue. It shows quickly that the system is behind or erroring and retrying. | S1 `[verified: read in source]` |
| Separate first-attempt age from retry age | Amazon's IoT service measures age only on the first delivery attempt, so the signal is not polluted by slow or retrying consumers. Described as common practice across Amazon. | S1 `[verified: read in source]` |
| Monitor queue depth | A consistently high count of visible messages may mean too few consumers or stuck processing. SQS exposes depth and the age of the oldest unprocessed message as metrics. | S8, S3 `[verified: read in source]` (S8 partial) |
| Dead-letter queue with an alarm | Move a message aside after a configured number of failed receives so it stops cycling; alarm on any message there; reprocess after the bug is fixed. Amazon alarms on any message in the DLQ because it means a bug. | S1, S7, S3, S11 `[verified: read in source]` |
| Do not rely on the DLQ alone | DLQ volume is a good availability measure but arrives too late to be the only detector. | S1 `[verified: read in source]` |
| Set the receive limit high enough | A limit of 1 sends a message to the DLQ after one failure; allow enough retries. | S7 `[verified: read in source]` |
| Keep the DLQ retention longer than the source queue's | For SQS standard queues the expiry clock keeps running from the original enqueue time. | S7 `[verified: read in source]` |
| Back-pressure to the producer | Reject work more aggressively at the producer as the backlog grows, for example an inbound limit scaled inversely to queue depth. Not suitable everywhere: Amazon prefers to accept retail orders and prioritise behind the scenes. | S1 `[verified: read in source]` |
| Shed load or bound the queue | Reject early when the rate cannot be sustained. For steady traffic the SRE book suggests a queue of 50% or less of the thread pool size; for bursty traffic, size it from threads in use, processing time and burst size. | S2 `[verified: read in source]` |
| Bound the consumers' combined downstream rate | So draining does not overload the next system. | S3 `[verified: read in source]` |
| Prefer fresh work (LIFO-like) | Customers facing a backlog prefer fresh data first. Sideline old messages to a separate backlog queue worked only when the live queue is caught up. The SRE book makes the same point for request queues (LIFO or CoDel). | S1, S2 `[verified: read in source]` |
| Drop old messages (TTL) | Where a periodic full sync will repair the gap anyway, discard messages older than the last sync. | S1 `[verified: read in source]` |
| Separate queues per workload, or shuffle-sharding | One queue per customer where there are few; otherwise a fixed set of queues with each customer hashed to a few of them, enqueueing to the shortest. | S1 `[verified: read in source]` |
| Spillover queue for excess traffic | Move a workload's over-limit messages to a separate queue; approximates a priority queue. | S1 `[verified: read in source]` |
| Per-workload concurrency limits | Separate thread pools or a counter per workload, so one slow destination cannot take all threads. | S1 `[verified: read in source]` |
| Heartbeat or stop at the deadline | Either extend the message's timeout while still working or stop when it expires. | S1 `[verified: read in source]` |
| Spare polling capacity | Track the share of polls that return empty; if none do, there is no headroom. | S1 `[verified: read in source]` |
| Trace ids in messages | Propagate a request id through queued messages for cross-host debugging. | S1 `[verified: read in source]` |
| Protect every layer | Synchronous systems are guarded at the front door; asynchronous systems need each component to protect itself, because some load always gets past admission control. | S1 `[verified: read in source]` |

### 2.6 How to decide, per operation

- **Does the caller need the answer in the response?** Azure's "might not be suitable" list for
  load levelling starts with a caller that requires a low-latency synchronous response. (S3)
  `[verified: read in source]` AWS's test from the other side: asynchronous fits when an
  acknowledgement of registration will do. (S5) `[verified: read in source]`
- **Is the load actually spiky?** If volume is predictably low and stable, a queue adds complexity
  for little benefit. (S3) `[verified: read in source]`
- **How long does the work take?** Azure's rule of thumb is that client-facing APIs mostly respond
  in about 100 ms or less; when backend work takes seconds, or minutes and longer, the response
  cannot wait for it. (S4) `[verified: read in source]` The 100 ms figure is stated without
  measurement conditions and should be treated as an expectation, not data.
- **Can the work fail on its own without failing the user's action?** This framing is mine; it
  combines the hard versus soft dependency distinction in S6 with the isolation benefit in S3 and
  S5. `[derived]`
- **Is a late result still useful?** If not, a queue only stores work that will be thrown away, and
  failing fast is more honest. Supported by S1 (results too late to be useful) and S5 (stale
  requests should not be processed). `[derived]` from those two passages.
- **What gives under sustained overload?** A queue does not answer this; the choice between blocking
  input and dropping work still has to be made. (S12) `[verified: read in source]`

### 2.7 The middle options

- **Accept, then poll.** The API validates the request, hands the work to another component such as
  a queue, and answers quickly with 202 and a location to poll. The status endpoint returns 200 with
  a status body while work is pending and redirects (303) to the result when done. A `Retry-After`
  header tells clients how often to poll. (S4) `[verified: read in source]`
- **Validate before accepting.** The request and the action should be checked first, and an invalid
  request answered at once with an error such as 400, so only failures that cannot be known up front
  are deferred. (S4) `[verified: read in source]`
- **The status resource should point somewhere.** RFC 9110 says the 202 body ought to describe the
  current status and point to or embed a status monitor. (S10) `[verified: read in source]`
- **Callbacks and push.** Where the client can receive them, webhooks, WebSockets or server-sent
  events replace polling; Azure recommends polling mainly when callbacks are impractical (browser
  code, firewalls). (S4) `[verified: read in source]`
- **The costs of accept-then-poll.** Status resources consume storage and need a retention policy;
  clients need a cancel path (Azure suggests DELETE on the status resource); and the client cannot
  tell a lost response from a request that never arrived, so Azure suggests an idempotency key on
  the initial request. (S4) `[verified: read in source]`
- **Lambda as a concrete case of both modes on one operation.** A function can be invoked
  synchronously (the output comes back in the HTTP response) or asynchronously (the service queues
  the event and returns at once; the example response is a bare 202 with no further information).
  (S1, S9) `[verified: read in source]`
- **Respond, then finish in the background inside the same process** (no durable queue). No source
  read this session discusses this option by name. The nearest evidence is a failure case: Amazon's
  2020 report describes services that buffered data locally for a best-effort side task, and the
  buffers themselves caused the outage when the dependency stayed down (I2 in
  `talks-and-incidents.md`). The general statement that in-memory background work is lost on a
  crash is `[unverified: memory]`.

---

## 3. Numbers

### 3.1 Sourced numbers

| # | Number | Context and conditions | Source |
|---|--------|------------------------|--------|
| N1 | 99.99% x 99.99% x 99.99% = 99.97% | Theoretical availability of a system with two independent hard dependencies, all three designed for 99.99%. A worked example, not a measurement. Page undated. | S6, https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html |
| N2 | 99.9% allows 8 hours 45 minutes of unavailability a year; 99.99% allows 52 minutes; 99.999% allows 5 minutes | AWS table of design goals, per year. | S6 |
| N3 | A one-hour processing outage needs double capacity for another hour to recover | Stated as holding regardless of rate; illustrative reasoning, published 2019. | S1, https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/ |
| N4 | 30 minutes of unthrottled spike at 10 times consumer capacity takes 300 minutes to clear | Hypothetical, ignoring autoscaling and other compensating factors, as the article itself says. 2019. | S1 |
| N5 | 100 messages/s at 100 ms uses 10 threads on average; at 10 s it uses 1,000 | Little's Law illustration. 2019. | S1 |
| N6 | SQS FIFO polls only the most recent unprocessed 20k messages | As described in 2019; the current limit was not checked against today's SQS documentation. | S1 |
| N7 | Queue 10 times the thread count, 100 ms per request: a request at a full queue takes 1.1 s | Worked example for a thread-per-request server. 2016. | S2, https://sre.google/sre-book/addressing-cascading-failures/ |
| N8 | Queue length of 50% or less of thread pool size for steady traffic | Rule of thumb, Google, 2016. | S2 |
| N9 | Mean items in system: 1 at 50% utilisation, 99 at 99% | M/M/1 model (one server, unbounded queue, Poisson arrivals, exponential service times). The author says real systems are not like this. 2021. | S13, https://brooker.co.za/blog/2021/08/05/utilization.html |
| N10 | Client-facing APIs mostly respond in about 100 ms or less | Stated expectation in Azure guidance, no conditions given. Page updated 2026. | S4, https://learn.microsoft.com/en-us/azure/architecture/patterns/async-request-reply |
| N11 | SQS: with a receive limit above 3, a message received 3 or more times without deletion is moved to the back of a standard queue | Current SQS docs, accessed 2026-12-24; product behaviour that may change. | S7, https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-dead-letter-queues.html |
| N12 | Asynchronous Lambda invocations can run up to the function timeout, "up to 30 minutes" | Current Lambda docs, accessed 2026-12-24. This differs from the 15-minute limit I recall, so re-check before use. | S9, https://docs.aws.amazon.com/lambda/latest/dg/invocation-async.html |

### 3.2 Derived arithmetic (no source needed)

Let `a` be the arrival rate, `c` the consumer capacity (both in messages per second), `T` the
length of an outage in which nothing is processed.

- **Backlog after the outage:** `a * T`.
- **Time to drain it while new work keeps arriving:** `a * T / (c - a)`. With `c = 2a` this is `T`,
  which matches N3. With `c = 1.25a` it is `4T`: a consumer fleet with 25% headroom needs four hours
  to recover from a one-hour stop. With `c = 1.1a` it is `10T`. If `c <= a` it never drains.
- **Same thing in utilisation terms:** with `u = a / c`, drain time is `T * u / (1 - u)`. It has the
  same shape as N9: headroom, not average throughput, decides recovery.
- **N4 restated:** a backlog worth 30 minutes of arrivals at 10 times capacity is 300 minutes of
  consumer work, and that is before counting the normal traffic that keeps arriving, so 300 minutes
  is a floor.
- **Chains of hard dependencies:** availability is the product. Five services at 99.9% each give
  `0.999^5`, about 99.5%. Ten give about 99.0%, roughly 87 hours a year against 8 hours 45 minutes
  for one (using N2's basis). Assumes failures are independent and says nothing about latency; real
  dependencies share causes, so treat the figures as illustration only.
- **Chain latency:** sequential calls add their latencies; the caller's timeout must exceed the sum
  of everything below it, or it gives up while work continues downstream (the wasted-work case in
  S2).

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **Do queues improve availability?** Azure (S3) and the AWS reliability pillar (S5) say plainly
   that they do. Amazon's own engineers (S1) say the improvement can backfire and lengthen
   recovery, and Hebert (S12) says queues used against overload make failures rarer and worse. These
   fit together if the claim is narrowed: a queue protects the caller from a short failure of the
   callee, and converts a long failure into a backlog that must be paid off.
2. **Average-load sizing versus headroom.** Azure (S3) lists "only need enough service instances to
   meet the requirements for an average load" as a benefit. S1 and S13 show that consumers sized
   close to average load have almost no ability to drain a backlog. The page should not repeat the
   Azure sentence without the drain-time arithmetic beside it.
3. **Back-pressure.** S12 treats back-pressure or shedding as mandatory. S1 says back-pressure is
   not right for every system and that Amazon's order processing prefers to keep accepting. S5 lists
   ignoring back-pressure as an anti-pattern. No real conflict, but the answer depends on whether
   refusing the work is worse than doing it late.
4. **Order of service.** Queues are normally first-in first-out; S1 and S2 both argue that under
   backlog the newest work is usually worth more. This conflicts with any consumer that needs
   ordering, which Azure (S3) treats as a feature to request only when strictly required.
5. **Where the dead-letter queue sits in monitoring.** S3 and S7 present it as the tool for failed
   messages. S1 agrees but warns it detects problems too late to be the only signal.
6. **SQS dead-letter age semantics.** S7 says that for standard queues the DLQ age metric reflects
   when the message was moved, while expiry still counts from the original enqueue time. The S8 row
   says something similar. I read both only once and the wording is easy to get backwards; re-check
   before stating it on a page.

**Could not verify this session**

- The author surname of S1 (Yanacek) and the chapter author of S2: memory or a previous notes file.
- "The Calculus of Service Availability" (X1) was not reached. The claim often attributed to it,
  that a service cannot be more available than its critical dependencies and should aim for
  dependencies one nine better, is `[unverified: memory]` and is not used.
- Any first-party statement comparing in-process background work with a durable queue.
- The transactional outbox as the fix for "wrote the database but failed to enqueue" is
  `[unverified: memory]`; it also belongs to another page.
- Whether N6 (20k) and N12 (30 minutes) match today's product limits beyond the pages read.
- Values inside the diagrams of S3, S4, S5 and the graph in S13 were not seen.
- S11 is only the free excerpt of the pattern; the book text on when a messaging system dead-letters
  a message was not read.

**What the non-free books are believed to cover (model memory only, not opened)**

- B1 Kleppmann, DDIA: message brokers versus direct RPC in the chapter on encoding and dataflow, and
  message brokers compared with logs in the stream-processing chapter. `[unverified: memory]`
- B2 Nygard, Release It!: integration points, cascading failures, blocked threads, timeouts,
  circuit breaker, bulkheads, and decoupling middleware as a stability pattern.
  `[unverified: memory]`
- B3 Hohpe and Woolf: the vocabulary of messaging (request-reply, correlation identifier, return
  address, dead letter channel, competing consumers). Only the S11 excerpt was read.

None of these should be cited on the page as if read.

**Open questions for the writer and fact checker**

- Most hard evidence here is from hyperscale multi-tenant services. Shuffle-sharding and per-tenant
  queues do not apply to a small team with one queue. Message age, a dead-letter queue with an
  alarm, consumer headroom and a decision about stale work apply at any size.
- The page needs a plain statement of the drain-time arithmetic; it is the least known cost and the
  best supported (S1, plus incidents I1 and I3).
- The 202-and-poll pattern is well specified (S4, S10); "respond then finish in the background" is
  not sourced and should be written cautiously or labelled.

---

## 5. Further reading picks

1. **Amazon Builders' Library, "Avoiding insurmountable queue backlogs"** (S1, about 5,000 words,
   roughly 20 minutes). The best single account of what a queue costs once it is in production:
   bimodal behaviour, recovery time, message age, and a dozen concrete defences. Free.
   https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/
2. **Fred Hebert, "Queues Don't Fix Overload"** (S12, about 1,900 words, under 10 minutes). The
   sharpest short argument that a queue moves a bottleneck's symptoms without adding capacity, and
   that back-pressure or shedding must still be chosen. Informal tone. Free.
   https://ferd.ca/queues-don-t-fix-overload.html
3. **Azure Architecture Center, "Asynchronous Request-Reply pattern"** (S4, about 15 minutes). The
   clearest specification of the middle option: accept with 202, poll a status resource, redirect to
   the result. Free.
   https://learn.microsoft.com/en-us/azure/architecture/patterns/async-request-reply
4. **Azure Architecture Center, "Queue-Based Load Leveling pattern"** (S3, about 8 minutes). A short
   beginner-level statement of the benefit, with an honest considerations list. Free.
   https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling
5. **Marc Brooker, "Latency Sneaks Up On You"** (S13, about 5 minutes). Why a queue's length
   explodes as utilisation nears 100%, in one formula. Free.
   https://brooker.co.za/blog/2021/08/05/utilization.html
6. **Google SRE book, "Addressing Cascading Failures", sections "Queue Management" and "Latency and
   Deadlines"** (S2, about 10 minutes for those sections). The synchronous side: what waiting
   requests cost a server and why deadlines must travel down the call chain. Free.
   https://sre.google/sre-book/addressing-cascading-failures/
