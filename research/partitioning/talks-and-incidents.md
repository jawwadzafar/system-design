# Research notes: "How is data split across machines?" (talks, engineering posts and incidents)

Researcher pass for step 15 of the path (slug `partitioning`, format `building-block`). Papers
and documentation are in `written-sources.md`. Date of access for every URL: 2026-12-24.

**The honest limit.** No video was watched or listened to. A talk is at most `transcript read`.

**How sources were read.** Each page was downloaded with a plain request and its text (converted
with `w3m -dump`) was read directly, not through a summarising tool. Where only the passages
found by keyword were read, the level is `partial read` and the passages are named. Images and
charts were not seen. Web search results were used only to find addresses; nothing is cited from
a search digest.

**Refusals and robots files.** The robots file of every host was read before fetching. Figma's
site and the platform serving Instagram's engineering posts disallow named AI clients, so neither
was fetched. No refusal was worked around.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Quotations are for the fact checker. They are not for the page.

---

## 1. Source access log

| ID | Title | Speaker or author | Event or site | Year | URL | Length (if the page states it) | Access level | How it was read |
|----|-------|-------------------|---------------|------|-----|-------|--------------|-----------------|
| T1 | Massively Scaling MySQL Using Vitess | Sugu Sougoumarane | QCon San Francisco 2018, published by InfoQ | 2018 | https://www.infoq.com/presentations/vitess/ | 51:18 | partial read | Raw text of InfoQ's official transcript. Read: the paragraphs on what Vitess is, how VTGate routes by WHERE clause, "Sharding Concepts" (primary and secondary vindex), and the order-table example. Not read: the demo and the rest. Video not watched. |
| T2 | Azure Cosmos DB: Low Latency and High Availability at Planet Scale | Mei-Chin Tsai, Vinod Sridharan (Microsoft) | QCon Plus November 2022, published by InfoQ | 2022 | https://www.infoq.com/presentations/azure-cosmos-db-scalability/ | 49:23 | partial read | Raw text of InfoQ's official transcript. Read: the paragraphs on logical and physical partitions, partitioning schemes, and partition splits. Video not watched. |
| T3 | Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service (conference presentation) | Elhemali and others | USENIX ATC 2022 | 2022 | https://www.usenix.org/conference/atc22/presentation/elhemali | not stated | abstract only | Raw text of the presentation page: abstract and the list of attachments (paper, errata slip, a presentation video). The paper itself is W28 in the written notes. Video not watched. |
| T4 | One to Many: The Story of Sharding at Box | Tamar Bercovici | published by InfoQ; the page names the conference only as "Cloud Tech" | year not read on the page | https://www.infoq.com/presentations/box-mysql-sharding/ | 41:00 | abstract only | Raw text of the page: summary and speaker bio. The page carries no transcript. Video not watched. |
| E1 | Herding elephants: Lessons learned from sharding Postgres at Notion | Garrett Fidalgo | Notion blog | 2021-10-06 | https://www.notion.com/blog/sharding-postgres-at-notion | n/a | partial read | Raw text. Read: the opening, "Application-level sharding", decisions on partition key and shard counts, the list of migration steps, the lessons. Skimmed: the migration detail. |
| E2 | The Great Re-shard: adding Postgres capacity (again) with zero downtime | Arka Ganguli, Tanner Johnson, Ben Kraft, Nathan Northcutt | Notion blog | 2023-07-17 | https://www.notion.com/blog/the-great-re-shard | n/a | partial read | Raw text. Read: the opening through the capacity decision, the division of logical schemas, the copy step, the PgBouncer detour. Not read: the cutover and verification sections. |
| E3 | How Discord Stores Billions of Messages | Stanislav Vishnevskiy | Discord blog | 2017-01-13 | https://discord.com/blog/how-discord-stores-billions-of-messages | n/a | partial read | Raw text. Read: the requirements, the data modelling section (partition key and buckets), the tombstone incident, the closing section. |
| E4 | How Discord Stores Trillions of Messages | Bo Ingram | Discord blog | 2023-03-06 | https://discord.com/blog/how-discord-stores-trillions-of-messages | n/a | partial read | Raw text. Read: "Our Cassandra Troubles" (hot partitions), the data services paragraphs, and the results section. Not read closely: the migration tooling. |
| E5 | Scaling Datastores at Slack with Vitess | Arka Ganguli, Guido Iaquinti (two authors seen in the byline; others may follow) | Slack Engineering | 2020-12-01 | https://slack.engineering/scaling-datastores-at-slack-with-vitess/ | "16 min read" | partial read | Raw text. Read: the opening figures, the description of the workspace-sharded design, its four listed problems, and the first paragraphs on the new sharding approach. |
| E6 | Partitioning GitHub's relational databases to handle scale | Thomas Maurer | GitHub Blog | 2021-09-27 | https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/ | "10 minutes" | partial read | Raw text. Read: the "Virtual partitions" and "Schema domains" sections. Used only to confirm it is about moving whole groups of tables, not about splitting one table. |
| I1 | Summary of the Amazon DynamoDB Service Disruption and Related Impacts in the US-East Region | Amazon Web Services | AWS post-event summary | event on Sunday, September 20; the text read does not state the year (2015 from memory) | https://aws.amazon.com/message/5467D2/ | n/a | partial read | Raw text. Read: the DynamoDB context, the cause, the timeline to recovery, the Monday follow-up, the corrective actions. Not read: the sections on other affected services. |
| X1 | How Figma's databases team lived to tell the scale | Figma | Figma blog | 2024 (from memory) | figma.com blog | n/a | could not access | Not fetched: the site's robots file disallows named AI clients. Supports no claim. |
| X2 | Sharding & IDs at Instagram | Instagram Engineering | Instagram engineering blog | 2012 (from memory) | instagram-engineering.com | n/a | could not access | The host timed out on two attempts, and the platform that serves it disallows named AI clients in its robots file. Supports no claim. |
| X3 | Carnegie Mellon database course, lecture on distributed databases | Andy Pavlo | CMU 15-445 | not confirmed | course site | n/a | could not access | The course site timed out, including its robots file. Not confirmed to exist in this session. Dropped. |
| X4 | Foursquare outage post-mortem (shard imbalance) | Foursquare / 10gen | 2010 (from memory) | no first-party address found | n/a | could not access | Only a third-party summary appeared in search. Third-party accounts are not used. Dropped. |

