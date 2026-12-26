PASS

# Fact check 5: news-feed (content/cases/news-feed.md)

Checked 2026-12-26. Narrow confirming round: only the fixes for fact check 4 and the four small gaps in staff review 4. The rest of the page was not rechecked. The ScyllaDB and Jaz pages were fetched again.

Counts (12 items): supported 2, supported with a wording fix 1, not supported 0, could not verify 0, own inference 9.

| # | Item | Where | Verdict | Check | Fix |
|---|---|---|---|---|---|
| 1 | FC4 blocker 1: "A cap on followers makes it safe: the burst is gone." | Step 3, Alt 1 | own inference | Replaced as asked. No longer contradicts the pick or Check yourself 2. | - |
| 2 | FC4 blocker 2: ScyllaDB stores on disk; ledger row added | What this does not settle, Sources | supported | Architecture page, HTTP 200: writes go to a memtable in RAM, later flushed to disk for persistence; frequent rows are cached in memory. Timelines in ScyllaDB confirmed in Jaz. Row and "partial read" are honest. | - |
| 3 | Research note W15 | written-sources.md | supported | Present; access level matches the ledger. | - |
| 4 | "may need far fewer machines and might close the gap; we have not sized it" | What this does not settle | own inference | Properly hedged. | - |
| 5 | "It is the familiar answer." | Alt 2 | own inference | No longer claims what is usual. | - |
| 6 | Step 8 opens "At ten times the users, a shard is 56 GB." | Step 8 | own inference | 112 GB / 2 = 56 GB. 56 s at 1 GB/s; 3.5 billion IDs. | - |
| 7 | One ID "in each copy of its shard"; "push plus pull still needs 96" (both optional in FC4) | The pick, So we pull | own inference | 384 x 200 / 800 = 96. | - |
| 8 | Staff gap 1: own-post load on primaries, 347,222 a second, about 3 times the 104,000 cache misses, unsized | At ten times | own inference | 347,222 x 30 x 1% = 104,167; ratio 3.3. | - |
| 9 | Staff gap 2: local copies last 5 s "from when the server asks the cache for its copy"; 60 + 5 = 65 | Step 6 | own inference | A server that asks just before the 60 s deadline holds the value 5 s more, so the bound now follows. | - |
| 10 | Staff gap 3: "Keep log events longer than the oldest snapshot, or use a donor." | Step 8 | supported with a wording fix | The reasoning holds. It is the snapshot's age that matters. | Optional: "longer than the age of the oldest snapshot". |
| 11 | Staff gap 4: "Stop asking a copy that lags too far." moved under path item 3 | Step 4 | own inference | Now clearly refers to an index copy. | - |
| 12 | "Restart one copy of a shard at a time", beside the new retention line | Step 8 | own inference | Holds with 18 copies. | - |

## Ledger and link findings

The new ScyllaDB row closes the only ledger gap from fact check 4. The new link and Jaz's post returned 200. Other links were not rechecked.

## What could not be checked

Nothing new. The limits in fact check 4 still apply.
