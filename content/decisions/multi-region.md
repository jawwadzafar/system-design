---
title: "When is a second region worth it?"
slug: multi-region
type: decision
stage: strategies
learned:
  - "Decide whether losing a region is worth paying to survive, using downtime and cost sums."
  - "Choose a second-region design and state what data a failover loses."
  - "Write a failover rule that names who decides and stops the old primary first."
summary: "Stay in one region with several zones unless you must survive losing it; then default to a warm standby that a person fails over to, if tens of minutes down is acceptable."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/multi-region/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/multi-region/comprehension-1.md
last_reviewed: 2026-12-26
---

# When is a second region worth it?

## The short answer

**Not to survive a lost zone.** Zones do that. Add a
region when waiting out the loss of yours costs more than the second one, a
rule says where data must live, or distant users need it closer.

If you must survive losing a region, our default is a **warm standby**: a small
working copy elsewhere, receiving data slightly late, which a person switches
to. It suits downtime limits of tens of minutes or more and can lose recent
writes. Losing no confirmed write typically needs three regions, with two
confirming each write, and slower writes.

## Before you read

- [Redundancy](redundancy.md): zones, regions, control and data planes.
- [Replication](../blocks/replication.md): a copy that is not waited for lags.
- [Distributed locks](distributed-locks.md): a lease is a lock that expires.

## In plain words

A firm with one office keeps working when one room floods. If the whole town is
cut off, it needs an office in another town, with keys, files and someone who
has the authority to say "we move today".

A **region** is that town. A second one is a second place to run your system.
Moving the work there is a **failover**.

The distance that protects you also delays every message between the two. So
either each write waits for the far region, or the far copy runs behind and is
missing the newest writes when you need it.

![Users write to the primary database in region A. Region B receives each write later. If region A is lost, the writes still on the way are missing in region B.](../assets/multi-region/lag.svg)

Two questions say what you need. How long may you be down? That is your
**recovery time**. How much recent data may you lose? That is your **recovery
point**. Backups and both targets get a later step of their own.

A second region helps when trouble stays in one region: a fire, a power loss,
a failed regional service. It does not help when the same bad code or setting
reaches both, or when a bad write or delete is copied across. For damaged data
you still need backups.

## When to choose what

### First: whether

Amazon Web Services (AWS) guidance says most availability and continuity goals
can be met in one region. It adds that unless you need recovery within minutes
or a few hours, waiting out a regional disruption may be better. So ask first
whether you must survive losing a region at all. Some who must can still be
down for hours, and backups or a pilot light may serve them.

Three reasons can justify more:

- **Downtime.** Your promise cannot absorb the loss of a region.
- **Rules.** Law or a contract says where data must be kept, or demands
  recovery from a lost region.
- **Distance.** Users far away wait too long. For reads, we would first try a
  [CDN](use-a-cdn.md) (a content delivery network). A region near them holding
  [copies](read-replicas.md) leaves writes travelling to the primary.

A standby answers only the need to survive a lost region. For rules about
place, or distant users who write, give each customer a home region (see Going
deeper). The default and the picture below do not cover that.

### Then: which design

AWS's ladder, cheapest first, is backup and restore, pilot light, warm standby
and active/active. Its guide also describes hot standby, a variant.

| Design | What the second region has | Consider it when |
|---|---|---|
| **Backup and restore** | Backups only | Hours down, and losing writes since the last backup, are acceptable |
| **Pilot light** | Copied data, servers off | You can wait for servers to start |
| **Warm standby** | A small working copy | Our default: tens of minutes or more |
| **Hot standby** | A full copy, no users | Growing during a failure is too risky |
| **Active/active** | A full copy serving users | Conflicting writes are prevented or tolerated |

A pilot light cannot serve until something is switched on. A warm standby can,
at reduced capacity, and must then grow. AWS says most customers find that if they
pay for a full environment, using it makes sense.

With several regions writing the same record, one write can silently replace
another (**last writer wins**). One way out is to give each record a home
region that alone writes it.

Active/active is therefore mostly a data question. Running servers in two places
is the smaller part; deciding which place may change each record is the larger
one.

