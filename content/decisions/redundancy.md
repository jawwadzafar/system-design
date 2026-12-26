---
title: "How many copies, and where?"
slug: redundancy
type: decision
stage: strategies
learned:
  - "Find the single points of failure and choose which failures to survive."
  - "Size a fleet and a set of replicas so they survive the loss of one zone."
  - "Work out combined availability and say why shared causes make the figure optimistic."
summary: "Keep enough copies to lose one whole failure domain and still carry peak load, place them where they do not fail together, and have the spare capacity running before you need it."
minutes: 11
status: published
fact_check: pass          # round 1, 2026-12-26, reviews/redundancy/fact-check-1.md
comprehension: pass       # round 1, 2026-12-26, reviews/redundancy/comprehension-1.md
last_reviewed: 2026-12-26
---

# How many copies, and where?

## The short answer

**Enough to lose one place and still carry your peak load.** By default, run
several zones (separate sites in one region) with the spare servers already
running, and keep a current copy of your data in a second zone. If your data
store decides by majority vote, use three zones.

Copies that fail for the same reason count for less. If
you can be down for hours and can lose what was written since the last backup,
one zone may do, with tested backups kept outside it. To survive losing a
region, add a second.

## Before you read

- [Availability targets](choose-slos.md): how much downtime you promise.
- [Replication](../blocks/replication.md): copies of data, and lag.
- [Load balancing](../blocks/load-balancing.md): traffic goes to healthy
  servers.

## In plain words

A spare key on the same ring as the first is no use when you lose the ring.
You have two keys and one thing that can go wrong.

A part whose failure stops the whole service is a **single point of failure**.
You remove it by adding **redundancy**: more of that part than you need, so
another can do its work.

The second copy helps only if it does not fail at the same moment. A group of
things that can fail on its own is a **failure domain**. A virtual machine is a
small one. A **zone** is a bigger one: a site, or group of sites, with its own
power, cooling and network. A **region** is a geographic area holding several
zones.

![Two copies in one zone are both lost when the zone fails. With one copy in each of two zones, one is still serving.](../assets/redundancy/zones.svg)

Copies in one rack can lose the same switch. Copies everywhere still run the
same software. So there are two questions, and the second matters more: how
many copies, and what do they share?

## When to choose what

### First: how long may you be down?

Start from your availability target. Over 30 days, 99.9% allows 43.2 minutes
of downtime and 99.99% allows 4.3 minutes.

Then follow one request from the user to the data and back. At each part ask:
if this stops, what stops with it? Count the load balancer, the database, the
queue, the service that checks logins and anything only one person can
restart.

One zone may do if you can be down for hours and can lose what was written
since the last backup. Keep tested backups outside that zone, and outside the
region if you must recover from losing it.

### Then: which failure must you survive?

| Copies spread over | Survives | Does not survive |
|---|---|---|
| Machines in one zone | One machine | The zone |
| Zones in one region | One zone | The region |
| Regions | One region | Faults they share |

Google Cloud's guide, reviewed in 2026, gives design targets of 99.9% for one
zone, 99.99% for several zones and 99.999% for several regions. They are
targets for its infrastructure, not promises about your application. A design
spread over regions costs more, moves more traffic and stores more data, and is
a later step on this path.

### Then: how many servers

Call the number of servers your peak needs N. Running one more is **N + 1**,
two more is **N + 2**. Google's book *Site Reliability Engineering* works its
capacity example at N + 2. Those extras cover single servers; a lost zone
is sized separately, below. Count N at a load you are content to run at during
an outage, and add spares on top if a deploy or a second fault must also be
survived.

If a zone can fail, the unit you can lose is a zone, and a spare server inside
it is no spare. To survive one of z equal zones, the other z − 1 must carry the
peak. So you run z ÷ (z − 1) times N.

Suppose N is 12 servers:

| Zones | Servers per zone | Total |
|---|---|---|
| 2 | 12 | 24 (200%) |
| 3 | 6 | 18 (150%) |
| 4 | 4 | 16 (133%) |

This works for **stateless** servers, which keep nothing that another server
would need. Divide N by the number of zones minus one, round up, and run that
many in every zone.

### Have the spare running already

