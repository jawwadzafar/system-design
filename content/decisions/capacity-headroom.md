---
title: "How much headroom do you keep?"
slug: capacity-headroom
type: decision
stage: strategies
learned:
  - "Size a fleet from a forecast peak, a load-tested limit per server and the loss of one zone."
  - "Set an autoscaling minimum from how fast load climbs and how long new servers take."
  - "Check that the fixed limits behind a fleet still fit at its largest size."
summary: "Keep enough to carry your forecast peak within your latency target with one zone gone, and enough spare to last until more capacity can arrive."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/capacity-headroom/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/capacity-headroom/comprehension-1.md
last_reviewed: 2026-12-26
---

# How much headroom do you keep?

## The short answer

**Enough to carry your expected peak with one zone gone, at a load where
responses are still fast enough.** By default, have those servers running.

Scale down in quiet hours only if new servers start serving sooner than your
spare runs out. Set the minimum from how fast load climbs and how long new
servers take.

Anything that takes weeks to enlarge, or cannot grow, you size ahead from a
forecast. A jump faster than any new server needs spare already running, or
you turn work away.

## Before you read

- [One machine](../blocks/one-machine.md): busier means slower.
- [Estimating load](estimate-load.md): peak is not average.
- [Redundancy](redundancy.md): surviving a lost zone.

## In plain words

A shop has four tills staffed and three customers when a bus arrives.
Calling in another cashier takes half an hour. Until then, what helps is the
fourth till, which was already staffed.

**Headroom** is the gap between the work you can carry and the work you are
carrying. The time between needing more capacity and having it is the **lead
time**. It includes noticing, deciding, starting the thing and warming it up.

```mermaid
flowchart TD
    A["Load starts to rise"] --> B["Something notices"]
    B --> C["More is requested"]
    C --> D["It starts and warms"]
    D --> E["It serves requests"]
```

Your headroom has to last from the first box to the last. A new server may
take minutes. A larger database or a higher **quota** (your provider's cap on
what you may run) may take days or weeks.

You also need spare for things that remove capacity, such as a failed
**zone** (a separate site within a region). So headroom answers two
questions: how much can arrive, and how much can vanish, before you can act?

## When to choose what

### First: find the number for one server

A [load test](../blocks/one-machine.md) sends rising traffic and records
response times. Take the highest rate at which one server still meets your
target. That is its **limit** here, lower than the rate at which it breaks.

Then size in four steps. The inputs are made up.

1. **Forecast the peak.** Today's busiest is 8,000 requests a second. You
   expect 9,000 before you could enlarge anything slow.
2. **Divide by the limit.** One server manages 750, so the peak needs
   9,000 ÷ 750 = 12 servers.
3. **Survive a zone.** With three zones, two must carry all 12. That is 6 per
   zone, so 18 in total.
4. **Check what is behind them**, at the largest number of servers you allow.

At the peak each of 18 servers takes 500 a second, two thirds of its limit.
[Redundancy](redundancy.md) explains the zone step. For 2 spare single
servers instead, the label is **N + 2**.