---

## 2. What each accessed source teaches

### T1, Vitess talk (official transcript, passages named above)

- Vitess is described by its co-creator as "essentially a sharding middleware" for MySQL
  `[verified: read in source]`.
- Routing is done by reading the query: the router looks at the WHERE clause and sends the query
  to the shard that holds the data; if the clause does not contain the sharding key, "it sends it
  to all shards, gathers the results, and sends them back" `[verified: read in source]`.
- The speaker separates the sharding key from the mapping function, and gives the reason: data
  grows differently in different cases, "Sometimes, you don't want that incremental growth to
  cause hot shards. Sometimes, you want ranges to be in the same shard."
  `[verified: read in source]`
- A secondary vindex is "basically a cross-shard index" for WHERE clauses on other columns
  `[verified: read in source]`.
- His worked example of what gets harder: an order belongs to both a user and a merchant, and it
  can live with only one. If orders live with users, finding a merchant's orders means "a scatter
  query through all the user shards" `[verified: read in source]`.
- On sharding done in application code: exciting at first, then "all you're left with is the pain
  of maintaining this sharded system" `[verified: read in source]`. This is an opinion from a
  vendor of the alternative; treat as such.

### T2, Cosmos DB talk (official transcript, passages named above)

- A logical partition key "is basically just a routing key"; each key lives in one physical
  partition and each physical partition holds many keys `[verified: read in source]`.
- On a split, the service picks "the optimal split point based on consumption or storage" and
  migrates data to child partitions `[verified: read in source]`. A third system, beside DynamoDB
  and CockroachDB, that splits on load as well as size.
