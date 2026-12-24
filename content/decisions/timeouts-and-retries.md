---
title: "How should a call fail? Timeouts, retries and backoff"
slug: timeouts-and-retries
type: decision
area: failure
summary: "Put a time limit on every call to another machine, retry only failures that could pass on a second try and requests that are safe to repeat, make at most three attempts with a growing random wait, and cap how much of your traffic may be retries."
minutes: 11
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# How should a call fail? Timeouts, retries and backoff

## The short answer

**Give every call to another machine a time limit, and retry sparingly.**
Without a limit, one slow service ties up everything that waits on it.

When a call fails, try again only if the failure could be temporary and the
request is safe to repeat. Make at most three attempts, in one place in your
system, waiting a longer, partly random time before each.

The advice flips when the other side has more work than it can handle: extra
attempts then add to the problem. So also cap the share of your traffic that
may be retries.

## Before you read

- You know what a client, a server and a request are.
- Optional: counting requests a second, and why the busiest moment matters,
  is in [How big is it? Estimating load](estimate-load.md)
- Making a request safe to send twice is its own decision. That page, on
  idempotency, is not published yet.

## In plain words

You ring a shop to ask whether something is in stock. Nobody picks up. You
now have three choices to make: how long to let it ring, whether to ring
again, and how soon.

A program that calls another machine over a network makes the same three
choices. Such a call can fail in ways a call inside one program cannot: the
answer can be slow, or never come. While the caller waits, it keeps hold of
the memory and network connections the request is using. With enough callers
waiting, the calling program itself runs out.

- A **timeout** is the longest a caller will wait before it gives up.
- A **retry** is sending the same request again after a failure. Many
  failures are brief, or hit only some requests, so a second try often works.
- **Backoff** is waiting between tries, and waiting longer each time.
- **Jitter** is making each wait partly random, so that callers who failed
  together do not all come back together.

![One call over time. The first try gets no answer and is given up at the timeout. After a short random wait, the second try also gets no answer. After a longer wait, the third try gets an answer in time.](../assets/timeouts-and-retries/one-call-three-tries.svg)

*One call with all four tools at work. Illustrative, not to scale.*

The catch: every retry is extra work for the machine being called. The work
arriving at a machine is its **load**, and a machine with more load than it
can handle is **overloaded**. Retrying against an overloaded machine adds
load at the worst moment. The rest of this page is about keeping the benefit
of retries without that harm.

## When to choose what

### A time limit on every call

Set a timeout on every call that leaves your program. Do not rely on a
default: gRPC, a toolkit for calls between services, sets no time limit
unless you ask for one.

To choose the value, measure how long the call takes when all is well. The
time a call takes is its **latency**. Then decide how many healthy calls you
accept cutting off. Amazon's engineering guidance gives its own example:
accept that 1 call in 1,000 times out wrongly, then set the timeout to the
latency that 999 calls in 1,000 finish within. Amazon says this works for
calls inside one region (one group of data centres), and that calls over
the internet need extra time added.

Then compare that value with how long the person at the top will wait. In a
2025 conference talk, the author Sam Newman advises letting the user's
patience win over a more generous technical limit. He also advises keeping
timeouts in configuration, so you can change them without releasing new code.

### Three questions before a retry

1. **Could a second try succeed?** A brief fault, or one bad server among
   many, yes. A request that is itself wrong, no: it will fail the same way.
2. **Is the request safe to repeat?** A timeout does not mean the work was
   not done. Reading data is usually safe to repeat. Creating something, or
   taking a payment, is not, unless the server is built to recognise a
   repeat.
3. **Are tries and retry budget left?** Both are explained next.

If any answer is no, return the error to whoever called you.

![A call has failed or timed out. Three questions in order. Could a second try succeed? If no, return the error. Is the request safe to repeat? If no, return the error. Are tries and retry budget left? If no, return the error. If yes to all three, wait a longer and partly random time, then try again.](../assets/timeouts-and-retries/three-questions.svg)

### How to retry

- **At most three attempts.** Google's book *Site Reliability Engineering*
  describes a limit of three attempts for each request at Google.
- **Back off, with a ceiling.** Double the wait limit after each failure, up
  to a maximum.
- **Add jitter.** Sleep for a random time between zero and the current wait
  limit.
- **Retry in one place.** A request often passes through several programs,
  each calling the next. We call each one a layer. If every layer retries,
  the attempts multiply, as "Rough numbers" shows.
- **Keep a retry budget.** Count your retries as a share of all your
  requests, and stop retrying above a set share. Google's book uses 10%.
- **Listen to the server.** If it says it is overloaded, do not retry.

Together:

