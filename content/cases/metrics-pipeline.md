---
title: "A metrics pipeline"
slug: metrics-pipeline
type: case-study
stage: case-studies
learned:
  - "Size a metrics system from its series count, and limit and watch what one release can add to memory."
  - "Keep long history without wrong sums or percentiles after restarts, retries and late data."
  - "Say how someone finds out when a collector, a store or the whole pipeline stops."
summary: "Design metrics collection and alerting for a thousand instances: series and memory, two collectors, long history, restarts, percentiles, late data, and monitoring the monitor."
minutes: 20
status: published
fact_check: pass          # round 3, 2026-12-26, reviews/metrics-pipeline/fact-check-3.md
comprehension: pass       # round 1, 2026-12-26, reviews/metrics-pipeline/comprehension-1.md
last_reviewed: 2026-12-26
---

# A metrics pipeline

## The brief

Design metrics collection and alerting for 50 services on 1,000 instances
(running copies), 20 each. Each instance exposes about 1,000 numbers, read
every 15 seconds. Some nightly jobs live for only a minute.

Engineers graph 15 days in full detail, and per-service trends for 400 days.
Alerts must keep working when one monitoring machine dies, and someone must
hear if monitoring itself stops. One region. Nothing is billed from these
numbers.

## Before you start

It leans on these earlier steps:

- [What do you measure to know it works?](../decisions/what-to-measure.md)
  Metrics, labels, series, percentiles, burn-rate alerts. This case applies
  them and does not repeat them.
- [What should you promise?](../decisions/choose-slos.md)
- [How big is it? Estimating load](../decisions/estimate-load.md)
- [How do copies of data stay in step?](../blocks/replication.md)
- [Clocks and order](../blocks/time-and-order.md)
- [Safe retries](../decisions/idempotency.md)
- [What do you do when you are overloaded?](../decisions/overload.md)

## Your turn

Take 45 minutes and paper, before opening anything.

1. What would you assume that the brief does not say?
2. Who starts each transfer: the service or the monitoring system?
3. How many series and samples is this? What happens when a release adds a
   label with a user's id in it?
4. What is the smallest set of machines that meets the brief? Work out its
   disk, and one other design's, from the same inputs.
5. What do you keep for 400 days? An instance restarts: what does your total
   show?
6. A number arrives late, or twice. What changes?
7. A monitoring machine dies, then a disk fills. What do you lose?
8. Everything you built stops at once. Who notices, and how?

## A worked answer

One reasonable design, not the only one. Decide each step before opening it.

A few words first. A **sample** is one value of one series at one time. A
**counter** is a number that only goes up, such as requests served, until its
process restarts and it begins again at zero. A **gauge** goes up and down,
such as memory in use.

### Step 1: fix the promises

Decide what may be lost, and what must never fail silently.

<details>
<summary>Assumptions to add before designing</summary>

- **A missing point is acceptable. A missing alert is not.** A graph with a
  hole is a nuisance.
- **Alerts read recent data only.** History is for people.
- **Numbers, not events.** Logs and traces are separate systems.
- **Instances can be listed.** Something, such as your deployment tool, can
  say which ones should exist now.
- **All instances of one service expose the same series,** apart from the
  instance's own name.

</details>

### Step 2: collect

Decide whether services send their numbers or are asked for them.

<details>
<summary>Our answer on pull and push</summary>

**A collector asks.** Every 15 seconds it reads a page from each instance and
stamps the values with the time. This is **pull**. Prometheus, a widely used
metrics tool, prefers it and calls the advantage over push slight.

Prometheus also counts knowing that a target is down as a point for pull: a
read that fails is itself a signal. Our own reason is that a slow collector
reads less often, where pushing services would pile up work against it.

Services send counters as **running totals**, not as "17 since last time".
Then, in the raw data, a missed read costs detail and no count: the next
total still includes it. This is **cumulative** reporting. Its opposite, **delta**, lets the sender
forget, and moves work downstream. Monarch, Google's monitoring system,
usually recommends cumulative series for counts such as disk operations,
though it asks for deltas where it aggregates during collection.

**The nightly jobs** may end between two reads. Each one pushes, to a small
holding service that the collector reads, the time it last succeeded. Alert
when that time is too old, and also when a job you expect has no time at all
(a rule asks whether the series is **absent**), since an empty holding
service looks healthy. Prometheus calls its holding service a
Pushgateway, and warns that a shared one is a single point of failure and
keeps what was pushed until someone deletes it.