You could instead start new servers after a zone fails. That depends on the
system that creates servers (the **control plane**) just when it may be
impaired. Mike Furr of Amazon calls the alternative **static stability**: keep enough running that
surviving a failure changes nothing. The part serving requests (the **data
plane**) carries on with what it already has.

The same goes for the standby, the surviving database copies, caches and connection limits: each must be big enough for the full load with a
zone gone. For a connection limit, that means the surviving servers can still
open all the connections the peak needs.

### Data is a different problem

A new copy of a database is useless until it has the data.

**One writer with a standby.** Keep the standby in another zone and switch to
it when the primary fails. Whether it can lose recent writes depends on how you
[replicate](../blocks/replication.md). If the primary waits for the standby,
losing the standby's zone stalls writes unless you have a second standby or you let the primary stop waiting, and then the standby's copy is no
longer current. If the system switches to the standby by itself, it must first
make sure the old primary can no longer take writes.

**Majority vote** (a [quorum](consensus.md)). 2f + 1 copies survive f
failures. Placement decides whether that includes a zone:

| Copies, by zone | Lose the fullest zone | Result |
|---|---|---|
| 2 + 1 | 1 of 3 left | Stops |
| 1 + 1 + 1 | 2 of 3 left | Works |
| 2 + 2 + 1 | 3 of 5 left | Works |

With only two zones, there is always one whose loss leaves no majority. Use
three. With three copies, a planned restart plus one failure also stops
you, which is why Google's book advises five where that matters.

### The decision in one picture

![If hours of downtime and losing writes since the last backup are acceptable, use one zone with tested backups kept elsewhere. If you must survive losing a region, use several zones plus a second region. Otherwise use several zones, with spare stateless capacity running and data copied to a standby or a majority across zones.](../assets/redundancy/decision.svg)

## What it costs

- **Idle capacity.** Three zones mean paying for 50% more servers than the
  peak needs, and in normal running each server carries only about
  two thirds of the load you counted N at.
- **Slower writes.** A write that waits for a copy in another zone waits for
  the trip there and back. We did not research prices for traffic between
  zones; check yours.
- **Data in more places.** A copy in another zone can lag behind, and you must
  decide what happens to writes it has not received.
- **More machinery.** Something must detect failure, move traffic and manage
  the spare capacity, and that machinery can fail too.
- **Testing.** A failover you have never run is a guess. Slack described
  practising by taking traffic away from a zone, a little more each week.
- **Steeply rising price.** Google's book warns that one more step of
  reliability may cost 100 times the previous one, and users may not notice it
  beyond the faults of their own network.

## Rough numbers

**Parts you need in a row multiply.** A service and two dependencies it cannot
work without, each 99.99% available: 0.9999 × 0.9999 × 0.9999 is about 99.97%.

**Spare copies multiply their downtime.** Two copies at 99.9% are both down
0.001 × 0.001 of the time, giving 99.9999%. That assumes they fail
independently and switching is instant and perfect. Treat it as a ceiling.

**A shared part caps the result.** Put both behind one part that is 99.95%
available and the whole is just under 99.95%: about 21.6 minutes down in 30
days.

**A shared cause does the same.** Suppose each copy is down 0.1% of the time,
and a tenth of that comes from a cause that takes both. Then both are down
0.01% from the shared cause, plus 0.09% × 0.09% by coincidence: about 4.4
minutes, not under 3 seconds.

![Bars of downtime in 30 days: one copy 43.2 minutes; two copies with a tenth of failures shared, 4.4 minutes; two fully independent copies, under 3 seconds.](../assets/redundancy/shared-cause.svg)

*Illustrative, derived from the inputs above.*

**Switching takes time.** At 99.99%, one failover lasting 5 minutes spends
more than the 4.3 minutes allowed in 30 days.

In a Google Cloud example combining its service agreements, one zone comes to
99.78% without even counting the database, which has no agreement there; two zones, database included, to 99.91%. Adding any database
figure to the first could only lower it. It is one example stack: about 95 and 39
minutes in 30 days, with your own code's faults not included. The 99.99% for several zones
above is a design target; 99.91% combines what is agreed for each part of a
stack. Those two zones are still far from a 99.99% target's 4.3 minutes, so do not read "several
zones" as meeting it.

## How it fails

### The copies share more than you thought

