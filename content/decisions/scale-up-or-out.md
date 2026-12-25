---
title: "Bigger machine or more machines?"
slug: scale-up-or-out
type: decision
stage: decisions
learned:
  - "Say which parts of a system to scale out and which to scale up first."
  - "Check that the thing that is full is hardware before paying for more of it."
  - "Work out how much more work extra machines do when part of the work cannot be divided."
summary: "Run the parts that keep no data on several identical machines, keep the database on one machine that you make bigger as it fills, and start splitting the data before the machine sizes run out."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/scale-up-or-out/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/scale-up-or-out/comprehension-1.md
last_reviewed: 2026-12-25
---

# Bigger machine or more machines?

## The short answer

**A bigger machine first for the part that holds your data. More machines for
the parts that hold none.**

Replacing a machine with a bigger one is **scaling up**. Your code does not
change, but sizes run out. Spreading the work over more machines is
**scaling out**. It has no fixed top, but the work must divide.

So run application code on several identical machines. Move the database to
a machine twice as big each time it fills. When it fills and none is on offer,
start dividing its data. Before either, check that hardware is what is full.

## Before you read

- [What can one machine do?](../blocks/one-machine.md) A machine has a limit,
  set by the resource that fills first.
- [How is traffic spread across machines?](../blocks/load-balancing.md) A
  load balancer shares requests among a pool of machines.
- [Should you add read replicas?](read-replicas.md) Replicas add room for
  reads only.

## In plain words

A courier's van is full every morning. The firm can buy a bigger van. The
driver and the route stay the same. But there is a biggest van on sale. Or
the firm can buy more vans. Then someone has to divide the parcels between them, and no driver may
need a parcel that is on another van.

A system has the same two moves when one part of it runs out of **capacity**:
the most work it can do while still meeting the response time you promised.
A **part** means the machines that do one job, such as the application
servers or the database.

- **Scaling up**, also called vertical scaling: give the same work one
  machine with more processor cores, more memory or faster disks.
- **Scaling out**, also called horizontal scaling: run more machines of the
  same kind and divide the work among them.

![On the left, scaling up: one machine is replaced by one bigger machine that does all the work. On the right, scaling out: a load balancer divides the work among three machines of the same size. Scaling up changes no code but has a top size. Scaling out has no fixed top but the work must divide.](../assets/scale-up-or-out/up-or-out.svg)

One thing decides how hard scaling out is: **state**, meaning data that a
later request will need and that only one machine has. An application server
can usually be made **stateless**: it keeps nothing between requests, so any
machine in the pool can serve any request. A database is all state. Dividing
it means deciding which machine holds which rows, which you met as
[partitioning](../blocks/partitioning.md).

## When to choose what

### First: check that hardware is what is full

A bigger machine helps only if it has more of the resource that is full.
More machines help only if the work divides. When requests queue for one
shared thing, such as a lock or a single thread, neither helps. That
waiting is **contention**.

So look before you buy. Find which part is full, then which of processor,
memory, disk or network fills first on it, by the method from
[What can one machine do?](../blocks/one-machine.md). If none is full and
requests still wait, fix the shared thing. This check is ours.

### Then: is the part a store of data?

| What is full | Move | Why |
|---|---|---|
| Application servers that keep nothing between requests | Scale out | Any machine can serve any request |
| Application servers that keep sessions in memory | Move those to a shared store, then scale out | Then any machine can serve any request |
| The database, or another store of data | Scale up first | No code changes. Dividing data is the hard part |
| Nothing: requests queue for one shared thing | Neither | Fix the shared thing |

The Twelve-Factor App, a set of rules for web applications by Adam Wiggins,
asks for processes that keep no state, with anything lasting held in a
database or similar store. It rules out a user's session kept in one
process's memory, and suggests a store whose entries expire. James
Hamilton, in a 2007 paper on running large internet services, says adding
machines is simple if any machine of a kind can replace another. He ranks the database among the hardest parts of such a
service to scale.

Two accounts show the shape. A Stack Overflow engineer listed the
question-and-answer site's 2016 hardware: eleven web servers, two for
staging, and database clusters each with one primary taking nearly all the
load. Let's Encrypt, which issues free certificates for websites, wrote in
2021 that it keeps one primary database and had moved it to a larger server.
It says hardware progress has let it avoid splitting that database "so far".

