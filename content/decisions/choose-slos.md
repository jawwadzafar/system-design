---
title: "What should you promise? Targets for speed and uptime"
slug: choose-slos
type: decision
stage: foundations
learned:
  - "Write a target with five parts: event, what counts as good, share, window and where it is measured."
  - "Work out the failure a target allows, in minutes and requests, and cap it by users and dependencies."
  - "Tell an internal objective from a contract, and say what happens when the error budget is spent."
summary: "Promise the least that keeps users content: a share of good requests over about four weeks, never 100%, with an agreed action for when the allowance is spent and a looser figure in any contract."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-24, reviews/choose-slos/fact-check-2.md
comprehension: pass       # round 1, 2026-12-24, reviews/choose-slos/comprehension-1.md
last_reviewed: 2026-12-24
---

# What should you promise? Targets for speed and uptime

## The short answer

**Promise the least that keeps your users content, and agree in advance
what you do when you miss it.**

Pick two or three things users feel, usually whether requests succeed and
whether they are fast enough. For each, write a target: a share of good
requests over about four weeks, such as 99.9%. Never 100%.

When in doubt, start slightly below what the system does today, and tighten
later.

Go lower when users could not notice more, or when the services you rely on
cannot deliver more. In a contract, promise less than you aim for.

## Before you read

- [What must you know before you design?](requirements-first.md) A
  requirement is a number with its conditions. **Availability** is the
  share of time a system is working.

## In plain words

The last page turned "fast" into a number. This page decides how high that
number goes, and what follows when you miss it.

Three things are often confused.

- **What you measured.** A number describing the service users got, such
  as the share of requests that succeeded. This is an **indicator**, in
  full a service level indicator (SLI).
- **What you aim for.** A target value for an indicator, such as "at least
  99.9%". This is an **objective**, a service level objective (SLO).
- **What you signed.** A contract saying what customers receive if you
  fall short. This is an **agreement**, a service level agreement (SLA).

Google's book *Site Reliability Engineering*, called the SRE book below,
gives a test for telling the last two apart. Ask what happens when the
target is missed. If no consequence is written down, it is an objective,
whatever people call it.

![A scale of the share of requests that succeed, with illustrative numbers. At the top, 100%, never the target. Below it the indicator, what you measured, at 99.95%. Then the objective, what you aim for, at 99.9%. Lowest, the agreement, what you signed, at 99.5%. The stretch from 100% down to the objective is the error budget, the failure you have accepted. The stretch from the objective down to the agreement is a safety margin.](../assets/choose-slos/three-numbers-one-scale.svg)

The gap between the objective and 100% is the failure you have decided to
accept. It is called the **error budget**. At 99.9%, one request in 1,000
may fail. How much is spent is bad events so far divided by bad events
allowed. Suppose 1,000,000 requests at 99.9%: 1,000 may be bad, so 600 bad
is 60% spent.

A **nine** is one more 9 in the percentage: 99.9% is three nines, 99.99%
is four.

A target is worth writing down for two reasons the SRE book gives. Without
one you cannot tell whether a bad week calls for action. And users who are
told nothing form their own beliefs about how reliable you are.

## When to choose what

### First: what to measure

Few things. The SRE book says a handful of indicators is enough, chosen
from what users care about, not what is easy to collect.

For a service that answers requests, start with availability and **latency**, how
long an answer takes. The last page counted availability in time. Here it
is the share of requests that succeed. For a system that processes data in
bulk, use how fresh and how correct its output is.

### Then: how to state it

Write each indicator as good events divided by all events. Google's
companion volume, *The Site Reliability Workbook*, recommends this form. A
target then has five parts. This example is ours, with success and
speed in one target; two targets work as well.

> 99.9% of checkout requests, counted at the load balancer over the last
> 28 days, return without a server error in under 400 ms.

