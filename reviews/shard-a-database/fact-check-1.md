# Fact check 1: shard-a-database

**Verdict: FAIL**

Two claims are `not supported`. One is in the body: the page says the rows
of GitHub's moved tables "were not split", and the post does not say that.
One is in the ledger: it says the name "directory" is ours, and Microsoft's
page gives that name itself. Thirteen more claims are true but overstate,
drop a condition or blur who said it. Every sum is right, the chart matches
the sums, every link resolves, and nothing on the page rests on a refused
source. All fixes are short and none is longer than what it replaces.

Checked 2026-12-25 by a fresh checker. All 21 cited sources were downloaded
again, one plain request each, under the tool's default client name, and
read as text. The robots file of every host was read first; none refuses
the paths used. The research notes were used only to find passages.

| Verdict | Count |
|---|---|
| supported | 62 |
| supported with a wording fix | 13 |
| not supported | 2 |
| could not verify | 0 |
| own inference, holds and is labelled | 16 |
| Total | 93 |

## Fixes

Line breaks inside the "Replace" text follow the page's wrapping; match on
the words. Each "With" is no longer than its "Replace".

### Blocking

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| N1 | "Try the cheaper moves first", GitHub paragraph | `The rows of those tables were not split.` | `It reports no row splits for them.` | The post never says these tables were left unsharded. It says GitHub "also use[s] horizontal partitioning (aka sharding)" and does not say on which tables. |
| N2 | Ledger, Microsoft row | `the lookup strategy, which we call a directory` | `the lookup or directory-based strategy` | Microsoft's page says the lookup strategy is "also called the directory-based strategy". The name is the source's, not ours. |

### Wording fixes (do not block, must be applied or answered)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| W1 | Short answer | `The accounts we read took one to three years.` | `The accounts we read took a year or more.` | Cash App's year ends at its first cutover, which moved tables and split no rows; it was still splitting a year later. Slack's three years ends at 99%, not at the finish. Both are lower bounds. If applied, change the ledger's `"one to three years" as a summary` to `"a year or more" as a summary`. |
| W2 | "In plain words", first paragraph | `says write capacity grows only by splitting` | `lists only splitting to add write capacity` | The Vitess page has a table of sharding actions by need. For more write capacity it lists "Split shards". It does not say nothing else can raise it, and the page's own rule says scale up first. |
| W3 | "The key is whoever owns the rows" | `a company, an account, a shop` | `a company or an account` | The sentence reports Citus. Its list is company, account, organisation or customer. "A shop" is ours. |
| W4 | "Rough numbers", after the chart | `it found in 2018 that` | `it wrote in 2018 that` | The post is dated December 2018. It gives no date for the measurement. |
| W5 | "Rough numbers", how long it took | `to move 99% of its query load to finer keys` | `to move 99% of its query load to Vitess` | Slack says Vitess serves 99% of query load. It does not say all of that load is keyed more finely; its keyspaces scale by users, teams and channels. |
| W6 | "One customer outgrows its shard" | `Each user now depends on many shards, so failures spread wider.` | `A user now depends on many servers, so failures spread wider.` | In the transcript this is said in the message-service part, of message servers and "backend servers", not of database shards. |
| W7 | "One shard down stops a feature for everyone", defence | `one shard and its other stores` | `one shard and its datastores` | On a page about a shop platform, "stores" reads as shops. Shopify's unit is a shard with its other datastores. |
| W8 | "Moving data overloads the shard it moves to" | `moving during a holiday lull had hidden the risk` | `moving in a seasonal lull had hidden the risk` | The report says "seasonal low period". "Holiday" is our gloss. In the ledger, `the holiday lull` becomes `the seasonal low`. |
| W9 | "Build it or adopt it" | `Intercom wrote that in 2019 it tried Vitess and a design of its own in production, and built its own, preferring a small design it fully understood.` | `Intercom wrote that it tried Vitess and a design of its own in production, and in 2019 chose its own, a small design over a complex tool.` | The 2020 post dates the start to late 2018 and gives no year for the trial. "2019" comes from the 2024 post and is the year of the decision. "Fully understood" is not in the post; it says a minimal solution, not a small slice of a complex tool it would have to learn. |
| W10 | "Build it or adopt it" | `By late 2023 its review listed downtime for maintenance, load on product teams and slow table changes, and it began moving to a managed Vitess.` | `In late 2023 its review listed downtime for maintenance, load on engineers and slow table changes; in 2024 it chose a managed Vitess.` | The review was "in late 2023". The decision to move was "earlier this year" in a post of October 2024. The load named is on engineering teams. |
| W11 | "What 'no downtime' means" | `Every move we read has one shape.` | `The moves we read share a shape.` | Not every account has all six steps. Cash App says its first cutover could not be undone without heavy data loss. The Citus passage read shows no comparing and no way back. In the ledger, `"every move we read has one shape"` becomes `"the moves we read share a shape"`. |
| W12 | "What 'no downtime' means" | `says two seconds of blocked writes` | `caps blocked writes at two seconds` | The manual sets a maximum: it "sets the max number of seconds to block writes to two seconds". |
| W13 | "Re-splitting can cost too much to repeat" | `giving up transactions and whole-data queries there` | `which weakened transactions and whole-data queries` | The paper says the other store "compromised" both. It does not say they were given up. |