### Then: may a confirmed write be lost?

**Copy later** (asynchronous). Writes stay fast. Those not yet copied are
stranded in the failed region and must be reconciled.

**Wait for another region** (synchronous). A confirmed write is already
elsewhere. With only two regions, losing either forces a choice: stop writes, or
continue unprotected. So this typically means three regions with two needed, a
[majority](consensus.md).

### The decision in one picture

![First: must you survive losing a region? If no, stay with several zones in one region. If yes: must no confirmed write be lost? If yes, use a majority across three regions. If no: are hours of downtime acceptable? If yes, use backups or a pilot light. If no: is your limit shorter than tens of minutes? If yes, this default does not cover it: you need a full standby or active/active, with automation. If no, use a warm standby that a person fails over to.](../assets/multi-region/decision.svg)

### The default, spelled out

For downtime limits of tens of minutes or more. A shorter limit is outside this
default, since a person-run failover is unlikely to meet it. That needs a full
standby or active/active with automation, which this page does not cover.

1. Keep several zones in the primary region.
2. Run a small copy in region B. One database accepts writes; B's copy follows.
3. Keep backups in B as well.
4. Keep capacity, data and instructions in B, so failover needs nothing in
   region A. Avoid calls between services that cross regions.
5. Before any trouble, set up a way to stop region A from outside it (the lease
   under "How it fails"). Without one, the person deciding cannot be sure A has
   stopped, and you must accept that risk in advance.
6. Write down who decides, then automate the steps they trigger.

Growing B during a failure needs its control plane and spare machines, perhaps
while others are moving there too. The default accepts that risk; a hot standby
is already full size.

## What it costs

- **Money.** AWS guidance says a typical multi-region setup can cost about
  twice a single region.
- **Write delay**, if you wait for another region. AWS says it can raise write
  latency by an order of magnitude, about ten times.
- **Lost or odd data**, if you do not wait. Readers away from the primary can
  see old values. Facebook described sending some such reads back to the
  primary region, trading delay for freshness.
- **Operations.** Each release, secret, limit and alarm now exists twice. Deploy
  one region at a time, and watch each from outside it, including how far the
  copy lags.
- **Rehearsal.** A standby you have not used is a guess. Practising means
  planned time and people who know the steps, and in our view some risk to real
  users.
- **A second move.** After the failed region returns, you have to reconcile data
  and move back.

## Rough numbers

**Downtime.** 99.99% availability allows 0.01% of 365 × 24 × 60 minutes: about
52.6 minutes a year. AWS guidance says noticing, deciding and acting can take at least
15 minutes, and that it is not unusual for recovery from one problem to take 30
to 45 minutes. A 45-minute recovery alone is 45 ÷ 52.6, about 86% of the year's
downtime allowance. Failing over does not skip noticing and deciding: even 15
minutes spent leaves under 38 for everything else, including any second event.
So do not count on a person-run warm standby to keep a 99.99% promise.

**Lost writes.** Suppose 200 confirmed writes a second. With the copy 1 second
behind, a sudden loss leaves 200 missing from B. With it 5 minutes behind,
200 × 300 = 60,000. Lag can grow during the very fault you are escaping.

**Waiting.** Microsoft gives a figure for its Cosmos DB database at its
strongest setting across regions: 99 in 100 writes finish within twice the
round trip between the farthest regions, plus 10 ms. Suppose 70 ms: 150 ms.

**Is it worth it?** For a full second region, suppose one region costs 100,000 a
month and two cost 200,000: 1,200,000 more a year. Suppose an hour down loses
200,000. The second region must avoid 6 hours of outage in an average year,
after subtracting the time failover takes and ignoring the cost of lost writes.
A small warm standby should cost less and so need fewer. We have no trustworthy
figure for how often a region fails, so look at your provider's record.

## How it fails

### Two regions both take writes

Region A stops answering B but still serves its own users. B is promoted, both
accept writes, and each holds data the other lacks: **split brain**.