</details>

### Step 3: count the series

Estimate the memory, then decide what stops a bad release from using all of
it.

<details>
<summary>The count, our measurement and the limits</summary>

1,000 instances × 1,000 series = **1,000,000 series**. Each is read every 15
seconds: 1,000,000 ÷ 15 = about **67,000 samples a second**.

Cardinality, the number of series, is what fills memory. What we measured,
with one Prometheus 3.5.0 in a container, scraping 1,000 pretend targets of
1,000 counters each:

- about **1.7 GB** of memory for 1 million series, after six minutes, so
  before any compaction (packing recent data into disk blocks) or restart;
- after we renamed every instance, as a full redeploy does, **2 million**
  series were held and memory reached **3.1 GB**.

Six minutes later the old series were still held. So plan memory for at least twice the
live series, and measure your own: real labels are longer than ours, and
queries need memory too.

**One release can multiply the count.** A label holding a user id makes a new
series for every user. Three guards:

- **Keep unbounded values such as user ids out of labels,** as the measuring
  step advises.
- **Cap the series one read may return.** Suppose 1,500 per instance. In stock
  Prometheus, going over fails the whole read: in our test, a cap of 999 on a
  page of 1,000 kept none of them. That instance goes dark, errors and all, so
  alert on failed reads.
- **Watch the number of series held,** and alert well below what memory
  allows. The cap above limits one read, not what builds up as old series are
  replaced by new ones. In our test, a cap of 150 on a page of 100, with new
  label values at every read, rejected nothing while 7,000 series piled up.

Cloudflare patches Prometheus to cap the total and drop only the excess; it
describes that as its own patch.

</details>

### Step 4: choose the smallest design

Count the disk, then decide how many machines and copies. Compare on the same
inputs.

<details>
<summary>Our answer: two collectors and no cluster</summary>

**The disk.** Prometheus documents 1 to 2 bytes a sample on average.

- A day is 67,000 × 86,400 = about 5.8 billion samples, so **6 to 12
  gigabytes (GB)**.
- 15 days is **86 to 173 GB**, before the index.

That fits on one machine. So do the series: Cloudflare reported in 2023 an
average of about 5 million series on each of its Prometheus servers.

**Run two collectors,** on separate machines, each reading every instance,
each evaluating every alert rule. They do not copy from each other. Prometheus
local storage is not replicated, so the second collector is the copy.

**Run an Alertmanager on each machine,** the program that sends on the alerts
Prometheus raises, so that one dead machine does not take both routes with it.
Both machines will raise the same alert and each sends its own copy, so send
them to a **hosted paging service** that turns the two into one page. It must
not live on either machine. The heartbeats of step 8 take the same route.

**For 400 days, each collector forwards summaries** to a history store on that
collector's machine (step 5 sizes them). The history store is a second database
that receives them and keeps them; we do not pick a product here. Prometheus can forward samples this way,
called **remote write**. It sends every sample unless told otherwise, so filter it
(`write_relabel_configs`) to the summaries only.

![Two identical machines. Each, machine A and machine B, has a collector that reads all 1,000 instances every 15 seconds, keeps 15 days of every series, and evaluates the alert rules, and an Alertmanager that sends its alerts on; the collector sends 5-minute per-service summaries to a history store that keeps 400 days. Both send alerts and their own steady heartbeats to one hosted paging service. It pages the person on call once for the two copies of an alert, and passes the heartbeats on to an outside watcher, which pages that person by its own route if one stops.](../assets/metrics-pipeline/whole-design.svg)

*Figure: the parts, from steps 4 to 8. Our own design.*

**The same inputs, other designs.** Sizes are per copy, at 1 to 2 bytes, in gigabytes (GB) or terabytes (TB).

| Design | Disk | Drawback |
|---|---|---|
| Ours | 92–196 GB, before index | Fixed summaries |
| All raw, 400 days | 2.3–4.6 TB | Slow long graphs |
| Distributed store | 2.3–4.6 TB if raw | Many parts |

"Ours" is the 86 to 173 GB of raw data plus 6 to 23 GB of summaries, worked
out in step 5.

**Keeping everything** is the honest rival: no summaries, no second store,
and you can ask any question of last year. It costs larger disks, and one
400-day line for one service, built from 20 instances, reads about 46
million points against about 115,000 from a summary. If nobody can say which
trends they will want, choose it.

