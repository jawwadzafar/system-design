# Research notes: "When do you split a database into shards, and by what key?" (written sources)

Researcher pass over written sources for step 30 of the path (slug `shard-a-database`, format
`decision`). Talks and incidents are in `talks-and-incidents.md`. Date of access for every URL:
2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, converted to text (`w3m -dump` or
`pdftotext`) and read directly, not through a summarising tool. Two web searches were used only
to find addresses; nothing is cited from a search digest. Images, diagrams and charts were not
seen, so no value that lives only inside a figure is cited. Where only named passages were read,
the level is `partial read` and the passages are named.

**Robots files** were read for every host before its pages were used. No refusal was worked
around. Hosts not read, and why, are in the second table of the log. One page was downloaded
before the robots file of the host it redirects to had been checked; that host says no to AI
training, so the downloaded text was deleted unread and nothing from it is used (X1).

**What is not repeated here.** `research/partitioning/` already covers how hash and range
splitting, routing tables, consistent hashing and rebalancing work, with MongoDB, Vitess, Citus,
DynamoDB, Notion, Discord and Slack as sources. These notes add only what bears on the decision:
when to shard, what to try first, how to choose the key, what breaks, what resharding costs, and
build against buy. Hot keys (step 53), multi-tenancy (60), cross-service transactions (34), one
database per service (23) and scale up or out (29) are touched only at the boundary.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source in this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or reasoning of my own.

Quotations are **for the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Read