### Scale the database up until the sizes run out

Each time the database fills, look for a machine you can pay for with twice
as much of the resource that is full: twice the cores if the processor is
full, twice the memory if memory is.

- **There is one.** Move to it.
- **There is none.** Start the split that day; a later step shows how. If a larger size is left, move to the largest, only to carry the load.

This rule is ours; no source we read gives one. Why twice: every resize
costs a stop or a switch of servers, so each should buy a long stretch of
growth.

Read replicas, from [the step before this one](read-replicas.md), are a
separate move: they take reads that can be slightly old, at any machine
size. The rule covers what a replica cannot take: every write, and reads
that must be current.

We have one account of how long a split takes. Slack's, whose story is
under "How it fails", began in 2017 and carried 99% of query load in
December 2020: about three years, by our subtraction. Its data was already divided by customer,
so that was a second, finer split.

### The decision in one picture

![Three questions in order. Is a hardware resource full: processor, memory, disk or network? If no, neither move helps: fix the shared thing. Is that part a database, or another store of data? If no, scale out: sessions go to a shared store first, then add machines. Is a machine with twice as much of the resource that is full on offer, at a price you can pay? If yes, scale up: move to that machine. If no, start the split now: divide the data, and use the largest size only to buy time.](../assets/scale-up-or-out/three-questions.svg)

## What it costs

**Money, when you rent.** A rented machine is called an **instance**, and a
**family** is one line of instance sizes on the same hardware. Within the two
Amazon Web Services (AWS) families we checked, price is proportional to size
except at the very top.

Scaling up also costs:

- **A stop to change size.** AWS's documentation says an instance must be
  stopped before its type is changed, and to plan for downtime. Let's
  Encrypt went another way: it ran the new server as a replica, then made it
  the primary.
- **A top size**, and limits near it. On 25 December 2026 the largest
  instance in AWS's memory-optimised tables had 2,064 vCPUs and 49,152 GiB
  of memory. A **vCPU** is the provider's unit of processor: here, one of a
  core's two threads. Google Cloud says machines in its two largest lines
  cannot be moved to other hardware while running. In our reading, host maintenance restarts them.
- **One machine is still one failure.** Hamilton says a single
  system, however well built, struggles to reach the highest availability.

Scaling out costs:

- **Code that keeps nothing.** Anything held in one machine's memory must
  move to a shared store.
- **Overheads one machine does not pay.** A 2015 paper by Frank McSherry and
  colleagues lists some: turning data into bytes to send it, and the
  network itself.
- **More to run.** A load balancer, releases to many machines, and any work
  the machines do to keep each other informed.

## Rough numbers

**Renting is proportional, until the top.** AWS's price list of 24 December
2026, US East (N. Virginia), Linux, hourly with no commitment: in one
general-purpose family, 2 vCPUs cost 0.1008 US dollars an hour and 192 cost
9.6768. 9.6768 ÷ 0.1008 = 96 = 192 ÷ 2. At the top of one memory-heavy
family, 384 vCPUs cost 48.7444 dollars and 192 cost 21.0077:
48.7444 ÷ (2 × 21.0077) = 1.16, so 16% more per unit. So below the top,
price does not pick a move; our conclusion.

**More machines give less than proportional gain.** Suppose a tenth of the
work cannot be divided. Amdahl's law, as Neil Gunther states it, gives the
gain on n machines as n ÷ (1 + 0.1 × (n − 1)). With 50, 0.1 × 49 = 4.9:
50 ÷ (1 + 4.9) = 8.5 times one machine. It never passes 1 ÷ 0.1 = 10.

Gunther's own law, met in "What can one machine do?", adds a cost for
keeping each pair of machines in step. Take 0.004 a pair: add
0.004 × n × (n − 1) to the divisor. The gain peaks at 15 machines, where
0.1 × 14 = 1.4 and 0.004 × 15 × 14 = 0.84:
15 ÷ (1 + 1.4 + 0.84) = 4.6 times. With 50,
0.004 × 50 × 49 = 9.8: 50 ÷ (1 + 4.9 + 9.8) = 3.2 times, less.