```text
limit = base              # say 100 ms
for attempt in 1, 2, 3:
  r = send(request, timeout)
  if r is ok: return r
  if not retryable(r): return r
  if attempt == 3: return r
  if not budget.allows(): return r
  sleep(random(0, limit))
  limit = min(cap, limit * 2)
```

The random sleep is the form called full jitter. We took it from the
simulator code that an Amazon article on jitter links to, not from the
article's text.

## What it costs

- **Some healthy calls are cut off.** Any timeout short enough to be useful
  will sometimes fire on a call that was about to succeed. You choose how
  often.
- **Extra load, at the worst time.** Retries are most numerous when the
  server is failing. Amazon's guidance calls retries selfish: the caller
  spends more of the server's time to improve its own chances.
- **Repeated work.** A request that timed out may still be running on the
  server. A retry can make it happen twice, so every retried request must be
  safe to repeat.
- **Slower failures.** Three attempts with waits between them take longer to
  fail than one. Suppose a 1 second timeout and waits of up to 100 ms and
  200 ms: the caller can wait 3 × 1 + 0.1 + 0.2 = 3.3 seconds before it
  reports an error.
- **Hidden trouble.** A retry that succeeds hides the first failure. Count
  retries and put them on a graph. Google's book warns that a rising retry
  rate is easily read as a symptom when it is part of the cause.
- **More settings.** Timeout, attempts, waits and budget must each match
  how the call behaves.

## Rough numbers

**Layers multiply.** This is our own arithmetic, not a measurement. Suppose
every layer makes up to three attempts, and the bottom layer keeps failing.
One layer sends 3 calls. Two layers send 3 × 3 = 9. Three layers send
3 × 3 × 3 = 27 calls for one request from a user.

![Bar chart of calls reaching the bottom layer from one user request when every layer makes three attempts: 3 calls with one layer, 9 with two, 27 with three, 81 with four and 243 with five.](../assets/timeouts-and-retries/calls-by-layers.svg)

*Derived: three attempts multiplied once per layer. Not measured.*

Amazon's guidance works the five-layer case and reaches the same 243.

**A budget bounds it.** Google's book gives the arithmetic. With three
attempts and no budget, a failing server can receive almost 3 times its
normal traffic. With retries capped at 10% of requests, the worst case is
about 1.1 times.

**A long timeout spreads a small fault.** The same book works an example:
1,000 requests a second, each taking 0.1 seconds, on servers that can
handle 1,000 requests at once between them. Normally about
1,000 × 0.1 = 100 are in progress. Now 5% of requests never finish, and the
timeout is 100 seconds. Those 50 requests a second each hold a place for
100 seconds: 50 × 100 = 5,000 places wanted. The healthy 950 a second need
950 × 0.1 = 95. Only 1,000 ÷ 5,095 = 19.6% of requests are served. A fault
in 5% of requests fails about 80%.

We found no measured figure for how much retries multiplied load in a real
outage.

## How it fails

### A brief fault becomes a long outage

A server slows down. Calls time out and are retried. The retries add load,
so more calls time out. The fault that started it can end and the loop
continues.

A 2021 research paper, "Metastable Failures in Distributed Systems", gives
an idealised example. A database is fast below 300 queries a second. The
application sends 280 and retries once on a timeout. A 10 second network
fault causes a surge, every query times out and is retried, and the database
sees 2 × 280 = 560. It never recovers, though the fault is gone.

Square, a payments company, reported this in 2017. Code in its sign-in
service retried a failed database operation up to 500 times with no wait
between tries. Merchants could not use the service for almost two hours.
Restarting the sign-in service did not help. Recovery came with a change
that let engineers turn the retries down.

*Defence:* few attempts, backoff, and a retry budget. To recover, cut the
load sharply or stop the retries.

### Everyone comes back at once

Callers that failed together and wait the same time return together.

Cloudflare, a company that runs a large network for websites, described
this in 2025. A bug made its dashboard call an internal service many times
a page instead of once, retries included, and the service was overwhelmed.
When the service restarted, every open dashboard signed in again at the
same moment and made it unstable again.

*Defence:* jitter. Cloudflare said it would add random delays.

### A long timeout lets waiting pile up

Amazon Web Services (AWS) reported this in 2011. Part of its storage
service became slow in one location. A request that created storage volumes
had a long timeout, so slow calls piled up until they used every place in a
pool of workers shared across the region. Requests for healthy locations
failed too.

*Defence:* shorter timeouts, and failing at once when a server is known to
be down.

### A short timeout cuts off healthy calls

A small rise in latency can then make every call time out and retry. Amazon's
guidance describes a timeout of about 20 ms that fired after each release:
the timer included opening a new secure connection, which took longer.

*Defence:* measure before choosing, and check what the timer covers.

## Going deeper

For readers with more experience.