| ID | Title | Author(s) | Year | URL (the copy read) | Tier | Access level | What was actually read |
|----|-------|-----------|------|---------------------|------|--------------|------------------------|
| W1 | Spanner: Google's Globally-Distributed Database | Corbett, Dean and others (Google) | OSDI 2012 | https://research.google.com/archive/spanner-osdi2012.pdf (Google's copy; the address redirects to Google's static file host) | 1 | `partial read` | Only the passage in the evaluation section on F1, the advertising backend: its history on manually sharded MySQL and the reasons for moving. |
| W2 | F1: A Distributed SQL Database That Scales | Shute and others (Google) | VLDB 2013 | https://research.google.com/pubs/archive/41344.pdf (Google's copy) | 1 | `partial read` | Abstract and the first page of the introduction (the four design goals). Nothing else. |
| W3 | Partitioning GitHub's relational databases to handle scale | Thomas Maurer | 2021-09-27, updated 2022-03-02 | https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/ | 1 | `full text read` | Whole article body. One architecture picture not seen. |
| W4 | Scaling Datastores at Slack with Vitess | Slack Engineering (authors as in the step 15 notes, row E5) | 2020-12-01 (date from the step 15 notes; not re-read on the page) | https://slack.engineering/scaling-datastores-at-slack-with-vitess/ | 1 | `full text read` | Whole article body. Four pictures and the migration progress chart not seen. |
| W5 | A Pods Architecture To Allow Shopify To Scale | Xavier Denis | 2018-03-02 | https://shopify.engineering/a-pods-architecture-to-allow-shopify-to-scale | 1 | `partial read` | From the top through "Request Lifecycle". Stopped at the start of "Disaster Recovery & Pod Mover". |
| W6 | Shard Balancing: Moving Shops Confidently with Zero-Downtime at Terabyte-scale | Paarth Madan, Xiaoli Liang | 2021-09-24 | https://shopify.engineering/mysql-database-shard-balancing-terabyte-scale | 1 | `partial read` | Nearly all body paragraphs, read through a filter that dropped short lines, so some list items and sentence ends were not seen. Charts not seen; the "four times" and "two times" figures were read in the prose that describes them. |
| W7 | Sharding Cash | Jon Tirsen (Square, Cash App) | 2018-11-07 | https://developer.squareup.com/blog/sharding-cash/ | 1 | `full text read` | Whole article body and both footnotes. |
| W8 | Cross-Shard Queries & Lookup Tables | Aaron Young (Square, Cash App) | 2018-12-04 | https://developer.squareup.com/blog/cross-shard-queries-lookup-tables/ | 1 | `full text read` | Whole article body and four footnotes. The two query-rate charts not seen; only their captions. |
| W9 | Building for the long-term: How we future-proofed our database architecture | Miles McGuire (Intercom) | 2020-11-17 | https://www.intercom.com/blog/database-architecture-sharding-project/ | 1 | `full text read` | Whole article body. |
| W10 | Evolving Intercom's database infrastructure | Ryan Sherlock (Intercom) | 2024-10-14 | https://www.intercom.com/blog/evolving-intercoms-database-infrastructure/ | 1 | `partial read` | From the top through "Sharding per customer"; the first paragraphs of "Connection management"; the maintenance-window paragraphs; "Native Sharding Support"; "Streamlined migrations and scalability". Not read: "Challenges faced during migration" and the rest. |
| W11 | Evolving Intercom's database infrastructure: Lessons and progress | Ryan Sherlock, Miles McGuire (Intercom) | 2025-03-11 | https://www.intercom.com/blog/evolving-intercoms-database-infrastructure-lessons-and-progress/ | 1 | `full text read` | Whole article body. The latency and cost charts not seen. |
| W12 | Vitess documentation, "Sharding" (reference) | The Vitess Authors (CNCF) | v24.0; page says last updated 2026-04-14 | https://vitess.io/docs/24.0/reference/features/sharding/ | 1 | `full text read` | Whole page body. |
| W13 | Vitess documentation, "Distributed Transactions" | The Vitess Authors | v24.0; last updated 2025-10-29 | https://vitess.io/docs/24.0/reference/features/distributed-transaction/ | 1 | `full text read` | Whole page body. |
| W14 | Vitess documentation, "Reshard" (VReplication reference) | The Vitess Authors | v24.0 | https://vitess.io/docs/24.0/reference/vreplication/reshard/ | 1 | `partial read` | The workflow steps, the actions (create, show, status, switch traffic, reverse traffic, cancel), and the options on maximum lag, DDL handling and reverse replication. Other options not read. The "MoveTables" page was fetched and only matched against the same passages by keyword. |
| W15 | Vitess documentation, "Unique Lookup Vindexes" (user guide) | The Vitess Authors | v24.0 | https://vitess.io/docs/24.0/user-guides/vschema-guide/unique-lookup/ | 1 | `partial read` | The first four paragraphs only. |
| W16 | Citus documentation, "Choosing Distribution Column" | Citus Data (Microsoft) | "stable" docs as served | https://docs.citusdata.com/en/stable/sharding/data_modeling.html | 1 | `partial read` | "Multi-Tenant Apps", "Real-Time Apps", "Timeseries Data", "Table Co-Location" through the naive distribution example and its listed drawbacks. The rest of the worked example not read. |
| W17 | Citus documentation, "Cluster Management" | Citus Data (Microsoft) | same | https://docs.citusdata.com/en/stable/admin_guide/cluster_management.html | 1 | `partial read` | "Rebalance Shards without Downtime" (through "How it Works") and "Tenant Isolation" (row-based sharding). |
| W18 | Citus documentation, "Creating and Modifying Distributed Objects (DDL)" and "What is Citus?" | Citus Data (Microsoft) | same | https://docs.citusdata.com/en/stable/develop/reference_ddl.html ; https://docs.citusdata.com/en/stable/get_started/what_is_citus.html | 1 | `partial read` | DDL page: the note and examples on primary keys, uniqueness constraints and foreign keys, and the reference-table paragraphs around them. "What is Citus?": only the opening of "Multi-Tenant SaaS Database" and the list under "When Citus is Inappropriate". |
| W19 | MongoDB Manual, "Sharding" | MongoDB, Inc. | manual as served 2026-12-25 | https://www.mongodb.com/docs/manual/sharding/ | 1 | `partial read` | From the top through "Considerations Before Sharding". |
| W20 | MongoDB Manual, "Reshard a Collection" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/sharding-reshard-a-collection/ | 1 | `partial read` | Introduction, "About this Task", "Before you Begin", the oplog note, the start of "Two-Phase Write Protocol", "Behavior" (minimum duration, retryable writes), "Reshard Limitations", "Error Case". The step-by-step procedure not read. |
| W21 | MongoDB Manual, "Change a Shard Key" and "Operational Restrictions in Sharded Clusters" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/sharding-change-a-shard-key/ ; https://www.mongodb.com/docs/manual/core/sharded-cluster-requirements/ | 1 | `partial read` | "Change a Shard Key": the page body (it is short). "Operational Restrictions": only the single-document modification and unique index paragraphs. |
| W22 | Sharding pattern (Azure Architecture Center) | Microsoft | page says last updated 2026-04-03 | https://learn.microsoft.com/en-us/azure/architecture/patterns/sharding | 1 | `partial read` | From the top through "Problems and considerations" and the tip that opens "When to use this pattern". The bullets under "When to use this pattern" and everything after were not read. Diagrams not seen. |
| W23 | Sharding with Amazon Relational Database Service | Lei Zeng (AWS Database Blog) | 2019-03-20 | https://aws.amazon.com/blogs/database/sharding-with-amazon-relational-database-service/ | 1 | `partial read` | From the top through the "Resharding" section's two workflows. The closing section not read. Diagrams not seen. |
| W24 | Aurora PostgreSQL Limitless Database architecture | Amazon Web Services | as served 2026-12-25, no date on the page | https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/limitless-architecture.html | 1 | `partial read` | The router and shard definitions, the key-terms list, and "Table types". |
| W25 | Dealing with large tables | PlanetScale (vendor blog) | date not read on the page | https://planetscale.com/blog/dealing-with-large-tables | 2 | `partial read` | The opening scenario, the vertical scaling section and the vertical sharding steps. The horizontal sharding part was not read. A vendor's worked example with invented sizes, not a measurement. |

Twenty-five rows; fifteen distinct works or documentation sets. Fourteen are tier 1.

