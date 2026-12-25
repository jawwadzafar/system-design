# Research notes: "When do you split a database into shards, and by what key?" (talks and incidents)

Researcher pass over conference talks and first-party incident reports for step 30 of the path
(slug `shard-a-database`). Written sources are in `written-sources.md` and are cross-referenced
here as W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For three talks the official
transcript published by InfoQ was read in part; for one only the event page. No talk below is
recorded as watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name, converted to text with `w3m -dump`, and read directly, not
through a summarising tool. Slides and pictures inside transcripts were not seen. Four web
searches were used only to find candidates; nothing is cited from a search digest, and two
numbers that appeared only in digests are listed in section 6 as not verified.

**Robots files** were read for every host before its pages were used. InfoQ, the Buildkite
status site and the Buildkite docs folder carry no rule against AI clients for the paths used.
The Buildkite blog says no to AI training and was not fetched. No refusal was worked around.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length (as the page states) | Access level | How it was read |
|----|-------|---------|-------------|-----|------|--------------|-----------------|
| T1 | Scaling Slack: The Good, the Unexpected, and the Road Ahead | Mike Demmer (Slack) | QCon San Francisco 2018; posted on InfoQ 2018-12-18 | https://www.infoq.com/presentations/slack-scalability-2018/ | 37:53 | `partial read` of the official transcript | Raw page text. Read: the summary; the paragraphs on the original workspace sharding; the whole section on the database change (hot shards, fine-grained keys, Vitess, the pace of migration); the paragraphs on lost failure isolation, scatter-gather at login and partial results; the closing remarks on migrations. Not read: the sections on the message service and edge cache. Video not watched. |
| T2 | Stripe's DocDB: How Zero-Downtime Data Movement Powers Trillion-Dollar Payment Processing | Jimmy Morzaria (Stripe) | QCon San Francisco 2025; posted on InfoQ 2026-04-30 | https://www.infoq.com/presentations/docdb-online-database/ | 43:50 | `partial read` of the official transcript | Raw page text. Read: the summary; the scale paragraph; "Database Infra at Stripe, Over the Years"; the shard key and chunk paragraphs; the data movement section through the traffic switch and its recap. Read by keyword only: the uses of the platform and the lessons. Not read: the opening analogy in full, the multi-tenancy section, questions. Video not watched. |
| T3 | Massively Scaling MySQL Using Vitess | Sugu Sougoumarane | QCon San Francisco 2018; posted on InfoQ 2019-02-19 | https://www.infoq.com/presentations/vitess/ | 51:18 | `partial read` of the official transcript | Raw page text. Passages new to this step: the paragraph on sequences and resharding, the set-up of the marketplace example (which table lives with which owner), and the lookup-index and two-phase-commit paragraphs. The step 15 notes (row T1 there) read the routing passages. The demo itself was not read. Video not watched. |
| T4 | One to Many: The Story of Sharding at Box | Tamar Bercovici (Box) | published by InfoQ; conference not identified in the text read | https://www.infoq.com/presentations/box-mysql-sharding/ | 41:00 | `abstract only` | Raw page text: the one-sentence summary and the speaker's biography. The page carries no transcript. Video not watched. |

### First-party incident reports and related pages

| ID | Title | Organisation | Date | URL | Access level | How it was read |
|----|-------|--------------|------|-----|--------------|-----------------|
| I1 | "Degraded performance" postmortem (four periods, 5 to 8 January 2025) | Buildkite | 2025-01 | https://www.buildkitestatus.com/incidents/txxkzf4r262c | `partial read` | Raw page text: summary, background, every dated section of the timeline, and "Seasonal Load" under next steps. The remaining next-step items were not read. The timeline picture not seen. |
| I1a | "Database migration" (archived announcement in the product docs) | Buildkite | covers December 2024 to March 2025 | https://buildkite.com/docs/pipelines/announcements/database-migration | `partial read` | Raw page text: introduction, "The migration process" (text only; its diagram not seen), first three questions. |

Incidents I2 to I5 in section 3 come from written sources already logged in
`written-sources.md` (W1, W5, W7, W8) and from T1.

### Discarded or not accessed