**Pass the time limit down.** If each layer invents its own timeout, lower
layers keep working on requests the top caller has abandoned. Google's book
describes **deadline propagation**: set one deadline at the top and send
what remains with every call. In its example the top allows 30 seconds and
uses 7, so the next server gets 23. That one uses 4, so the next gets 19.
gRPC's documentation says this is on by default in Java and Go and must be
switched on in C++. The server's own code still has to stop work it started.

**Backoff is not a retry policy.** Google's book says to always use
randomised exponential backoff. Marc Brooker, an AWS engineer, argued in
2022 that backoff spreads out a short spike but, with a large population of
independent callers, only delays work in a long overload. New callers have
not heard the bad news. What limits total work is a cap on retries.

**Token buckets.** One way to build the budget: each success adds a fraction
of a token to a bucket, and each retry spends a whole one. AWS documents a
standard retry mode for its client libraries, opt-in when we read it in
December 2026: three attempts, full jitter, waits capped at 20 seconds, and
a bucket of 500 tokens. The weakness is that each client sees only its own
traffic. In Brooker's simulation, splitting the same traffic across more
clients made the bucket drain too slowly.

**Circuit breakers divide people.** A circuit breaker counts failures and,
past a threshold, fails calls at once without sending them, testing again
later. The software author Martin Fowler and Microsoft's documentation
present it as a defence against failures that spread. Amazon's guidance says breakers add a second
mode of behaviour that is hard to test and can slow recovery. Brooker's
objection: real services often fail in part, and a breaker that opens then
fails the requests that would have worked.

**Which layer retries.** Amazon says one point in the stack. Google says
the layer directly above the one that refused. Microsoft says the lower task
should fail fast and let the higher one decide. All agree: not every layer.

## Check yourself

<details>
<summary>1. In one or two sentences, how should a call to another machine fail?</summary>

Within a time limit. Retry only if the failure could be temporary and the
request is safe to repeat: at most three attempts, in one layer, with a
growing random wait, and never beyond your retry budget.

</details>

<details>
<summary>2. Your web server calls a payment service, which calls a bank. Both callers retry three times. What would you change?</summary>

Retry in one layer only, since two layers of three attempts send up to
3 × 3 = 9 calls to the bank. And check that a repeated payment request is
safe, because a timeout does not mean the payment was not taken.

</details>

<details>
<summary>3. A database had a 10 second network fault an hour ago. It is still overloaded, and its callers show a high retry rate. What is happening?</summary>

The retry loop. Timeouts cause retries, retries add load, and the load
causes more timeouts, so the overload outlasts the fault. Stop or cap the
retries, or cut the load sharply, until the database catches up.

</details>

## Read or watch next