### Not read

| ID | Source | Access level and reason |
|----|--------|-------------------------|
| X1 | Stripe engineering post on zero-downtime data migrations in its document database (2024, from memory) | `could not access`. The address on `stripe.com` redirects to another host whose robots file says no to AI training. The page was downloaded before that host's file was checked; the text was deleted unread and nothing from it is used. The conference talk on the same system, published by InfoQ, is T2 in the talks notes. |
| X2 | Etsy, "Scaling Etsy Payments with Vitess" (Code as Craft) | `could not access`. The site answered 403 to the article request. Not retried. |
| X3 | Notion, "Herding elephants" and "The Great Re-shard" | `could not access` under the ruling recorded for step 29: the robots file disallows two named AI crawlers for the whole site. Not fetched in this session. The step 15 notes (rows E1, E2) record a `partial read` made before that ruling; the orchestrator should decide which ruling stands before the page cites Notion. Nothing here rests on it. |
| X4 | Figma, posts on vertical partitioning and horizontal sharding of Postgres | `could not access`. Robots file disallows named AI clients. Not fetched. |
| X5 | Pinterest, "Sharding Pinterest: How we scaled our MySQL fleet" | `could not access`. Hosted on a platform whose robots file disallows named AI clients. Not fetched. |
| X6 | Buildkite blog posts on its sharding project | `could not access`. The robots file says no to AI training for the blog (it says yes for the docs folder only). Not fetched. The status-site postmortem and a docs page are in the talks notes. |
| X7 | Square, "Shard Splits with Consistent Snapshots"; PlanetScale, "Types of sharding" | Downloaded, not read. Support nothing. |
| X8 | Designing Data-Intensive Applications (partitioning chapter) | `model memory`. Paid book; nothing opened. Supports no claim. |
| X9 | Stack Overflow's account of staying on few large database servers | Not re-fetched. `research/scale-up-or-out/` holds it (row W7 there). Cited here only as a pointer. |

---

## 2. Findings

### 2.1 What the decision is, and what pushes a team to it

- Sharding means cutting the rows of the same tables across several database servers, each with
  the same schema and its own replicas. It is separate from replication: a shard is normally one
  primary plus replicas (W12) `[verified: read in source]`.
- The limits named by the sources are a single server's storage, its computing power, its
  network, and sometimes geography or law (W22); MongoDB's manual names CPU exhausted by query
  rate and a working set larger than memory (W19) `[verified: read in source]`.
- The signs teams actually reported before sharding:
  - Already on the largest machine the provider sells: Intercom ("the very biggest servers" on its
    managed service, W9), Shopify (in 2015 a larger server could no longer be bought, W5),
    Buildkite (see talks notes, I1) `[verified: read in source]`.
  - Schema changes on the largest tables had become close to impossible (Intercom, W9), or took
    months on the largest unsharded tables (W10) `[verified: read in source]`.
  - Any incident on the one main cluster hurt every feature stored on it (GitHub, W3)
    `[verified: read in source]`.
  - Teams across the company spending time on database headroom instead of features (W9)
    `[verified: read in source]`.
  - Failing to stay up at weekly peak traffic (Cash App, W7) `[verified: read in source]`.
- Write volume is the distinguishing limit. Vitess's own table says read capacity can be raised
  by adding replicas or splitting shards, but write capacity only by splitting (W12). AWS frames
  sharding as the answer when writes exceed one database (W23) `[verified: read in source]`.

### 2.2 The cheaper moves, and the order teams took them in

- Cash App lists the order it went through before sharding: caching, moving historical data out,
  reading from replicas, buying bigger hardware. Each "bought us time"; sharding was the last
  item (W7) `[verified: read in source]`.
- GitHub ran for about ten years on one main MySQL cluster, adding in turn: separate databases
  for some features, read replicas, a connection proxy, and ever larger machines (W3)
  `[verified: read in source]`.
- Intercom's order from 2011: bigger instance; from 2014, moving a functional area's tables to
  their own database ("functional sharding"); a managed engine with cheap read replicas; only
  then splitting by customer (W10) `[verified: read in source]`.
- Moving a group of tables to its own server is the step just before sharding in every account
  read. It needs groundwork: GitHub first grouped tables into "schema domains", then used
  linters to find and remove queries and transactions that crossed a group boundary, and only
  then moved the group (W3). It moved 130 of its busiest tables in one cutover (W3). Intercom
  notes the cost: queries across databases got harder and keeping data consistent needed
  transactions across databases (W10) `[verified: read in source]`.
- GitHub's result from table moves alone, with no row-level sharding of those tables: the tables
  once on the main cluster served more traffic two years later with the average load on each
  host halved (W3) `[verified: read in source]`. The same post says horizontal sharding was also
  in use elsewhere and promised a later post.
- A vendor walk-through recommends the same ladder: grow the machine, then move the one or two
  fast-growing tables to their own server, then shard those tables (W25)
  `[verified: read in source]`. It is an invented example, useful only for the ordering.