| Candidate | Outcome |
|-----------|---------|
| A conference talk by Figma's database team on sharding Postgres | Not confirmed. A search suggested one exists; four guessed addresses on InfoQ returned not-found, and no official page was located. Dropped; not recommended. The company's own posts are refused by its robots file (W-notes X4). |
| Intercom status-site write-ups (a 2025 query-routing failure and a January 2026 outage) | `could not access`. Both addresses redirected to another host's home page, which did not serve the write-ups. Deleted; nothing used. What a search digest said about them is not cited. |
| Buildkite blog posts on the sharding project | `could not access`: the site's robots file says no to AI training outside its docs folder. Not fetched. |
| Stripe's written post on the same system as T2 | `could not access` (see written notes, X1). T2 is the InfoQ transcript of a separate conference talk, served by InfoQ. |
| An InfoQ news item on Etsy's move of about a thousand shards to Vitess | Not fetched. It is a third party's summary and the first-party post answered 403 (written notes, X2). Not used. |
| Foursquare's 2010 shard-imbalance outage | Dropped for the reason given in the step 15 notes: no first-party address found. |
| QCon slides for T3 | Not fetched; the transcript was available. |

---

## 2. What each accessed source teaches

### T1, Slack (official transcript, passages named above)

- The first design pinned every workspace to one database shard, with a mapping in the monolith.
  The speaker credits it with keeping a small team focused on the product
  `[verified: read in source]`.
- What broke it was size of single customers, not total size. With all of an organisation's
  users and channels on one shard, a burst of activity inside one organisation landed on one
  machine. He describes one day's ranking of the busiest hundred databases in which a single
  shard was roughly five to ten times busier than the rest (his own approximate wording about a
  chart not seen) `[verified: read in source]`.
- The fix was to shard by finer objects (user id for user tables, channel id for channel
  tables), with the routing knowledge moved out of application code into a router
  `[verified: read in source]`.
- Three costs he names, each useful for the page's "what you now own" section:
  1. The migration went slower than hoped, because it changed both where data lives and how the
     application uses it; teams were also tempted to bundle long-wanted table changes into the
     move, which slowed it further `[verified: read in source]`.
  2. Failure isolation got worse. Under workspace sharding one shard down hurt only its
     workspaces; with fine keys each user depends on many shards, so failures spread wider and
     extra protection had to be built `[verified: read in source]`.
  3. Some operations have no single-shard home. Building the channel list at login needs data
     keyed by user and data keyed by channel. Slack changed clients to accept partial results
     within a time bound and fill gaps later `[verified: read in source]`.
- His one-line rule on fan-out: with a hundred shards to ask, every such operation is as slow as
  the slowest of them `[verified: read in source]`.

### T2, Stripe (official transcript, passages named above)

- The path over the years: a handful of shards with applications connecting directly; by 2017
  tens of shards, with much data still unsharded and maintenance (new shards, indexes,
  resharding) done by engineers with ad hoc scripts; then a proxy layer in front of all shards;
  then, as growth continued, vertical scaling of shards until some reached tens of terabytes;
  then a control plane, a routing metadata service and a data movement platform
  `[verified: read in source]`.
- Product engineers name a shard key when they create a collection; the key space is cut into
  contiguous chunks, and a table maps each chunk to a shard `[verified: read in source]`.
- Moving a chunk follows the same six steps as the written accounts: register the intent in the
  routing service, bulk-load a point-in-time snapshot onto the target, replay later writes from
  the change log until caught up, check the two sides match, switch traffic at the proxies, and
  mark the move complete `[verified: read in source]`.
- Two details beyond the written accounts:
  - The replay reads the change stream from the change-data-capture system, not from the source
    shard, so the move does not take throughput from the live shard
    `[verified: read in source]`.
  - The switch uses a version number on each chunk's route. The source shard's version is
    bumped first, so requests carrying the old version are rejected and retried, and can never
    be applied to the old location after the switch `[verified: read in source]`.
- Replication also runs backwards after the switch so traffic can be returned to the source
  `[verified: read in source]`.
- The same machinery is used to merge under-used shards and to move data onto shards running a
  newer database version `[verified: read in source]`.

### T3, Vitess (official transcript, passages new to this step)

- Choosing where a shared table lives is a decision with a loser. In the marketplace example an
  order relates to a user, a merchant and a product; placing orders with users means a
  merchant's orders can only be found by asking every user shard
  `[verified: read in source]`. Quote: "If you are going to shard a system, you have to make
  this tough decision".
- A lookup index for a second column lives in a different place from the row it describes, so
  writing both is a distributed transaction; two-phase commit can make it all-or-nothing but
  "have their costs" `[verified: read in source]`.
