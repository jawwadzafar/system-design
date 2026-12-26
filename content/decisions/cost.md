---
title: "What is it costing, and what would cut it?"
slug: cost
type: decision
stage: strategies
learned:
  - "Work out a cost per unit of work, and say what it includes and hides."
  - "Rank cost cuts by saving, engineering time, and what each one could break."
  - "Test whether a commitment would pay for itself before you sign it."
summary: "Trace the bill to owners and a unit cost, stop the unused, make large cuts that repay their work, ask what each cut protected, and commit to discounts last."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/cost/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/cost/comprehension-1.md
last_reviewed: 2026-12-26
---

# What is it costing, and what would cut it?

## The short answer

**Trace the bill before you cut it.** Give each cost an owner, and track the
cost of one useful thing, such as an order.

By default, cut in this order: stop what nobody needs, then fix the large items
where the saving repays the work, and only then promise your provider steady
spending in return for a discount.

Before each cut, ask what it protected. If the answer is surviving a failure,
getting data back or a duty to keep records, whoever answers for that risk
decides. A cut that takes more work than it saves can wait.

## Before you read

- [Estimate the load](estimate-load.md): rough arithmetic is enough to choose.
- [What should have a spare?](redundancy.md): some idle capacity is there for
  failures.

## In plain words

A household with a large electricity bill does not start by buying a cheaper
heater. It finds out what is drawing power, switches off what nobody is using,
and only then looks for a better tariff.

A cloud bill is the same kind of thing. You rent machines, storage and network
from a provider, and pay for what you use or reserve. The bill lists what you
rented. It does not by itself say which feature or team needed it.

So first **attribute** it: record which team or service each cost belongs to,
for example with **tags**, labels you attach to rented resources. Then divide
by the work done. Cost for one order, request or active user is the **unit
cost**.

```mermaid
flowchart TD
    A["The whole bill"] --> B["Split by owner"]
    B --> C["Divide by work done"]
    C --> D["Cut, then measure again"]
```

A total on its own misleads. Suppose last month cost 30,000 US dollars for
5 million orders, which is 0.6 cents an order. This month cost 40,000 for
8 million, which is 0.5 cents. The bill rose by a third while each order got
a sixth cheaper.

You can spend less in four ways: ask for less work, hold less equipment to do
it, need less equipment for each piece of work, or pay a lower price for it.

## When to choose what

### First: see it

Tag what you can. Give each large cost a named owner. Turn on an alert for
unusual spending, which providers offer (AWS calls one Cost Anomaly
Detection). Sort the costs by size and start with the large ones.

For the unit cost, write down what goes in. Include shared costs, such as
logging, and **commitments** (a promise of steady spending in return for a
discount), spread over the months they cover. Pick a
unit that drives the load. Then keep the definition fixed, or the trend means
nothing.

Read it on a schedule, soon after the spending happens. The engineers who build
a feature should see what it costs, because their design choices affect much
of what can be changed.

### Then: choose the cut

A **zone**, in the table, is a separate site within a provider's **region** (a
geographic area).

| Cut | Fits when | What it can break |
|---|---|---|
| Stop or delete the unused | Nobody needs it now | Something with a forgotten user |
| Keep data for less time | Old data is never read, and nothing obliges you to keep it | Investigations and recovery |
| Colder storage class | Large data, rarely read | Cheap, quick reads |
| Send fewer bytes, or nearer | Network is a large item | Spread across zones |
| Spot machines | Work can be interrupted | Work that cannot restart |
| Commit to spending | Use is steady | Freedom to change your mind |

**Unused things.** AWS gives the example of development and test machines
needed 40 of the 168 hours in a week: stopping them the rest of the time can
save about 75% of their running cost. A spare or a backup may sit idle and
still be needed. Stop or detach first, and delete only after a waiting period,
because a forgotten user shows up late.

**Stored data.** Set a **retention** period, how long data is kept before
deletion. A **storage class** is a price plan for stored data. Colder classes
charge less to hold it, and add conditions: a minimum time billed and a fee to
read it back. See [where large files go](blob-storage.md).

**Spot machines.** AWS sells its own unused capacity cheaply as **Spot Instances**. It
can take them back with a two-minute notice.

**Commitments.** You promise to spend a set amount an hour for one or three
years, and get a discount. Commit after removing waste, or you sign up to pay
for the waste. As a cautious start, commit to the level you expect to use
nearly all the time, not to the peak. If you already have a commitment,
a cut saves money only on usage above it. Below that you pay the committed
amount anyway until the term ends.