### Wording that follows a source closely

A program compared the page with every source for shared runs of five or
more words. Apart from titles and the one marked quotation, it found two.

| # | Where | Replace | With | Source's run |
|---|---|---|---|---|
| C1 | GitHub paragraph | `with half the average load on each host` | `with hosts half as loaded on average` | "the average load on each host" |
| C2 | "What 'no downtime' means", and the ledger's Vitess row | `a few seconds of read-only time` | `read-only time of a few seconds` | "a few seconds of read-only" |

Two more sentences share no run of five words but keep the source's
sentence shape. They are attributed, so they are optional:

| # | Where | Replace | With |
|---|---|---|---|
| C3 | Citus filter test | `Then ask of each query whether it would still work with a filter on that id added to every table.` | `Then test each query: add a filter on that id to every table it reads. Does it still work?` |
| C4 | Shopify loops | `With any one shard down, such an action failed for the whole platform,` | `With one shard down, such an action broke for every shop,` |

### Ledger fixes

| # | Row | Replace | With | Why |
|---|---|---|---|---|
| L1 | Intercom 2020 | `trying Vitess and its own design in 2019 and building its own` | `trying Vitess and its own design, then building its own` | The 2020 post has no "2019". |
| L2 | Intercom 2024 | `Going live in 2020; the late-2023 review and the move to a managed Vitess` | `Deciding in 2019; live in 2020; the late-2023 review; managed Vitess` | The 2019 decision is stated here. |
| L3 | Slack 2020 post | `re-keying by channel and user; three years, 2017 to late 2020, and 99% of query load` | `the wish to key by channel; three years, 2017 to late 2020; 99% of load on Vitess` | The post names the channel key. Keying by user is in the talk. Goes with W5. |
| L4 | Square, "Sharding Cash" | `the customer row and the rows that hang off it` | `the customer as the unit, fully safe inside` | This post names the customer as the unit and says transactions inside it are fully safe. |
| L5 | Square, "Cross-Shard Queries" | `full guarantees inside one unit` | `the unit as a row and its rows` | This post defines the unit as one row and its rows. It says nothing of transaction guarantees. |

L4 and L5 only swap two entries that sit in each other's rows.

## The writer's questions, answered

- **Code host, two years.** Supported. In 2019 the main cluster answered
  950,000 queries a second on average; in 2021 the clusters holding the
  same tables answered 1,200,000, and "the average load on each host
  halved". The post's opening also says "a 50% load reduction". The
  sentence before it on the page fails (N1).
- **Outage account.** Supported. The report names "connection exhaustion"
  in the database pooling tier and thread pool exhaustion in the Agent API
  tier, "the latter of which led to impact across all shards". The first
  period began on 2025-01-05 and the last ended on 2025-01-08. Only
  "holiday" needs a fix (W8).
- **Four years in sequence.** 2020, late 2023 and 2025 hold. 2019 is the
  year of the decision, not of the trial (W9), and the move to the managed
  product was decided in 2024 (W10).
- **The "quarter" and its year.** The quarter holds: scatter queries were
  25% of database traffic, found by tooling over the router's query plan
  statistics. The year of the measurement is not given (W4).
- **One shard and the other stores.** The source supports a request being
  assigned to one pod, a shard with its other datastores, by a rule in the
  load balancer. The page's word "stores" misleads (W7).
