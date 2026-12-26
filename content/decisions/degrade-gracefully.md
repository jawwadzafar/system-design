---
title: "What still works when a dependency is down?"
slug: degrade-gracefully
type: decision
stage: strategies
learned:
  - "Decide, for each dependency, whether to deny, use a held copy, leave out, queue or fail."
  - "Set an age limit for each piece of held data, and say what happens past it."
  - "Plan how to test a degraded path and how to come back from it."
summary: "Decide before the outage what each dependency's failure does: protective checks deny, parts you can do without are left out or served from held copies, and work that can safely wait is queued."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/degrade-gracefully/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/degrade-gracefully/comprehension-1.md
last_reviewed: 2026-12-26
---

# What still works when a dependency is down?

## The short answer

**Decide before the outage, one dependency at a time.** Ask in this order:

1. **Could skipping it allow something unacceptable?** Deny, unless you hold
   proof that is still valid.
2. **Can the main action finish without it, or with a young enough copy?** Use
   the copy, or leave the part out. Queue side work you still owe, such as a
   receipt.
3. **If it cannot, is it safe to finish later?** Queue it and say it is pending. If not, fail
   fast and say so.

## Before you read

- [How should a call fail?](timeouts-and-retries.md): a call needs a time
  limit, or you wait for ever.
- [Should you add a cache?](add-a-cache.md): a cache is a saved copy, and it
  can be out of date.

## In plain words

A shop's card machine stops working. The shop does not close. It takes cash,
and it stops offering the loyalty points that needed the same link. It does
not hand out goods to anyone who says they have paid.

Software has the same choices. A **dependency** is anything your service calls
to do its job: a database, another service, a company's payment system. If its
failure makes your request fail, it is a **hard dependency**. If you lose one
part and keep the rest, it is a **soft dependency**.

**Graceful degradation** means turning hard dependencies into soft ones on
purpose. The page still loads, without the part that could not be fetched.
(Some writers use the same phrase for doing cheaper work when a server is
[overloaded](overload.md). Here it is about something being down.)

```mermaid
flowchart TD
    A["Request"] --> B["Do the main job"]
    B --> C(["Extra part<br/>answers in time?"])
    C -- "yes" --> D["Show it"]
    C -- "no" --> E["Leave it out"]
```

An endless loading spinner is not degraded service. It is a failure that has
not admitted it yet.

## When to choose what

### First: name the one thing that must work

Pick the user action you would protect above all others, such as "a customer
can place an order". Everything else may fail quietly. This is not only engineering. Product and design people need to agree, because they know
what a user can do without.

### Then: ask three questions about each dependency

Ask them in this order. Stop at the first one that settles it.

1. **Could skipping it allow something unacceptable?** Someone reads another
   person's data, or spends money they do not have. If yes, **deny** when it is
   down, unless you hold proof that is still valid, such as a signed pass that
   has not expired. You are still checking, with older facts. Denying is
   **failing closed**; letting requests through unchecked is **failing open**.
   Login and permission checks always fail closed.
2. **Can the main action finish without it, or with a young enough copy?** If
   yes, use the copy, or if you have none, **leave the part out**. If it is work
   you still owe, such as a receipt, put it in a [queue](queue-or-log.md).
3. **Is it safe to finish later?** You reach this only when the action cannot
   finish now. If yes, queue it and tell the user it is pending. If no,
   **fail fast**: return a clear error at once.

### The decision in one picture

![Three questions about a dependency that is down. Could skipping it allow something unacceptable? If yes, deny, unless you hold proof that is still valid. If no: can the main action finish without it, or with a young enough copy? If yes, use the copy or leave the part out, and queue work you still owe. If no: is it safe to finish later? If yes, queue it and say it is pending. If no, fail fast.](../assets/degrade-gracefully/decision.svg)

### A copy needs an age limit

For each piece of data you keep as a stand-in, write down how old it may be,
and what happens past that age. Past the limit, do what you wrote down. For a
permission or a price that may mean refusing; for configuration it is often to
keep using it and alert. Without a written rule, a stand-in quietly becomes the
truth.

