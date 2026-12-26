FAIL

# Fact check 3: news-feed (content/cases/news-feed.md)

Checked 2026-12-26. Narrow scope: new or changed numbers since round 2 (redone with python3), and whether the brief, sizing, later steps, diagrams and Check yourself answers agree and support the choice of hybrid. Sources and links were not reopened.

Counts (20 items): supported 0 (no source claims in scope), own inference that holds 14, supported with a wording fix 3, not supported 3, could not verify 0.

## Claims

| # | Claim | Where | Verdict | Check | Fix |
|---|---|---|---|---|---|
| 1 | Pull: 35 cores, 1.6 GB a day, 11.2 GB for 7 days | Alt 2 | own inference, holds | 34.7; 11.2 | - |
| 2 | Hybrid: 6 lists 0.03 ms, about 1 core; 516,000 inserts; 39 machines | Third design, table | own inference, holds | 1.04; 515,625; 38.4 | - |
| 3 | 10x: 112 GB, about 350 cores; 384 machines, 10 cores | Table | own inference, holds | 112; 347; 384; 10.4 | - |
| 4 | Split index: "each read waits for the slowest of many machines" | Side by side | not supported | 112 GB / 100 GB = 1.12, so two shards before overhead, not many | See fix 1 |
| 5 | "At 100 million users, pulling is cheaper... But the brief asks for ten times that", so hybrid | Side by side | not supported | At 10x the page's own table still has pull far cheaper: about 350 cores and no timeline store, against 384 machines plus queue and workers. See below | See fix 1 |
| 6 | "Timelines split by reader, so a read still asks one place for most of its feed" | Side by side | supported with a wording fix | True for gathering IDs only. The same read then does 30 post lookups and per-author block lookups across shards (Steps 5, 6), which pull would also do | Say "for most of its IDs", and do not present it as removing fan-out from reads |
| 7 | Meta 2015 gathers across many machines at read time | Side by side | supported with a wording fix | Supported in round 1, but it shows read-time gathering working at large scale. Placed after "waits for the slowest of many machines" it reads as support for rejecting pull | Say so plainly, or move it to Alt 2 |
| 8 | Threshold: 100,000 / 484,000 = about 0.2 s | Choose the threshold | own inference, holds | 484,375 spare; 0.21 s. Computed at 1x; at 10x peak inserts (5.2M) exceed the stated 1M/s, which assumes capacity is added | Say "at today's size" |
| 9 | Alt 1: 311,000 spare, 96 s | Alt 1 | own inference, holds | 96.5 | - |
| 10 | 500M follows, 5 per user, 57,870 lookups, 12.8 MB | Third design | own inference, holds | python3 (lookups are an average, the table is peak; correctly not mixed) | - |
| 11 | Staleness 60 + 5 = 65 s posts, 60 s the rest, 5 s normal delete | Step 6 | own inference, holds | Agrees with Step 1 "about a minute" and Step 5's 5 s copy | - |
| 12 | Lease 30 s, token, replaced rebuild discards | Step 8 | own inference, holds | Matches rebuild.svg | - |
| 13 | 1 in 39: 890 reads/s, 178,000 lookups; all lost 6.9M | Step 8 | own inference, holds | 890.3; 178,063; 6.94M | - |
| 14 | 10x section: 115,741; 1.7M/5.2M; 128 MB; 10.4M | Ten times | own inference, holds | 1.72M; 5.16M | - |
| 15 | 100x section: 17M/52M; 3.5M; 5.7M saved, 58M added; 9.6 TB; 690M | Hundred times | own inference, holds | 17.2M; 51.6M; 5.73M; 57.7M to 57.9M; 694M | - |
| 16 | Prompts give insert capacity and merge time | Step 3 | own inference, holds | Both inputs appear before they are used | - |
| 17 | Diagrams (skew, write path, rebuild, Mermaid) match the text | Steps 2, 4, 5, 8 | own inference, holds | Values and paths agree | - |
| 18 | Answer 1: pull reads "from an index that outgrows one machine" | Check yourself | supported with a wording fix | At the stated 100M it is 11.2 GB and fits; it outgrows only at 10x (112 GB) | Add "at ten times this size" |
| 19 | Answer 2: 5,000 cap, "Push for everyone ... no burst to justify a second path" | Check yourself | not supported | The page's verdict is that pull wins near this size ("If your product will stay near this size, pull"). The missing burst rules out the second path, but does not choose push over pull. The question gives no size | See fix 2 |
| 20 | Hidden mistakes and scale answers, reworded headings and summaries | End | own inference, holds | No conflict with the steps | - |

## Why the choice does not follow

The page rejects pull at 10x on one ground: a 112 GB index does not fit a 100 GB machine.

- The margin is 12%. It rests on a 7-day window chosen by the page (6 days is 96 GB) and on the 100 GB machine size given for the timeline store.
- Overflowing means two shards (more with real overhead, which the page does not estimate). A read then asks two shards, plus replicas. That is not "many machines".
- The hybrid needs 384 machines for timelines alone. The page shows nothing near that for pull. Its 350 cores would be about 11 machines at an assumed 32 cores each (my assumption; the page gives no core count).
- "Ten times the users" therefore does not show pull losing. A staff engineer would choose pull from these numbers.

## Fixes that block a pass

1. Make the choice follow from shown numbers. Size pull at 10x properly (index bytes with overhead, shards, replicas, bytes read and network per read, machines) and set it against the hybrid's 384 machines plus workers. Include whatever actually makes pull lose, such as the memory traffic of merging 200 lists or measured tail latency. If nothing does, choose pull, or say the hybrid is taught for a stated reason other than these numbers. Delete "many machines" unless the shard count supports it.
2. Answer 2: make it depend on size, for example "No second path is needed. Between push and pull, size pull first: near or below this product's size it may be simpler. If you push, the largest job is 5,000 inserts."

## Wording fixes (do not block)

Items 6, 7, 8 and 18. Also the table is headed "At peak" but its 112 GB row is storage, not a peak rate.

## Ledger and links

Not rechecked (outside scope). "The side-by-side comparison" is listed under Our own reasoning.

## Not checked

Phone rendering. External sources, unchanged since round 2.