**A distributed store** splits the work. In Grafana Mimir's classic setup,
front processes (distributors) pass samples to others (ingesters) that keep
write-ahead logs, files that replay after a crash, and object storage holds
the long term. Its preferred setup now writes through Kafka, a shared log.
This is what you move to when one machine cannot hold the series. Here it
adds parts that can fail, to hold what one machine holds.

No queue sits between services and collectors. The counters keep their own
totals, and the collector writes to its own disk.

</details>

### Step 5: keep a year

Decide what a summary contains, so that restarts and percentiles stay right.

<details>
<summary>Our answer on summaries</summary>

Every 5 minutes, each collector works out per service, adding its instances
together. It does this with **recording rules**: where an alert rule raises an alert, a
recording rule saves its result as a new series, the record.

- for a counter, its **rate** (increase a second), over a window of 5 minutes
  15 seconds (explained below);
- for a gauge, the largest value read from any instance in the last 5 minutes
  (`max_over_time` finds each instance's largest, `max` the largest of those),
  and the average over those 5 minutes of the service's sum:
  `avg_over_time((sum by (service) (g))[5m:15s])`. Here `g` is the gauge. The
  `[5m:15s]` part is a subquery: work out the sum every 15 seconds across 5
  minutes, then average those results;
- for durations, the rate of each histogram range. A histogram counts requests
  by duration, for instance how many took up to 100 ms and how many up to 1
  second, and each such range is a counter;
- once per service, how many instances were read, averaged the same way:
  `avg_over_time((count by (service) (up == 1))[5m:15s])`. Here `up` is 1 for
  an instance whose read succeeded.

The instance label goes, so 1,000,000 series become 50 services × 1,000 =
50,000 rows. If each row were one value: 50,000 × 288 a day × 400 days = 5.76
billion samples, **6 to 12 GB**. Gauge rows need two, so that is a floor.
Two for every row would be 12 to 23 GB, the ceiling we use. Rates are
fractions, which may pack worse than raw counts; even two values at 8 bytes
is 92 GB.

**Take each instance's rate first, then add.** A rate function sees a counter
fall and treats it as a restart. Applied to a sum, one instance's restart
looks like the whole sum restarting. In our test, two instances each served 1
request a second and one restarted. With counters near 100,000 and a 10-minute window,
rate then sum gave about 1.97 a second, sum then rate about 173.

![Two charts of the same two instances. Above, each counter climbs and one falls to zero when it restarts, while the other keeps climbing. Below, their sum drops by half at that moment. A rate function reads the drop as the whole sum restarting from zero and counts all that remains as new requests: 173 a second instead of 2.](../assets/metrics-pipeline/sum-then-rate.svg)

*Figure: illustrative shapes; the two rates are from our test.*

A restart still loses what was counted between the last read and the exit. So
do not bill from these.

**Make the window reach back over the whole gap.** A 5-minute rule with a
1-minute window looks at one minute in five. In our test, 600 requests landed
in an unlooked-at minute and the history showed none.

A rate sees only the rise between reads inside its window. With a window of
exactly 5 minutes, the 15 seconds between one run's last read and the next
run's first read belong to neither. The extra 15 seconds takes in that earlier
read, so each gap between reads is counted once; the same test then showed 600.

One weakness remains. If the read that two windows share fails, neither run
counts the 30 seconds from the read before it to the read after it. In our test
all 600 requests arrived then, and the summaries showed none. And for a counter
that has just started from zero, such as on a new instance, treat the summary
as approximate, not exact: it also leaves out whatever it counted before its
first read.

**Never store a percentile to combine later.** Take one instance with 10,000
requests, nearly all under 100 ms, and one with 10, all between 100 ms and 1
second. The average of their 99th percentiles came to 545 ms. Adding their
range counts first gave 99 ms. Both are estimates from ranges, but the first
lets 10 requests weigh as much as 10,000.

**A gauge needs the whole window too.** A rule that runs every 5 minutes and
reads only the newest value misses a spike in between: in our test, a gauge
went from 1 to 100 for a minute and the record said 1. With `max_over_time` it
said 100.

**For a gauge, add first, then average over time.** (A counter is different:
rate first, then add.) Adding each instance's own average
counts a replaced instance and its replacement in full: in our test one
instance using 10, replaced halfway by another using 10, recorded 20 instead
of 10. An average per instance is then the average sum ÷ the average count,
never an average of averages.

</details>

### Step 6: late and repeated data

Decide what a sample that arrives late, or twice, does to a total.

<details>
<summary>Our answer on time and retries</summary>

**Pull removes most of it.** The collector stamps each read itself, so an
instance's clock does not place samples. A failed read is not retried; the
next total covers it.

**Late data comes from forwarding.** After the history store has been away,
a collector sends old summaries. Each carries the time it was computed for,
so the store must accept old times. The rule ran over what the collector had
at that moment and is not run again.

**Sent twice must mean stored once.** A resent sample has the same series,
time and value. Require the history store to keep one of them, and test that
yours does. A retried **delta** is different: added twice, it counts twice.

**Two collectors are two copies, not two halves.** A dashboard reads one of
them. Adding both doubles every count.

**The job timestamp** is safe to push twice: it says when, not how many more.

If you aggregate pushed data centrally, late points are a harder choice.
Monarch groups them in time buckets with a window for admission and drops
older ones, so that a backlog cannot stop it catching up with the present,
which alerting needs. In a 2023 outage, Datadog restored live data and alerts
first and filled in history afterwards, finishing two days later. Live first
is our default too.

</details>

### Step 7: survive a dead part

Decide what each failure costs, and what you do not repair.

<details>
<summary>Our answer on failure</summary>

| What fails | What you lose |
|---|---|
| One machine | A gap, or its whole copy |
| A history store | Nothing at once |
| A full disk | New samples and alerts there |

**One machine dies.** Dashboards switch to the other. When it returns, it has
a hole. We do not copy data between them to fill it: that is a second system
to get right. If its disk is lost, it starts with no history, so copy the
survivor's history when you replace it. We have not tried that.

**A history store is away.** Remote write reads from the collector's
write-ahead log into queues. If the outage outlasts the log's clean-up, after
about two hours, the older data is never sent. The other machine's history is
then the good copy. The summaries are also still on the collector for 15 days;
copying them over needs a tool we have not built or tested.

The queue for a destination is split into **shards**, each sending in
parallel. If one shard fills because its sends are slow or failing, nothing
more is read from the log into any of them. So one stuck shard holds back all
forwarding to that store, while collection goes on. Allowing more shards costs
the collector more memory.

**A disk fills.** Rules judge stored samples, so that machine's alerts go
blind too. Alert when the disk is, say, 70% full. Something must report that
number for the collector to read; without it the alert has nothing to judge.
Fly.io, a hosting company, reported that in March 2026 full storage
stalled its metrics intake, and that a configuration mistake then accepted
data without passing it on, losing about an hour for good.

**Both die together.** Two identical collectors read the same pages, so a
series explosion reaches both. The second copy protects against a broken
machine, not against bad input. Only the limits of step 3 do that.

**Depend on little.** Give each collector its own disk, a saved copy of the
last list of instances, and a way to page that does not pass through your
services. Roblox reported that in its October 2021 outage its telemetry
depended on the system that was failing. Amazon reported that in December 2021
internal network congestion also removed its operators' live monitoring.

</details>

### Step 8: watch the watcher

Every monitoring machine is off. Decide who finds out.

<details>
<summary>Our answer on silent failure</summary>

**Silence looks like health.** A rule such as "errors above 1%" returns
nothing when there is no data, and an empty result raises no alert. In our test the
rule stayed empty once the series stopped, while a rule asking whether the
series was **absent** did fire.

So have each collector raise a **heartbeat**: an alert that is meant to fire
all the time. It goes where real alerts go, to the paging service, which
passes it on to a small watcher **outside** your system. Set the paging service
to page nobody for the heartbeat itself. The watcher pages, by its own route,
when it stops arriving.

**Set how often it is sent.** Prometheus hands alerts to a separate program,
Alertmanager (one on each machine, step 4), which sends them on. By default it repeats an unchanged alert
only every 4 hours (`repeat_interval`). For the heartbeat, set that and
`group_interval`, how often it checks whether to send (5 minutes by default),
to one minute. Do not count on a beat a minute: in our test one arrived every
two minutes. So let the watcher wait several minutes before it pages. A heartbeat that skips the paging service does not test it. If
yours will not pass every repeat on, send the heartbeats from Alertmanager
straight to the watcher, and test the paging service with a scheduled test
page.

- **Make it depend on real data:** fire only while, say, more than 900
  instances were read successfully. It then tests reading, storing, rules and
  sending together. An always-true rule tests only the last two.
- **One heartbeat for each collector,** each watched. One shared heartbeat
  hides the death of the other, so name them apart or the paging service may
  merge them.
- **Page on reads that keep failing** across a share of a service, not on one,
  and when the number of listed instances drops sharply. An empty list reads
  no failures at all.
- **Ask after each expected service.** Losing one whole service is only 20
  instances of 1,000. A rule per service, asking whether any successful read
  is **absent**, catches it.
- **Keep the outside test** of the user's path from the measuring step. It
  does not care whether your metrics work.

The outside watcher is one more thing that can fail quietly. Fire a test
through it on a schedule.

Alert rules run on the collector against its newest samples, so detection
takes one read, one rule evaluation and however long the rule waits, plus
delivery.

</details>

## Where designs go wrong

<details>
<summary>Mistakes, and incidents in metrics systems</summary>

In the exercise:

- **Sizing by samples and forgetting series.** Disk is cheap here; memory is
  what runs out.
- **Building a cluster for one machine's load.**
- **Summing counters, then taking the rate.**
- **Averaging percentiles.**
- **No answer to "who pages when the pager is broken".**

In these two incidents, the intake failed:

- **Too many series.** GitLab's review of one event reports that 18 of 210
  ingesters in its Mimir store ran out of memory from series held there. The
  store lost its quorum, the majority it needs to answer, and queries and
  alerting stopped.
- **One sender over forecast.** Grafana Labs reported that in March 2021 a new
  tenant, one customer of its shared service, sent more than expected, a
  bug stopped limits applying, and senders replaying their backlog caused
  further waves.

*Defence:* limits that are tested, and senders that back off.

</details>

## Going deeper

### At ten and a hundred times

<details>
<summary>What gives way first</summary>

**Ten times** is 10 million series and 667,000 samples a second. Scaling our
measurement in a straight line gives about 17 GB of memory, and 31 GB across
a redeploy, before queries. Cloudflare's largest server held about 30
million series. So try a bigger machine first, and test it. Disk for 15 days
becomes 0.9 to 1.7 TB.

When one machine is no longer enough, or one team's release should not blind
the others, split by service into several pairs of collectors, each paging
for its own services. Keep each service wholly in one pair, so its sums stay
local.

What breaks is any question across services. A company-wide error rate needs
a layer above that reads each pair's summaries, and that layer needs its own
heartbeat.

**A hundred times** is 100 million series. Hand-placing services on pairs
stops being a plan. This is where a distributed store earns its parts, or a
design like Monarch's: recent data held in memory in independent zones near
where it is produced, with a global query layer, returning partial results
and keeping monitoring going inside a zone when zones are cut off. Cardinality
gets worse with containers and more labels: a 2021 conference slide
illustrates a move from about 150,000 possible series to 150 million.

In a shared store, give each team its own limits.

</details>

### What a senior colleague would push on

<details>
<summary>The objections and our replies</summary>

**"Your two collectors will disagree."** Yes. They read at different moments,
so graphs differ slightly and one may alert first. Accept it, or pay for
a system that replicates samples and needs a majority to work.

**"Buy it."** Often right. Ask the seller the same questions: what a label
explosion does, how late data is treated, and who tells you when it is down.
Keep one heartbeat that leaves through a different company.

**"Why keep 15 days raw?"** Because an incident question is often "which
instance", and summaries have dropped that. The number is from the brief;
a week would about halve the disk and leave memory much as it is.

</details>

## Check yourself

**1. Why add instances together only after taking each one's rate?**

<details>
<summary>Answer</summary>

A rate function treats a fall as a restart from zero. In a sum, one
instance's restart is a partial fall, so the whole remaining total is counted
as new. Per instance, only that instance's small loss remains.

</details>

**2. A team wants a label for each of 2,000 customers on a request counter
with 40 series, on 20 instances. What do you say?**

<details>
<summary>Answer</summary>

Each instance could reach 40 × 2,000 = 80,000 series, 1,600,000 across 20:
more than the whole system today. It also breaks the 1,500 cap, so those
instances would go dark. Offer logs or traces for per-customer questions, or
separate counts for a few named large customers.

</details>

**3. A graph shows errors falling to zero at 03:00, and nobody was paged. The
service was failing. What do you check?**

<details>
<summary>Answer</summary>

Whether there was data at all. Failed reads, a cap exceeded, an empty
instance list or a full disk all leave an error rule with nothing to judge.
Then check why the watcher stayed quiet: the heartbeat may not depend on real
reads, may skip the route real alerts take, or one collector's may cover the
other's.

</details>

## Read or watch next

- Cloudflare,
  [How Cloudflare runs Prometheus at scale](https://blog.cloudflare.com/how-cloudflare-runs-prometheus-at-scale/),
  15 minutes: series, memory and limits.
- Prometheus,
  [Remote write tuning](https://prometheus.io/docs/practices/remote_write/),
  10 minutes: what buffers, and when data is lost.
- Fly.io,
  [a metrics outage](https://fly.io/infra-log/metrics-outage/),
  2 minutes: how a configuration mistake lost data while the alarms stayed
  silent.
- Adams and others,
  [Monarch](https://storage.googleapis.com/gweb-research2023-media/pubtools/6348.pdf),
  30 minutes: freshness before completeness, at a very large scale.

Reading times are our estimates.

## Sources

Read on 26 December 2026 unless said otherwise. We did not watch or listen to
any talk.

| Source | Access | Used for |
|---|---|---|
| Prometheus, [FAQ](https://prometheus.io/docs/introduction/faq/) | partial read: pull versus push | The preference for pull; knowing a target is down |
| Prometheus, [When to use the Pushgateway](https://prometheus.io/docs/practices/pushing/) | partial read: pitfalls | The holding service's risks |
| Prometheus, [Storage](https://prometheus.io/docs/prometheus/latest/storage/) | partial read: local storage, retention, sizing | Bytes a sample; no replication; retention |
| Prometheus, [Alertmanager configuration](https://prometheus.io/docs/alerting/latest/configuration/) | partial read: route settings | Default repeat and group intervals |
| Prometheus, [Metric and label naming](https://prometheus.io/docs/practices/naming/) | partial read: cardinality warning | No unbounded label values |
| Prometheus, [Remote write tuning](https://prometheus.io/docs/practices/remote_write/) | partial read: queues, shards, loss, memory | Forwarding, blocking and loss |
| OpenTelemetry, [Metrics data model](https://opentelemetry.io/docs/specs/otel/metrics/data-model/) | partial read: temporality | Cumulative and delta |
| Adams and others, [Monarch](https://storage.googleapis.com/gweb-research2023-media/pubtools/6348.pdf), PVLDB 2020, Google's copy | partial read: abstract, introduction, collection aggregation, scale | Cumulative series; late data; zones |
| Cloudflare, [Prometheus at scale](https://blog.cloudflare.com/how-cloudflare-runs-prometheus-at-scale/), 2023 | partial read: cardinality, limits, patches | Series per server; limits; failed reads |
| Grafana, [Mimir architecture](https://grafana.com/docs/mimir/latest/get-started/about-grafana-mimir-architecture/) | partial read: component lines, classic and ingest storage setups | Parts of a distributed store |
| Skillington, [SREcon21 slides](https://www.usenix.org/system/files/srecon21_slides_skillington.pdf) | slides read: text layer | The series illustration |
| Datadog, [8 March 2023 outage](https://www.datadoghq.com/blog/2023-03-08-multiregion-infrastructure-connectivity-issue/) | partial read | Live data before history |
| Amazon, [December 2021 event](https://aws.amazon.com/message/12721/) | partial read: monitoring impact | Monitoring lost with the network |
| Grafana Labs, [March 2021 outage](https://grafana.com/blog/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/) | partial read: nearly whole | Tenant, limits, replay |
| GitLab, [Mimir incident review](https://gitlab.com/gitlab-com/gl-infra/production/-/issues/20782) | partial read: summary and notes | Ingester memory and quorum |
| Fly.io, [metrics outage, 19 March 2026](https://fly.io/infra-log/metrics-outage/) | full text read | Full storage; accepted and dropped |
| Roblox, [October 2021 outage](https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021) | partial read: telemetry passages | Telemetry depending on what it watched |

**Our own reasoning, not taken from a source:** the brief and its inputs;
every calculation; our tests and their results; the two-collector design,
an Alertmanager on each machine,
hosted paging service and history stores; the job and service absence rules;
what a summary holds; rate before sum, window length and percentile advice as
applied here; the caps and the series watch; resend and two-copy rules; the
failure table and disk alert level; the heartbeat design; splitting at ten
times; the advice at a hundred times and to buyers; and the check yourself
cases.