- **The event.** Checkout requests.
- **What makes one good.** No server error, and fast enough. A request
  the user got wrong is not your failure. Honeycomb, which sells a
  monitoring service, found one of its indicators counted users' mistakes
  as its own.
- **The share.** 99.9%. For speed, do not use an average: count the
  requests under a threshold. "99% within 400 ms" is the same as saying the
  **99th percentile** is at most 400 ms.
- **The window**, the period you count over. The workbook suggests the
  most recent four weeks, so every window holds the same number of weekends.
- **Where it is measured.** As near the user as you can afford. Server
  logs miss requests that never arrived; the load balancer in front of your servers sees those that reached it; client code sees most and costs most.

### How high to set it

**Never 100%.** The workbook gives the reasons: a service that may never
fail may never be changed, and the path between you and your users is less
reliable than you are.

Three ceilings apply. Take the lowest.

1. **What users notice.** Liz Fong-Jones, an engineer at Honeycomb, says:
   "A good SLO barely keeps your users happy." More costs money and
   delivery speed. To find the level, ask the people who study your
   users, or slow the system for colleagues and note when it feels sluggish.
2. **What you depend on.** A **critical dependency** is anything your
   service cannot work without. A 2017 article from Google, "The Calculus
   of Service Availability", says a service cannot be more available than
   its critical dependencies together. Google's rule of thumb is that each
   should offer one more nine than you do. If one does not, lower your
   target or find a way to work without it.
3. **How fast you repair.** Our rule: one full outage, detection to
   repair, must fit inside the window's budget. In 30 days that is 43.2
   minutes at 99.9% and 4.32 at 99.99% (see "Rough numbers").

With nothing else to go on, the workbook accepts starting from what the
system does today, rounded down, and revising. The SRE book advises
starting loose, because a strict target that must later be relaxed is worse.

![Start from the level that barely keeps users content, then three questions in order. Can what it depends on deliver about one nine more than this? If no, lower it or work without that part. Is the error budget longer than a repair takes you? If no, lower it or automate recovery. Is it agreed, in writing, what happens when the budget is spent? If no, agree that first. If yes to all three, publish the target, and in a contract promise less than this.](../assets/choose-slos/which-ceiling.svg)

### Agree now what happens when the budget is spent

While error budget is left, release as usual. When it is spent, stop and
repair. The workbook's example policy says that if the last four weeks'
budget is exceeded, all changes halt except urgent and security fixes.

Agree this before the first miss, with people who have the authority to
stop releases. Without that, the workbook says, the target is one more
number on a chart. If the team can never ship, loosening the target is a
legitimate outcome.

### In a contract, promise less

Business and legal staff set a contract. Your part is to say how hard the
figure is to meet, and to make it measurable without argument. Keep it
looser than the objective: the Google article notes that users become
unhappy well before a contract is broken.

## What it costs

- **Spare capacity and slower delivery.** The SRE book names these as the
  two costs of reliability: machines kept in reserve, and work that is not
  spent on features. We found no measured figure for what an extra nine
  costs. The book says the cost does not rise in a straight line, and gives no
  measurement.
- **Frozen releases.** A spent budget delays features. That is the
  mechanism working, and it will be unpopular the first time.
- **Measuring.** Counting what users saw can mean new code in the client
  and a service to receive its reports.
- **Agreement.** The people who decide the product, the developers and the
  operators must each accept the target and the policy.
- **Enough traffic.** Honeycomb's rule of thumb from 2020 is that a 99.9%
  target needs a few tens of thousands of events a day. With far fewer,
  two or three failures spend the budget, and an ordinary alert does the
  job better.

## Rough numbers

The arithmetic is ours; the contract figures are dated.

**What each nine allows.** Thirty days hold 30 × 24 × 60 = 43,200 minutes.
The allowance is that, multiplied by 100% minus the target. The minutes column is the same allowance taken as one complete outage, at steady traffic.