- Vertical scaling is described by Microsoft as a way to "postpone these limitations
  temporarily" (W22) `[verified: read in source]`. Whether it is enough is step 29's subject.
- Archiving old rows as a first move is named only in Cash App's list ("moving out historical
  data", W7). No source read here measures it `[verified: read in source]` for the mention;
  anything more is unsourced.
- A team with two years of runway chose to start then, not later: Intercom estimated about two
  years before the problem became critical and began at once, because the work was expected to
  take long (W9) `[verified: read in source]`. The project took about 18 months (W9).

### 2.3 Choosing the shard key

- The rule common to every source: pick the unit that most queries and transactions stay inside,
  put that unit's id on every table that belongs to it, and keep all of a unit's rows on one
  shard.
  - Citus: find what a tenant is (company, account, organisation, customer), then ask of each
    query whether it would still work with a filter on that id added to every table (W16).
  - Cash App: the "entity group", one root row (the customer) and all rows that hang off it;
    inside a group transactions keep their full guarantees, across groups they do not (W7, W8).
  - Shopify: the shop id is on every shop-owned table and is the key (W6).
  - Slack, first design: the workspace id (W4).
  - Google's advertising database on MySQL: each customer and all related data on one fixed
    shard (W1).
  - AWS: the customer id added to every table as the "data isolation point" (W23)
  `[verified: read in source]`.
- Microsoft's list of properties: the key should not change, should have many distinct values,
  should spread data and load evenly, and should match the dominant queries so most requests hit
  one shard. Avoid values that only increase, values with few distinct options, and values that
  change often (W22) `[verified: read in source]`. Citus adds the same two tests (many distinct
  values, even spread) and warns against a timestamp as the key (W16).
- A bad key, shown concretely: Citus's worked example distributes two related tables by their
  own row ids instead of the tenant id. The join can no longer run on one node; the application
  must issue two queries across all shards and combine them itself (W16)
  `[verified: read in source]`.
- One table often has several candidate owners. The Vitess talk's order-table example (talks
  notes, T3) and Slack's later move from workspace to channel and user keys (W4) both show that
  the choice gives up cheap access by the other owner `[verified: read in source]`.
- Why the key is hard to change:
  - Microsoft: changing it "typically" means migrating all data to a new layout, "an expensive
    and risky operation on a live system" (W22).
  - MongoDB: resharding by a new key is supported from version 5.0, but needs spare storage,
    I/O and CPU headroom and blocks writes briefly (W20; numbers in section 3). The lighter
    option is to "refine" the key by adding fields to its end (W19, W21). What older versions
    allowed was not read.
  - Slack found application code tied to the old key throughout: counting messages in a channel
    assumed which workspace the channel lived on (W4).
  - Citus: primary keys and uniqueness constraints must include the key column (W18), so the key
    is baked into the schema of every table
  `[verified: read in source]`.

### 2.4 Where routing lives

Three places, each seen in a first-party account.

- **In the application.** Slack's original design: the monolith looked up the workspace's shard
  in a metadata cluster and opened a connection to it (W4). Intercom's 2020 design: built in
  house on its existing managed MySQL and a proxy, with query routing in application logic (W9,
  W10). AWS describes the same shape (W23). Slack counts simple debugging and fast product work
  among its early advantages (W4) `[verified: read in source]`.
- **In a proxy that speaks the database's protocol.** Vitess's router parses each query, finds
  the key and sends it to the right shard, so the application sees one database (W12; W4, W7).
  GitHub put the same router in front of MySQL to move tables (W3). Stripe built its own proxy
  layer (talks notes, T2) `[verified: read in source]`.
- **In the database product.** Citus routes by inspecting the tenant id in the query (W16);
  MongoDB's router targets a shard when the query has the key (W19); Aurora's Limitless
  Database hides shards and routers behind one endpoint (W24) `[verified: read in source]`.
- Shopify routes one level higher: a rule in the load balancer assigns each web request to a
  "pod" (a shard plus its other datastores) before the application runs, so a unit of work can
  only ever reach one shard (W5, W6) `[verified: read in source]`.
- Why Slack did not keep routing in the application when it changed keys: prototypes showed the
  application's assumptions about data placement were deeply entangled, and in-application
  routing would not have fixed operations or let it use replicas (W4)
  `[verified: read in source]`.
- Why Intercom built its own in 2019 and not Vitess: after trying both in production for a few
  weeks with two engineers, it preferred a minimal design it fully understood to a small slice
  of a large tool (W9). In 2024 it reversed that choice (section 2.8)
  `[verified: read in source]`.

### 2.5 What stops working across shards

- **Queries without the key go to every shard.** MongoDB calls these broadcast or
  scatter-gather operations and warns they can run long (W19). Vitess scatters a lookup by a
  non-key id to all shards (W15). Cash App measured the cost (section 3) and explains why it
  grows: when a shard splits, the data is divided but the scatter queries are not; each new
  shard still receives all of them (W8) `[verified: read in source]`.
