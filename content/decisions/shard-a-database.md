---
title: "When do you split a database into shards, and by what key?"
slug: shard-a-database
type: decision
stage: decisions
learned:
  - "Say when to divide a database, and whether to move whole tables or shard their rows."
  - "Choose a shard key, and handle a customer too big for one shard and a query with no key."
  - "Work out the load on each shard when some queries name no shard key."
summary: "Start the split the day the database is full and no affordable machine twice as big is on offer: move whole table groups out first, and shard a group that meets the same test by the id of whoever owns its rows, once every query names that id."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-25, reviews/shard-a-database/fact-check-3.md
comprehension: pass       # round 1, 2026-12-25, reviews/shard-a-database/comprehension-1.md
last_reviewed: 2026-12-25
---

# When do you split a database into shards, and by what key?

## The short answer

**Start the split the day your database is full and no affordable machine
twice as big is on offer. No later.** **Full** means at peak it cannot
take more work and still answer in the promised time.

First move whole groups of tables to their own servers. Cut one group's
rows across servers, called **sharding**, only when that group meets the
same test.

Shard by the id of whoever owns the rows, usually the customer: the
**shard key**. First make every query name it.

The accounts we read took a year or more. The key is very hard to change.

## Before you read

- [How is data split across machines?](../blocks/partitioning.md) Step 15.
  Name the key and a request reaches one machine; without it, all. A hash
  rule or a map places each key.
- [Bigger machine or more machines?](scale-up-or-out.md) Scale the database
  up while a machine twice as big is on offer.
- [What does a transaction promise?](../blocks/transactions.md)
  All-or-nothing, inside one database.

## In plain words

The parcel tracker's database is one primary server with replicas. Every
write goes through the primary. When writes fill it, replicas cannot help:
the documentation of Vitess, a sharding layer for the database MySQL, lists
only splitting to add write capacity.

It can be divided two ways.

- **Move whole tables.** The billing tables go to a server of their own.
  Parcels and scans stay. Each table still lives in one place.
- **Shard.** Cut the rows of the same tables across several servers. Each
  server is a **shard**, step 15's partition: it has the same tables as
  the others, its own primary and replicas, and a part of the rows.

The tracker's customers are senders: the shops that post parcels. Shard by
sender, and every parcels row and scans row carries a sender id, and all of
one sender's rows live on one shard. The router from step 15 reads the
sender id in each query and passes the query to that shard.