- Hierarchical partition keys are offered for skewed data where one tenant outgrows a partition
  `[verified: read in source]`.

### E1 and E2, Notion (a fixed number of logical partitions, moved whole)

- Notion sharded in application code and chose the workspace ID as the partition key, because
  each block belongs to one workspace and users mostly query one workspace at a time, which
  avoids most cross-shard joins (E1) `[verified: read in source]`.
- It created far more logical shards than machines: 480 logical shards, each a Postgres schema,
  on 32 physical databases, 15 per database (E1) `[verified: read in source]`.
- The stated reason for 480 is divisibility: it "provides flexibility to add or remove physical
  hosts while preserving uniform shard distribution", for example going from 32 to 40 to 48
  hosts, where 512 would force doubling (E1) `[verified: read in source]`.
- Two years later it used exactly that: from 32 machines to 96, by dividing each machine's 15
  schemas across three new machines, 5 each. No row was re-hashed; whole schemas moved (E2)
  `[verified: read in source]`.
- The trigger for the first sharding was not disk space alone: the Postgres VACUUM process
  "began to stall consistently", with transaction ID wraparound as the threat (E1)
  `[verified: read in source]`.
- A lesson stated in E1: they waited until the old database was heavily strained, and the
  partition key "was not yet populated in the old database", which kept them from using logical
  replication for the double-write `[verified: read in source]`.

### E3 and E4, Discord (partition key design and hot partitions)

- Messages were first keyed in Cassandra by `(channel_id, message_id)`. On import, Cassandra
  warned of partitions over 100MB, because one channel is one partition and channels grow
  without bound (E3) `[verified: read in source]`.
- The fix was to add a time bucket to the partition key, `((channel_id, bucket), message_id)`,
  sized at about 10 days so the largest channels stayed under 100MB. The cost: a quiet channel
  must query several buckets to collect enough messages (E3) `[verified: read in source]`.
- Six years on, the same key had a second problem: load, not size. A large server's channel gets
  far more reads than a small one, and "One channel and bucket pair received a large amount of
  traffic", slowing the node; because reads and writes used quorum, "all queries to the nodes
  that serve the hot partition suffer latency increases" (E4) `[verified: read in source]`.
- Changing the database did not remove the cause: "Hot partitions can still be a thing in
  ScyllaDB", so they also put a service in front that merges identical concurrent requests, and
  routed requests to that service by consistent hashing on the channel so that requests for the
  same channel meet on the same instance (E4) `[verified: read in source]`.

### E5, Slack (a shard key that stopped fitting)

- Slack first partitioned by workspace: all of a workspace's data on one shard, and a metadata
  cluster used "as a lookup table to map a workspace id to the underlying shard id" (E5)
  `[verified: read in source]`. This is a routing table in its simplest form.
- What went wrong as it grew: single large customers outgrew the largest hardware; products that
  cross workspaces did not fit; and "we were hitting some major hotspots, while also massively
  underutilizing the majority of our database fleet" (E5) `[verified: read in source]`.
- Because it was hard to split shards and move teams, they over-provisioned most shards (E5)
  `[verified: read in source]`.
- The change was to shard by a finer key where it suited, for example message data "by the unique
  id of the channel", using Vitess (E5) `[verified: read in source]`.

### E6, GitHub

- Before any horizontal split, GitHub grouped tables into "schema domains" and enforced with
  linters that queries and transactions do not cross them, so that whole groups could later move
  to other clusters (E6) `[verified: read in source]`. This is partitioning by table group, not
  by key; it belongs to the later decision page more than to this one.

---

## 3. Real incidents

### I1. DynamoDB, US-East, Sunday 20 September (year not stated in the text read; 2015 from memory)

- **What happened.** For several hours a large share of requests to DynamoDB in one region
  failed, and services built on it were affected `[verified: read in source]`.
- **Mechanism.** Storage servers hold partitions and must periodically confirm which partitions
  they are assigned (their "membership") with an internal metadata service. A brief network
  disruption made many storage servers ask at once. Membership lists had grown, because global
  secondary indexes have their own partitions, so some answers took longer than the storage
  servers' time limit. Servers that could not get their membership "removed themselves from
  taking requests" and retried, which kept the metadata service overloaded and spread the failure
  to servers not touched by the network event `[verified: read in source]`.