- **Amazon Builders' Library, "Timeouts, retries, and backoff with jitter"**
  (about 10 minutes). The best single article on this decision.
  [Read](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **Google, *Site Reliability Engineering*, chapter 22**, the sections
  "Retries" and "Latency and Deadlines" (about 15 minutes). The retry loop
  and deadlines, with worked numbers.
  [Read](https://sre.google/sre-book/addressing-cascading-failures/)
- **Square, "Incident Summary: 2017-03-16"** (a short read). A retry loop in
  a real system, hour by hour.
  [Read](https://developer.squareup.com/blog/incident-summary-2017-03-16/)
- **Marc Brooker, "What is Backoff For?"** (about 5 minutes). What backoff
  cannot do. We read most of it and did not see its charts.
  [Read](https://brooker.co.za/blog/2022/08/11/backoff.html)
- **Sam Newman, "Timeouts, Retries and Idempotency In Distributed Systems"**
  (talk, about 51 minutes). A plain walk through the whole subject. We read the
  transcript and did not watch the video.
  [Watch or read](https://www.infoq.com/presentations/distributed-systems-resiliency/)

Reading times are our estimates, except the talk's length.

## Sources

What each source was used for, and how much of it we read. Charts in these
sources are images and we did not see them; no number on this page comes
from a chart. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Amazon Builders' Library, [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/), 2019 | full text read | What a waiting caller holds; partial and brief failures; choosing a timeout from measured latency, and the limits of that method; retries as selfish; a timeout does not mean the work was not done; the five-layer example (243); retry at one point; capped backoff; the 20 ms timeout story; the reservation about circuit breakers |
| Google, *Site Reliability Engineering*, [Handling Overload](https://sre.google/sre-book/handling-overload/), 2016 | full text read | Up to three attempts for each request; the 10% retry budget; the 3 times and 1.1 times figures; the layer above retries; "overloaded, do not retry" |
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/), 2016 | partial read: the sections "Retries" and "Latency and Deadlines" | The retry loop and how to recover; do not retry requests that cannot succeed; the retry-rate graph warning; the 5% and 100 second example; failing at once; deadline propagation and the 30, 23, 19 example; randomised exponential backoff |
| gRPC, [Deadlines](https://grpc.io/docs/guides/deadlines/), documentation read in December 2026 | full text read | No time limit by default; propagation by language; the server must stop its own work |
| Bronson and others, [Metastable Failures in Distributed Systems](https://sigops.org/s/conferences/hotos/2021/papers/hotos21-s11-bronson.pdf), HotOS 2021 | partial read: the request-retries case study and the passages on handling metastability | The 280, 300 and 560 example |
| Marc Brooker, [Exponential Backoff And Jitter](https://aws.amazon.com/blogs/architecture/exponential-backoff-and-jitter/), AWS Architecture Blog, 2015 | full text read; charts and printed formulas not seen | That jitter spreads retries out; the article that links to the simulator |
| AWS, [backoff_simulator.py](https://raw.githubusercontent.com/aws-samples/aws-arch-backoff-simulator/master/src/backoff_simulator.py), the simulator linked from the article above | partial read: the first 90 of 159 lines, with all five backoff classes | The full jitter formula in the pseudocode |
| Marc Brooker, [What is Backoff For?](https://brooker.co.za/blog/2022/08/11/backoff.html), 2022 | partial read: all but the last footnote; charts not seen | What backoff does and does not do |
| Marc Brooker, [Fixing retries with token buckets and circuit breakers](https://brooker.co.za/blog/2022/02/28/retries.html), 2022 | full text read; charts not seen | How a retry token bucket works; the weakness with many clients |
| Marc Brooker, [Will circuit breakers solve my problems?](https://brooker.co.za/blog/2022/02/16/circuit-breakers.html), 2022 | full text read | The partial-failure objection to circuit breakers |
| AWS, [SDKs and Tools reference: Retry behavior](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html), documentation read in December 2026 | partial read: retry modes, settings, backoff formula, the retry quota section up to "When does the quota block retries" | The opt-in standard retry mode: three attempts, full jitter, 20 second cap, 500 tokens |
| Martin Fowler, [CircuitBreaker](https://martinfowler.com/bliki/CircuitBreaker.html), 2014 | partial read: the opening explanation and the two examples | What a circuit breaker is and is for |
| Microsoft, [Circuit Breaker pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker), Azure Architecture Center | partial read: passages found by keyword, not end to end | What a circuit breaker is and is for |
| Microsoft, [Retry pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry), Azure Architecture Center | partial read: retry strategies, the idempotency paragraph, the nested-retry consideration | Safe to repeat; the lower task fails fast |
| Sam Newman, [Timeouts, Retries and Idempotency In Distributed Systems](https://www.infoq.com/presentations/distributed-systems-resiliency/), QCon London 2025 | transcript read; video not watched, slides not seen | User patience over a technical limit; timeouts in configuration; one bad server as a reason to retry |
| Square, [Incident Summary: 2017-03-16](https://developer.squareup.com/blog/incident-summary-2017-03-16/), 2017 | partial read: the summary, the timeline to about 12:00 and the action items | The Square incident |
| Cloudflare, [A deep dive into Cloudflare's September 12, 2025 dashboard and API outage](https://blog.cloudflare.com/deep-dive-into-cloudflares-sept-12-dashboard-and-api-outage/), 2025 | full text read | The Cloudflare incident |
| AWS, [Summary of the Amazon EC2 and Amazon RDS Service Disruption in the US East Region](https://aws.amazon.com/message/65648/), 2011 | partial read: the passages on the control plane, the long timeout and the remedies | The AWS 2011 incident |

**Our own reasoning, not taken from a source:**

- The phone call comparison, and the picture of one call with three tries.
- The three questions as a checklist. Each question comes from the sources
  above; putting them in this order is ours.
- The layer arithmetic and its chart (3, 9, 27, 81, 243). Amazon's article
  works only the five-layer case.
- "At most three attempts" as general advice. Google's book describes its
  own practice; applying it to any system is our judgement.
- The pseudocode. Its jitter line follows the simulator code; the rest is
  our assembly of the advice above.
- The 3.3 second example under "What it costs", with made-up inputs.
- "Count retries and put them on a graph", drawn from the book's warning.
- "Almost two hours" for Square: the report gives 10:02 to 11:55, which is
  113 minutes.
- In the long-timeout example, the book speaks of threads and of ten
  servers with 100 threads each. We say "places" and give the total.
- "Shorter timeouts" as the defence for the AWS 2011 failure. AWS's report
  promises improved timeout logic; the wording is ours.

The Amazon Builders'
Library link redirects to a copy of the same article on another AWS site.
The research notes for this page are kept in the project repository.