Marc Brooker makes the point in a talk: a second copy helps only
against threats that do not hit both. Software and configuration are shared by
design. Amazon reported that in February 2017 a mistyped command removed too
much capacity from its S3 storage service. Cloudflare reported that in November
2025 a bad configuration file reached all its machines.

*Defence:* release changes to one zone at a time, and limit what one command
can remove.

### One dependency lives in one place

Cloudflare reported that in November 2023 one of three data centres lost power.
Its main cluster mostly worked, but some services in it depended on data
systems that ran only in the failed building. Losing that whole building had
never been tested.

*Defence:* take a whole zone away on purpose and see what breaks.

### A zone is half broken

Slack reported that on 30 June 2021 a faulty network link in one zone left
parts of its system disagreeing about which servers were up, and users saw
errors despite several zones. The zone was
neither fully up nor down. This is **gray failure**: your health checks see
health while users see failure.

*Defence:* be able to **drain** a zone (stop sending it traffic) by hand, in
steps, without needing anything inside that zone. Slack built this.

### Recovery eats the spare capacity

Amazon reported that in April 2011 a network change gone wrong in one zone left
many storage volumes seeking new copies at once. They used up the free space,
and long waits let the trouble spread to the region's control plane.

*Defence:* keep spare room for re-copying, and slow retries down.

### Failover moves more than you meant

GitHub reported that in October 2018 a 43-second network break led automated
tooling to move database primaries to the other side of the United States.
Each side then held writes the other lacked, and the application could not
cope with the added delay. Service was degraded for over 24 hours.

*Defence:* decide what may fail over by itself. Test that the whole system
works afterwards, not only the database.

## Going deeper

**Failures come in bunches.** A 2010 study of Google's storage found that about
37% of node failures happened in groups of two or more, each failing within
two minutes of the last, with the large groups tracking racks. In its model of three copies, the average time
until data became unavailable was about 200 times shorter with these bursts
included than with independent failures. Rack-aware placement typically helped
about threefold against smaller bursts, for the larger encodings (ways of storing data that spread it over
more copies or pieces).

**Returns shrink.** A 2006 study by Nath and others replayed real failure
records and found that extra copies or fragments (pieces
from which data can be rebuilt) often bought less and less,
and that a design
that won on paper could lose in practice.

**More redundancy can hurt.** A 2017 paper on gray failure, by Huang and
others, notes that where one request touches many switches, adding switches
raises the chance that it meets a half-broken one.

**Calls that cross zones spread the damage.** Amazon's article gives this case,
under simplifying assumptions: with three zones and one impaired, a request that picks a zone at random at
each of N services avoids it with chance (2/3) to the power N. For three
services that is about 30%. Keeping calls inside the zone they entered holds it
at two thirds.

**Split by customer too.** One bad customer can follow your traffic to every
copy. Amazon's **shuffle sharding** gives each customer a few servers chosen
from the fleet. With 8 servers and 2 each there are 28 possible pairs, so the
chance another customer has exactly the same pair is 1 in 28, against 1 in 4
with four fixed pairs. Clients must retry on the other server. This works
alongside rate limiting, the previous step on this path.

## Check yourself

<details>
<summary>1. In a sentence or two, how many copies and where?</summary>

Enough that losing one failure domain, usually a zone, leaves capacity for the
peak, already running. Data needs a current copy in another zone, or a
majority spread over three.

</details>

<details>
<summary>2. Your peak needs 10 servers and you use three zones. How many do you run to survive losing one?</summary>

Two zones must carry 10, so 5 per zone and 15 in total. Losing one zone leaves
10, with no room for a further failure.

</details>

<details>
<summary>3. Five database copies sit 3 in zone A and 2 in zone B. Zone A loses power and writes stop. Why, and what do you change?</summary>

Two of five is not a majority. Spread them 2, 2 and 1 across three zones, so
that losing any zone leaves at least three.

</details>

## Read or watch next

- **Furr, "Static stability using Availability Zones"** (about 15
  minutes). Spare capacity across zones.
  [Read](https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones)