- **Joins.** Only joins between rows that share the key value stay on one node (Citus
  co-location, W16; Limitless collocated tables, W24). Small shared tables are copied to every
  node as "reference tables" so they can still be joined locally (W16, W18, W24; Microsoft says
  the same of reference data, with the caveat that copies can briefly disagree, W22). GitHub
  replaced cross-group joins with two queries joined in application code (W3)
  `[verified: read in source]`.
- **Transactions.** Vitess offers three modes: one shard only (full guarantees), multi-shard
  best effort ("No atomicity"), and two-phase commit, which is atomic but slower at commit and
  still lets a concurrent cross-shard read see a half-applied transaction (W13). Cash App
  refused cross-shard transactions for money movement because they "can fail partially" (W7).
  Microsoft says most sharded systems avoid distributed transactions and accept eventual
  consistency between shards, and that a workload needing strong integrity across shards should
  reconsider the key or sharding itself (W22) `[verified: read in source]`. The mechanics of
  two-phase commit belong to the transactions and step 34 pages.
- **Unique constraints.** MongoDB enforces a unique index across shards only when the index
  starts with the full shard key (W21). Citus rejects a primary key or uniqueness constraint
  that leaves out the distribution column, and will not check uniqueness or references between
  worker nodes (W18) `[verified: read in source]`.
- **Generated ids.** Auto-increment columns on separate shards can produce the same value
  (W22). AWS suggests ids with shard-identifying digits or UUIDs (W23); Vitess replaces
  auto-increment with sequences (talks notes, T3) `[verified: read in source]`. Id choice is the
  `choose-ids` page.
- **Lookups by another column need a second index that itself spans shards.** Vitess's lookup
  index is a table mapping the other column to the key. Cash App describes the consequences: an
  extra round trip per query, and because the lookup row and the data row live under different
  keys they are written in separate transactions, lookup first, so a failure leaves a harmless
  dangling pointer and not a missing one (W8, W15) `[verified: read in source]`.
- **Schema changes run once per shard.** Microsoft lists coordinating schema changes, backups
  (a point-in-time restore of one shard can disagree with the others) and monitoring across all
  shards as multiplied operational work (W22). Intercom, with one database per customer for
  large tables, found that adding a table took days (W10). The same team notes the upside:
  sharded tables were small enough to migrate at all, which the giant tables had not been (W10)
  `[verified: read in source]`.
- **Whole-data questions.** With no global view, analytics over all shards moves to a separate
  system fed from every shard (W23) `[verified: read in source]`.
- **Failure isolation cuts both ways.** A shard failing leaves the others up (W19, W23). But
  code that loops over all shards fails when any one is down: Shopify found such loops
  throughout its code after sharding, and a single shard outage made those actions unavailable
  everywhere (W5) `[verified: read in source]`.

### 2.6 Moving data and resharding without downtime

- The shape is the same in every account: copy the existing rows in the background, replay the
  changes made since the copy began from the database's change log, verify, stop writes for a
  moment, switch the routing, keep the old copy for rollback.
  - Vitess: create the workflow, watch progress, compare source and target, switch traffic,
    clean up (W14). During the write switch the source is made read-only until the target
    catches up, so writes "pause or error out" for that period; a lag threshold stops the switch
    from starting if catching up would take long (W14). By default a reverse stream is started
    so traffic can be switched back (W14). The overview page puts the read-only period at "a few
    seconds" (W12).
  - Shopify moves one shop at a time: batch copy of the shop's rows plus tailing the binary log,
    then an exclusive lock on that shop's writes, a routing-table update, and later deletion of
    the stale copy. Its copy algorithm is modelled in a formal specification and checked by
    verifiers before, during and after (W6).
  - GitHub's hand-built cutover for table groups: make the old primary read-only, wait for the
    new one to catch up, repoint the proxy, re-enable writes; writes fail during that window
    (W3).
  - Citus moves shards with logical replication and takes a brief write lock only to flip
    metadata; tables need a primary key or replica identity first (W17).
  - Intercom wrote copying, double writes and read comparison into its application (W9).
  - AWS's managed-database recipe uses a read replica promoted to a new primary, with the
    partitions being moved set read-only meanwhile (W23)
  `[verified: read in source]`.
- Mapping many small logical partitions onto fewer servers makes later moves cheaper, since a
  partition moves whole and nothing is re-hashed (W22). That is step 15's material; the decision
  point here is to choose the number of logical partitions generously at the start.
  `[verified: read in source]` for W22; the advice sentence is `[derived]`.
- Microsoft's general advice: prefer many small shards to a few large ones, because small ones
  move faster (W22) `[verified: read in source]`.
- First cutovers were not reversible in early tooling: Cash App's first table-group cutover
  could not be undone "without very significant data loss"; a footnote says the tool later
  gained reversal (W7) `[verified: read in source]`.
