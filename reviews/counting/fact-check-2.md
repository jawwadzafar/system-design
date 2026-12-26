# Fact-check: counting (step 64), round 2

**PASS**

No claim is unsupported or unverifiable. Both round 1 blockers are fixed: "about use, not size" is reworded, and the SQL run is recorded in `code-run-1.md`. The wording fixes below do not block publishing.

Scope: the round 1 failures and wording fixes, and claims added or changed since. Counts: 33 claims; 16 supported, 4 supported with a wording fix, 0 not supported, 0 could not verify, 13 own inference.

## Fixes that matter most

1. Repair warning (row 17): "waiting events" are counted twice only if events are saved before the batch adds them. The page's own batch recipe saves both in one transaction.
2. Canva and Snowflake (row 24): Canva did not move an existing recomputation. It replaced incremental counting with recomputation in Snowflake.
3. Bill run (row 7): the wait works only if something enforces a longest writing transaction.
4. "Our own reasoning" (row 32): remove "keeping ids longer than replays", which is no longer on the page, and add the batch recipe.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Default: count when asked, then stored total; same order in summary, table and picture | Short answer and others | own inference | The four now agree (round 1 rows 1, 10) |  |
| 2 | Events win over totals if none are missing | In plain words | own inference | Now listed |  |
| 3 | Bills and payouts go straight to totalling from events; the top-down rule is for display | Table | own inference | Matches the picture |  |
| 4 | A screen can read a total or estimate; a bill is a repeatable run after a cut-off | What for | own inference | Holds with row 7 |  |
| 5 | Setting from the same events repeats safely; adding doubles | What for | own inference | Now says "same events" |  |
| 6 | A spending limit needs one conditional update or a row lock; two writers that only read can both pass | What for | supported | PostgreSQL Transaction Isolation, Read Committed: an updater waits and re-checks WHERE on the new row version; a plain SELECT sees its own snapshot; FOR UPDATE locks the updated version |  |
| 7 | Wait longer than the longest writing transaction before a bill run | What for | supported with a wording fix | Code run E: without the wait the figure changed (0, then 1); with it, 1 and 1. `now()` in the SQL is the arrival time the cut-off tests | Add "so enforce a limit on how long one can last" |
| 8 | A retry can count twice (DynamoDB); the printed statement with `happened_at` and `arrived_at` counts an id once | Retry | supported | AWS Atomic counters: "not idempotent", retry "would risk updating the counter twice". Code run A uses the same statement; a repeated id counted once |  |
| 9 | `happened_at` is set once and resent | Retry | own inference | Holds |  |
| 10 | A batch in memory is lost in a crash; a retried flush can add twice; save total with queue position | Retry | own inference | Agrees with `hot-keys.md`, "Hot writes" | Add to "ours" (row 32) |
| 11 | Also store the batch's events and add only the new ones; the position does not skip an id sent twice | Retry | supported | Code run, "Batched a, b, a": 3 without events, 2 with them (result table only, no script saved) |  |
| 12 | Picture, alt text, SVG title and description | Picture | own inference | Branches agree; the description now has "and an estimate will do". Read as source, not rendered |  |
| 13 | Deleting old rows lets a repeat count again, and a repair counts only what is left | Costs | own inference | One row holds id and event. Holds |  |
| 14 | Lag, lost list and two records of one fact | Costs | own inference | Now listed |  |
| 15 | Unlocked repair can lose an addition; locking the row first fixes it | How it fails | supported | Transaction Isolation; code run C: unlocked short by 29, 9, 19, locked by 0, 0, 0 |  |
| 16 | On a split total the repair writes the full count into every part | How it fails | supported | Code run D: 2 events, parts sum 20 |  |
| 17 | On a batched total, check and repair count waiting events, which are added again | How it fails | supported with a wording fix | Code run D shows it only where the event is saved and its +1 still waits. With the recipe under "Batches need more care", no saved event is waiting, so this does not happen | "On a batched total that saves events before adding them, ..." |
| 18 | The repair needs every event; writers wait and hold connections; index `views (video)` | How it fails | own inference | Listed. Holds |  |
| 19 | Canva: rerunning fixes most wrong totals, as long as the source events are right | Wrong events | supported | Canva: "we can fix most of them by rerunning the pipeline ... as long as the source data remains accurate" |  |
| 20 | The SQL stores when an event happened and when it arrived | Late events | supported | Page SQL; code run A |  |
| 21 | Once a second is in a sample code comment; 10 parts take 10 times the writes | Rough numbers | supported | Firestore counters page: comment "Each shard can support being incremented once per second"; prose "10x as many writes" |  |
| 22 | The bound on Count-Min's miss depends on the total of all counts, with high probability; says nothing useful for an item with 50 | Rough numbers | supported | Cormode Theorem 1: with probability at least 1 - delta, the estimate is at most the true value plus epsilon times the total |  |
| 23 | Use decides whether you may estimate; size decides whether you need to. Reddit chose an estimate, Canva exact recomputation | Going deeper | own inference | Heading now listed. Reddit gives memory and CPU as its reason; Canva recomputes exactly |  |
| 24 | Moving its recomputation to Snowflake took the delay from over a day to under an hour, cut stored data by more than half, and added infrastructure | Going deeper | supported with a wording fix | Canva: "unlike the incremental counting before"; "from over a day to under 1 hour"; "over 50% of the data stored"; "Infrastructure complexity". The recomputation began with the move | "replacing its running counters with recomputation in Snowflake ..." |
| 25 | PostgreSQL's table estimate is as fresh as the last vacuum or analyse | Going deeper | supported | Wiki Count estimate: updated by VACUUM, ANALYZE and a few DDL commands such as CREATE INDEX |  |
| 26 | Self-check answers 2 and 3 | Check yourself | own inference | Follow from the body |  |
| 27 | Canva reading entry dated 2024 | Read or watch | supported | Post dated 12 April 2024 |  |
| 28 | Firebase ledger row: sample code and limitations; once a second, 10 parts, read cost | Sources | supported | Page sections "Solution" and "Limitations" |  |
| 29 | SQL run: PostgreSQL 16, 16 clients, 16,000 attempts, 500 ids, total 500 | Sources | supported | `code-run-1.md` B: 16000/16000, no failures, 500 and 500 (ids generated by pgbench, as the log says) |  |
| 30 | Locked repair lost nothing in three runs; unlocked lost in all three | Sources | supported | Code run C |  |
| 31 | Also reproduced: batched and split faults, one id twice in a batch, a bill run that changed | Sources | supported | Code runs D, E and "Batched a, b, a" |  |
| 32 | The "Our own reasoning" list | Sources | supported with a wording fix | Round 1 omissions are now there. "Keeping ids longer than replays" no longer appears on the page; the batch recipe (rows 10, 11) is not listed as advice | Drop the first, add the second |
| 33 | Research note: once a second is in a code comment, not the prose; SQL runs point to `code-run-1.md` | Research notes | supported | Firestore page; the file exists |  |

## Ledger

- Access levels are unchanged and match the log. No claim rests on memory or a summary alone. No talk is implied watched.
- Optional: the Transaction Isolation row's "Used for" could add the unlocked repair and the spending limit.
- Round 1's note that the Reddit and Canva posts may be raised to full text read still stands; the page understates, which is safe.
- "The research notes and review reports ... are kept in the project repository" becomes true only when the untracked review files are committed with the page.

## Links

All 12 external links returned 200 on 26 December 2026. TikTok redirects to the same post without `/en-us/`; the Reddit link resolves to an archived copy of 27 October 2018. All relative page links and the SVG exist.

## Not checked

- I did not run the SQL or start a container; rows that cite a code run rest on the writer's log.
- The SVG was not rendered. Source figures were not viewed.
- Claims unchanged since round 1 and passed there were not rechecked, apart from those above.
