---
title: "What do you do when you are overloaded?"
slug: overload
type: decision
stage: strategies
learned:
  - "Limit the work a server accepts, and size that limit from a load test."
  - "Order your traffic by priority and say what is refused first."
  - "Tell from a few measurements that you are overloaded, and bring a stuck service back."
summary: "Refuse early what you cannot finish in time: cap the work each server holds, keep the queue short, shed the least important requests first, and ramp up slowly to recover."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/overload/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/overload/comprehension-1.md
last_reviewed: 2026-12-26
---

# What do you do when you are overloaded?

## The short answer

**Refuse early what you cannot finish in time.** Cap how much work each
server holds at once, keep any queue short, and turn away the least
important requests first. A refusal you send quickly is better than an answer
that arrives after the caller has gone.

Adding servers helps, but takes minutes. The advice flips for work nobody is
waiting on: keep it and do it later, while it is still worth doing and you can
catch up.

## Before you read

- [How should a call fail?](timeouts-and-retries.md): callers give up and
  may retry.
- [How big is it?](estimate-load.md): load is requests a second, and peaks
  matter.

## In plain words

A kitchen can cook 20 meals an hour. If 30 orders an hour arrive and the
waiter accepts them all, the line grows all evening. Soon the food reaches
tables that have already left, and the kitchen is busy cooking it.

A server has the same problem. **Overload** is more work arriving than it can
do. The number that matters is **goodput**: requests answered correctly and
soon enough for the caller to use. In overload, goodput can fall towards zero
while the server is fully busy.

It can collapse because waiting has side effects. Callers give up and try
again, so more work arrives. Waiting requests hold memory, and the server
spends effort switching between them. A server that is removed for being too
slow leaves its share to the others.

```mermaid
flowchart TD
    A["Requests arrive"] --> Q(["Room to finish<br/>in time?"])
    Q -- "yes" --> S["Serve it"]
    Q -- "no" --> R["Refuse it at once"]
```

Refusing on purpose is called **load shedding**. Slowing the sender down
instead, so it does not send what you cannot take, is **backpressure**.

## When to choose what

### First: is anyone waiting?

- **A person or program is waiting for the answer.** Shed. A late answer is
  wasted, and the caller may already have retried.
- **Nobody is waiting, and the result is still useful later** (sending an
  email, resizing a photo). Keep it in a queue, covered in
  [queue or log](queue-or-log.md). Watch the age of the oldest item, and drop
  items once they are too old to matter, where losing them is acceptable. This
  works only if arrivals later fall below what you can do. If they stay above
  it, add workers or refuse new work; a queue only delays the choice.
- **You can make the sender wait** (a stream you read from another
  program). Then you need not refuse or store the excess. Use backpressure: ask for only as much as you can handle. TCP,
  the protocol under most connections, does this by telling the sender how
  much room is left.

If nobody is waiting and a late result is useless (fetching a page early),
do not queue it: do it now if there is room, or drop it.

### Then: cap the work you hold

A **slot** is room to work on one request now. A **queue** place is room to
wait for a slot. A **place** is either of the two, and the **limit** is how
many places a server has. Count the requests it has accepted and not yet
finished, working or waiting. When that count reaches the limit, refuse the
next one.

Count requests in progress, not requests a second. Requests differ in cost,
and when something slows down, the count in progress rises by itself. It is
still a rough guard: it does not measure what each request costs, and a fixed
number goes stale. Load test one server past its breaking point to find how
many requests it can work on at once. We suggest setting the number of slots a
little below the number in progress at which goodput was highest in that test,
with a short queue on top. The limit is the
two added together.

Give the queue an age limit too. Before starting queued work, check whether it
can still finish before the caller gives up; if not, drop it. The caller's
time limit comes from a deadline it sends (see [timeouts](timeouts-and-retries.md))
or one you assume.

### Then: decide what goes first

Sort requests into a few classes. Suppose three:

| Class | Example | Refused when this share of places is taken |
|---|---|---|
| Background | Fetching the next page early | 50% |
| Normal | Loading a settings screen | 80% |
| Critical | Pressing pay | 100% |