- **Two seconds.** In the manual, as a maximum (W12).
- **"Table group".** Ours. No source read uses the term; a search of all
  21 texts finds none. GitHub's name is "schema domain". The label on the
  page and in the ledger is right.
- **"Adopt".** An ordinary verb that Intercom's posts also use ("adopt
  Vitess"). The pairing "build it or adopt it" and the advice are ours and
  are labelled so. No fix.
- **Directory against hashing.** The contrast is ours and is labelled.
  Microsoft says the lookup strategy gives "more control" and that a hash
  routes "without maintaining a map"; it does not draw the contrast. The
  word "directory" is Microsoft's (N2).
- **One to three years.** Cash App: late 2016 to a first cutover in
  November 2017, about a year, and that cutover moved tables. Intercom:
  "almost exactly 18 months" from first code to go-live. Slack: began 2017,
  "exactly three years" later at 99%, post dated 1 December 2020. The
  figures under "Rough numbers" carry their conditions. The short answer's
  summary claims more than they give (W1).

## Sums and the chart

Every sum was redone by hand.

| Sum on the page | Check |
|---|---|
| 6,400 × 0.1 = 640 | right |
| 6,400 − 640 = 5,760 | right |
| 5,760 ÷ 4 + 640 = 1,440 + 640 = 2,080 | right |
| 6,400 ÷ 4 = 1,600 | right |
| two shards 3,520 | 2,880 + 640, right |
| eight shards 1,360 | 720 + 640, right |
| 5,760 ÷ 16 + 640 = 360 + 640 = 1,000 | right |
| 6,400 ÷ 1,000 = 6.4 | right |
| Q2: 96 is not twice 64 | twice is 128, right |
| Q3: k ÷ 4 + (1 − k) = 0.4, k = 0.8, a fifth | 1 − 0.75k = 0.4, right |

`load-on-each-shard.svg`: the scale is 200 units for 6,400, so 32 queries
a unit. The no-key part is 20 wide in every bar, which is 640. The keyed
parts are 180, 90, 45, 22.5 and 11.2 wide: 5,760, 2,880, 1,440, 720 and
358. The last is 360 rounded to one decimal of a unit. The labels read
6,400, 3,520, 2,080, 1,360 and 1,000 and match the page. The chart says
"Our illustrative values. Not measured.", its description says the same,
and so does the caption. "Under a sixth" in the description is right:
1,000 is 6,400 ÷ 6.4.

## Pictures, table, examples and scenarios against the sources

Source pictures were not seen in this check either. The comparison is with
the sources' text, captions and picture descriptions.

- **`move-tables-or-shard-rows.svg`.** Our own. No source text describes a
  picture with this layout or these values. Microsoft's picture
  descriptions use tenants 55 and 56 and shards A, B, C, N. Cash App's
  example uses a dinosaur id of 32 on shard B. Shopify's uses pod 42.
  The page's sender numbers and shard numbers match none.
- **`when-to-shard.svg`.** Our own. No source has a decision flow.
- **`load-on-each-shard.svg`.** Our own numbers and drawing. The idea that
  each shard still takes every keyless query is Cash App's, and the page
  credits it. The post's two charts show measured rates; this chart does
  not redraw them. The shard counts 2, 4, 8 and 16 also appear in the
  post ("two or four or even eight shards", and a caption about 16), but
  these are plain doublings.
- **The table.** Our own. No source has one like it.
- **Worked example.** Our own values. Cash App's illustration uses 10,000
  scatter queries a second and 70%; the page uses neither.
- **Tracker example (tracking number without sender id).** Our own, on the
  handbook's running example. It has the same shape as Cash App's lookup
  by egg id, and as an agent token in the Buildkite report that carries no
  shard. Neither's values or wording are used.
- **Self-check 2 (clinics).** Our own. No source has these values.
- **Self-check 3 (four shards at 40%).** Said plainly: this follows the
  shape of Cash App's account, where shards holding a quarter of the data
  were nowhere near "the 1/4 you would expect". The name is removed, but
  the values are ours (four equal shards, 40%, a fifth), the source gives
  no percentage, and the body credits Cash App for the reasoning. It tests
  the page's own sum. No fix required.

## Claims