| Target | Allowed in 30 days | Bad requests in a million |
|---|---|---|
| 99% | 432 minutes (7.2 hours) | 10,000 |
| 99.9% | 43.2 minutes | 1,000 |
| 99.99% | 4.32 minutes | 100 |
| 99.999% | 0.432 minutes (26 seconds) | 10 |

Each extra nine divides the allowance by ten. The Google article's worked
example allows 2 minutes to detect a fault and 5 for a person to start on
it: 7 minutes, more than 99.99% allows. At four nines
recovery must be automatic, or a failure must touch only part of the
traffic.

**Dependencies spend your budget.** Suppose five critical dependencies,
each at 99.999%, failing independently. All five work together
0.99999⁵ = 0.99995 of the time, or 99.995%. They fail 0.005% of the time.
A 99.99% target allows 0.01%, so half your budget is gone before your own
code fails.

**What a contract says.** Read on 24 December 2026: the agreement for
Amazon Web Services' rented servers (page last updated May 2022) states
99.5% a month for a single server. That allows 0.005 × 43,200 = 216 minutes. Falling short, but not below 99%, earns a
credit of 10% of that server's bill, if you claim it. The page says these
terms are your sole remedy. The figure says when you get
money back, not how the service will behave.

## How it fails

### An average hides the slow requests

Suppose 19 requests in 20 take 50 ms and 1 in 20 takes 1,000 ms. The
average is 0.95 × 50 + 0.05 × 1,000 = 47.5 + 50 = 97.5 ms. No request took
that long, and the figure looks healthy. The SRE book warns of this shape:
most requests fast, a long tail far slower.

![Two bars with illustrative numbers. 19 requests in 20 take 50 milliseconds. 1 request in 20 takes 1,000 milliseconds. The average, 97.5 milliseconds, is a time no request took, and it hides the slow one.](../assets/choose-slos/average-no-request-took.svg)

*How to spot it:* complaints of slowness while the average looks fine.
*Defence:* count the share of requests under a threshold.

### A target nobody is called for

Honeycomb published this account of 6 November 2019. For four periods of about
20 minutes each, it rejected 1% to 3% of the data customers sent. A probe
that tests whether the service is up barely registered it. The measurement
behind the objective showed it within minutes. But that alert was not yet
set to call the engineer on duty. Someone off duty noticed, and finding the
cause took several hours.

*Defence:* every target has an agreed action, and a named person is called.

### A service that beats its target

Chubby is a locking service inside Google. The SRE book says it failed so
rarely that other teams built on it as if it never would. When it did fail,
their services failed in front of users. The team now holds it to its
target: in a quarter with too little real failure, they take it down on
purpose.

*Defence:* treat the target as a ceiling too. Others will depend on
whatever you deliver, not on what you promised.

### A rare slow call becomes a common slow page

Suppose one page needs answers from 100 servers at once, and each is slower
than a second once in 100 requests. All 100 are fast together
0.99¹⁰⁰ = 0.37 of the time, so 63% of pages take over a second. The example
is from "The Tail at Scale", a 2013 paper by Jeffrey Dean and Luiz André
Barroso of Google.

*Defence:* do not copy the page's target onto the services behind it. They
need stricter ones.

## Going deeper

For readers with more experience.

**Average or percentile is still argued.** The SRE book holds that the
average hides what matters. So does Brendan Gregg, who studied latency
from hundreds of production servers. Marc Brooker, an engineer at Amazon
Web Services, shows how the slow tail comes to dominate, and still writes:
"if you're going to measure just one thing, make it the mean." He adds
that you probably want more than one thing.

**Percentiles are often computed wrongly.** Gil Tene of Azul Systems
makes two points in the slides of his 2015 talk "How NOT to Measure
Latency". Percentiles cannot be averaged, and an hour's figure cannot be rebuilt
from those of shorter periods. And a test tool that waits for each
reply before sending the next request stops measuring while the system is
stalled. We read the slides only.