The percentages are made up to show the shape. Set yours from your traffic.
Health checks (the load balancer asking "are you alive?") sit outside the
limit and are answered first, or a busy server gets removed and its work
lands on the rest.

Mark the class where the request enters your system and pass it along with
every call it causes. Do not let a caller raise its own class. In the sketch,
`PLACES` is the limit:

```python
SLOTS, QUEUE = 100, 50
PLACES = SLOTS + QUEUE
SHARE = {"background": 0.5,
         "normal": 0.8,
         "critical": 1.0}

def admit(kind, present):
    return present < PLACES * SHARE[kind]

def still_wanted(waited, work, limit):
    return waited + work < limit
```

`present` counts every request the server holds, of any class. So background
work is refused once 75 places are taken, while critical work can use all 150.
Real code must check and count in one step, and free the place on every exit,
errors included.

### Where to shed

Shed at the server that is the bottleneck, because it knows its own load.
Put a coarse limit further out, at the load balancer or proxy, and set it
high enough that it acts only when the servers cannot.

### The decision in one picture

![Three steps in order. If nobody is waiting for the answer, queue it and drop it when too old. If someone is waiting and there is a place free for its class, accept it; if not, refuse at once. Before starting queued work, drop it if it can no longer finish in time.](../assets/overload/decision.svg)

"Queue it" here is the long-lived queue for work nobody waits on, not the short
queue of places inside a server. The picture leaves out backpressure, and work
not worth keeping.

## What it costs

- **You fail requests on purpose.** Someone sees an error. Say so plainly in
  the response: HTTP status 503 says the server is currently unable to handle
  the request. Add a marker, agreed with your callers, that means "overloaded, do not retry"; see
  [the timeouts page](timeouts-and-retries.md).
- **Idle places.** Keeping room for critical work means refusing background
  work while some places are free.
- **Refusing is not free.** Reading and rejecting a request costs something,
  and enough excess can sink a server anyway. Refuse before doing expensive
  work.
- **A rarely used path.** A cheaper fallback answer (no recommendations, say)
  is a good way to shed, but if it rarely runs it may not work when needed.
- **Settings that age.** A limit found by load testing goes stale as your
  code and traffic change. Repeat the test, and keep the shedding settings in
  the service's own code repository where changes are reviewed.
- **More to watch.** Each class needs its own counts, or you cannot see who
  is being refused.

## Rough numbers

Suppose a server has 100 slots and each request takes 0.1 seconds, so it
finishes 100 ÷ 0.1 = 1,000 a second. Suppose 1,200 a second arrive, callers
give up after 1 second, all requests are critical, refused callers do not
retry, and refusing costs nothing.

**With an unlimited queue,** 200 extra requests stay behind each second.
After 4.5 seconds there are 900 waiting, so a new request waits
900 ÷ 1,000 = 0.9 seconds and then needs 0.1 more. Every request arriving
after that is answered too late. In the end the server is fully busy and
delivers nothing useful.

**With 150 places,** at most 50 wait, for 50 ÷ 1,000 = 0.05 seconds. The server
delivers 1,000 good answers a second and refuses 200.

The capacity is the same in both runs. Only the line in front of it differs.

![Chart of good answers a second over 12 seconds. With an unlimited queue they hold at 1,000 for about 5 seconds, then fall to zero. With a limit of 150 places they stay at 1,000.](../assets/overload/goodput.svg)

*Derived from the inputs above with a small simulation. Not measured.*

A backlog of queued work drains at capacity minus arrivals. Suppose 12,000
items wait, you can do 1,000 a second and 900 still arrive: 12,000 ÷ 100 =
120 seconds.

## How it fails

### How you know you are overloaded

Watch four things: goodput, requests refused for each class, time spent
waiting in the queue, and requests in progress against the limit. Processor
use alone misleads: a busy server that keeps up is fine, and a server stuck
waiting on a slow database can be idle and overloaded.

### New servers die as fast as they start