Here is a made-up shop. The limits are examples, not advice. The number is the
question that settled it.

| Dependency | When it is down | Limit |
|---|---|---|
| Permission service | 1: deny, unless the signed pass is still valid | pass valid 1 hour, then deny |
| Recommendations | 2: leave the panel out | no copy |
| Product descriptions | 2: use the copy | copy up to 1 day old, then leave out |
| Stock count | 2: show "availability unknown", take the order, accept some overselling | no copy |
| Receipt email | 2: queue it, as work you still owe | send within 1 day, then alert |
| Card payment | 1: deny, no order without payment | no copy |

Suppose the permission service also issues the passes. A person whose access
you remove can then keep that access for up to an hour. During an outage, people
with a valid pass carry on, but nobody can get a new one. After an hour,
everyone is denied. You choose that in advance.

"Down" often means no reply. If you sent a request that changes something, such
as a card charge, and heard nothing, say the outcome is unknown, not that it
failed, and [check before trying again](idempotency.md).

### Prefer holding data to having a second way of fetching it

A **fallback** is a different path used when the main one fails. Amazon's
engineering library has an article that argues against most of them. They are
not all alike. A held copy, or a part left out, asks for nothing new during the
failure. A second way of fetching the same thing is a new path, and it runs only
on your worst day. A queue, a spare database you read from, and even the code
that serves a held copy may also run rarely, so test them too. A copy held in
memory is gone after a restart, and a server started during the outage has none,
so do not restart or deploy casually while running on held copies.

Having what you need in place before the failure, so nothing new must be
fetched or created, is called **static stability**. Amazon reported that
during a database disruption in one region in October 2025, its virtual servers that were
already running, and so needed nothing new, stayed healthy, while starting new
ones failed for hours.

## What it costs

- **Stale answers.** A user may see an old price or an old permission. The age
  limit sets how old.
- **More ways to run.** Every degraded mode is a second behaviour that someone
  must understand, test and watch.
- **Spare capacity, if you want to be statically stable.** Amazon's example
  runs a service in three zones (separate data centre areas) with 50% more
  capacity than it needs, so each zone runs at about 66% of its tested load.
  Losing one zone then needs nothing new, and you pay for the spare all year.
- **Design effort.** Someone has to decide what "without recommendations"
  looks like on screen, and what a pending order means.
- **Isolation work.** A dependency that hangs can use up every connection or
  worker you have, and take healthy features with it. Giving each dependency
  its own small pool of them is called a **bulkhead**, after the walls that
  divide a ship.

## Rough numbers

**Availability** here means the share of time something works. When you cannot
work without your dependencies, their availabilities multiply with yours,
assuming they fail independently.

Amazon's guidance gives this case: a service at 99.99% with two hard
dependencies, each at 99.99%, ends up at about 99.97%.

Take a harsher case we worked out: a service that never fails by itself, with
three hard dependencies at 99.9% each.

- Together: 0.999 × 0.999 × 0.999 ≈ 0.997, or 99.7%.
- Time unavailable: 0.3% of 8,760 hours a year ≈ 26 hours.

Now suppose two of the three become soft, so only one can stop the main
action:

- Main action: 99.9%.
- Time unavailable: 0.1% of 8,760 hours ≈ 9 hours.

The other two still fail as often. Users lose a part instead of the whole, for
up to about 18 hours a year. These figures assume the degraded path itself
never fails, which you only learn by testing it, and that the degraded path
lasts as long as the outage. A copy past its age limit may make the dependency hard again.

## How it fails

### The fallback breaks the thing it falls back to

Amazon's library describes an incident on its retail site around 2001. Caches
that held shipping speeds failed together. The web servers then asked the
database directly, the database locked up, and the whole site and the
warehouses stopped.

*Spot it:* ask what load the fallback puts on its target if every server uses
it at once. *Defence:* if the target cannot take it, leave the part out.

### The fallback has never run

Code that runs rarely can hide a fault for a long time.

*Defence:* keep the degraded path much simpler than the main one. Test it by
breaking one dependency at a time: return errors, give no reply at all, and add
delay. Run it on a few servers on a normal day, and where you can, use both
paths all the time.