**Count requests or minutes.** The SRE book says Google prefers the share
of successful requests, because a large service is rarely wholly down.
Cloud contracts for servers still count minutes. Google Cloud's, read on
24 December 2026, counts only periods of a minute or more.

**Freezing for someone else's outage.** The workbook reports two schools
of thought. Its example policy halts releases either way, and makes
reliability work mandatory when the team's own fault caused the miss, or a
dependency could be made less critical.

**Two copies do not multiply.** Two zones (separate groups of data
centres) at 99.9% each look like 99.9999% on paper, since
0.001 × 0.001 = 0.000001. The workbook calls such sums deceptive unless
the shared parts are listed, because the copies share dependencies.

## Check yourself

<details>
<summary>1. What does a target consist of, and how high should it be?</summary>

Five parts: the event, what makes it good, the share, the window and where
it is measured. Set it at the least that keeps users content, never 100%,
and no higher than your dependencies and your repair time allow.

</details>

<details>
<summary>2. Product asks for 99.99% a month. Every request needs a payment provider whose contract says 99.9%. What do you say?</summary>

Not as designed. The provider would need about one more nine than you, not
one fewer, and its contract figure only says when credits are paid. Either
find a way to keep working when it is down, or lower the target.

</details>

<details>
<summary>3. The dashboard shows an average response of 90 ms, inside the target, yet users complain of slowness. What is wrong?</summary>

The average hides a slow tail. Count the share of requests under a
threshold, and check that you measure where users are, not only in server
logs.

</details>

## Read or watch next