- The speaker presents sequences (in place of auto-increment) and lookup indexes as what
  reduces the pain of moving from an unsharded to a sharded system, and resharding without
  downtime as the most valued feature `[verified: read in source]`.

### T4, Box (event page only)

- The summary says the talk covers moving from one MySQL database to a fully sharded
  architecture while serving 2 billion queries a day `[verified: read in source]` for the
  summary sentence only. Nothing else is known; it supports no claim beyond its existence.

---

## 3. Real incidents

### I1. Buildkite, four periods of degraded service after shard migrations (5 to 8 January 2025)

- **Background.** The original database was nearing the largest size the cloud provider
  supports. Core tables were extracted in early 2023 and horizontal sharding built in mid 2023.
  The largest customers were moved off the original database in early 2024, cutting its load by
  more than half. From December 2024 the remaining customers were being moved in weekly
  windows, each customer seeing a planned outage of about 30 minutes inside a two-hour window
  (I1, I1a) `[verified: read in source]`.
- **What happened.** On Sunday 5 January a batch of migrations finished its first phase (lock
  the customer, move core records and recent history, unlock) in an hour. The second phase,
  backfilling history, then loaded the target shard more heavily than any earlier migration
  had. That one shard's load exhausted connections in the pooling tier and threads in an API
  tier, and the thread exhaustion hurt customers on every shard. Later the target database
  crashed and restarted. Over the next three days load returned in new forms as customers came
  back from the holiday period `[verified: read in source]`.
- **Mechanisms found.**
  - A backfill with no regard for database load.
  - A connection pool that limited connections per shard when several shards shared one
    database cluster, so the cluster as a whole could be given more work than it could take; one
    database saw three to four times the load of any other at peak.
  - A replication slot left behind when a new cluster was set up in haste, unmonitored because
    the alert was misconfigured.
  - Shared application tiers that let one overloaded shard affect all.
  `[verified: read in source]`
- **Fixes.** Backfill concurrency cut, then backfills made to slow down under database load;
  the troubled database doubled in size; one busy shard moved to a cluster of its own; load
  shedding and isolation between customers added; the slot dropped and the alert corrected
  `[verified: read in source]`.
- **Their own lesson.** Migrating during a seasonal lull hid the risk until normal peak traffic
  returned; the report says the team "may have been overconfident" and should judge each change
  under peak load `[verified: read in source]`.
- **Why it matters for the page.** It is a dated, first-party case of every claim in the
  written notes' section 2.6: copying is load, shards are not isolated if they share a pool or
  a cluster, and a lull is the wrong time to conclude a move is safe.

### I2. Shopify, one shard down made actions unavailable everywhere (described 2018, period 2015 to 2016)

- After sharding in 2015 the codebase contained loops that ran an action against every shard.
  If any shard was down, that action failed for the whole platform, and the exposure grew with
  each added shard. The fix was structural: each unit of work is assigned to exactly one
  isolated group of datastores, and nothing is allowed to reach across (W5)
  `[verified: read in source]`. No dates or durations of specific outages are given.

### I3. Slack, shards overwhelmed by single organisations (described 2018 and 2020)

- Recurring postmortems in which one shard was swamped by activity inside one large
  organisation, such as bulk provisioning of users or deletion of channels (T1). The written
  post adds that the largest customers' shards had reached the largest hardware, and that a
  shard outage was a full outage for every customer on it (W4). Fix: re-keying on a new routing
  layer over three years (W4) `[verified: read in source]`.

### I4. Cash App, shard splits that relieved less load than expected (2018)

- Not an outage but a measured failure of the plan. After splits, the smaller shards carried far
  more queries than their share of data implied. The cause was queries without the key, a
  quarter of all traffic, which every shard must answer. Fix: add the key to queries, and add
  lookup indexes where the key cannot be known (W8) `[verified: read in source]`.

### I5. Google's advertising backend, a resharding that took over two years (before 2012)

- The team then avoided further resharding by moving some data to another store, which cost it
  transactions and the ability to query all data together; it later left sharded MySQL
  altogether (W1) `[verified: read in source]`.

### I6. Intercom, disk I/O saturation on replicas during a migration to a new sharded platform (June and July 2024)