### The dependency you did not know was hard

Amazon reported that when its storage service failed in February 2017, it could
not update service status on its dashboard for about the first two hours,
because the dashboard depended on that storage.

*Defence:* break dependencies on purpose and see what stops, including login,
dashboards and the tools you use to repair and announce.

### You degrade and nobody notices

A silent fallback can serve old data for a long time.

*Defence:* count degraded answers, alert on them, show the age of held data,
and keep a switch that turns the degraded mode off if it misbehaves.

### Coming back hurts

Cloudflare reported an outage of 2 hours 28 minutes in June 2025, when the
central store behind one of its services failed. When it returned, refilling
caches added load. One fix it listed was to re-enable parts of the store
gradually. Slack reported that in February 2022, after much of a cache tier
emptied, it limited how many new sessions could start, so that people who
already had the app loaded could be served again, though not perfectly.

*Defence:* come back in steps. Turn the dependency on for a small share of
requests, watch errors and delay, then raise it. Replay queued work at a
limited rate, safe to [run twice](idempotency.md), and expire what is too old,
telling anyone you told it was pending.

## Going deeper

**Fail closed has a bill too.** In the June 2025 Cloudflare incident, its
Access product failed closed, so identity logins failed. Its bot check,
Turnstile, had switches that let users through, at the stated cost that a
token could be used more than once. Our reading: two checks, two answers, decided by what a wrong "yes" would
cost. A switch that opens a check should be deliberate,
logged and switched back.

**The other direction is argued too.** Google reported that on 12 June 2025 a
policy check in its interface path crashed on bad data, so many API requests
failed worldwide. One stated fix was to split up the checking service so that a
failing part fails open. The report says the wider system this check belongs to makes
sure each request is authorized and meets policy and quota checks; it does not say how authorization
is treated. "Fail open" is a sound goal for a check that guards comfort, such as
a soft quota, and a dangerous one for a check that guards access.

**Up but wrong.** In November 2025, Cloudflare reported that a bad input file
broke its bot scoring. A newer version of its proxy returned errors; an older
one scored all traffic zero and stayed up. Our reading: the zero worked like a default value. It keeps you running, and
every decision built on it rests on a made-up fact. Ask what the
reader of the value will do with it.

**Keep what you have when new input is bad.** Google's book *Site Reliability
Engineering* advises keeping the previous configuration and raising an alert,
rather than applying an empty or broken one. The same habit applies to local
state: do not throw it away because a refresh failed, without thinking through the
result.

**How much to build.** Amazon's article on fallback prefers making the main
path more reliable, or letting the caller handle the error. Netflix's
Hystrix library documentation suggested a fallback for most reads, and passing
errors up for writes and batch jobs. Your answer depends on how cheap and how
testable the stand-in is.

## Check yourself

<details>
<summary>1. A dependency is down. What three questions do you ask?</summary>

Could skipping it allow something unacceptable? Can the main action finish
without it, or with a young enough copy? Is it safe to finish later?

</details>

<details>
<summary>2. The service that says whether a user may download a file is down. A teammate proposes allowing downloads until it returns. What do you say?</summary>

No. Skipping it could allow something unacceptable, so deny, unless you hold
proof that is still valid. If downtime is too costly, before the next outage
issue signed proof that expires, and accept that removed access lasts until it does.

</details>

<details>
<summary>3. A cache fails and your web servers go straight to the database, which stops. What went wrong?</summary>

The fallback moved all the load onto something that could not take it. Leave
the feature out or limit how many requests may reach the database, and test with
the cache off for every server at once, under real load.

</details>

## Read or watch next

- **Amazon Builders' Library, "Avoiding fallback in distributed systems"**
  (about 15 minutes). The case against fallbacks.
  [Read](https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/)