- **The Site Reliability Workbook, "Implementing SLOs"** (about 35
  minutes). The ratio form, the window, the policy, a worked example.
  [Read](https://sre.google/workbook/implementing-slos/)
- **Site Reliability Engineering, "Embracing Risk"** (about 22 minutes).
  Why not 100%, and where error budgets come from.
  [Read](https://sre.google/sre-book/embracing-risk/)
- **Liz Fong-Jones, "Cultivating Production Excellence"** (talk, 23
  minutes, with a transcript). Indicator, target, window and budget in
  brief. We read part of the transcript and did not watch it.
  [Watch or read](https://www.infoq.com/presentations/measuring-service-level-objectives/)
- **Honeycomb, "Running Dry on Memory Without Noticing"** (about 5
  minutes). The incident above.
  [Read](https://www.honeycomb.io/blog/incident-report-running-dry-on-memory-without-noticing)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. All were read
on 24 December 2026. For talks we read a transcript or slides. We did not
watch any video. Figures, charts and formula images in the sources were not
seen.

Two papers were read from copies hosted by their authors or the authors'
employer, because the journal's own pages refused our requests. Each row
names the copy read.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [Service Level Objectives](https://sre.google/sre-book/service-level-objectives/), online edition, copyright 2017 | full text read | Indicator, objective, agreement and the test between them; why write a target; a handful of indicators; kinds of system; the average and the long tail; start loose; Chubby; users build on what you deliver, not on what you promise; a contract is set by business and legal staff |
| Google, *Site Reliability Engineering*, [Embracing Risk](https://sre.google/sre-book/embracing-risk/), copyright 2017 | full text read | The two costs of reliability; cost not rising in a straight line; request-based availability; releases stop when the budget is spent; loosening a target |
| Google, *The Site Reliability Workbook*, [Implementing SLOs](https://sre.google/workbook/implementing-slos/) | full text read | Good events over all events; freshness and correctness for bulk data; latency as a count under a threshold; the four-week window; where to measure; why not 100%; starting from current performance; the policy and its preconditions; stakeholder agreement; cost of measuring; two schools on freezing; two zones; how much of a budget is spent |
| Google, *The Site Reliability Workbook*, [Example Error Budget Policy](https://sre.google/workbook/error-budget-policy/), policy dated 2018 | full text read | Halting changes; freezing for another team's outage |
| Google, *Site Reliability Engineering*, [Availability Table](https://sre.google/sre-book/availability-table/), copyright 2017 | full text read | Cross-check of our 30-day column |
| Treynor, Dahlin, Rau and Beyer, [The Calculus of Service Availability](https://sre.google/static/pdf/calculus_of.pdf), ACM Queue, 2017 | partial read: pages 1 to 9 of 19, in the copy Google hosts. The ACM Queue page refused our request | Dependencies as a ceiling; the extra nine; 2 and 5 minutes to detect and start; users unhappy before a contract breaks |
| Dean and Barroso, [The Tail at Scale](https://www.barroso.org/publications/TheTailAtScale.pdf), Communications of the ACM, 2013 | partial read: introduction and the sections on variability and scale, in the copy on co-author Barroso's site. The journal's page refused our request | The 100-server example |
| Danyel Fisher, Honeycomb, [Challenges with Implementing SLOs](https://www.honeycomb.io/blog/challenges-with-implementing-slos), 2020 | partial read: opening, "Expressing SLOs", closing lessons | Users' mistakes counted as failures; tens of thousands of events a day |
| Liz Fong-Jones, Honeycomb, [Incident Report: Running Dry on Memory Without Noticing](https://www.honeycomb.io/blog/incident-report-running-dry-on-memory-without-noticing), incident of 2019 | full text read | The Honeycomb incident |
| Liz Fong-Jones, [Cultivating Production Excellence](https://www.infoq.com/presentations/measuring-service-level-objectives/), InfoQ Live, published 2021 | partial read: sections of the official transcript; video not watched | The quotation; the cost of a higher target; how to find the level users notice; the shape of our example target |
| Gil Tene, [How NOT to Measure Latency](https://www.slideshare.net/InfoQ/how-not-to-measure-latency-60111840), QCon San Francisco 2015 | slides read: slide text only, charts not seen | Averaging percentiles; a tool that waits for replies |
| Marc Brooker, [Tail Latency Might Matter More Than You Think](https://brooker.co.za/blog/2021/04/19/latency/), 2021 | full text read | The quotation on the mean |
| Brendan Gregg, [Frequency Trails: What the Mean Really Means](https://www.brendangregg.com/FrequencyTrails/mean.html), 2014 | partial read: opening sections | Gregg's position on averages |
| Amazon Web Services, [Amazon Compute Service Level Agreement](https://aws.amazon.com/compute/sla/), page last updated 25 May 2022 | partial read: commitments, credit tables, remedy sentence, definitions | The 99.5% figure, the 10% credit, sole remedy |
| Google Cloud, [Compute Engine Service Level Agreement](https://cloud.google.com/compute/sla), page marked last modified 20 December 2026 | partial read: target tables and definitions | Downtime counted in periods of a minute or more |

**Our own reasoning, not taken from a source:**

- The repair rule in ceiling 3. The figures in the budget-spent example are
  ours; the workbook works the same sum with 3 million requests. "As near
  the user as you can afford" is our wording for the workbook's advice to
  measure closer to the user with the least engineering work.
- The five parts of a target, assembled from the SRE book, the workbook
  and the Fong-Jones talk, and the checkout example.
- "Take the lowest of three ceilings", and the three questions in the
  picture.
- All arithmetic in "Rough numbers" and "How it fails". The 30-day column
  agrees with the availability table in the SRE book's appendix.
- That four nines over 30 days rules out repair by a person. The 2 and 5
  minutes are the Google article's; the conclusion is ours.
- That half the budget goes to five dependencies. The Google article
  reaches the same share in yearly minutes.
- That a contract figure says when money is returned and not how a service
  behaves.
- The defences under "How it fails" are our wording. Two restate sources: count requests under a threshold (the workbook) and treat a target as a ceiling (the SRE book). "It will be unpopular the first time" is ours.
- The 19-in-20 example. Its figures (about 50 ms, and 5% of requests 20 times slower) are the SRE book's; the average is our arithmetic.

The research notes for this page are kept in the project repository.