![A line chart of how many times the work of one machine a group of machines does, drawn from two formulas with our own illustrative values. With a tenth of the work undividable, 50 machines do 8.5 times the work and the curve stays below a dashed line at 10 times. With a small added cost for each pair of machines, the curve peaks at 4.6 times with 15 machines and falls to 3.2 times with 50.](../assets/scale-up-or-out/gain-from-more-machines.svg)

*Derived from the two formulas. Our illustrative values, not measured.*

**For the decision.** Gunther's table puts read-only queries in its ideal class and updates to database records under both costs. For stateless
application servers, the undividable share is what they all call, such as
the database; our reading.

## How it fails

### The bigger machine is no faster

Roblox, the online game platform, described this after a 73-hour outage in
October 2021. Writes to a cluster its services used to find each other
slowed from a usual median under 300 ms to about 2 seconds. Suspecting the
servers were overloaded, the team moved that cluster to 128-core machines,
double the cores, with faster drives. Write latency did not improve. One of
two causes was contention: a new feature concentrated work on one shared
channel inside the software, and writes blocked behind it. The report says
contention got worse on the larger machines. A return to 64 cores did not
help.

*Defence:* find what is full before you pay for more of it.

### Adding machines pushes all of them over a limit

AWS described this after a failure of Kinesis, its service for streams of
data, on 25 November 2020. Each front-end server kept threads for every
other server in the fleet. After a small addition of
servers, every server needed more threads than its configured limit allowed,
and servers could no longer build the map they route requests by. The fix
needed a restart of thousands of servers, at a few hundred an hour. Errors
ran from 5:15 AM to 10:23 PM Pacific time. AWS said it would first
move to larger servers, so that the fleet needs fewer of them.

By our arithmetic, at one thread per peer, n servers hold n × (n − 1) in
all.

*Defence:* know each per-machine cost that grows with the fleet, put an
alarm on it, and test a fleet size before you need it.

### The biggest machine is not big enough

Slack, the workplace chat service, kept each customer's data on one database
server. As larger customers joined, one such customer's server was already the biggest machine on offer, and it
still kept running out. In our reading, more servers could not help, because
one customer's work was not divided between them. Slack's answer was a
finer split, begun in 2017.

*Defence:* start the split the first time the database fills with no
machine twice as big on offer.

## Going deeper

For readers with more experience.

**Scaling out can follow demand.** An AWS Auto Scaling group has a minimum,
a maximum and a desired number of machines, and rules move the desired
number with demand. The autoscaler in Kubernetes, software that runs
programs across a group of machines, checks every 15 seconds by default.
Scaling up cannot follow demand this way where a resize needs a stop; that
is our inference.

**The machinery can misread the signal.** Slack described 4 January 2021. A
network fault left its web servers' threads waiting, so processor use fell,
and the autoscaler removed machines. When thread use rose, it asked for
1,200 servers in 14 minutes. The service that sets up new machines was
itself slowed, and many never became ready. Low
processor use is not always spare capacity; that reading is ours.

**A good scaling curve is not speed.** McSherry, Isard and Murray's 2015
paper compares one thread with published figures for cluster systems.
Twenty rounds of one graph computation, over 1.47 billion edges, took 300
seconds on one laptop thread. Four cluster systems, on 128 cores each, had
reported 249 to 857 seconds. The conditions matter: graph work only, data
that fits in one machine, cluster times not rerun, and comparisons the
authors call "neither perfect nor always fair". Their point: a system
can scale well because it carries overhead that divides well.

**Neither move escapes Gunther's law.** His examples cover processors in one
machine and machines in a cluster. In our reading, Roblox met it
inside a machine and Kinesis between machines.

## Check yourself

<details>
<summary>1. In one sentence, which move suits which part of a system?</summary>

Scale out the parts that keep no data. Move the database to a machine twice
as big each time it fills, and start dividing its data the first time it
fills with none on offer. First check that hardware is what is full.

</details>

<details>
<summary>2. Your tuned database runs on 40 vCPUs and its processor is full at peak. The largest size you can rent has 120. What do you do?</summary>