![Two ways to divide one full server that holds the billing, parcels and scans tables. Moving whole tables puts billing on server 1 and parcels and scans on server 2, so each table still lives in one place. Sharding puts the parcels and scans tables on both shard 1 and shard 2 and cuts their rows by sender: shard 1 holds the rows of senders 7, 12 and 31, shard 2 those of senders 3, 18 and 40. A router that knows sender 12 is on shard 1 sends that sender's queries there.](../assets/shard-a-database/move-tables-or-shard-rows.svg)

*Our own drawing; the sender numbers are made up.*

The catch: a person waiting for a parcel has a tracking number and no
sender id, so the router cannot tell which shard to ask.

## When to choose what

### Try the cheaper moves first

Cash App, the payments app from Square, listed in 2018 what it did first:
caching, moving old data out, reading from replicas, bigger hardware.

GitHub, the code-hosting service, wrote in 2021 that it sorted its tables
into groups, removed the queries and transactions that crossed between
groups, found by automated checks, and then moved groups off its main
cluster. It reports no row splits for them. Yet
in 2021 they served more queries than in 2019, with hosts half as loaded
on average.

We call tables that are joined or changed together, and with nothing else,
a **table group**.

### Start the day the test is met

The test is step 29's. **Twice as big** means twice as much of the resource
that is full. The table is our rule.

| What you see | Do |
|---|---|
| Database not full | No need yet |
| Full, an affordable machine twice as big on offer | Scale up |
| Full, and no affordable machine twice as big on offer | Start the split that day. A larger size, if left, only carries the load meanwhile |
| That day, several table groups | Move one group to its own server. Ask again |
| That day, one table group | Make every query name the key. Shard by the owner's id, with a directory |
| Customer too big for a shared shard | A shard of its own |
| Customer too big for the largest machine | A finer key for its busiest tables |
| Query with no shard key | Add the key, or a lookup table, or a separate system |

Why not later: the work is long. The test counts doubles, not last sizes, so a smaller step up
may be left to carry the load. Intercom, a customer messaging company,
began sooner than our rule, which names the latest day. Already on its
managed service's biggest servers, it wrote in 2020, it judged it had about
two years of room, began at once, and took about 18 months.

### The key is whoever owns the rows

The documentation of Citus, which spreads the database PostgreSQL over
machines, gives the test. Name the customer in your system: a company or an
account. Then test each query: add a filter
on that id to every table it reads. Does it still work?

### A directory lets you place one customer

Step 15 gave two ways to find a key's shard: a rule alone, such as a hash,
or a looked-up map. Keep the map, one row per customer, in the router.
Microsoft's guidance on sharding names this the lookup or **directory**
strategy. A rule alone cannot
place one customer specially; that contrast is ours.

**Too big for a shared shard.** Citus's documentation expects a few huge
customers among many small, and has a function that cuts one customer's
rows into a shard of its own. Our test: the customer alone makes
more than an equal share of the load, the total divided by the number of
shards.

**Too big for the largest machine.** Its busiest tables need a **finer
key**: the id of something smaller that the customer has many of, as Slack
used channels and users. That gives up keeping one customer's rows on one
shard.

### Every query must name the key

A query with no shard key goes to every shard: a **scatter query**. Cash
App's two fixes: add the key, or, where the query cannot know it, keep a
**lookup table** from the column it has to the key. The tracker needs one
from tracking number to sender id. It is not the directory, which maps key
to shard; "What it costs" has more. For analysis across all
shards, a guide from Amazon Web Services (AWS) uses a separate system fed
from every shard.

### The decision in one picture

![Two questions in order. First: is the database full, with no affordable machine twice as big on offer? If no, no need yet: if it is full, scale up. If yes, start the split that day; a larger size, if one is left, only carries the load meanwhile. Second: does the database hold more than one table group? If yes, move a group to its own server, then ask the first question again. If no, shard that group: by its owner's id, usually the customer; first make every query name that key; keep a directory from key to shard. Three edge cases sit in the same box. A customer too big for a shared shard gets a shard of its own. A customer too big for the largest machine gets a finer key for its busiest tables. A query with no shard key gets the key added, or a lookup table, or a separate system.](../assets/shard-a-database/when-to-shard.svg)

*Our rule: start the split the day the database is full and no affordable
machine twice as big is on offer. No source states it.*

## What it costs

- **Joins and transactions stop at the shard's edge.** Citus runs a join on
  one machine only between rows that share the key value. Cash App's unit
  was one customer row and every row that hangs off it; inside it a
  transaction keeps its full promise. It refused transactions across
  shards for moving money, because they can fail in part.
- **Uniqueness needs the key.** Citus rejects a primary key or uniqueness
  rule that leaves out the shard key column, and does not check uniqueness
  between its machines. Microsoft notes that counting columns on separate
  shards can hand out the same value. So the parcels table can keep a tracking number unique per sender only; that consequence is ours. Make
  numbers that cannot repeat, as in
  [What makes a good identifier?](choose-ids.md)
- **A lookup table costs a trip and a write.** Cash App wrote that each
  lookup adds a round trip, and that the lookup row and the data row,
  under different keys, are written in separate transactions. Our reading: it is one more sharded table, split by the column you
  search by, so it grows by adding shards.
- **Every chore runs once per shard.** Microsoft lists schema changes,
  backups and monitoring.
- **Rebalancing never ends.** Shopify, which hosts online shops and shards
  by shop, wrote in 2021 that shops grow unevenly, so it keeps moving them
  between shards.
- **The key is baked in.** Microsoft says changing it typically means
  migrating all the data, "an expensive and risky operation on a live
  system".

## Rough numbers

**Queries with no key set a floor.** Suppose a full database takes 6,400
queries a second and 10% name no shard key: 6,400 × 0.1 = 640. The other
6,400 − 640 = 5,760 name it. Split into four shards. Each takes a quarter
of the keyed queries and all of the rest: 5,760 ÷ 4 + 640 = 1,440 + 640 =
2,080, not 6,400 ÷ 4 = 1,600. Two shards give 3,520, eight 1,360, and
sixteen 5,760 ÷ 16 + 640 = 360 + 640 = 1,000. No split goes below 640.

![Stacked bars of queries a second on each shard, from our own illustrative values. A database takes 6,400 queries a second, 640 of which name no shard key. Every shard takes all 640, and the other 5,760 are shared out. Each shard takes 6,400 with one shard, 3,520 with two, 2,080 with four, 1,360 with eight and 1,000 with sixteen. The part that names no key is the same length in every bar.](../assets/shard-a-database/load-on-each-shard.svg)

*Derived from the sum above; the 6,400 and the 10% are illustrative.
Queries are counted, not their cost.*

The reasoning is Cash App's. Using its router's statistics, it wrote in
2018 that a quarter of its database traffic was such queries.

**How many shards** is ours: the first doubling that leaves each shard at
most half full, on machines like the full one. Two give 3,520 ÷ 6,400 =
55%; four give 2,080 ÷ 6,400 = 32.5%. So four.

**How long it took.** Cash App: about a year, late 2016 to its first
split. Slack: three years, 2017 to late 2020,
to move 99% of its query load to Vitess.

## How it fails

### Queries without the key eat the gain

After Cash App's splits, the smaller shards carried far more queries than
their share of the data implied.

*Defence:* before the split, list every query that names no key. Cash App
read the list from its router. GitHub's checks ran in development, with
sampling in production.

### One customer outgrows its shard

Slack, the workplace chat service, first kept each customer's workspace on
one shard. Mike Demmer of Slack said in a 2018 talk that single large
organisations broke this, not total size: a burst inside one landed on one machine. Slack re-keyed its
busiest data by channel and by user, at two prices. A user now
depends on many servers, so failures spread wider. And the channel list
built at login needs data under both keys.

*Defence:* a directory, and a shard of its own for a customer over an
equal share. A finer key only past the largest machine.

### One shard down stops a feature for everyone

Shopify wrote in 2018 that after it sharded in 2015 its code held loops
that ran an action on every shard. With one shard down, such an action
broke for every shop.

*Defence:* rules in Shopify's load balancers assign each request to one
shard and its datastores before application code runs. Shopify lets nothing reach across, and says a request then needs only those online. What replaced the loops, we did not read.

### Moving data overloads the shard it moves to

Buildkite, a build service, was moving customers to new shards in batches.
By its own report, on 5 January 2025 one batch's background copy of
history, a **backfill**, loaded the target shard more than any earlier
move had. Database connections ran out, and so did threads in a
tier all shards shared, so customers on every shard were hurt. Trouble
returned until 8 January. Its lesson: moving in a seasonal lull had
hidden the risk.

*Defence:* Buildkite made backfills slow down when the database is loaded.
Judge a move at peak traffic.

## Going deeper

**Build it or adopt it.** Routing can live in your application, in a
router in front, or in the database product.
Seniors disagree on which. Intercom wrote that it tried Vitess and a design
of its own in production, and in 2019 chose its own, a small design over a
complex tool. It went live in 2020. In late 2023 its review listed downtime
for maintenance, load on engineers and slow table changes; in 2024 it chose
a managed Vitess. In 2025 it reported sharding further databases in days.
Read that with care: Intercom, by then the vendor's customer, wrote
mid-move, its two largest databases still to go. Our advice is to adopt.
Either way the key and the queries stay yours: Cash App
called the router's picture of one database "imperfect".

**What "no downtime" means.** The moves we read share a shape. Copy the
rows, replay later changes from the database's
log, compare both sides, pause writes, switch the route, and keep a way
back. Vitess's overview says read-only time of a few
seconds. MongoDB, a document database, caps a re-split's blocked writes at two seconds. Cash App measured under a
second at its first switch in 2017. These are different operations on
different systems.

**Re-splitting can cost too much to repeat.** Google's 2012 paper on its
database Spanner says the advertising system's last re-split of
customer-keyed MySQL shards took over two years. The team then held growth
down by keeping some data in another store, which weakened transactions and
whole-data queries.

## Check yourself

<details>
<summary>1. When do you shard, and by what key?</summary>

Start the split the day the database is full and no affordable machine
twice as big is on offer. Table groups move out first. Shard a group that
meets the same test, by its owner's id, once every query names it.

</details>

<details>
<summary>2. A booking service for 3,000 clinic chains is one table group, full on 64 cores. The largest on offer has 96. One chain makes 60% of the writes. Patients find bookings by phone number. What now?</summary>

Start the split today: the database is full and no affordable machine
twice as big is on offer (2 × 64 = 128). The 96 only carries the load.
Shard by chain id, with a directory; the big chain gets its own shard.
Add a lookup table from phone number.

</details>

<details>
<summary>3. A homework site, full at 9,000 queries a second, plans three shards on machines like today's, each a third full. But 2,700 search by join code, with no shard key. What is wrong?</summary>

9,000 − 2,700 = 6,300 name the key. Each shard takes 6,300 ÷ 3 + 2,700 =
2,100 + 2,700 = 4,800: 4,800 ÷ 9,000 = 53% full, not a third. Add a
lookup table for join codes.

</details>

## Read or watch next

- **Square, "Sharding Cash" and "Cross-Shard Queries & Lookup Tables"** (5
  and 8 minutes). The first split, then the scatter-query
  surprise, measured. Read in full.
  [Read](https://developer.squareup.com/blog/sharding-cash/)
- **GitHub, "Partitioning GitHub's relational databases to handle scale"**
  (10 minutes). How far moving table groups goes. Read in full.
  [Read](https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/)
- **Mike Demmer, "Scaling Slack"** (38-minute talk, with transcript). A
  customer key failing, and what the finer key cost. Read in part.
  [Read](https://www.infoq.com/presentations/slack-scalability-2018/)

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources
were not seen, so nothing here rests on a figure. Documentation is as the
sites served it in December 2026.

| Source | Access | Used for |
|---|---|---|
| Jon Tirsen, Square, [Sharding Cash](https://developer.squareup.com/blog/sharding-cash/), 2018 | full text read | What Cash App did before sharding; the customer as the unit, fully safe inside; refusing transactions across shards for money, because they can fail in part; about a year from late 2016 to the first split; under a second at the first cutover in 2017; the "imperfect" picture of one database |
| Aaron Young, Square, [Cross-Shard Queries & Lookup Tables](https://developer.squareup.com/blog/cross-shard-queries-lookup-tables/), 2018 | full text read; two charts not seen | A quarter of traffic being queries without the key, measured from the router's statistics; shards busier after a split than their share of data; why a split does not divide such queries, which is the reasoning under our arithmetic; the two fixes, adding the key and a lookup table; the unit as a row and its rows; a lookup adding a round trip; the lookup row and the data row under different keys, written in separate transactions |
| Thomas Maurer, GitHub, [Partitioning GitHub's relational databases to handle scale](https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/), 2021, updated 2022 | full text read; one picture not seen | Grouping tables, the automated checks for queries and transactions that cross groups, moving groups off the main cluster; more queries in 2021 than 2019 with hosts half as loaded on average; checks in development and sampling in production |
| Miles McGuire, Intercom, [Building for the long-term: How we future-proofed our database architecture](https://www.intercom.com/blog/database-architecture-sharding-project/), 2020 | full text read | Already on the biggest servers its managed service offered; about two years of room, starting at once, about 18 months; trying Vitess and its own design, then building its own |
| Ryan Sherlock, Intercom, [Evolving Intercom's database infrastructure](https://www.intercom.com/blog/evolving-intercoms-database-infrastructure/), 2024 | partial read: from the top through sharding per customer, the start of connection management, the maintenance windows, native sharding support, streamlined migrations; the migration challenges read by the fact checker in round 1 | Deciding in 2019; live in 2020; the late-2023 review; managed Vitess |
| Ryan Sherlock and Miles McGuire, Intercom, [Evolving Intercom's database infrastructure: Lessons and progress](https://www.intercom.com/blog/evolving-intercoms-database-infrastructure-lessons-and-progress/), 2025 | full text read; charts not seen | Sharding further databases in days; its two largest databases still to move |
| Ganguli, Iaquinti, Zhou and Chacón, Slack, [Scaling Datastores at Slack with Vitess](https://slack.engineering/scaling-datastores-at-slack-with-vitess/), 2020 | full text read; pictures and the progress chart not seen | The workspace as first key; the wish to key by channel; three years, 2017 to late 2020; 99% of load on Vitess |
| Mike Demmer, Slack, [Scaling Slack: The Good, the Unexpected, and the Road Ahead](https://www.infoq.com/presentations/slack-scalability-2018/), QCon San Francisco 2018 | partial read of the official transcript: the summary, the workspace sharding, the whole database section, the passages on failure isolation and login. Not watched | Single large organisations, not total size, breaking the workspace key; the burst that lands on one machine; re-keying by channel and by user; the two prices |
| Xavier Denis, Shopify, [A Pods Architecture To Allow Shopify To Scale](https://shopify.engineering/a-pods-architecture-to-allow-shopify-to-scale), 2018 | full text read: from the top through the request lifecycle by the researcher; the rest of the body, including disaster recovery, by the fact checker in round 1 | The loops over every shard after sharding in 2015; one shard down breaking an action for every shop; each request assigned by rules in the load balancers to one shard and its datastores before application code runs; a request needing only those online |
| Paarth Madan and Xiaoli Liang, Shopify, [Shard Balancing: Moving Shops Confidently with Zero-Downtime at Terabyte-scale](https://shopify.engineering/mysql-database-shard-balancing-terabyte-scale), 2021 | partial read: nearly all body paragraphs, through a filter that dropped short lines; charts not seen | Sharding by shop; shops growing unevenly, so shops keep being moved; part of the shape of a move |
| Buildkite, [Degraded performance, postmortem](https://www.buildkitestatus.com/incidents/txxkzf4r262c), January 2025 | partial read: summary, background, every dated part of the timeline, and the seasonal-load item; the next steps on cluster size, pooling and shard routing read by the fact checker in round 1 | The batch moves; the backfill on 5 January loading the target shard; connections and shared threads running out; customers on every shard hurt; trouble until 8 January; the seasonal low; backfills that slow down under load |
| The Vitess Authors, [Sharding](https://vitess.io/docs/24.0/reference/features/sharding/), v24.0 | full text read | A shard as its own primary and replicas with the same tables; only splitting listed to add write capacity; read-only time of a few seconds |
| The Vitess Authors, [Reshard](https://vitess.io/docs/24.0/reference/vreplication/reshard/), v24.0 | partial read: the workflow steps, the actions and three options | Part of the shape of a move: compare, switch, a way back |
| Citus Data, [Choosing Distribution Column](https://docs.citusdata.com/en/stable/sharding/data_modeling.html) | partial read: multi-tenant apps, real-time apps, timeseries data, table co-location through the first example | Naming the customer; the filter test; joins on one machine only between rows that share the key value |
| Citus Data, [Cluster Management](https://docs.citusdata.com/en/stable/admin_guide/cluster_management.html) | partial read: rebalancing without downtime through how it works, and tenant isolation | A few huge customers among many small; the function that gives one customer its own shard; part of the shape of a move |
| Citus Data, [Creating and Modifying Distributed Objects](https://docs.citusdata.com/en/stable/develop/reference_ddl.html) | partial read: the note and examples on primary keys, uniqueness and foreign keys | A primary key or uniqueness rule must include the shard key column; no uniqueness check between machines |
| MongoDB, Inc., [Reshard a Collection](https://www.mongodb.com/docs/manual/core/sharding-reshard-a-collection/) | partial read: the introduction, about this task, before you begin, behaviour, limitations; the procedure not read | Two seconds of blocked writes |
| Microsoft, [Sharding pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding), Azure Architecture Center, updated April 2026 | partial read: from the top through problems and considerations, and the opening tip of when to use it | The lookup or directory-based strategy; a preference for more, smaller shards, cited only under our own reasoning; counting columns that collide; schema changes, backups and monitoring per shard; the cost of changing the key |
| Lei Zeng, Amazon Web Services, [Sharding with Amazon Relational Database Service](https://aws.amazon.com/blogs/database/sharding-with-amazon-relational-database-service/), 2019 | partial read: from the top through the two resharding workflows | Questions over all shards going to a separate system fed from each |
| Corbett and others, Google, [Spanner: Google's Globally-Distributed Database](https://research.google.com/archive/spanner-osdi2012.pdf), OSDI 2012 | partial read: only the passage on the advertising backend in the evaluation section | The re-split of over two years; growth held down with another store, and what it weakened |

**Our own reasoning, not taken from a source:**

- The rule as a whole: start the split the day the database is full and no
  affordable machine twice as big is on offer; asking it of the database
  and then of one table group; the table and the two questions in the
  picture. The test, the meaning of "twice as big" and the larger size
  that only carries the load come from step 29 of this handbook. The
  meaning of "full" restates that step's "capacity". The order, table
  moves before sharding, is the sources'.
- The name "table group". GitHub's post has its own name for the idea.
- "Why not later: the work is long", drawn from Intercom's account; that
  the test counts doubles so a smaller step up may be left; that our day
  is the latest; and "a year or more" as a summary of the durations under
  "Rough numbers" and Intercom's 18 months.
- That a rule which only hashes cannot place one customer specially.
  Microsoft describes the control a lookup gives; the contrast is ours.
  One row per customer is ours; the router is one of step 15's three places.
- The equal-share test for a customer too big for a shared shard.
- The wording of what a finer key is and what it gives up. Slack's keys
  and their two prices are Slack's.
- The three-part answer for a query with no shard key, assembled from Cash
  App's two fixes and the AWS guide; and keeping the lookup table apart
  from the directory.
- That a lookup table is one more sharded table, split by the column you
  search by. Cash App says only that its rows sit under different keys.
- What the uniqueness rule means for tracking numbers.
- The 6,400 queries a second, the 10%, every figure worked from them, and
  the chart. Cash App explains why a split does not divide such queries;
  the numbers and the sum are ours.
- The half-full way to pick a number of shards. Microsoft's page prefers more, smaller shards and gives no way to pick a count.
- The defence for a customer that outgrows its shard; and "judge a move
  at peak traffic" as general advice from Buildkite's lesson.
- "Our advice is to adopt", from Intercom's accounts, and "the key and the
  queries stay yours".
- "These are different operations on different systems", and "the moves
  we read share a shape" as a summary of the Vitess, Citus and Shopify
  accounts.
- The parcel tracker's senders and tracking numbers, both drawings, and the
  clinic and homework-site scenarios in "Check yourself".

**Left out because we could not verify it:** any threshold in rows, bytes
or queries a second at which to shard; any measurement of how much
archiving old rows defers it; any account of a team that sharded too early;
the cost in money of many small servers against one large one; a first-hand
report of data lost or misrouted at a cutover. Several well-known accounts
of sharding could not be read, because their sites refuse automated readers
or did not answer, and nothing here rests on them. The research notes for
this page are kept in the project repository.