Sources: SQ1 "Sharding Cash"; SQ2 "Cross-Shard Queries & Lookup Tables";
GH the GitHub post; IC1, IC2, IC3 the Intercom posts of 2020, 2024, 2025;
SL the Slack post; T the talk transcript; SH1, SH2 the Shopify posts of
2018 and 2021; BK the Buildkite report; V1, V2, V3 the Vitess pages on
sharding, distributed transactions and Reshard; C1d, C2d, C3d the Citus
pages in ledger order; MG MongoDB; MS Microsoft; AWS; SP Spanner.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The rule: full and no machine twice as big; table groups first; shard by owner's id once queries name it | Summary, short answer | own inference, labelled | Ledger and "The table is our rule" | |
| 2 | Accounts took one to three years | Short answer | wording fix | SQ1, IC1, SL | W1 |
| 3 | The key is very hard to change | Short answer | supported | MS shard key selection; SP | |
| 4 | Keyed request reaches one machine, unkeyed asks all | Before you read | supported | The partitioning page | |
| 5 | Step 29's rule | Before you read | supported | The scale-up-or-out page | |
| 6 | Transaction: all-or-nothing in one database | Before you read | supported | The transactions page | |
| 7 | Vitess is a sharding layer for MySQL; write capacity only by splitting | In plain words | wording fix | V1 table of needs and actions | W2 |
| 8 | A shard has the same tables, its own primary and replicas, part of the rows | In plain words | supported | V1: "identical schema"; one primary and many replicas | |
| 9 | Shard and shard key are the usual words | In plain words | supported | MS: shard key "sometimes referred to as the partition key" | |
| 10 | Tracker shards by sender; router reads the sender id | In plain words | own inference, labelled | Ledger, last item | |
| 11 | First picture and caption | In plain words | own inference, labelled | Caption | |
| 12 | A tracking number alone names no shard | In plain words | own inference, labelled | Follows from 10 | |
| 13 | Cash App's earlier moves: caching, old data out, replicas, bigger hardware | Cheaper moves | supported | SQ1: "caching, moving out historical data, replica reads, buying expensive hardware" | |
| 14 | Steps 27 to 29 covered three of those | Cheaper moves | supported | Topic map | |
| 15 | GitHub grouped tables, checked for crossing queries and transactions, moved groups off the main cluster | Cheaper moves | supported | GH: schema domains, two linters, 130 tables moved | |
| 16 | The rows of those tables were not split | Cheaper moves | **not supported** | GH does not say it; it also uses horizontal sharding, tables unnamed | N1 |
| 17 | More queries in 2021 than 2019, half the average load per host | Cheaper moves | supported | GH results list | C1 |
| 18 | "Table group" is our name | Cheaper moves | own inference, labelled | No source uses it; GH says "schema domain" | |
| 19 | The test and the table are ours; no source gives a threshold | One test | own inference, labelled | None found in any text read | |
| 20 | Intercom: about two years of room, began at once, about 18 months | One test | supported | IC1: "probably had two years"; "almost exactly 18 months" | |
| 21 | Do not wait; move to a larger machine meanwhile | One test | own inference, labelled | Ledger | |
| 22 | Citus: name the customer: a company, an account, a shop | The key | wording fix | C1d: company, account, organisation or customer | W3 |
| 23 | Sources call it a tenant | The key | supported | C1d, MS | |
| 24 | Citus's filter test | The key | supported | C1d multi-tenant section | C3 |
| 25 | Cash App's unit: a customer row and its rows; full promise inside | The key | supported | SQ2 entity group; SQ1 "fully ACID" inside a customer | |
| 26 | Microsoft: key never changes, many values, even spread | The key | supported | MS: "immutable, has high cardinality, distributes data and load evenly" | |
| 27 | Citus: few huge tenants, most small; a function isolates one | Two cases | supported | C2d tenant isolation | |
| 28 | A directory is a table from key to shard; hashing alone cannot place one customer | Two cases | supported; the contrast is own inference, labelled | MS lookup strategy; "more control" | |
| 29 | Too big for the largest machine: a finer key, as Slack found | Two cases | supported | SL: shard "reached the largest available hardware" | |
| 30 | A keyless query goes to every shard: a scatter query | Two cases | supported | SQ2 | |
| 31 | Cash App's two fixes: add the key, or a lookup table | Two cases | supported | SQ2 | |
| 32 | The tracker needs tracking number to sender id | Two cases | own inference, labelled | Follows from 31 | |
| 33 | AWS: a separate system fed from every shard | Two cases | supported | AWS: a warehouse holding data "from all database shards" | |
| 34 | Second picture; "No source states it" | One picture | own inference, labelled | Caption | |
| 35 | Citus joins on one machine only for rows sharing the key value | Costs | supported | C1d co-location. Small shared tables copied to every node are the exception; not needed here | |
| 36 | Vitess: transactions across shards in two forms | Costs | supported | V2 table of modes | |
| 37 | Citus rejects a primary key or uniqueness rule without the key | Costs | supported | C3d: "must include the distribution column" | |
| 38 | Microsoft: counters on separate shards can collide | Costs | supported | MS note on autoincrement | |
| 39 | Microsoft: schema changes, backups, monitoring per shard; a restored shard can disagree | Costs | supported | MS operational burden list | |
| 40 | Shopify shards by shop; shops grow unevenly; it keeps moving them (2021) | Costs | supported | SH2 | |
| 41 | Microsoft on changing the key, with quotation | Costs | supported | MS; the quotation is exact | |
| 42 | All sums | Rough numbers | supported | Redone, see above | |
| 43 | The chart | Rough numbers | supported | Recomputed from coordinates | |
| 44 | The reasoning is Cash App's | Rough numbers | supported | SQ2: "as your data shards, your scatter queries don't" | |
| 45 | Found in 2018, from router statistics, a quarter of traffic | Rough numbers | wording fix | SQ2: 25%; no date of measurement | W4 |
| 46 | Cash App: about a year, late 2016 to first split | Rough numbers | supported | SQ1: "back up to late 2016"; "One year later" | |
| 47 | Intercom: about 18 months | Rough numbers | supported | IC1 | |
| 48 | Slack: three years, 2017 to late 2020, 99% to finer keys | Rough numbers | wording fix | SL: 99% on Vitess | W5 |
| 49 | Smaller shards carried more than their share of data | How it fails | supported | SQ2 chart captions (text read, charts not seen) | |
| 50 | Cash App read the list from its router | How it fails | supported | SQ2 "Taking a Pulse" | |
| 51 | GitHub's checks: development, and sampling in production | How it fails | supported | GH: query linter in development and test; transaction linter in production, sampled | |
| 52 | Slack first kept each workspace on one shard | How it fails | supported | SL, T | |
| 53 | Demmer, 2018: single large organisations; a burst lands on one machine | How it fails | supported | T database section | |
| 54 | Slack re-keyed busiest data by channel and user | How it fails | supported | T: user tables by user id, channel tables by channel id | |
| 55 | Each user depends on many shards; failures spread wider | How it fails | wording fix | T message-service section | W6 |
| 56 | The channel list at login needs both keys | How it fails | supported | T: the sidebar at login | |
| 57 | Shopify: sharded 2015; loops over every shard; one down fails the action; more shards, worse | How it fails | supported | SH1 opening | C4 |
| 58 | Shopify assigns each request to one shard and its other stores before code runs | How it fails | wording fix | SH1 request lifecycle; SH2 pod definition | W7 |
| 59 | Buildkite moved customers in batches | How it fails | supported | BK background | |
| 60 | 5 January 2025: the backfill loaded the target more than any earlier move | How it fails | supported | BK first period | |
| 61 | Connections and shared threads ran out; every shard hurt | How it fails | supported | BK first period | |
| 62 | Trouble until 8 January | How it fails | supported | BK summary and last period | |
| 63 | Lesson: a holiday lull hid the risk | How it fails | wording fix | BK "Seasonal Load" | W8 |
| 64 | Backfills now slow under load; judge a move at peak | How it fails | supported | BK: "respect database load as backpressure"; "always evaluate changes under peak loads" | |
| 65 | Vitess's three modes | How it fails | supported | V2 | |
| 66 | Cash App refused transactions across shards for money | How it fails | supported | SQ1: they "can fail partially" | |
| 67 | Keep each transaction inside one key value | How it fails | own inference, labelled | Ledger | |
| 68 | Routing can live in three places; seniors disagree | Going deeper | own inference, labelled | Holds: SL, SQ1 and IC1 chose differently | |
| 69 | Intercom in 2019 tried both and built its own | Going deeper | wording fix | IC1, IC2 | W9 |
| 70 | Live in 2020 | Going deeper | supported | IC2: "completed in 2020" | |
| 71 | Late-2023 review; began moving to managed Vitess | Going deeper | wording fix | IC2 | W10 |
| 72 | 2025: further databases sharded in days | Going deeper | supported | IC3 | |
| 73 | A vendor's customer, mid-move, two largest databases to go | Going deeper | supported | IC3 closing | |
| 74 | Our advice is to adopt | Going deeper | own inference, labelled | Ledger | |
| 75 | Cash App: the picture of one database is "imperfect" | Going deeper | supported | SQ1 | |
| 76 | Every move has one shape, six steps | Going deeper | wording fix | SQ1 footnote; C2d; V3 | W11 |
| 77 | Vitess: a few seconds of read-only time | Going deeper | supported | V1 | C2 |
| 78 | MongoDB: two seconds of blocked writes | Going deeper | wording fix | MG | W12 |
| 79 | Cash App: under a second, first cutover, 2017 | Going deeper | supported | SQ1: "less than a second of downtime"; a year before November 2018 | |
| 80 | Different operations on different systems | Going deeper | own inference, labelled | Ledger | |
| 81 | Spanner paper, 2012: last re-split took over two years | Going deeper | supported | SP section on the advertising backend | |
| 82 | Growth held down with another store, giving up two things | Going deeper | wording fix | SP: "compromised" | W13 |
| 83 | Self-check 1 | Check yourself | own inference, labelled | Restates 1 | |
| 84 | Self-check 2 | Check yourself | own inference, labelled | Sum right | |
| 85 | Self-check 3 | Check yourself | own inference, labelled | Sum right | |
| 86 | Square posts: 5 and 8 minutes | Read next | supported | Both pages | |
| 87 | GitHub post: 10 minutes | Read next | supported | The page | |
| 88 | Demmer: 38-minute talk with a transcript | Read next | supported | 37:53; transcript on the page | |
| 89 | Buildkite: a long report | Read next | supported | The page | |
| 90 | Ledger access levels match the research log | Sources | supported | All 21 rows compared | L1 to L5 |
| 91 | "The lookup strategy, which we call a directory" | Sources | **not supported** | MS: "also called the directory-based strategy" | N2 |
| 92 | "Table group" is ours; GitHub has its own name | Sources | supported | GH | |
| 93 | What was left out, and that refused accounts support nothing | Sources | supported | The page names none of them | |

