FAIL

# Fact check 4: news-feed (content/cases/news-feed.md)

Checked 2026-12-26, after the change to pull from an in-memory index. Sources were downloaded again and arithmetic redone with python3.

Counts (40 items): supported 13, supported with a wording fix 4, not supported 1, could not verify 0, own inference 22.

Every number on the page and in the three SVGs recomputes correctly. The failure is one sentence the new pick contradicts, and one missing ledger row.

## Claims

| # | Claim | Where | Verdict | Source and check | Fix |
|---|---|---|---|---|---|
| 1 | It wins when follower counts have a ceiling | Step 3, Alt 1 | not supported | The page's own table has pull at 36 machines against 384 for stored timelines, and that gap is memory, not burst. Check yourself 2 says a cap makes push 'safe, not automatically better'. | 'A cap on followers makes it safe: the burst is gone.' |
| 2 | ScyllaDB stores on disk | What this does not settle | supported with a wording fix | ScyllaDB's own pages (scylladb.com/product/technology/, /glossary/sstable/): memtable in RAM, flushed to SSTables on disk, with a row cache. True, but no ledger row and not in the research notes. | Add a ledger row (ScyllaDB, architecture page, partial read) and a notes entry. |
| 3 | Bluesky's timelines are in ScyllaDB, per Jaz | same | supported | Jaz: Timelines table sharded by user in ScyllaDB, replicated. | - |
| 4 | Disk 'needs far fewer machines and might close the gap; not sized' | same | supported with a wording fix | Unsized, so 'needs' is too firm. Disk must still hold 38.4 TB and take about 15M row writes a second. | 'may need far fewer machines' |
| 5 | Bluesky pushes; a reference inserted into every follower's timeline (2025) | Alt 1 | supported | Jaz, Timeline Fanout section. | - |
| 6 | Burst: 3M inserts/s plus 689,000, about 3.7M | Alt 1 | own inference | 3.69M. | - |
| 7 | Alternative 2 'is the usual answer' | Alt 2 | supported with a wording fix | No ledger source says what is usual. | 'It is the familiar answer' |
| 8 | 10x hybrid: 1,718,750; 5.2M peak; 38.4 TB; 384; 5 large lists; 10 cores | Alt 2 | own inference | 11,574 x 148.5 = 1,718,750; 5.16M; 384; 10.4. | - |
| 9 | Feeding Frenzy: per pair, per reader, weighed by cost; Yahoo! Research and Princeton, 2010 | Alt 3 | supported | Lemmas 1 and 2, Theorems 1 and 2. | - |
| 10 | Why Alt 3 loses: needs measured rates and costs | Alt 3 | own inference | Holds. | - |
| 11 | 112 GB, 2 shards of 56 GB | The pick | own inference | 1e9 x 16 x 7 = 112 GB. | - |
| 12 | 347,222 reads/s; 347 cores; 174 a shard | The pick | own inference | Correct with the assumed 1 ms. | - |
| 13 | 18 copies, 36 machines; 30%, 45%, 49% busy | The pick | own inference | 30.2%, 45.3%, 49.4%. | - |
| 14 | 30M account's post is one ID in each copy | The pick | own inference | Each copy of its own shard. | 'in each copy of its shard' (optional) |
| 15 | Table: 18/3 copies; 36/384 machines; 2/38.4 TB; 347/10 cores; 34,722/5.2M; 0.9/0.4 GB/s; 2/1 shards; 2%/1% | Side by side | own inference | 2,016 GB; 0.89 GB/s; 0.17 + 0.25 = 0.41 GB/s; 1.99%. | - |
| 16 | 2,560 bytes a read; 480 bytes; writes 5.2M x 3 x 16 | Side by side | own inference | 1,600 + 960; 30 x 16; 0.25 GB/s. | - |
| 17 | About a tenth of the machines; no fan-out jobs; 96 machines at 200 entries | So we pull | own inference | 9.4%; 9.6 TB = 96. The 96 is push plus pull. | 'push plus pull still needs 96' (optional) |
| 18 | Meta described a feed service gathering at read time, 2015 | So we pull | supported | Multifeed: aggregators fan out to all leaves, about 20 in a replica, recent actions held in memory. | - |
| 19 | Merge can get about 12 times dearer: 4,096 cores, 12 ms | When to take hybrid | own inference | 384 x 2/3 x 32 x 0.5 = 4,096; 11.8 ms. | - |
| 20 | 90 days: 1.44 TB, 26 shards, 78 machines, 23% slow | When to take hybrid | own inference | 25.7; 78; 23.0%. Processors 21% busy with a zone lost. | - |
| 21 | 230,000 / 11,574 = 20 inserts; 200 lookups; 1.28 TB; 11.2 GB | Step 2 | own inference | 19.8; correct. | - |
| 22 | Mastodon keeps newest 800 entries | Step 2 | supported | feed_manager.rb MAX_ITEMS = 800. | - |
| 23 | Index path, outbox, sets; own-posts query 347,222/s | Step 4, write-path.svg | own inference | Matches diagram and alt. | - |
| 24 | 1.04M post lookups, 10,400 to store; 30 per shard, cursor | Step 5, Mermaid | own inference | 1,041,660; 10,417; diagram matches text. | - |
| 25 | X checks visibility per post and viewer | Step 6 | supported | README request path and visibility filtering. | - |
| 26 | Block lookups 1.04M; 10,000 hot reads; 65 s bound | Step 6 | own inference | 0.3 x 34,722 = 10,417. | - |
| 27 | Ranking: 17,600 bytes, 6.1 GB/s; 17.4M; 174,000; 6.9M; 16 GB | Step 7 | own inference | 6.11; 17.36M; 173,611; 6.94M; 16.0. | - |
| 28 | Meta 2021: about 500 reach the heavy model | Step 7 | supported | Pass 0 selects about 500. | - |
| 29 | Rebuild: 56 GB in about a minute; 3.5 billion IDs, an hour; other shard | Step 8, rebuild.svg | supported with a wording fix | Arithmetic right (56 s, 3,500 s), but these are ten-times figures and the step does not say so; today there is one 11.2 GB shard. | Open with 'At ten times the users'. |
| 30 | 10,000 follows cost 50 ms | Step 8 | own inference | Correct. | - |
| 31 | Bluesky drops writes; Mastodon pushes to accounts seen within 7 days | Step 8 | supported | Jaz; activity.rb USER_ACTIVE_DAYS 7. | - |
| 32 | Hachyderm, December 2022 | Failures | supported | Queue latency; cause suspected to be usage plus queue priority. | - |
| 33 | mastodon.social, about eight days, early 2025 | Failures | supported | 28 January to 5 February; some clients; Redis replaced. | - |
| 34 | Threads follow backlog | Failures | supported | Transcript: millions waiting; system redesigned across workers. | - |
| 35 | Jaz: fan-out 5 to 10 minutes, then under 10 s | Failures | supported | Results section (P99 full post fan-out). | - |
| 36 | 10x section: one shard today, 35 cores, 6 copies; 36; 10.4M | Ten times | own inference | 34.7; 4 copies left at 27% busy. | - |
| 37 | 100x: 1.12 TB, 20 shards, 3.5M, 3,472 cores, 360, 18%, 11,200 bytes, 39 GB/s, 4 GB/s, 384, 52M, 690M | Hundred times | own inference | 1.12; 20; 173.6; 360; 18.2%; 38.9; 1.67 + 2.48; 384; 51.6M; 694M. | - |
| 38 | Skew chart and alt: 0.01% of posts, 25% of inserts | skew.svg | own inference | 49.9%, 24.9%, 25.2%. | - |
| 39 | Check yourself 1 to 3 | End | own inference | 384 against 36; answers 2 and 3 agree with the steps. | - |
| 40 | Opaque token; offset against cursor | Ledger, Step 5 | supported | X docs: tokens are opaque strings. Slack: offset and cursor sections. | - |

## Fixes that block a pass

1. Item 1: replace "It wins when follower counts have a ceiling."
2. Item 2: add the ScyllaDB source to the ledger and the research notes.

## Wording fixes (do not block)

Items 4, 7 and 29; items 14 and 17 are optional.

## Ledger findings

- "A database that stores on disk" has no ledger row (item 2). It is true; read by this check at partial read.
- The other rows match the research notes' access levels. The Meta 2015 row supports the pull pick as stated. No talk is implied to have been watched. Nothing rests on model memory or a secondary summary apart from the gap above.

## Link findings

All external links returned 200 (Mastodon and X checked at the repository pages and raw files). All internal links point to published pages.

## What could not be checked

Phone rendering, and figures in the PDF and in Jaz's graphs. The 1 ms merge, 1 in 100 slow calls and machine size are the page's labelled assumptions.