Canva, a design company, reported an outage of 12 November 2024. A slow
download left many users waiting; when it completed, their apps all called
the service at once, about three times the usual peak. A fault in its
measuring code had also lowered what each server could handle. Servers ran
out of memory faster than automatic scaling could replace them, and new ones
failed as soon as they were marked healthy. Canva blocked all traffic, let
the servers start, and let traffic back gradually.

*Recovery:* when healthy servers die on arrival, adding more may not be
enough. Cut traffic hard, wait for servers to be ready, then admit a small
share and raise it in steps while errors and delay stay normal.

### Automatic scaling makes it worse

**Autoscaling** adds or removes servers by rule. In January 2021, Slack
reported, a network fault left its web servers waiting. Their processor use
fell, so the autoscaler removed servers. Then busy worker threads triggered a
scale-up, and it tried to add 1,200 servers in a quarter of an hour. The
service that prepares new servers hit its own limits, and most were not
serving.

*Defence:* do not let low processor use alone shrink a fleet. Know the quota
and startup limits you will hit. If many servers share one database, check
that more of them will not just overload it.

### Shedding hides the need to grow

If you refuse requests at a processor level near the one that triggers
scaling, servers may be added late or not at all. Amazon's guidance warns of
this.

*Defence:* scale at a lower level than you shed, and alert on refusals.

### Failing costs more than succeeding

Grafana, a monitoring company, reported that in March 2021 a bug in its limit
enforcement let one customer overload the cluster. Producing the errors used
more processor than handling good requests, and its gateway servers failed
their health checks.

*Defence:* make the refusal path the cheapest path, and load test it.

## Going deeper

**What to measure as the signal.** Google's book *Site Reliability
Engineering* describes using processor use or active threads per server.
WeChat's engineers, in a 2018 paper, chose time spent waiting in the queue,
because response time also counts slow services further down and processor
use flags busy servers that are coping. Netflix described using processor use
for a service's own load and delay for a slow dependency.

**Random shedding compounds.** The WeChat paper shows that if one user
request needs K services and each independently refuses with probability p,
it succeeds only (1 − p)^K of the time. With a priority fixed at entry,
servers tend to refuse the same kinds of request first. A busier server can
still refuse what an idle one accepted.

**Serve the newest first.** In a long queue, the oldest requests are the ones
whose callers have gone. Processing the newest first (last in, first out) can
save the ones that can still succeed. A short queue makes this matter less.

**A slow dependency can take every place.** One limit for the whole server
lets requests stuck on one slow database crowd out all others. A separate,
smaller limit for each dependency contains it.

**Clients can shed too.** Google describes clients that start refusing some
calls themselves when the server rejects many of them.
It works less well for clients that call rarely, since they see too little to
judge.

**Finish what you started.** Amazon's guidance suggests favouring requests
that complete earlier work, such as later pages of a list over first pages,
so effort already spent is not wasted.

## Check yourself

<details>
<summary>1. In a sentence or two, what do you do when overloaded?</summary>

Refuse early what you cannot finish in time: cap work in progress, keep the
queue short, and refuse the least important first. Keep for later only work
that nobody is waiting on, is still useful and can be caught up.

</details>

<details>
<summary>2. A teammate proposes a queue of 10,000 requests to absorb spikes. Each server does 500 a second and callers wait 2 seconds. What do you say?</summary>

A full queue means 10,000 ÷ 500 = 20 seconds of waiting, far beyond 2. Most
of it would be work for callers who have left. Keep the queue short and check
age before starting.

</details>

<details>
<summary>3. Your servers restart, pass their health checks, take traffic and die within seconds. Adding servers does not help. What now?</summary>

Block or cut most traffic at the edge, let the servers start fully, then let
traffic back in small steps while watching errors and delay.

</details>

## Read or watch next

- **Amazon Builders' Library, "Using load shedding to avoid overload"**
  (about 25 minutes). The best single article.
  [Read](https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/)