## Ledger findings

- Access levels match the research log for all 21 rows. No row claims
  more than was read. No talk is implied to have been watched.
- Nothing on the page rests on a source at `abstract only`, `secondary
  summary`, `model memory` or `could not access`. The refused company
  accounts are not named or used anywhere on the page. The company blog
  that an older step's notes had read, and that these notes record as
  refused, supplies nothing here. The Buildkite material comes only from
  its status site, whose robots file does not refuse; the planned-downtime
  figure from its docs folder is not used.
- Ledger rows that need a change: N2, L1 to L5, and the three ledger
  phrases tied to W1, W8 and W11.
- Read more fully here than the log records, so the level may be raised in
  this checker's name: the 2018 Shopify post (whole body, including the
  disaster-recovery part); the 2024 Intercom post (the migration
  challenges as well); the Buildkite report (the next-step items on
  cluster size, pooling and shard routing as well).
- The sentence under the ledger heading says pictures in the sources were
  not seen. That is still true after this check.

## Link findings

All 21 source links answer 200 and serve the work the ledger names, with
the stated authors and dates where the page shows them. The GitHub address
is served through a redirect to another host of the same owner; that
host's robots file has no rule against the path. The Spanner address
redirects to Google's static file host, which has no robots file. The four
"Read next" links are among the 21. The three internal links
(`../blocks/partitioning.md`, `../blocks/transactions.md`, `choose-ids.md`)
and the three image paths exist.

Robots files read: 13 hosts plus the two redirect targets. None names AI
clients for the whole site and none says no to AI training. One names AI
clients and disallows only reference and tool folders; the blog folder
used here is not among them.

## What could not be checked

- Pictures, charts and diagrams inside the sources. Only their captions
  and text descriptions were read. Claim 49 rests on caption text.
- The talk's video and slides. Only the official transcript was read.
- Whether the page's reading time of 11 minutes is right.
- The refused accounts, by rule. They were not opened.