- **Figures.** Network disruption at 2:19am PDT. By 2:37am the customer error rate "had risen
  far beyond any level experienced in the last 3 years, finally stabilizing at approximately
  55%". At 5:06am the team paused requests to the metadata service so capacity could be added.
  At 7:10am error rates were low enough for most customers to resume. A residual error rate of
  0.15% to 0.25% lasted into Monday `[verified: read in source]`.
- **Fix.** More metadata capacity; monitoring of membership size; storage nodes ask less often
  and wait longer; and, longer term, "many instances of the metadata service each serving only
  portions of the storage server fleet" `[verified: read in source]`.
- **Why it matters for this page.** The map of which machine holds which partition is itself a
  service that everything depends on. The 2022 paper (W28) describes the later redesign of
  routing metadata around the same weakness.

### I2. Discord, hot partitions on the messages cluster (ongoing until 2022)

- **What happened.** Repeated pages for the on-call team; latency across the whole Cassandra
  cluster rose when one channel-and-bucket partition got heavy traffic (E4)
  `[verified: read in source]`.
- **Mechanism.** One partition key, one set of three replica nodes; a busy channel overloads
  those nodes, and every other partition they serve suffers with it (E4)
  `[verified: read in source]`.
- **Fix.** Request coalescing in a service in front of the database, consistent-hash routing to
  that service, then a move from 177 Cassandra nodes to 72 ScyllaDB nodes, completed in May 2022
  (E4) `[verified: read in source]`.

### I3. Discord, a channel that took 20 seconds to load (2017 post)

- **Mechanism.** A channel had deleted millions of messages; loading it made Cassandra scan
  millions of tombstones across nearly empty buckets. Not a partitioning failure in itself, but a
  cost of the time-bucket scheme: the reader has to walk buckets (E3)
  `[verified: read in source]`.
- **Fix.** Shorter tombstone lifetime (10 days down to 2) and code that remembers empty buckets
  (E3) `[verified: read in source]`.

### I4. Slack, hot spots under workspace sharding (described in 2020)

- Not a single outage: a standing condition. A few shards holding large customers ran hot while
  most of the fleet sat underused, and a shard outage meant a full outage for every workspace on
  it (E5) `[verified: read in source]`.

### I5. Notion, shards at capacity (late 2022)

- "Some of the shards were exceeding 90% CPU utilization at peak traffic", many were near their
  provisioned disk throughput, and the connection pooler was at its limits. Resolved by the 32 to
  96 re-shard without downtime (E2) `[verified: read in source]`.

---

## 4. Numbers

All read in the source text, not in a digest. None needs re-checking for that reason; the fact
checker should still match each against the page.

| Figure | What it measures | Source | Date |
|---|---|---|---|
| 480 logical shards, 32 physical databases, 15 per database | Notion's first sharded layout | E1 | published 2021-10-06 |
| 500 GB per table, 10 TB per physical database | Upper bounds Notion set when sizing | E1 | 2021 |
| at least 60K total IOPS | Notion's stated need at the time | E1 | 2021 |
| 32 to 96 machines; 15 schemas per machine to 5 | Notion's re-shard | E2 | published 2023-07-17 |
| over 90% CPU at peak | Some Notion shards, late 2022 | E2 | 2023 |
| about 100 PgBouncer instances, up to 6 connections each per shard, 600 per shard | Notion's connection pooling before the re-shard | E2 | 2023 |
| 100MB | Partition size at which Cassandra logged warnings for Discord | E3 | published 2017-01-13 |
| about 10 days | Discord's message bucket window | E3 | 2017 |
| 12 nodes, replication factor 3, nearly 1TB compressed per node | Discord's Cassandra cluster | E3 | 2017 |
| 177 Cassandra nodes; then 72 ScyllaDB nodes with 9 TB of disk each, up from an average of 4 TB | Discord's messages cluster at the start of 2022 and after migration | E4 | published 2023-03-06 |
| p99 of 40 to 125 ms down to 15 ms (fetching historical messages); 5 to 70 ms down to 5 ms (inserts) | Discord, Cassandra against ScyllaDB | E4 | 2023 |
| 2.3 million queries per second at peak (2M reads, 300K writes); median 2 ms, p99 11 ms | Slack's Vitess deployment | E5 | published 2020-12-01 |
| 99% | Share of Slack's query load served by Vitess at the time | E5 | 2020 |
| approximately 55% | Customer request error rate at the height of the DynamoDB event | I1 | event dated September 20 (year not in the text read) |
| 2:19am to 7:10am PDT | Start of the network disruption to restoration for most customers | I1 | same |
| "6000 plus shards" | Vitess shards, as the speaker put it; the scope (which deployment or all users) is not clear from the passage | T1 | 2018 |
| 32 shards | Square's Cash App on Vitess, per the speaker ("I believe") | T1 | 2018, second-hand |
| 51:18, 49:23, 41:00 | Lengths of T1, T2, T4 as shown on the InfoQ pages | T1, T2, T4 | n/a |

