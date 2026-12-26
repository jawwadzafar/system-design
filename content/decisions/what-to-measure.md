---
title: "What do you measure to know it works?"
slug: what-to-measure
type: decision
stage: strategies
learned:
  - "Choose what to measure from the user's side, and what to record to find causes."
  - "Turn an error budget into paging and ticket rules, and work out when each fires."
  - "Spot a rule that pages too much, too late or never."
summary: "Measure what users get, record enough inside to explain it, and page a person when the error budget is being used too fast to wait."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/what-to-measure/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/what-to-measure/comprehension-1.md
last_reviewed: 2026-12-26
---

# What do you measure to know it works?

## The short answer

**First what your users get, then what explains it.** For each service,
count requests, failures and durations. For each resource, such as a disk,
watch how busy it is, what is waiting and its errors.

By default, page someone (call now) when failures use your error budget too
fast to wait, and open a ticket when the loss is slow. Also page when an
outside test keeps failing, or traffic drops far below normal for that time
of day. Do not page on a busy processor alone.

With little traffic, ratios get jumpy: send test requests or loosen the
target.

## Before you read

- [Targets](choose-slos.md): an **error budget** is the failure a target
  allows. At 99.9%, 1 request in 1,000.
- [Queues and logs](../blocks/queues-and-logs.md): waiting work piles up as a
  backlog.

## In plain words

A restaurant can watch its ovens all evening and still not know that meals
reach tables cold. It has to check the plate the guest gets. It also has to
watch the ovens, or it cannot say why the plate is cold.

**Monitoring** is collecting and showing numbers about a running system. Google's
book *Site Reliability Engineering*, called the SRE book below, asks two
questions of it: what is broken, and why. What is broken is the **symptom**,
such as checkouts failing. Why is the **cause**, such as a full disk.

![Where to measure. Users send requests to the load balancer, then the service, then its database. The load balancer shows what users get: failures and waiting time. The service and database show why. A test request sent from outside also checks the path users take.](../assets/what-to-measure/where-to-measure.svg)

You can look from outside or from inside. A test from outside sees what a user
would see. Inside measures can show failures that retries hide, and trouble
that is about to start.

The two views move with your position. A slow database is a symptom to the
team that runs it, and a cause to the team that calls it.

## When to choose what

### Start with a short list

Three published lists answer "what first". They overlap.

| List | What you watch | Point it at |
|---|---|---|
| **Four golden signals** (SRE book) | Latency (how long), traffic (how much), errors, saturation (how full) | The system users touch |
| **RED** (Tom Wilkie) | Rate, errors, duration | Each service |
| **USE** (Brendan Gregg) | Utilisation (how busy), saturation (work waiting), errors | Each resource |

Use RED for what callers experience and USE for the machines under it. They
are meant to be used together. The word saturation differs: how full in the
first list, work waiting in USE.

### Make the user's numbers honest

- **Count near the user.** The load balancer sees requests that reached it.
  An outside test also covers the way there, for the requests it tries.
- **Time successes and failures apart.** Fast errors can make latency look
  better, and slow errors are worse still.
- **Count wrong answers as errors,** even with a success status. If you
  promise a time limit, a late answer is one too.
- **Separate the caller's mistakes from yours,** but watch their count too. A
  sudden jump can be your fault, such as a release that breaks sign-in.
- **Do not judge speed by the average.** Count requests slower than a limit.
  A percentile, such as the time 99% of requests come in under, cannot be
  combined once each server has worked out its own; histograms (counts of
  requests in ranges of duration) can.

### Then record what explains them

For each call to a dependency, record its latency and whether it succeeded.
For a queue, watch its depth and how long work waits in it.

Three kinds of record help:

- **Metrics** are numbers taken at intervals. Quick to graph and alert on,
  but coarse.
- **Logs** are records of events, with more detail. The Workbook says
  Google alerts on metrics and looks for causes in logs.
- **Traces** follow one request through the parts of the system.

An article from Amazon says it writes one structured log entry (named fields,
not free text) for each unit of work, passes a trace ID to every downstream
call, and derives metrics from those entries.

### The decision in one picture

Now decide what happens when a number goes bad.