The processor is full, so look for twice the vCPUs: 2 × 40 = 80 is on
offer. Move to 80. When 80 fills, 2 × 80 = 160 is more than 120: start the
split that day, and move to 120 to carry the load meanwhile.

</details>

<details>
<summary>3. You go from 10 to 20 application servers and complete only a tenth more requests. They are a third busy. The database processor is full. What went wrong?</summary>

The database was the part that was full, so the new application servers had
nothing to add. Find which part is full first. Then move the database to a
machine with twice the processor, or start the split if none is on offer.

</details>

## Read or watch next

- **McSherry, Isard and Murray, "Scalability! But at what COST?"** (six pages). Why a scaling curve is not a performance result.
  [Read](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf)
- **Let's Encrypt, "The Next Gen Database Servers Powering Let's Encrypt"**
  (about 1,200 words). One big database, and what the upgrade bought.
  [Read](https://letsencrypt.org/2021/01/21/next-gen-database-servers)
- **AWS, "Summary of the Amazon Kinesis Event"** (about 3,000 words). Adding
  machines triggers a failure.
  [Read](https://aws.amazon.com/message/11201/)
- **Slack, "Slack's Outage on January 4th 2021"** (nine minutes, by its
  own label). Automatic scaling failing in both directions.
  [Read](https://slack.engineering/slacks-outage-on-january-4th-2021/)

Lengths are our estimates unless stated. We read the last two in part.

## Sources

What each source was used for, and how much of it we read. Charts, graphs
and screenshots in these sources were not seen; only their text is used. No talk was watched; none is relied on.

| Source | Access | Used for |
|---|---|---|
| Adam Wiggins, The Twelve-Factor App, [Processes](https://12factor.net/processes) and [Concurrency](https://12factor.net/concurrency), undated | full text read | Stateless processes; lasting data in a store; no session in one process's memory; session data in a store with expiry |
| James Hamilton, [On Designing and Deploying Internet-Scale Services](https://www.usenix.org/legacy/event/lisa07/tech/full_papers/hamilton/hamilton.pdf), LISA 2007 | partial read: the overall application design tenets, "Avoid single points of failure" and "Partition the service" | Interchangeable machines make scaling out easy; database scaling among the hardest problems; one system alone and high availability |
| Nick Craver, [Stack Overflow: The Architecture, 2016 Edition](https://nickcraver.com/blog/2016/02/17/stack-overflow-the-architecture-2016-edition/), 2016 | partial read: from the top through the first half of the database section | Eleven web servers, two for staging; one primary per database cluster |
| Josh Aas and James Renken, [The Next Gen Database Servers Powering Let's Encrypt](https://letsencrypt.org/2021/01/21/next-gen-database-servers), 2021 | full text read; graphs not seen | One primary database moved to a larger server; "so far"; the new server brought up as a replica and promoted |
| Amazon Web Services, [EC2 bulk price list, US East (N. Virginia)](https://pricing.us-east-1.amazonaws.com/offers/v1.0/aws/AmazonEC2/current/us-east-1/index.csv), published 2026-12-24 | partial read: on-demand Linux rows, shared tenancy, for six instance families | The four prices in "Rough numbers" |
| Amazon Web Services, [EC2 instance types: memory optimized](https://docs.aws.amazon.com/ec2/latest/instancetypes/mo.html), fetched 2026-12-25 | partial read: the performance table rows for six families | The 2,064 vCPU, 49,152 GiB instance; two threads per core |
| Amazon Web Services, [Amazon EC2 instance type changes](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-resize.html) and [Change the instance type](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/change-instance-type-of-ebs-backed-instance.html), fetched 2026-12-25 | partial read: the parent page in full; the considerations and first steps of the second | A stop to change size; plan for downtime |
| Google Cloud, [Memory-optimized machine family](https://cloud.google.com/compute/docs/memory-optimized-machines), fetched 2026-12-25 | partial read: the X5 and X4 series overviews, limitations and tables | No live migration on the two largest series |
| McSherry, Isard and Murray, [Scalability! But at what COST?](https://www.usenix.org/system/files/conference/hotos15/hotos15-paper-mcsherry.pdf), HotOS 2015 | full text read; scaling curves not seen | Overheads of a cluster; the 300 second and 249 to 857 second figures and their conditions; scaling well by carrying overhead |
| Neil Gunther, [A General Theory of Computational Scalability Based on Rational Functions](https://arxiv.org/pdf/0808.1431), arXiv, 2008 | partial read: abstract, sections 1 and 2, the start of section 5 | Amdahl's law as stated there; the universal scalability law; both formulas behind our chart; its table of which work is ideal and which pays both costs; that it covers processors in one machine and machines in a cluster |
| Amazon Web Services, [What is Amazon EC2 Auto Scaling?](https://docs.aws.amazon.com/autoscaling/ec2/userguide/what-is-amazon-ec2-auto-scaling.html), fetched 2026-12-25 | partial read: the opening definition, the worked example and the feature list | Minimum, maximum and desired size |
| Kubernetes documentation, [Horizontal Pod Autoscaling](https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/), fetched 2026-12-25 | partial read: the opening definition, how the autoscaler works, stabilisation and tolerance | The 15 second loop |
| Roblox, [Roblox Return to Service 10/28-10/31 2021](https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021), 2022 | partial read: the summary, the hardware replacement, the move to 128 cores, "Research Into Contention" and the cause | The Roblox incident |
| Amazon Web Services, [Summary of the Amazon Kinesis Event in the Northern Virginia (US-EAST-1) Region](https://aws.amazon.com/message/11201/), 2020 | partial read: the failure, its cause and remedies, and the dependent services | The Kinesis incident |
| Slack, [Scaling Datastores at Slack with Vitess](https://slack.engineering/scaling-datastores-at-slack-with-vitess/), 2020 | partial read: the introduction, "The beginning", the challenges of the original design and "What to do?" | Data divided by customer; one customer outgrowing the largest machine; 2017 and the 99% figure |
| Slack, [Slack's Outage on January 4th 2021](https://slack.engineering/slacks-outage-on-january-4th-2021/), 2021 | partial read: from the top through the cause and the first paragraph on monitoring | The autoscaler removing machines, then asking for 1,200 |
| Kavya Joshi, [Applied Performance Theory](https://www.infoq.com/presentations/little-usl-scalability-performance/), QCon talk, 2018 | abstract only | Nothing on the page rests on it |

**Our own reasoning, not taken from a source:**

- The verdict: scale out the parts that keep no data, scale the database up
  first. Hamilton and the Twelve-Factor App supply the reasons; Stack
  Overflow and Let's Encrypt show the shape. No source states it as a rule.
- The first check, that hardware is what is full, and the table's last row.
  Roblox's account is one case of it.
- The table's second row as a step. The Twelve-Factor App says where session
  data belongs; putting that move before scaling out is ours.
- The whole doubling rule: twice as much of the resource that is full, the
  reason for twice, starting the split the first time no such machine is on
  offer, and using a larger size only to carry the load meanwhile.
- That read replicas sit outside that rule. What a replica can and cannot
  take is from the read replicas page.
- The courier and its vans, the three questions and all three self-check
  scenarios.
- All arithmetic: the price ratios from AWS's listed prices; both scaling
  curves, from Gunther's formulas with our values of a tenth and 0.4% a
  pair; the thread count for Kinesis; about three years for Slack's split,
  as 2020 − 2017.
- The chart's values and its range of 1 to 50 machines. The formulas are Gunther's. His Figure 1 also draws both curves and the first one's limit; we had not seen it when we drew ours.
- That below the top sizes rented price does not choose between the moves.
- That host maintenance restarts a machine that cannot be moved.
- That a resize needing a stop cannot follow demand, and that low processor
  use is not always spare capacity.
- That more servers could not help Slack while one customer's work stayed on
  one server.
- That the undividable share for application servers is what they all call.
- That the Roblox and Kinesis incidents are the two costs in Gunther's law.
  Neither report mentions the law.

The AWS price list is a file of about 300 MB; the researcher kept only the
rows named above. Prices differ by region and by commitment, and we have none for other providers. The research
notes for this page are kept in the project repository.