- Rebalancing is recurring work, not a one-off. Shopify assigns new shops to arbitrary shards,
  shops grow unevenly, and usage across shards drifts apart, so it keeps moving shops (W6)
  `[verified: read in source]`.
- A copy in progress is itself load. MongoDB asks for I/O below 50% and CPU below 80% before
  resharding and warns the database can run out of disk and shut down if space is short (W20).
  Buildkite's 2025 outages began with a backfill overloading the target shard (talks notes, I1)
  `[verified: read in source]`.

### 2.7 A customer too large for one shard

- Slack states the limit of tenant-keyed sharding as a question: what if one team's data does
  not fit the largest shard? Its largest customers' shards reached the largest hardware
  available, a few shards ran hot while most of the fleet sat underused, and moving or splitting
  was hard enough that it over-provisioned everywhere (W4) `[verified: read in source]`.
- Slack's answer was to change the key for the busiest data from workspace to channel and user,
  which spread one customer over many shards and took a new routing layer and three years (W4)
  `[verified: read in source]`.
- The cheaper answers, where the customer still fits one machine: give it a shard, or a node, of
  its own. Citus has a function that cuts one tenant's rows into a dedicated shard that can then
  be moved to its own node, and notes tenant sizes tend to follow a Zipf-like curve, a few huge
  and many small (W17). Microsoft lists dedicated shards for high-value or volatile tenants
  (W22). Buildkite moved its largest customers first (talks notes, I1)
  `[verified: read in source]`.
- A lookup (directory) from tenant to shard is what makes a dedicated shard possible; a pure
  hash of the tenant id cannot place one tenant specially (W22 describes the lookup strategy's
  extra control) `[verified: read in source]` for the W22 statement; the contrast is `[derived]`.
- Uneven load between tenants in general is step 53 and step 60.

### 2.8 Built-in or managed sharding against doing it in the application

- For it: routing, resharding and failover come with the product, and the application does not
  carry shard logic. Slack chose Vitess over extending its own routing for these reasons, and
  later reused it for new services and for data residency by region, which it had not planned
  (W4). During the March 2020 surge it split a busy keyspace with the built-in workflow (W4)
  `[verified: read in source]`.
- Against it, as Intercom saw it in 2019: a large tool to learn and operate, of which it needed
  a small part (W9). Slack reports gaps it had to fill by contributing code, and that adoption
  meant reworking provisioning, backups, service discovery and more (W4). Cash App found
  documentation thin and features missing at the time (2016 to 2017) (W7)
  `[verified: read in source]`.
- The proxy's illusion of one database is "imperfect": cross-shard transactions and fan-out
  queries behave differently from single-shard ones, and existing code does not know that (W7).
  A router does not remove the need to choose a key, rewrite queries to carry it, and find the
  scatter queries (W8) `[verified: read in source]`.
- Intercom's reversal is the clearest build-against-buy evidence read. It finished its own
  customer-sharded layer in 2020 (W9, W10). By late 2023 its review listed downtime for
  maintenance and failover, cognitive load on product teams, slow table migrations and a wish
  for low-effort scaling, and it began moving to managed Vitess (W10). It then reports sharding
  databases "in a matter of days" where one table had taken months (W11). It also says running
  Vitess itself would have needed heavy investment in expertise, which is why it bought a
  managed service (W11) `[verified: read in source]`. Read with care: W10 and W11 are written
  by a customer of the vendor while the migration was under way, and its two largest databases
  had not yet moved (W11).
- What even a managed product leaves with the team: Microsoft's tip is to check which duties the
  platform takes on, noting that with one of its own products the platform manages the shard
  map and routing but the team still designs the key and runs splits (W22). Aurora Limitless
  still asks the user to choose a shard key and declare which tables are collocated or reference
  tables (W24). Citus says it does not offer all of PostgreSQL across nodes (W16)
  `[verified: read in source]`.
- Leaving sharded MySQL altogether for a database that splits itself: Google's advertising
  backend did this, for the reasons in section 2.9 (W1, W2) `[verified: read in source]`.

### 2.9 Accounts with durations and outcomes

| Who | What they did | How long, and what it cost or returned | Source |
|-----|---------------|----------------------------------------|--------|
| Google advertising backend | Customer-keyed sharded MySQL, resharded by hand | The last resharding took more than two years and coordination across dozens of teams; growth was then held down by parking some data in another store, at the cost of transactions and whole-data queries | W1 |
| GitHub | Moved table groups off the main cluster; no row sharding of those tables | Plan set in 2019, results reported in 2021; average host load halved | W3 |
| Slack | Re-keyed from workspace to finer keys on Vitess | Began 2017; 99% of query load three years later | W4 |
| Cash App | First split of an unsharded MySQL with Vitess | Struggling in late 2016; first split about a year later, the post implies two full-time members of the sharding team; under a second of downtime at the cutover | W7 |
| Intercom | Built customer sharding in application code | About 18 months from first code to go-live; the largest table alone took "many months" | W9 |
| Intercom, later | Moved to managed Vitess | Further sharding in days; migration of its two largest databases still ahead in March 2025 | W11 |
| Shopify | Sharded by shop in 2015, isolated shards into pods from 2016 | Ongoing shop moves to rebalance | W5, W6 |