- **Amazon Builders' Library, "Static stability using Availability Zones"**
  (about 20 minutes). Holding what you need in advance.
  [Read](https://aws.amazon.com/builders-library/static-stability-using-availability-zones/)
- **Cloudflare, "Service outage June 12, 2025"** (about 5 minutes). Fail open,
  fail closed and switches in one incident.
  [Read](https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/)
- **Kligerman, "Graceful Degradation as a Feature"** (45 minute talk). Choosing
  the core action. We read the transcript and did not watch it; the speaker
  worked for a testing-tool vendor.
  [Watch or read](https://www.infoq.com/presentations/graceful-degradation-chaos-engineering/)

Reading times are our estimates, except the talk's length.

## Sources

What each source was used for, and how much of it we read. Diagrams and graphs
are images and we did not see them. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Gabrielson, [Avoiding fallback in distributed systems](https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/), Amazon Builders' Library, 2019 | full text read | Case against fallbacks; the 2001 retail incident; rarely run code; prefer reliable main path or caller handling; push data ahead, credentials valid for hours; use both paths all the time |
| Furr, [Static stability using Availability Zones](https://aws.amazon.com/builders-library/static-stability-using-availability-zones/), 2019 | full text read; diagrams not seen | Static stability; the three-zone capacity example |
| AWS Well-Architected, [graceful degradation](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_graceful_degradation.html) (marked as a historical copy) | full text read | Hard to soft; omit, stale, queue and replicas; when consistency may matter more, as in payments; simple tested degraded path; keep local state |
| AWS Well-Architected, [Availability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html) | partial read: dependency passages | Multiplying availabilities; the 99.97% case |
| Google, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | partial read: queue, shedding and degradation passages | The other meaning of the term; test on a few servers; alert and keep an off switch |
| Treynor Sloss, [Best Practices for Production Services](https://sre.google/sre-book/service-best-practices/) | partial read: failing sanely and rollouts | Keep the previous configuration |
| Netflix, [Hystrix "How To Use"](https://raw.githubusercontent.com/wiki/Netflix/Hystrix/How-To-Use.md) | partial read: fallback passages | Fallback for reads, errors up for writes and batch |
| Microsoft, [Bulkhead pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead) | partial read: context and solution | Bulkheads |
| Kligerman, [Graceful Degradation as a Feature](https://www.infoq.com/presentations/graceful-degradation-chaos-engineering/), 2019 | transcript read | The one action that must work; a shared decision; spinner; ways to inject failure |
| Cloudflare, [June 12, 2025 outage](https://blog.cloudflare.com/cloudflare-service-outage-june-12-2025/) | full text read; graphs not seen | Fail closed, Turnstile switches, refill load, gradual re-enabling |
| Nolan, [Slack's Incident on 2-22-22](https://slack.engineering/slacks-incident-on-2-22-22/), 2022 | full text read | Limiting new sessions |
| AWS, [S3 disruption](https://aws.amazon.com/message/41926/), 2017 | full text read | Status page dependency |
| AWS, [DynamoDB disruption](https://aws.amazon.com/message/101925/), 2025 | partial read: passages found by search | Running servers stayed healthy, launches failed |
| Google Cloud, [incident report, 12 June 2025](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | partial read: summary and next steps | The fail-open fix |
| Cloudflare, [18 November 2025 outage](https://blog.cloudflare.com/18-november-2025-outage/) | partial read: impact and bot module passages | Errors against score zero |

**Our own reasoning, not taken from a source:**

- The card machine comparison, and the three questions and their order.
- Login and permission checks always failing closed, and valid held proof as
  still checking.
- The made-up shop, its choices and age limits.
- Writing down what happens past each age limit.
- The distinction between held data and a second fetching path, as a way to
  read the sources' different advice; queues, replicas and held-copy code as
  paths to test; restarts losing copies.
- Reading Amazon's report of running servers as static stability.
- Saying a request with no reply has an unknown outcome.
- The three-dependency and two-soft arithmetic (the method of multiplying is
  Amazon's).
- Asking what load a fallback puts on its target; testing on a normal day;
  limiting requests to the database; watching login and repair tools; showing
  data age.
- The steps for coming back: a small share, a limited replay rate, run twice
  safely, expire old work and say so. Gradual re-enabling itself is from
  Cloudflare.
- The cost-of-a-wrong-yes reading of Cloudflare's two checks and the rule for
  switches; the quota and access contrast; reading a score of zero as a default.

The research notes for this page are kept in the project repository.