- While moving a critical database, replicas hit their provisioned I/O limit at peak, causing
  slow service in two months; adding replicas took hours to catch up. The stated lesson is that
  scaling under pressure is slow (W11) `[verified: read in source]`. Relevance is partial: it is
  a migration incident, not one caused by sharding itself.

---

## 4. Numbers

All read in source text in this session unless marked.

| Number | Context | Source, date |
|--------|---------|--------------|
| 19 shards across 7 databases | Buildkite after about two years of work | I1, 2025-01 |
| Load on the original database cut by more than 50% | After moving the largest customers, early 2024; the docs page says they were about half its load | I1, I1a |
| About 30 minutes of planned downtime per customer in a two-hour window | Buildkite's customer migrations, December 2024 to March 2025 | I1a |
| First phase of a migration batch: one hour (07:00 to 08:00 UTC) | 5 January 2025 | I1 |
| Four periods of degradation over about 78 hours, three becoming outages | 5 January 13:30 UTC to 8 January 19:30 UTC | I1 |
| One database at 3 to 4 times the load of any other | At peak, traced to per-shard connection limits | I1 |
| One shard roughly 5 to 10 times busier than the others | Slack, one historical day; the speaker's approximate reading of a chart not seen | T1, 2018 |
| More than 5 million queries per second; more than 2,000 shards; petabytes of data | Stripe's document database fleet as stated in the talk | T2, talk given 2025 |
| Traffic switch takes from milliseconds to at most 2 seconds; failed requests succeed on retry | Stripe's chunk migration | T2 |
| Shards of tens of terabytes | Stripe, before adding shards | T2 |
| 6,000 plus shards | Said in passing in the Vitess talk about deployments; what is being counted was not clear from the passage read. Do not use. | T3, 2018 |
| 2 billion queries per day | Box, from the talk summary only | T4 |

`[derived]` Buildkite's incident window, 13:30 on the 5th to 19:30 on the 8th, is 78 hours.
`[derived]` Buildkite's 19 shards on 7 databases average under three shards per database, which
is the arrangement that made a per-shard connection limit unsafe.

---

## 5. Watch or read next

None of these was watched. Recommendations rest on the transcript or text read.

**Beginner friendly**

1. **Mike Demmer, "Scaling Slack"** (T1, 37:53 per InfoQ; transcript on the page). The database
   part is a plain account of a tenant key failing and what the finer key then cost. Read in
   part.
2. **Buildkite's January 2025 postmortem** (I1; a long status-page report). A clear timeline of
   how a shard migration goes wrong after it appears finished. Read in most part.

**Senior**

3. **Jimmy Morzaria, "Stripe's DocDB"** (T2, 43:50 per InfoQ; transcript on the page). The most
   detailed description read of a no-downtime chunk move, including the versioned route check.
   Read in part.
4. **Sugu Sougoumarane, "Massively Scaling MySQL Using Vitess"** (T3, 51:18 per InfoQ;
   transcript on the page). The marketplace example makes the "one table, several owners"
   problem concrete. Read in part; the demo was not read.
5. **Tamar Bercovici, "One to Many: The Story of Sharding at Box"** (T4, 41:00 per InfoQ). Listed
   only because its summary matches this page's question exactly. Not read beyond the summary,
   so this is a lead, not an endorsement.

---

## 6. Open items for the fact checker

- I1: re-read the sentence on per-shard against per-cluster connection limits and the "3-4x"
  figure. Confirm "19 shards across 7 databases".
- I1a is an archived announcement written before the migrations; it states intent ("will
  migrate"), not outcome.
- T1: the "5 to 10 times" figure is the speaker's hedged reading of a slide. If used, it must
  carry that hedge.
- T2: the scale figures are the speaker's statements at the 2025 conference. The talk describes
  a patched fork of the database; behaviour does not transfer to the stock product.
- T3: the "6,000 plus shards" remark is ambiguous and is marked do not use.
- Two numbers seen **only in search digests** and therefore not verified and not used: a size
  and shard count for Etsy's fleet, and a 71-minute duration for an Intercom outage. Neither
  first-party page could be read.
- Section 3 incidents I2 to I5 rest on written sources; their access levels are in
  `written-sources.md`.

---

## 7. Could not source

- A first-party postmortem of data loss or misrouting caused by a shard cutover. None was found
  that could be read.
- Any talk transcript on sharding Postgres specifically.
- A first-party account of a team that sharded too early.
- The Figma, Notion, Pinterest and Etsy accounts (refused or forbidden; see the written notes).