- **Fred Hebert, "Queues Don't Fix Overload"** (about 8 minutes). Why a bigger
  queue does not help. [Read](https://ferd.ca/queues-don-t-fix-overload.html)
- **Google, *Site Reliability Engineering*, "Handling Overload"** (about 25
  minutes). Priorities and client-side refusal.
  [Read](https://sre.google/sre-book/handling-overload/)
- **Canva, "API Gateway outage"** (a short read). A full overload and recovery.
  [Read](https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/)
- **Netflix talk on prioritised load shedding** (about 51 minutes). Priorities
  in practice. We read the transcript and did not watch it.
  [Watch or read](https://www.infoq.com/presentations/service-level-prioritized-load-shedding/)

Reading times are our estimates, except the talk's length.

## Sources

What each source was used for, and how much of it we read. Charts are images
and we did not see them. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Yanacek, [Using load shedding to avoid overload](https://aws.amazon.com/builders-library/using-load-shedding-to-avoid-overload/), Amazon Builders' Library, 2019 | full text read | Goodput; late work is wasted; refuse early; rejection has a cost; check age; finish work already started; layers, with high proxy limits; health checks first; shedding can block scaling; alarms on rejections; load testing that refusing is cheap |
| Yanacek, [Avoiding insurmountable queue backlogs](https://aws.amazon.com/builders-library/avoiding-insurmountable-queue-backlogs/), 2019 | full text read | Asynchronous backlogs: watch message age, drop old messages where safe |
| Google, [Handling Overload](https://sre.google/sre-book/handling-overload/) | full text read | Request rates are a poor measure; priority classes passed along calls; client-side throttling; processor or threads as signal |
| Google, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | partial read: overload, queue, shedding and recovery passages | Limit in-flight requests; small queues; newest first; degraded answers that rarely run; drop, recover, ramp up |
| Hebert, [Queues Don't Fix Overload](https://ferd.ca/queues-don-t-fix-overload.html), 2014 | full text read; drawings not seen | A queue delays failure under lasting overload |
| Zhou and others, [Overload Control for Scaling WeChat Microservices](https://arxiv.org/pdf/1806.04075), 2018 | partial read: detection, priority and evaluation passages | Queue time as signal; priority fixed at entry; (1 − p)^K |
| Mendiratta and Fedorka, [Enhancing Reliability Using Service-Level Prioritized Load Shedding at Netflix](https://www.infoq.com/presentations/service-level-prioritized-load-shedding/), 2025 | transcript read | Priorities set at the edge, not raised downstream; signals; load test past the limit; settings kept in the repository; autoscaling takes minutes |
| Tarjan, [Scaling your API with rate limiters](https://stripe.com/blog/rate-limiters), Stripe, 2017 | partial read: the limiters and load shedders | Reserving capacity for critical requests; restoring traffic slowly |
| [RFC 9110, section 15.6.4](https://www.rfc-editor.org/rfc/rfc9110.txt) | partial read: that section | The meaning of 503 |
| [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.txt) | partial read: zero-window passages | TCP holds the sender back |
| Canva, [API Gateway outage](https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/), 2024 | full text read; figures not seen | The Canva incident |
| Nolan, [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/), 2021 | full text read; images not seen | The Slack incident |
| Wilkie, [Grafana Cloud outage](https://grafana.com/blog/2021/03/26/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/), 2021 | full text read | The Grafana incident |

**Our own reasoning, not taken from a source:**

- The kitchen comparison, and the three-step order of the decision.
- The three classes, their examples and percentages, the 100 slots and 50
  queue places, and the code. The idea of priorities and reserved capacity is
  from Google, Netflix, WeChat and Stripe.
- Setting the limit a little below where goodput peaks.
- Placing health checks outside the limit.
- All arithmetic in "Rough numbers", its simulation and chart, and the
  question 2 figures.
- The four things to watch, and knowing quota and startup limits.
- Ramping back in steps while errors and delay stay normal.
- Not letting low processor use alone shrink a fleet, checking a shared
  database.
- That a queue needs arrivals to fall, and the sketch's concurrency caution.
- A separate limit for each dependency.

The research notes for this page are kept in the project repository.