**Network.** Look for copies of data travelling between zones; the sums are
below. Also look for traffic taking a paid route when a free or cheaper one
exists. [Going deeper](#going-deeper) has an example with gateways.

### Last: weigh the work

An engineer's week costs money too. Estimate the monthly saving, the time to
build the change, and the time to look after it. Take large savings that need
little work first. A change that repays itself only after the system will have
been replaced is a loss.

### The decision in one picture

![Five steps in order. 1: trace the bill to owners and a cost per unit of work. 2: pick a cut, first what nobody needs, then large items whose saving repays the work. 3: ask what the spend protected: surviving a failure, getting data back or a duty to keep records. If it protected one of these, the owner of that risk decides, and the item is cut only if they agree. 4: cut and measure. 5: commit only to the steady use that remains.](../assets/cost/decision.svg)

## What it costs

- **The looking.** Tags drift, shared costs need a rule for splitting, and
  someone has to read the report. Late data is hard to act on.
- **Engineering time** that would have built something else.
- **Less slack.** Fewer spare machines, zones or copies means less cover when
  something fails. [How much spare to hold](capacity-headroom.md) is an earlier
  decision.
- **Less history.** Deleted logs and backups cannot be read in next month's
  investigation. Check your
  [recovery targets](backup-and-recovery.md) before shortening anything.
- **Less flexibility.** A commitment can outlive the design it was bought for,
  and you go on paying until its term ends.
- **More moving parts.** Stop schedules, storage rules and interruption
  handling are all code that can be wrong, and someone has to own them.
- **Slower work.** A cold copy, a smaller machine or a compressed file may
  save money and add waiting. Measure what users feel before and after, as in
  [choosing targets](choose-slos.md).

## Rough numbers

AWS pages, read December 2026. Prices vary by region and time.

**Crossing zones.** For virtual machines and several other services, AWS states
0.01 US dollars a gigabyte (GB) in each direction between zones: 0.01 to leave
one and 0.01 to enter the other. So 100,000 GB a month costs 2,000 dollars.
AWS says its managed database (RDS) does not charge for copying to its standby
in another zone.

**Commitments.** AWS advertises up to 66% off on its flexible plan, which covers
more kinds of use, and up to 72% on its narrower one. In a simple model, you pay
for the whole term, used or not, at (1 − discount) of the **on-demand**
(pay-as-you-go) price. So committing wins only if you would otherwise pay on
demand for more than (1 − discount) of the term: at 30% off, over 70%.

**Repaying the work.** Say a fix removes all 2,000 dollars above, takes 6
engineer-weeks at 4,000 dollars each, and needs 500 a month of upkeep. It costs
24,000, saves 1,500 a month, and repays in 16 months.

**Stored data grows.** Write 100 GB of logs a day, delete nothing, and with
30-day months you hold 36,000 GB after one year and 72,000 after two. Adding up
each month-end total, the second year's storage bill is about 2.8 times the
first, with no more traffic. Keep 90 days and you level off at 9,000 GB.

![Line chart, illustrative. Logs written at 100 GB a day with nothing deleted grow in a straight line to 72,000 GB after 24 months. With 90-day retention they stop at 9,000 GB after three months.](../assets/cost/storage-growth.svg)

*Illustrative: 100 GB a day, 30-day months.*

## How it fails

### A cost jumps and the invoice tells you

Troy Hunt, who runs a free service that lets people check for leaked passwords,
published his account in 2022. A download file grew past the 15 GB limit that
his [CDN](use-a-cdn.md), a network of caches near users, would store. Every
download then came from cloud storage, and he paid for each byte sent out to
the internet (**egress**), at 0.1205 Australian dollars a GB. The extra was
over 11,000 Australian dollars in about a month. He found it on the invoice.

*Spot it:* a daily view of spend by item. *Defence:* check large files against
the cache's size limit, and set alerts on spend and egress. Hunt also changed
his cache rules and removed the download links.

### The cheaper class costs more

In AWS's storage class for rarely read data (Standard-IA), an object is billed
as at least 128 KB (kilobytes) and at least 30 days. A 10 KB file is billed as
12.8 times its size, and one deleted after a day still pays for 30. Reading it
back has a fee. The class that moves data for you (Intelligent-Tiering) leaves
objects under 128 KB where they are.

*Spot it:* check object sizes, ages and read rates before moving. *Defence:*
move only large, old data, or pack small files together.

### The saving removes the cover

Moving everything into one zone ends the cross-zone charge, and one zone
failure then stops everything. Spot machines can all be taken back at once.
An old backup deleted to save storage may be the only clean one.

*Spot it:* for each cut, name the failure the spend covered. *Defence:* have
whoever answers for that failure agree, and keep enough ordinary machines for
the work that cannot wait.

### The saving comes back

A clean-up is done once, and the habits that made the waste remain. A Pinterest
programme manager described checking monthly for regressions such as rising data
transfer.

*Defence:* a named owner who reads a chart of the unit cost and of the largest
items in total. With growth, unit cost can fall while waste rises.

### Committed to the wrong thing

You commit, then move to a different kind of machine or service that the plan
does not cover, and pay for both.

*Defence:* check what the plan covers against your plans for its whole term,
and buy in smaller pieces.

## Going deeper

**Format is a cost lever.** HubSpot wrote in 2023 about its log storage. It
rewrote raw text logs (JSON) into a compact column-by-column format (ORC). Its
job for this was keeping up with only about 30% of files. A catch-up run turned
34.7 petabytes (PB, a million GB) into 1.47 PB, about 24 times smaller, in just
over 8 days with 140 copies of the converter. It also cut raw file retention from
730 to 460 days, matching converted files, and counted that saving separately.

**Trading one resource for another.** Dropbox reports that over 90% of file
retrievals are for data uploaded in the last year. For rarely read data, it stopped
keeping a full set in each region. It splits the data into pieces, plus spare
pieces for rebuilding, spread across regions. That uses less disk and more
long-distance network on each read.

**Bytes across zones.** Amplitude, a company that sells product analytics,
reported that traffic between zones had become its largest AWS expense. It set out
to cut the size and volume of what it sent. Check gateways too: AWS charges per
GB processed by its NAT gateway, which gives private machines a route out. A
gateway endpoint, a private route to S3 (AWS's object storage), has no data
transfer charge within a region, and its traffic can skip the NAT gateway and
that fee.

**Sharing machines.** A 2015 Google paper on its cluster manager, Borg, found
that running different kinds of work on the same machines needs fewer of them.

**Average is not marginal.** Unit cost spreads fixed costs over the work, so it
falls as you grow without anyone doing anything, and halving traffic will not
halve the bill. To price a new feature, ask what one more unit adds.

**Leaving the cloud.** Two investors at a16z, a venture capital firm, reported
in 2021 that experts they spoke to put the cost of running your own equipment,
at large scale, at a third to a half of the cost of doing the same work in the
cloud. It is an estimate from expert interviews, not a measurement, and we found
no neutral one. We would compare it with your own figures, including the staff
to run it.

## Check yourself

<details>
<summary>1. What do you do before cutting anything?</summary>

Trace the bill to owners, and work out the cost of one unit of useful work with
a fixed definition. Then, before each cut, ask what it protected. If it is
surviving a failure, getting data back or a duty to keep records, whoever
answers for that risk decides.

</details>

<details>
<summary>2. A team wants a three-year commitment at a 40% discount for machines needed only half the hours and switched off the rest. Should they?</summary>

No. In the simple model they would have to pay on demand for more than 60%
(1 − 0.4) of the term. After stopping what is unused, commit only to what runs
nearly all the time, which may be nothing here.

</details>

<details>
<summary>3. After moving millions of tiny files to a cold class, the storage bill rose. Why?</summary>

Each object is billed at a minimum size, so tiny files are charged for far more
than they hold. Minimum durations and read fees add to it.

</details>

## Read or watch next

- **FinOps Foundation, "FinOps Principles"** (2 minutes). Shared words for
  engineers and finance.
  [Read](https://www.finops.org/framework/principles/)
- **AWS, "Overview of Data Transfer Costs"** (about 10 minutes). Where network
  charges arise.
  [Read](https://aws.amazon.com/blogs/architecture/overview-of-data-transfer-costs-for-common-architectures/)
- **Hunt, "How I Got Pwned by My Cloud Costs"** (about 10 minutes). A bill
  traced to its cause.
  [Read](https://www.troyhunt.com/how-i-got-pwned-by-my-cloud-costs/)
- **HubSpot, "Saving Millions on Logging"** (two parts, about 20 minutes). Find,
  test and measure a saving.
  [Part 1](https://hubspot.engineering/blog/savings-logging-part1/),
  [part 2](https://hubspot.engineering/blog/savings-logging-part2/)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Figures and charts
were not seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| AWS Well-Architected, [cost design principles](https://docs.aws.amazon.com/wellarchitected/latest/cost-optimization-pillar/design-principles.html) | partial read: first principles | Output against cost; the 40 of 168 hours example |
| FinOps Foundation, [FinOps Principles](https://www.finops.org/framework/principles/) | full text read | Unit economics; engineers own cost; timely data |
| Google, *Site Reliability Engineering*, [Introduction](https://sre.google/sre-book/introduction/) | partial read: efficiency and provisioning | Demand, capacity and efficiency |
| AWS, [Spot Instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/using-spot-instances.html) and [interruptions](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/spot-interruptions.html) | partial read: definition, fit, notice | Spot capacity and its notice |
| AWS, [Savings Plans](https://docs.aws.amazon.com/savingsplans/latest/userguide/what-is-savings-plans.html) and [compute pricing](https://aws.amazon.com/savingsplans/compute-pricing/) | partial read: terms and stated maximums | Commitment terms and discounts |
| AWS, [S3 storage classes](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-class-intro.html) | partial read: sizes, durations, fees | Minimum size and duration; retrieval fees |
| AWS, [EC2 on-demand pricing](https://aws.amazon.com/ec2/pricing/on-demand/) | partial read: data transfer text | The price between zones |
| AWS Architecture Blog, [data transfer costs](https://aws.amazon.com/blogs/architecture/overview-of-data-transfer-costs-for-common-architectures/) | partial read: zone, region, NAT and endpoint passages | Database replication; NAT; gateway endpoints |
| AWS, [Cost Anomaly Detection](https://docs.aws.amazon.com/cost-management/latest/userguide/getting-started-ad.html) and [allocation tags](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/cost-alloc-tags.html) | partial read: opening definitions | Alerts and tags |
| Verma and others, [Borg](https://research.google.com/pubs/archive/43438.pdf), EuroSys 2015 | partial read: utilisation and sharing | Sharing machines |
| Wang and Casado, [The Cost of Cloud](https://a16z.com/the-cost-of-cloud-a-trillion-dollar-paradox/), a16z, 2021 | partial read: repatriation estimates | The estimate about leaving the cloud |
| Peterson, [Beyond Million Dollar Lines of Code](https://www.infoq.com/presentations/cost-effective-cloud-systems/), InfoQ, 2024 | partial read: transcript passages | Cost per unit of work |
| Junck, [Optimizing Efficiency and Capacity Management](https://www.infoq.com/presentations/pinterest-cloud-optimization/), QCon Plus 2021 | partial read: transcript passages | Named owners; large, easy work first; monthly regression checks |
| Hunt, [How I Got Pwned by My Cloud Costs](https://www.troyhunt.com/how-i-got-pwned-by-my-cloud-costs/), 2022 | partial read: story, cause, cost, fixes | The download incident |
| HubSpot, [logging, part 1](https://hubspot.engineering/blog/savings-logging-part1/) and [part 2](https://hubspot.engineering/blog/savings-logging-part2/), 2023 | partial read: attribution, discovery, retention, conversion, results | The log conversion |
| Dropbox, [Magic Pocket cold storage](https://dropbox.tech/infrastructure/how-we-optimized-magic-pocket-for-cold-storage), 2019 | partial read: access pattern, design, savings | The cold storage design |
| Amplitude, [AZ-awareness](https://amplitude.com/blog/reducing-costs-with-az-awareness), 2018 | full text read: a short summary; the longer article it links to was not read | Cross-zone traffic |

**Our own reasoning, not taken from a source:**

- The household comparison and the order examples with 30,000 and 40,000
  dollars.
- What to include in a unit cost, and keeping its definition fixed.
- The table's "what it can break" column.
- The order of cuts, committing only after removing waste, and committing
  below the peak.
- The break-even rule, the repayment example and the log growth sums.
- The examples of what a cut removes, including a duty to keep records, and
  asking who answers for that risk.
- Letting a cut wait when it takes more work than it saves, or repays too late.
- Idle spares and backups, waiting before deleting, existing commitments, and
  keeping ordinary machines for work that cannot wait.
- The list of what cutting costs you.
- The small-file sum and the advice on moving to a cheaper class.
- The sections on savings coming back and on committing to the wrong thing.
- The "Spot it" and "Defence" lines, apart from the fixes Hunt describes.
- That traffic through a gateway endpoint can skip the NAT fee.
- The difference between average and added cost.
- Comparing the cloud estimate with your own figures.

The research notes for this page are kept in the project repository.