- **Brooker, "Greenwater, Washington: an Availability Story"** (about 20
  minutes). Failing together. We read the transcript and did not watch it.
  [Watch or read](https://www.infoq.com/presentations/availability-defining-designing-people/)
- **Huang and others, "Gray Failure"** (6 pages). Why spares can sit unused.
  [Read](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf)
- **Slack, "Migration to a Cellular Architecture"** (a short read). Draining a
  zone. [Read](https://slack.engineering/slacks-migration-to-a-cellular-architecture/)

Reading times are our estimates, except the talk's length.

## Sources

What each source was used for, and how much of it we read. Figures were not
seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Furr, [Static stability using Availability Zones](https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones), Amazon Builders' Library, 2019 | full text read | Static stability, 50% spare over three zones, standby in another zone, zone-by-zone releases, cross-zone calls |
| AWS, [Fault Isolation Boundaries: static stability](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html) | partial read: that section | Control plane and data plane |
| AWS, [Availability with redundancy](https://docs.aws.amazon.com/whitepapers/latest/availability-and-beyond-improving-resilience/availability-with-redundancy.html) | partial read: that section | Redundant parts multiply; the unit of failure decides the spare; cost of machinery |
| AWS Well-Architected, [Availability](https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html) | partial read: that section | Dependencies in a row, the 99.97% example, the 99.9999% example |
| Google Cloud, [Design reliable infrastructure](https://docs.cloud.google.com/architecture/infra-reliability-guide/design), 2026 | partial read: single-zone and multi-zone sections | Single points of failure; 99.78% and 99.91% example; design targets |
| Google Cloud, [Building blocks](https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks) | partial read: failure domains and targets | Failure domain; design targets |
| Microsoft, [Availability zones](https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview) | partial read: zone passages | What zones separate |
| Google, [Managing Critical State](https://sre.google/sre-book/managing-critical-state/) | partial read: replica count and placement | 2f + 1; five replicas |
| Google, [Addressing Cascading Failures](https://sre.google/sre-book/addressing-cascading-failures/) | partial read: capacity planning | N + 2 |
| Google, [Embracing Risk](https://sre.google/sre-book/embracing-risk/) | partial read: cost passages | Cost of further reliability |
| Ford and others, [Availability in Globally Distributed Storage Systems](https://research.google.com/pubs/archive/36737.pdf), 2010 | partial read: failures, placement and model results | Bursts, racks, the model comparison |
| Nath and others, [Subtleties in Tolerating Correlated Failures](https://www.usenix.org/legacy/events/nsdi06/tech/full_papers/nath/nath.pdf), 2006 | partial read: introduction and diminishing returns | Shrinking returns |
| Huang and others, [Gray Failure](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf), 2017 | partial read: sections 1 to 3 | Gray failure; more redundancy can hurt |
| MacCarthaigh, [Workload isolation using shuffle-sharding](https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding), 2019 | partial read | Shuffle sharding |
| Brooker, [Greenwater, Washington: an Availability Story](https://www.infoq.com/presentations/availability-defining-designing-people/), 2021 | transcript read | Copies help only against uncorrelated threats |
| Bethea, [Slack's Migration to a Cellular Architecture](https://slack.engineering/slacks-migration-to-a-cellular-architecture/), 2023 | full text read | The 2021 incident and drains |
| Bethea, [Slack's cellular architecture talk](https://www.infoq.com/presentations/slack-cellular-architecture/), 2024 | partial read: parts of the transcript | Weekly practice drains |
| Prince, [Cloudflare control plane outage](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/), 2023 | full text read | The 2023 incident |
| Cloudflare, [Outage on 18 November 2025](https://blog.cloudflare.com/18-november-2025-outage/) | partial read: opening and impact | The configuration file |
| AWS, [S3 disruption](https://aws.amazon.com/message/41926/), 2017 | full text read | The mistyped command |
| AWS, [EC2 and EBS disruption](https://aws.amazon.com/message/65648/), 2011 | partial read: first day | The volume copying incident |
| GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | partial read: the end not read | The 2018 incident |

**Our own reasoning, not taken from a source:**

- The key ring comparison, the order of the decision and the request walk.
- The default, and when one zone with backups is enough.
- Where backups go, how to count N, the other parts that must carry the load,
  and the standby cautions (the same as on the replication page).
- All server counts, the zone placement table and the check questions. The
  rules they apply are from the sources above.
- The shared part and shared cause examples, the chart and the failover
  example.
- Minutes of downtime worked from percentages, and "about 200 times" from the
  study's model figures.
- The added wait on writes, and most of the defences other than draining.

The research notes for this page are kept in the project repository.