![Three questions in order. Will users be hurt if nobody acts? If no, keep the number for diagnosis and send no alert. Can it wait until working hours? If yes, open a ticket. Does it need a person's judgement? If no, automate the response, and page while that is not built or fails. If yes, page someone.](../assets/what-to-measure/page-or-ticket.svg)

So a failed nightly backup gets at least a ticket, though no user has noticed
yet.

A page should be urgent, something a person can act on, and in need of
judgement. Spend your effort on symptoms. Page on a cause when it will hurt
users before a ticket would be read, such as a disk about to fill.

### Page on how fast the budget goes

**Burn rate** is the share of requests failing, divided by the share your
target allows. At 99.9% over 30 days, 0.1% failing is a burn rate of 1, which
spends the budget in 30 days. 1.44% failing is 14.4.

*The Site Reliability Workbook*, a companion to the SRE book, suggests these
as starting rules for that target:

| Burn rate and window | Budget used | Action |
|---|---|---|
| 14.4, over 1 hour | 2% | Page |
| 6, over 6 hours | 5% | Page |
| 1, over 3 days | 10% | Ticket |

Each rule also requires the same rate over a short window one twelfth as long,
such as 5 minutes for 1 hour. That confirms the failure is still happening.

Budget used is burn rate × hours ÷ 720, the hours in 30 days: 14.4 × 1 ÷ 720
is 2%. These rules count failed requests; a latency target needs rules of its
own.

These rules need requests to count. If a bad DNS record or a dead load
balancer stops them arriving, the rules may stay silent. So also page when the
outside test keeps failing or traffic drops far below normal for that time of
day.

## What it costs

- **People.** The SRE book says a Google reliability team of 10 to 12 often
  has one or two members mainly on monitoring. That description is from 2016.
- **Code in every service.** Each request and dependency call must be timed
  and recorded.
- **Outside tests.** Test requests are more software, which must keep doing
  what real users do.
- **Attention.** Every page interrupts someone. Count that before you add a
  rule.
- **Storage.** A **label** is a tag on a metric, such as the endpoint. Every
  combination of label values is stored as its own series, one line of values
  over time. We found no
  trustworthy figure for the price of metrics or logs.
- **Missing detail.** Keeping only some traces saves overhead, and can miss
  rare failures.
- **Upkeep.** Signals nobody uses and rules that rarely fire are candidates
  for removal. Dashboards need a named audience and a question they answer. Rare is
  not the same as useless, since an outage rule should seldom fire. But one you
  have never seen fire may not work when you need it.

## Rough numbers

The sums are ours. They assume steady traffic and no earlier failures.

**When do the rules page?** Time to fire is threshold ÷
failing share × window. In a total outage where requests still arrive and
fail, the 1-hour window reaches 1.44%
failures after 1.44 ÷ 100 × 60 = 0.86 minutes, about 52 seconds. The 5-minute
window is sooner.

Suppose instead 1% of requests fail, a burn rate of 10. The 1-hour rule never
fires, because 1% stays under 1.44%. The 6-hour rule needs 0.6%, so it fires
after 0.6 ÷ 1 × 6 = 3.6 hours. By then 10 × 3.6 ÷ 720 = 5% of the month's budget
is gone (30 days are 720 hours).

So if one customer with 1% of traffic fails completely,
the page takes hours.
Give key customers or features their own counts; small ones have the
low-traffic problem below.

**How many series?** Say 20 endpoints and 5 status classes: 100 combinations.
Across 50 servers that is 5,000 series for one counter. A classic latency histogram
keeps one per time range, so several times as many. Add a label for 10,000 users and the counter can reach
50 million. Prometheus, a metrics tool, advises keeping
most metrics under 10 combinations and finding another way above 100; ours is at 100. Put user
IDs in logs or traces instead.

**What does an average hide?** The SRE book's illustration: at 1,000 requests
a second with an average of 100 ms, 1% of requests may still take 5 seconds.

## How it fails

### It pages too much

Picture a rule that fires when 0.1% of requests fail over 10 minutes. That
much spends 10 ÷ 43,200 = 0.02% of a 30-day budget, and the Workbook notes
such a rule could fire 144 times a day while the target is still met.

The SRE book tells of Google's team for Bigtable, a database, which turned off
its email alerts and relaxed its target to get time to fix causes.

*Spot it:* alerts that are closed with no action. *Defence:* page on burn rate,
and delete or demote the rest.

### It pages too late

A tempting rule says "fire only if this stays bad for an hour". A total outage
then waits as long as a mild fault. An hour fully down is 60 minutes against a
budget of 43.2 minutes, so the budget is gone before anyone is called. A brief dip
also restarts the clock.

*Spot it:* users report faults first. *Defence:* let the size of the failure
set the speed, with the long and short windows above.

### Too few requests

At 10 requests an hour, one failure makes that hour 10% failed, a burn rate of
100 (10% divided by 0.1%; the Workbook prints 1,000, which we take to be a
slip). It pages. The whole month holds 7,200 requests, so 99.9% allows about 7
failures.

*Defence:* the Workbook offers several, among them: send **synthetic** requests (scripted
test traffic), group small services together, or lower the target. These
lose something. Successful test requests can hide real users' failures, and
a grouped total can hide one broken service.

### The average hides saturation

Gregg reports processors hitting 100% in bursts while five-minute averages
stayed at or under 80%.

*Defence:* watch waiting work as well as how busy a thing is.

### The monitoring fails with the system

AWS's account of 25 November 2020 says its monitoring service, CloudWatch,
depended on Kinesis, another of its services. When Kinesis failed, metrics
were mostly not processed and alarms reported that they had too little data.

*Defence:* keep monitoring independent of what it watches, and treat missing
data as an alarm.

An outside test is one independent view. In Cloudflare's account of 2 July
2019, a firewall rule deployed at 13:42 exhausted processors everywhere, and a
synthetic test from outside paged at 13:45.

## Going deeper

For readers with more experience.

**Are metrics, logs and traces enough?** Charity Majors, co-founder of a
company that sells monitoring tools, argues that numbers summed up in advance
cannot answer questions nobody foresaw. Records with many fields for each
event can. Google and Amazon guidance build operations on metrics and logs.
The practical test is whether you can ask a new question of yesterday's data
without shipping code.

**Should a resource ever alarm?** The SRE book prefers paging on symptoms.
An Amazon article also alarms on limits being approached. A resource alarm speaks earlier
and names a place to look, but may fire while users are fine.

**Sampling.** Google's tracing system, Dapper, found in 2010 that tracing one
request in 1,024 was enough for many uses on busy services. A failure that
happens 100 times a day would then be traced about once in ten days. Keep
error counts unsampled.

**The thresholds depend on the target.** At a 99% target, a burn rate of 14.4
means 14.4% failing. At 90% it means 144%, and the Workbook notes that such a rule can never
fire. The Workbook says you may need to tune the
parameters. Work the sum again for each target, and give a latency target its own rules.

**Dashboards do not watch.** Amazon reports that processes relying on people
reading dashboards fail; alarms must do the watching. A dashboard is for
looking into an alarm. In a 2025 talk, Martha Lambert described how the
company incident.io layers them: how bad it looks to users, then each system's
indicators, then logs, then traces. Its teams predict how the system behaves under load, apply the load, and add
the graphs they find missing.

## Check yourself

<details>
<summary>1. What do you measure first, and what should page?</summary>

What users get (failures and latency), then what explains it: rate, errors and
duration per service; utilisation, saturation and errors per resource. Page
when the error budget is being used too fast to wait, and also when the outside
test keeps failing or traffic drops far below normal for that time of day.

</details>

<details>
<summary>2. Your target is 99.9% over 30 days and 3% of requests are failing. Which paging rule fires first, and when?</summary>

The burn rate is 30. The 1-hour rule needs 1.44%, reached after
1.44 ÷ 3 × 60 = 29 minutes. The 6-hour rule needs 0.6%, reached after
0.6 ÷ 3 × 360 = 72 minutes. So the 1-hour rule pages first.

</details>

<details>
<summary>3. Average latency improved during an incident, yet users are complaining. What might be wrong?</summary>

Requests may be failing quickly, which pulls the average down. Look at errors,
and at the latency of successful and failed requests separately.

</details>

## Read or watch next

- **SRE book, "Monitoring Distributed Systems"** (about 30 minutes). The four
  signals and what deserves a page.
  [Read](https://sre.google/sre-book/monitoring-distributed-systems/)
- **The Workbook, "Alerting on SLOs"** (30 minutes or more). Why the rules
  have two windows.
  [Read](https://sre.google/workbook/alerting-on-slos/)
- **Grafana Labs, "The RED Method"** (about 4 minutes). A write-up of Wilkie's
  talk, which we have not watched.
  [Read](https://grafana.com/blog/the-red-method-how-to-instrument-your-services/)
- **Cloudflare, outage of 18 November 2025** (about 12 minutes, the post's figure). How errors
  that come and go mislead. We read parts.
  [Read](https://blog.cloudflare.com/18-november-2025-outage/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. All were read on
26 December 2026. We watched no video, and figures and charts were not seen.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [Monitoring Distributed Systems](https://sre.google/sre-book/monitoring-distributed-systems/) | partial read: definitions to the start of the closing section | What and why; outside and inside views; the dependency point; four golden signals; errors and failed-request latency; what deserves a page; team size; removing unused rules; Bigtable; the average example |
| Google, *The Site Reliability Workbook*, [Alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | partial read: the body, with formulas as alternative text; figures not seen | Burn rate; the three rules and short windows; the 10-minute rule; duration clauses; low traffic |
| Google, *The Site Reliability Workbook*, [Monitoring](https://sre.google/workbook/monitoring/) | partial read: passages found by keyword | Metrics and logs |
| Amazon Builders' Library, [Instrumenting distributed systems](https://aws.amazon.com/builders-library/instrumenting-distributed-systems-for-operational-visibility/), 2019 | partial read | Dependency calls; queues; caller errors; structured logs and trace IDs; watching resource limits |
| Amazon Builders' Library, [Building dashboards](https://aws.amazon.com/builders-library/building-dashboards-for-operational-visibility/) | partial read: passages found by keyword | Dashboards and alarms; audience; alarms on resources |
| Grafana Labs, [The RED Method](https://grafana.com/blog/the-red-method-how-to-instrument-your-services/), 2018, on Tom Wilkie's talk | secondary summary: the company's write-up, read in full; talk not watched | RED, and RED with USE |
| Brendan Gregg, [The USE Method](https://www.brendangregg.com/usemethod.html) | partial read | USE and its definitions; the 80% average |
| Prometheus, [Instrumentation](https://prometheus.io/docs/practices/instrumentation/) | partial read | Labels, series, the 10 and 100 guidance |
| Prometheus, [Alerting](https://prometheus.io/docs/practices/alerting/) | partial read | Alerting on symptoms |
| Prometheus, [Histograms](https://prometheus.io/docs/practices/histograms/) | partial read | Combining percentiles; classic histogram series |
| OpenTelemetry, [Signals](https://opentelemetry.io/docs/concepts/signals/) | full text read | What a trace is |
| Sigelman and others, [Dapper](https://research.google.com/pubs/archive/36356.pdf), Google, 2010 | partial read: design goals and sampling | Tracing overhead; one in 1,024 |
| Charity Majors, [Observability is a many-splendored thing](https://charity.wtf/p/observability-is-a-many-splendored-thing), 2020 | partial read | Her argument about summed metrics |
| Martha Lambert, [From Dashboard Soup to Observability Lasagna](https://www.infoq.com/presentations/observability-layers/), QCon London 2025 | partial read: official transcript; video not watched | Layered dashboards and testing them |
| AWS, [Kinesis event of 25 November 2020](https://aws.amazon.com/message/11201/) | partial read: passages on alarms and CloudWatch | The monitoring dependency |
| Cloudflare, [Outage of 2 July 2019](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) | partial read: timeline and process | The outside test |
| Cloudflare, [18 November 2025 outage](https://blog.cloudflare.com/18-november-2025-outage/) | partial read: impact, diagnosis, timeline | Recommended reading |
| Google Cloud, [incident of 12 June 2025](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) | partial read: root cause, response, remediation | Keeping monitoring independent |

**Our own reasoning, not taken from a source:**

- The restaurant picture, the three questions in the second diagram, and the
  wording of "page on a cause when it will hurt users before a ticket is
  read".
- All sums on this page, except the 2%, 5% and 10% budget figures, the 0.02%,
  the 144 times a day and the 100 ms example, which are the sources'. The Workbook
  discusses how long its rules take to fire; we did the sums shown here from
  its formula and thresholds. It also works out some of these itself, such as
  the 7 allowed failures and the 90% case.
- The ticket for a failed backup, paging while automation is missing or fails,
  paging on a failed outside test or a drop in traffic, and watching for jumps
  in caller errors. The SRE book does mention rules for unexpected changes in
  request rates.
- The first diagram's split of what each place shows, what the load balancer
  and an outside test can each see, and the "Spot it" and "Defence" lines
  where no source gives them.
- Separate counts for important customers or features.
- Treating missing data as an alarm extends Amazon's point that a missing
  series should be noticeable.
- The costs of outside tests and of interrupting people, and the doubt about
  a rule never seen to fire.
- Putting user IDs in logs or traces, and that sampling can miss rare
  failures (Dapper says low-traffic work may miss important events).
- The test of asking a new question without shipping code, keeping error
  counts unsampled, and the trade-off of a resource alarm.

The research notes for this page are kept in the project repository.