All rows `[verified: read in source]`.

### 2.10 Failure modes named by written sources

1. **Scatter queries eat the gain.** A quarter of Cash App's traffic was queries without the
   key, and splits relieved far less load than the data moved (W8).
2. **A tenant outgrows its shard.** Slack (W4).
3. **Any-shard-down takes a feature down everywhere.** Shopify's loops over all shards (W5).
4. **Partial failure of a cross-shard write.** The reason Cash App restructured its code (W7);
   Vitess's default multi-shard mode gives no atomicity (W13).
5. **Resharding is so costly it stops happening.** Google's two-year resharding, after which the
   team limited growth instead of doing it again (W1).
6. **Drift between shards.** Shopify's most and least used shards differed by almost four times
   before a rebalance (W6).
7. **Application logic welded to the key.** Slack (W4); Google needed sharding knowledge in
   business logic (W1).
8. **A reshard that starves the live workload or fills the disk.** MongoDB's warnings (W20).
9. **In-house sharding becomes its own maintenance burden.** Intercom (W10, W11).

All `[verified: read in source]`.

### 2.11 Defences named by written sources

- Before splitting, make every query carry the key: linters in development and sampling in
  production (GitHub, W3); the router's own per-query statistics to list scatter queries (Cash
  App, W8).
- Forbid cross-shard work by construction: assign each request to one shard at the edge
  (Shopify, W5).