---

## 5. Watch or read next

None of the talks below was watched. Recommendations rest on the transcript passages or page
text named in the log.

**Beginner friendly**

- **Notion, "Herding elephants"** (E1), a blog post; its length is not stated on the page. The clearest first-hand
  account of choosing a partition key and a count of logical shards. Read in part.
- **Discord, "How Discord Stores Billions of Messages"** (E3), a blog post.
  Shows a partition key being designed, failing on size, and being fixed with a time bucket. Read
  in part.
- **Sugu Sougoumarane, "Massively Scaling MySQL Using Vitess"** (T1), 51:18, with an official
  transcript. Explains routing by WHERE clause and why cross-shard queries hurt. Transcript read
  in part; not watched.

**Senior**

- **AWS, summary of the DynamoDB disruption** (I1). A short post-event summary of a partition map
  service failing under its own clients' retries. Read in part.
- **Discord, "How Discord Stores Trillions of Messages"** (E4). Hot partitions at scale and what
  did and did not fix them. Read in part.
- **USENIX ATC 2022 DynamoDB presentation** (T3). Listed on the strength of the paper (W28), which
  was read in part. The page offers a video; its length is not stated. Not watched.

---

## 6. Open items for the fact checker

1. **Year of I1.** The text read gives "Sunday morning, September 20" without a year. 2015 is
   from memory. Confirm from the page or drop the year.
2. **E5 byline.** Two authors were seen; the page may list more.
3. **T1 figures** ("6000 plus shards", Cash App "32 shards") are a speaker's remarks from 2018,
   the second hedged with "I believe". Not for the page as facts.
4. **E4 on consistent hashing** routes requests to a service in front of the database, not data
   to database nodes. Do not present it as an example of data partitioning.
5. **E2**: the cutover and verification sections were not read. Any claim about how the cutover
   worked needs a fresh read.
6. **T4 and T3** are `abstract only`. T4's year and conference were not confirmed beyond the
   words on the page.
7. **Access levels are `partial read` throughout.** No talk transcript was read end to end, so
   none is `transcript read`.

---

## 7. Could not source

- **Figma's sharding post** (X1): robots file disallows named AI clients. Not fetched.
- **Instagram's ID and sharding post** (X2): host timed out; its serving platform disallows
  named AI clients. Not read.
- **A university lecture on partitioning** (X3): the one candidate's site timed out. No lecture
  is recommended.
- **Foursquare's 2010 outage** (X4): no first-party account found. Not used.
- **A first-party post-mortem of a single outage caused by a poor shard key**: none found. The
  Slack and Discord accounts describe standing conditions, not one dated outage.
- **A first-party account of a "hash modulo N" re-shard going wrong**: none found.
- **A beginner-level talk with a transcript** on consistent hashing itself: two older InfoQ
  talks on Dynamo and Riak appeared in search but were not opened, so they are not listed.
