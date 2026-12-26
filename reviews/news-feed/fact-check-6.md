PASS

# Fact check 6: news-feed (content/cases/news-feed.md)

Checked 2026-12-26. Very narrow round: the step 3 derivations (recomputed with python3), the side-by-side table, the relay in the write-path diagram, the reworded sentences and Check yourself answer 2. No sources were re-fetched and no links rechecked. No diff was used, so "reworded sentences" means the sentences in and around these items.

Counts (10 items): supported 0, supported with a wording fix 1, not supported 0, could not verify 0, own inference 9.

| # | Item | Where | Verdict | Check | Fix |
|---|---|---|---|---|---|
| 1 | 148.5 pushed followers; 1,718,750 inserts a second, 5.2 million at peak | Step 3, Alt 2 | own inference | 10 billion / 86,400 x 148.5 = 1,718,750; x 3 = 5,156,250. | - |
| 2 | 5 large authors followed per user | Step 3, Alt 2 | own inference | 10,000 x 500,000 = 5 billion; / 1 billion = 5. Merging 6 lists: 0.03 ms, 10.4 cores. | - |
| 3 | 3 copies; 38.4 TB, 384 machines | Step 3, Alt 2 | own inference | 1e9 x 800 x 16 x 3 = 38.4 TB; / 100 GB = 384. One copy per zone, as the table's 3 says. | - |
| 4 | 4,096 merge cores; 12 ms each | When to take the hybrid | supported with a wording fix | 384 x 32 = 12,288; x 2/3 x 1/2 = 4,096; / 347,222 = 11.8 ms. "More opens" adds reads rather than making each gather dearer. | Optional: say more opens raise the total merge work. |
| 5 | 200 entries, still 96 machines | So we pull | own inference | 9.6 TB / 100 GB = 96. | - |
| 6 | Workers insert 1,000,000 a second: 689,000 at peak, 311,000 spare, about 96 s, about 3.7 million needed | Step 3 inputs, Alt 1 | own inference | 30 million / 311,000 = 96.5 s; 30 million / 10 + 689,000 = 3.69 million. The hybrid's 5.2 million peak exceeds today's rate, at ten times the users; the table's "384 + workers" does not claim otherwise. | - |
| 7 | Side-by-side table and the text under it | Side by side | own inference | 18 and 3 copies; 36 and 384 machines; 2.0 and 38.4 TB; 347 and 10 cores; 34,722 and 5.2 million writes; 0.89 and 0.42 GB/s; 2 and 1 shards; 2% and 1%. All agree with the text. | - |
| 8 | Relay in the diagram | Step 4, write-path.svg | own inference | Service saves post and event, relay, log, every index copy. Matches the path, the caption's alt text and the SVG description. | - |
| 9 | Check yourself 2 | Check yourself | own inference | Agrees with Alt 1 (a cap makes push safe) and the pick. No new claim or contradiction. | - |
| 10 | Other sentences around these items | Step 3, 100x, Check yourself 1 | own inference | No contradiction. "Push plus pull" and "hybrid" name the same design. | Optional: use "the hybrid" throughout. |

## Ledger and link findings

Not rechecked in this round.

## What could not be checked

The diagram was read as SVG source, not rendered. The limits in fact check 4 still apply.