These 18 hold if you keep all of them running. If a rule with a target picks
the number, [the rule's slack](#the-autoscaler-sits-above-your-limit) means
you need more.

### Then: can it arrive in time?

**Autoscaling** adds and removes servers by rule. It suits growth that is
slower than its lead time.

Suppose a new server takes 6 minutes to serve, and in the morning load climbs
by 300 requests a second each minute. In one lead time it rises by 1,800. You
need that much spare at the moment the rule asks for more.

Say the rule aims at 500 requests a second per server. It may not ask until
each takes 550, because the Kubernetes autoscaler, for one, ignores differences
within 10% by default. That leaves 200 spare on each server, and 1,800 ÷ 200
is 9 servers. Set the **minimum** at 9.

At night, at 3,000, the rule alone would run 6. They manage 4,500, which the
climb passes at minute 5, before anything new arrives. Nine manage 6,750, which
the load only just reaches as the new servers start. A percentage of spare is
small in requests when load is small.

![Chart of load climbing from 3,000 requests a second by 300 a minute. Six servers manage 4,500 and are passed at minute 5; the servers they ask for at minute 1 arrive at minute 7. Nine servers manage 6,750; the servers they ask for at minute 6.5 arrive at minute 12.5, just as the load reaches that line.](../assets/capacity-headroom/climb.svg)

*Illustrative, derived from the inputs above, with each rule asking at 550 per
server.*

A minimum of 9 covers the climb, not a zone lost during it: 6 would be left,
no better than the rule alone at night. If you cannot accept that, run all 18 all day, so that nothing new has to start
when a zone fails. Amazon calls running the spare in advance **static stability**.

| What changes | Lead time | What to do |
|---|---|---|
| Gradual daily rise | Minutes | Autoscale above a minimum |
| Sudden jump, lost zone | No time to wait | Have it running, or shed |
| Database size, quota | Can be weeks | Provision from a forecast |

To shed is to [refuse work](overload.md). For the slow row, forecast
further ahead than the lead time, as Google's book *Site Reliability
Engineering* advises. We would also repeat the forecast on a schedule. A slow
item such as a standby database may also need to survive a lost zone.

### Or shorten the lead time

- Cut what a new server does before it can serve.
- In Kubernetes, which runs programs across machines, keep low-priority
  placeholders that hold room and are evicted when real work needs it.
- On AWS, a **warm pool** holds servers prepared in advance. AWS advises it
  where startup is very slow, since it adds cost.

### Then: what does not scale with you

Say each server holds 20 database connections and the database accepts 500.
Your 18 servers use 360. But you let autoscaling go to 30, and that is 600.

When a zone fails at the peak, the survivors are far over the rule's target,
so it starts 6 replacements. The 6 unreachable servers may not drop out of the
count: AWS warns that resources you cannot reach may still be running and count
against a quota. So 18 plus 6 makes 24, and you should allow at least 24
servers. Setting the maximum at exactly 24 gives
480 connections.

That leaves 20. A release that starts new servers before stopping old ones
needs more, and so do the database's other clients. Count both in the same sum.

Do the same for the database's throughput, caches, addresses, quotas and other
companies' rate limits.

### The decision in one picture

![For each kind of capacity, ask in order. Can it be added in minutes? If no, provision it ahead from a forecast. If yes, must it absorb a jump or a lost zone with nothing new starting? If it must, have the spare running, or shed. Otherwise autoscale, with a minimum set from the climb. In every case check the fixed limits behind it.](../assets/capacity-headroom/decision.svg)

## What it costs

- **Idle servers.** Here 6 of 18 are beyond what the forecast peak needs. At
  night far more are idle if you keep all 18.
- **Or a gamble.** Scaling down saves money and relies on the system that
  creates servers working when you need it. A zone failure may disturb it,
  and the other zones may lack free machines.
- **Load tests.** The limit changes as your code and traffic change, so you
  must measure it again.
- **Forecasting.** Someone has to own it and revisit it.
- **Limits that move together.** When the peak or the pool size changes, the
  maximum, the quota and the connection count all have to be worked out again.
- **A price on speed.** A stricter response target lowers the limit per
  server. At 600 instead of 750, the same 9,000 needs 15 servers, or 24 across
  three zones.

More zones shrink the spare: across four, 12 needed servers become 16, not
18.

## Rough numbers

**Waiting rises steeply.** In the simplest one-server model, the
[earlier formula](../blocks/one-machine.md) makes mean response time, compared with a request that never waits, 2 times as
long at 50% busy, 5 times at 80% and 10 times at 90%. Real servers with
several cores wait less, so measure yours.

**We have no trustworthy general percentage** for how busy is safe. Google
engineers describe a target set for each resource, such as processor, memory
and storage.

**Autoscaler delays**, defaults read in December 2026:

- Kubernetes waits out 5 minutes of lower readings before scaling down.
- Google Compute Engine assumes a new machine takes 60 seconds to
  initialise, and holds back scaling in over a 10 minute window.

**Storage.** As read in December 2026, Amazon's managed database service
(RDS), if you turn storage autoscaling on, grows a disk when free space has
been at or below 10% for five minutes. It stops at a maximum you set, allows at
most four storage changes in 24 hours, and waits for the last one to finish
optimising. A fast load can outrun that.

## How it fails

### Slowness often comes before errors

As a server nears its limit, the slowest requests slow sharply, often before
errors appear. The engineer Marc
Brooker calls high-percentile latency (how long the slowest few
requests take) a poor measure of efficiency but an early warning of overload.

*Defence:* alert on it, and on the share of the limit in use.

### The autoscaler sits above your limit

The Kubernetes autoscaler ignores differences within 10% of its target by
default. A target of 500 can settle near 550. Lose a zone and each survivor
takes 825, over the limit of 750.

*Defence:* subtract the tolerance. Here, aim near 450. Plan on 21 servers
at the peak across three zones, and 7 replacements make 28: 560 connections, over
500. Shrink the pools (15 each gives 420) and load test again.

### The autoscaler reads the wrong thing

The rule reads an average across servers. Google's *SRE Workbook* warns that
unhealthy servers can count in that average, so the rule may not act. A bug or a stuck dependency can instead scale a service
up without limit.

*Defence:* a minimum, a maximum, enough quota and a switch that stops it.

### Recovery needs more than any normal day

Datadog, a monitoring company, described an outage in March 2023 that
headroom did not cause. While recovering, it first hit a limit of 15,500
machines in a network peering group (a set of linked networks). Later, some
clusters ran short of network addresses. Some workloads had tried to scale past
twice their usual number of copies.

*Defence:* list the hard limits and check them at recovery size, not at
everyday size.

### New servers are not yet full servers

Google's book describes services that lean on a cache: restarted cold, they
carry far less. It also warns that spare processor time borrowed from
neighbours on a machine can vanish.

*Defence:* load test with a cold cache, and count only capacity you have
reserved.

### The spare is taken by something else

Grafana Labs, another monitoring company, described a 2019 outage. It rolled
out priority levels, which decide what gets pushed out when room is short. The
aim was to avoid keeping a large space empty for upgrades.

"Medium" was the default. The programs already receiving production data had
not yet been marked high, so they had no priority. Then a new cluster of the
same software was added where room was short. It set no priority, got the
default, outranked the old programs and pushed them out. So the room that
production needed went to a newcomer. The outage lasted about 26 minutes, and
adding machines ended most of it.

*Defence:* know what would be evicted to make your spare, and test it.

## Going deeper

For readers with more experience.

**N + 2 and zones are different spares.** Google's example has a peak of
19,000 requests a second and clusters that each break at 5,000: four to carry
it, about six with N + 2. That covers one planned and one unplanned loss. A
release that takes servers out at peak needs its own spare, on top of the zone
step. Size on your limit, not on the breaking rate that example uses.

**Advance or on demand.** Amazon's writing on static stability wants spare
running before a failure. Autoscaling guidance from Google and AWS leans on
adding servers as load moves, while still keeping a buffer. We read these as
answering different events: a failure is immediate, ordinary growth is not.

**Two thirds assumes even spreading.** One busy zone or one
[hot key](hot-keys.md) reaches its limit while the average looks fine.

**Lend the headroom.** Google's 2015 paper on Borg, its system for running
work across clusters, describes keeping deliberate spare for growth, spikes
and failures, and lending unused reservations to batch jobs that can be
killed. In a median cell (a group of machines managed together), about 20% of
the work ran on such reclaimed resources, and separating the two kinds of work
would have needed 20% to 30% more machines. That is one very large company.
Do not expect the same from a small fleet.

**Forecasts miss.** Praval Panwar of Microsoft, in 2026 conference slides,
advises keeping reserve above the forecast, meeting targets with a zone or
region gone, and deciding in advance what to shed.

**Revisit the plan.** Evan Smith of Hosted Graphite, in 2018 conference
slides, says the buffer must cover the lead time, and suggests reviewing a
capacity plan every one to three months at first.

## Check yourself

<details>
<summary>1. In a sentence or two, how much headroom?</summary>

Enough to meet the latency target at the forecast peak with a zone gone, and
to cover whatever load rises before more capacity can serve.

</details>

<details>
<summary>2. Peak 10,000 a second, 500 per server, three zones, 15 connections each, database limit 500. How many servers, and what breaks?</summary>

20 carry the peak, so 10 per zone and 30 in total: 450 connections. Replacing
a lost zone means 40 servers and 600 connections, which does not fit. Use
smaller pools (12 gives 480), and load test that a server still meets its
limit.

</details>

<details>
<summary>3. Each morning responses slow for a few minutes, then recover. Average use never looks high for long. Why?</summary>

At night the fleet shrinks, so its spare in requests is small. The climb
passes it before new servers can serve. Raise the minimum, or shorten the lead
time.

</details>

## Read or watch next

- **Brooker, "Latency Sneaks Up On You"** (about 5 minutes). Why the last
  stretch of utilisation hurts.
  [Read](https://brooker.co.za/blog/2021/08/05/utilization.html)
- **Furr, "Static stability using Availability Zones"** (about 15
  minutes). Why spare runs in advance.
  [Read](https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones)
- **Google, *SRE Workbook*, "Managing Load"**, autoscaling section (about 10
  minutes). Fencing an autoscaler.
  [Read](https://sre.google/workbook/managing-load/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Figures were not
seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | partial read: capacity, cold cache, load testing, slack processor time | The 19,000 example; cold cache; borrowed processor time |
| Same book, [Introduction](https://sre.google/sre-book/introduction/) | partial read: forecasting and provisioning | Forecast beyond the lead time |
| Same book, [Service best practices](https://sre.google/sre-book/service-best-practices/) | partial read: capacity planning, overload | N + 2 as one planned and one unplanned loss; load testing |
| Google, *SRE Workbook*, [Managing Load](https://sre.google/workbook/managing-load/) | partial read: autoscaling | Unhealthy servers, runaway scaling, limits and stop switch; buffer while new servers start |
| Torres and Colish, [SRE Best Practices for Capacity Management](https://sre.google/static/pdf/login_winter20_10_torres.pdf), 2020 | partial read: principles, start of provisioning | A target per resource |
| Furr, [Static stability using Availability Zones](https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones), 2019 | partial read: control plane and spare capacity | Spare running in advance; creating servers during a failure |
| AWS Well-Architected, [Static stability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html) | partial read: guidance | Free machines in other zones; more zones, less spare |
| AWS Well-Architected, [Quota gap](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_manage_service_limits_suff_buffer_limits.html) | partial read: guidance | Resources you cannot reach may still be running and count against quotas |
| Kubernetes, [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/) | partial read: algorithm, readiness, stabilisation | Tolerance and scale-down window |
| Kubernetes, [Overprovision node capacity](https://kubernetes.io/docs/tasks/administer-cluster/node-overprovisioning/) | partial read: placeholder pods | Placeholders |
| Google Cloud, [Autoscaler overview](https://docs.cloud.google.com/compute/docs/autoscaler) | partial read: initialisation and stabilisation | The 60 second and 10 minute defaults |
| AWS, [Target tracking policies](https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html) | partial read: target, warm-up, scale in | Autoscaling keeps a buffer |
| AWS, [Warm pools](https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html) | partial read: introduction, warning | Warm pools |
| AWS, [RDS storage autoscaling](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html) | partial read: triggers and increments | The disk rule |
| Verma and others, [Borg](https://research.google.com/pubs/archive/43438.pdf), 2015 | partial read: abstract, utilisation, reclamation | Lending headroom |
| Brooker, [Latency Sneaks Up On You](https://brooker.co.za/blog/2021/08/05/utilization.html), 2021 | full text read; graph not seen | Early warning; real systems differ from the simple queue |
| Panwar, [Infinity Is Not a Strategy](https://www.usenix.org/system/files/srecon26amer_slides_panwar.pdf), SREcon26 | partial read: passages of the slides | Reserve and shedding advice |
| Smith, [Capacity Planning in Four Parts](https://www.usenix.org/sites/default/files/conference/protected-files/srecon18emea_slides_smith.pdf), SREcon18 Europe | slides read | Buffer covers the lead time; how often to revisit |
| Datadog, [2023-03-08 incident: platform-level recovery](https://www.datadoghq.com/blog/engineering/2023-03-08-deep-dive-into-platform-level-recovery/) | partial read: capacity limits and timeline | The Datadog limits |
| Grafana Labs, [Outage using Kubernetes pod priorities](https://grafana.com/blog/how-a-production-outage-was-caused-using-kubernetes-pod-priorities/), 2019 | full text read | The Grafana outage |

**Our own reasoning, not taken from a source:**

- The shop comparison, the verdict and default, and the four sizing steps as an
  order.
- That a larger database or a higher quota may take days or weeks, and
  repeating the forecast on a schedule.
- All made-up inputs and the sums on them: server counts, the climb, the
  minimum of 9, the connection limits and the chart.
- Setting a minimum from the climb, and that a percentage target gives little
  spare at low load. Applying Kubernetes's tolerance to the minimum.
- Counting releases and other clients against the connection limit, and zone
  loss for slow items.
- Subtracting the autoscaler's tolerance before planning for a lost zone.
- Shortening lead time by trimming startup work, and applying the fixed-limit
  check to caches, addresses and other companies' rate limits.
- The table of what to do for each lead time.
- Reading the advance and on-demand advice as answering different events.
- The cautions on releases at peak, uneven load and small fleets.
- The defences under "How it fails", other than fencing the autoscaler.