- Prove a migration on a small table before the largest one, and compare reads from both sides
  (Intercom, W9; Slack's double-read comparison, W4).
- Keep a second, independent way to move data (GitHub built its own cutover beside the vendor
  tool, W3) and a way back (reverse replication, W14).
- Do cutovers at the lowest-traffic time and check lag first (W3, W14). The talks notes hold a
  caution on trusting a seasonal lull (I1).

All `[verified: read in source]`.

---

## 3. Numbers

Every number below was read in the source text. Conditions are as the source states them; none
is a controlled benchmark.

| Number | Conditions | Source, date |
|--------|------------|--------------|
| 950,000 queries per second on one main cluster in 2019 (900,000 on replicas, 50,000 on the primary) | GitHub's main MySQL cluster, averages | W3, 2021 |
| 1,200,000 queries per second in 2021 across the clusters holding the same tables (1,125,000 replicas, 75,000 primaries); average load per host halved | After moving table groups; averages | W3, 2021 |
| 130 tables moved in one cutover; the cutover steps ran in "a few tens of milliseconds" | Busiest tables; done at lowest daily traffic; a handful of failed writes | W3, 2021 |
| 2.3 million queries per second at peak (2 million reads, 300,000 writes); median 2 ms, 99th percentile 11 ms | Slack on Vitess, late 2020 | W4, 2020 |
| Three years (2017 to late 2020) to move 99% of query load | Re-keying plus a new routing layer | W4, 2020 |
| Query rates up 50% in one week | March 2020; met by splitting one keyspace | W4, 2020 |
| "Thousands of workspaces" per shard; "thousands" of sharded hosts in autumn 2016 | Slack's first design | W4, 2020 |
| 25% of database traffic was scatter queries | Cash App on Vitess, measured from the router's query statistics, 2018 | W8, 2018 |
| Under one second of downtime | Cash App's first table-group cutover, about November 2017 | W7, 2018 |
| Over half a million lines of code written for one database | Cash App at the time it sharded | W7, 2018 |
| More than two years for one resharding | Google advertising backend on sharded MySQL, tens of terabytes uncompressed | W1, 2012 |
| About 18 months, first code to go-live; "more than 20 tables" on the new layer at launch | Intercom's in-house customer sharding; tens of billions of rows, tens of thousands of reads and writes per second, largest available instances | W9, 2020 |
| About two years of estimated runway when the project began (late 2018) | Intercom | W9, 2020 |
| 13 database clusters in the main region; hundreds of terabytes; 2 million reads per second | Intercom, 2024 | W10, 2024 |
| 16,000 connections per host limit; one database needing 135,000 active connections | Intercom on its previous managed engine | W10, W11 |
| Maintenance windows of 5 to 70 minutes; ten windows for one engine upgrade | Intercom on its previous engine | W10, 2024 |
| Six months of engineering for one database's engine upgrade in 2022, against "a couple of weeks" to migrate it later | Intercom; vendor-customer account | W11, 2025 |
| Almost four times between the most and least used shard before a simulated rebalance, about two times after | Shopify; read from prose describing charts not seen | W6, 2021 |
| Two seconds of blocked writes; minimum duration five minutes | MongoDB online resharding, as documented | W20 |
| Free space per shard for resharding: (collection size + index size) × 2 ÷ number of shards; I/O below 50%, CPU below 80% | MongoDB's stated preconditions, not enforced by the database | W20 |
| 128 TiB maximum shard capacity | Aurora Limitless, limit on unsharded "standard" tables | W24 |
| "100K+ tenants" | Citus's claim for its multi-tenant use case; a vendor statement, not a measurement | W18 |
| Twopc abandon age: 300 seconds in the example, 5 to 10 minutes recommended | Vitess configuration | W13 |

### Derived arithmetic

- `[derived]` GitHub, 2019 to 2021: total queries grew by 250,000 per second, about 26%;
  primary (write-side) queries grew from 50,000 to 75,000, which is 50%. Writes grew about twice
  as fast as the total. The post does not draw this conclusion.
- `[derived]` GitHub's primary took 50,000 of 950,000 queries, about 5%. On this workload 95% of
  load could go to replicas, which is why replicas and table moves carried it so far.
- `[derived]` MongoDB's own example: a 2 TB collection with a 0.4 TB index across four shards
  needs (2 + 0.4) × 2 ÷ 4 = 1.2 TB free on each shard. The manual gives this result.
- `[derived]` Cash App's explanation as arithmetic: if a database takes 10,000 scatter queries
  per second and is split in two, each half still takes 10,000. With S shards a scatter query
  costs S executions, so scatter load grows linearly with the shard count while keyed load per
  shard falls. The 10,000 figure is the post's own illustration, not a measurement.
- `[derived]` Slack: 300,000 of 2.3 million peak queries are writes, about 13%.

---

## 4. Disagreements and open questions

- **Build or adopt.** Intercom (2020) chose to build; Slack and Cash App chose Vitess in the
  same years; Intercom (2024) abandoned its own layer for managed Vitess. The sources do not
  conflict on facts; they show the same team reaching opposite answers five years apart, with
  the stated difference being how many options existed and what its own layer cost to run (W10).
- **How much downtime "zero downtime" means.** Vitess's overview says a few seconds of read-only
  time (W12); its reference says writes pause or fail during the switch and that buffering can
  "virtually eliminate" visible impact (W14); MongoDB says two seconds of blocked writes (W20);
  Cash App measured under a second (W7); GitHub tens of milliseconds for a proxy repoint (W3);
  Buildkite scheduled about 30 minutes per customer (talks notes). These are different
  operations on different systems and should not be put on one scale without saying so.
- **Tenant id as the key.** Citus and Microsoft recommend it; Slack is the account of it
  failing at the top end. Both hold: it is the right first key where tenants are many and small
  relative to a machine, and it needs an exit for the largest tenant.
- **Is sharding "always worth pursuing"?** The AWS post says so for write-heavy transaction
  workloads beyond one database (W23). Every first-party account read instead treats it as the
  last resort after cheaper moves (W3, W7, W9, W10). The page should side with the accounts and
  say the AWS sentence is conditional on writes already exceeding one database.
- **Could not verify or source:**
  - No source read gives a threshold (rows, bytes or queries per second) at which to shard. The
    accounts give their own sizes only. The page must not state a threshold.
  - No measurement of how much archiving old data defers sharding.
  - No first-party account read of a team that sharded early and regretted it. The claim that
    premature sharding is a common mistake is `[unverified: memory]`.
  - Cost in money: nothing read compares the bill for one large machine with many small ones for
    a sharded database. Step 29's notes may hold general figures.
  - Notion, Figma, Pinterest, Etsy and Stripe's written posts were not read (see log). Durations
    often quoted for them are `[unverified: memory]` and are not given here.
  - The Slack post's publication date was taken from the step 15 notes, not re-read.
  - W6 was read through a line filter; the fact checker should re-read the "four times" and
    "two times" sentences in the page itself.
  - W10 and W11 are a vendor's customer writing mid-migration; "90%+" query improvements and
    "60%+" cost reduction in W11 concern storage and materialised views, not sharding, and are
    left out of the table on purpose.

---

## 5. Further reading picks

1. **Square, "Sharding Cash" and "Cross-Shard Queries & Lookup Tables"** (W7, W8; stated as 5
   and 8 minute reads). The best short pair on what the split costs afterwards: the entity
   group, the first cutover, and the scatter-query surprise with a measured share.
2. **GitHub, "Partitioning GitHub's relational databases to handle scale"** (W3; stated as 10
   minutes). How far moving table groups goes before any row-level sharding, and the linter
   groundwork that makes it safe.
3. **Slack, "Scaling Datastores at Slack with Vitess"** (W4; about 16 minutes per the step 15
   notes). The tenant key failing for the largest customers, and the build-or-adopt reasoning.
4. **Intercom, the 2020 post followed by the 2024 post** (W9, W10; stated as 9 and 16 minutes).
   Read together they show the lifetime cost of an in-house layer.
5. **Citus, "Choosing Distribution Column"** (W16; a few pages). The clearest worked example of
   a good and a bad key for the same query.
6. **Microsoft, "Sharding pattern"** (W22; one long page). A vendor-neutral checklist of
   considerations, useful as a review list before committing.