*Defence:* **fence** the old primary (make it unable to accept writes) before
promoting, which makes B's database accept writes. You may not reach A. One way
is a lease, set up beforehand, that A keeps renewing with two of three
voting places in three regions, one outside A and B. A stops writing when it
cannot renew. To fail over, have two of the three refuse A's renewals, wait one
full lease time, then promote.

A stalled machine can overrun a lease. The
[locks page](distributed-locks.md) has the store refuse an older grant number,
which cannot work across two databases. Have A stop well before the lease ends,
and treat it as strong protection, not proof. The price: a healthy A that
cannot reach two places stops writing, and depends on other regions.

A's scheduled jobs, queue workers and message senders must obey the lease too. Otherwise both regions may charge a card or
send an e-mail.

### Nobody decides, or software decides wrongly

A false failover costs data and time; a slow one costs the outage. AWS says to
automate the action and leave the trigger to people.

*Defence, ours:* name who on call decides without further approval, and by when. Two Form3 engineers gave their test in 2026: is the
provider likely to take much longer to recover than our rehearsed failover,
counting that we must later move back? They did not fail over in AWS's October
2025 outage, and judged afterwards that doing so would have made their
customer's outage longer.

### The failover needs the thing that failed

AWS reported that in December 2021 network congestion hit its control planes
and impaired tooling meant to move its status page to a standby region.

*Defence:* fail over using only the data plane, with everything it needs already
in region B.

### The standby was never real

It has lower quotas (provider limits on what you may run), a missing secret or
certificate, or a dependency found only in A. Cloudflare reported in 2023 that
its disaster recovery site met a **thundering herd**, a rush of waiting
requests, and some mostly newer products had no fully tested recovery.

*Defence:* take region A away on purpose. Add capacity before sending users' requests to B, then move them in steps, since B's caches
start cold.

The order to rehearse, ours:

```mermaid
flowchart TD
    D["A person decides"] --> F["Fence region A"]
    F --> P["Promote B's database"]
    P --> S["Grow region B"]
    S --> M["Move users over"]
```

To move back, keep A's stranded writes to reconcile (compare with B's data and
decide what to keep), then rebuild A's copy from B. When you switch, B stops
writing before A starts.

## Going deeper

**Placement can defeat the label.** Google reported that in April 2023 a water
leak led to a fire in its europe-west9 region. A regional database had two of
its three voting copies in one building, so it lost its majority and the
region's control plane suffered. Ask where copies physically are.

**Global databases offer both bargains.** AWS's DynamoDB global tables by
default copy later and settle clashes by last writer; a strong mode waits for
another region and loses no acknowledged write. In its October 2025 disruption,
customers with global tables could use other regions' copies, with long
replication lag. Aurora, another AWS database, describes a planned switchover
that loses no data. That differs from an unplanned failover, so rehearsing one
does not, in our view, prove the other.

**Active/standby can be a deliberate end state.** Form3 ran its United States
platform with an East Coast primary and, on a different cloud provider, a West
Coast standby restored from backups, because agreement across the continent
could easily have broken its delay targets. Its customers accepted downtime and
some data loss. After the 2025 outage, where restoring data was the bottleneck,
they started on continuous copying.

**Copy work with care.** In that work, still in progress, they planned to copy
records across but not the outbox of pending actions, which could otherwise fire
in the wrong place.

**Rules about place change the shape.** An engineer from Rippling described a
design they were building: each company's data wholly in one region, with
requests routed by company. This answers a rule about place; by itself it does
not say where a company goes when its region is lost. The warning: rarely used
cross-region paths decay.

## Check yourself

<details>
<summary>1. When is a second region worth it?</summary>

When waiting out the loss of your region costs more than running a second, a
rule requires it, or distance does. Zone failures alone are no reason. The warm
standby default is only for surviving a lost region, with tens of minutes or
more allowed and some recent writes lost.

</details>

<details>
<summary>2. You take 50 confirmed writes a second and the standby is 2 minutes behind when region A is lost. What do you tell the business?</summary>

About 50 × 120 = 6,000 confirmed writes are missing in B. It is an estimate,
from the last lag reading before A went quiet. Say so before promoting, keep A
fenced, and plan to reconcile them if A's disks return.

</details>

<details>
<summary>3. After a failover, some orders exist only in A and newer ones only in B. What happened?</summary>

Split brain, or writes still waiting to be copied. If A took writes after B was
promoted, A was not fenced. If the A-only orders all predate promotion, it was
lag.

</details>

## Read or watch next

- **AWS, "Multi-Region fundamentals"** (about 20 minutes). The case for and
  against. [Read](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/fundamental-1.html)
- **AWS, "Disaster recovery options in the cloud"** (about 15 minutes). The
  ladder of designs.
  [Read](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html)
- **McFarlane and Holditch, Form3's talk** (transcript). A real failover
  decision. We read parts and watched none.
  [Watch or read](https://www.infoq.com/presentations/form3-multicloud-architecture/)
- **Google, europe-west9 incident report** (about 10 minutes). Placement and
  majority. [Read](https://status.cloud.google.com/incidents/dS9ps52MUnxQfyDGPfkY)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Figures were not
seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| AWS, [Disaster recovery options](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) | partial read: the patterns up to multi-site | Ladder of designs; full environment in use; manual start and false failovers; data plane only; backups still needed; testing by removing a region |
| AWS, [Multi-Region fundamentals](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/fundamental-1.html), parts 1 to 4 | partial read: the opening of each | When one region is enough; 15 and 30 to 45 minutes; cost; write delay; stranded writes; three regions; cross-region calls; standby gaps; independent deploys and monitoring; automate, people trigger |
| Google Cloud, [Multi-regional deployment](https://docs.cloud.google.com/architecture/deployment-archetypes/multiregional), 2026 | partial read: overview, use cases, cost note | Rules and distant users as reasons |
| Asthana, InfoQ, [Trade-offs in multi-region architectures](https://www.infoq.com/articles/multi-region-latency-cost-tradeoffs/) | partial read: key points and cost | Distant users |
| Microsoft, [Cosmos DB consistency levels](https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels) | partial read: latency and recovery passages | The write delay formula |
| AWS, [DynamoDB global tables](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html) | partial read: consistency modes | Last writer wins; strong mode |
| AWS, [Aurora Global Database](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html) | partial read: replication and switchover | Planned switchover against failover |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), 2013 | partial read: across regions | Stale reads sent to the primary |
| McFarlane and Holditch, [Form3 talk](https://www.infoq.com/presentations/form3-multicloud-architecture/), 2026 | partial read: parts of the transcript | Failover rule; the 2025 decision; US standby; outbox |
| Strachan, [Understanding Architectures for Multi-Region Data Residency](https://www.infoq.com/presentations/architecture-multi-region-storage/), 2023 | partial read: most of the transcript | Home region per company; unused paths; last writer wins |
| AWS, [DynamoDB disruption](https://aws.amazon.com/message/101925/), 2025 | partial read: overview and DynamoDB section | Global tables during the outage |
| AWS, [us-east-1 event](https://aws.amazon.com/message/12721/), 2021 | partial read: network and control plane passages | The 2021 incident |
| Google Cloud, [europe-west9 incident](https://status.cloud.google.com/incidents/dS9ps52MUnxQfyDGPfkY), 2023 | partial read: summary, impact, timeline | The placement incident |
| Cloudflare, [Control plane outage](https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/), 2023 | partial read: failure and recovery sections | The recovery site |

**Our own reasoning, not taken from a source:**

- The office comparison, the three reasons grouped together, the decision
  order and the warm standby default.
- Trying a CDN first for distant readers, and the table's "consider it when"
  column.
- The two-region choice between stopping writes and going on unprotected.
- Active/active being mostly a data question, and the risk to users in a
  rehearsal.
- The downtime bounds on the default, and that a standby does not answer place
  rules or distant writers, which call for a home region per customer.
- Not counting on a person-run warm standby to keep a 99.99% promise.
- The lease as a way to fence, its limits and price, and stopping jobs and
  senders.
- Naming a decider and a deadline, the failover order, moving users in steps
  and moving back.
- The lost-write and break-even sums, the percentage of the yearly allowance,
  the check questions, and the warning about switchover rehearsals.

The research notes for this page are kept in the project repository.
