# Fact check: batch-or-stream, round 2

**Verdict: PASS**

Date: 2026-12-26. Scope: the round 1 failures and wording fixes, and claims
added or changed since, including the answers to `staff-review-1.md`. Claims
round 1 supported and that have not changed were not all re-read. Sources were
fetched with curl (default client name) and read as extracted text.

Counts over 30 claims: supported 17; supported with a wording fix 2; not
supported 0; could not verify 0; own inference 11.

"S" = supported, "W" = supported with a wording fix, "Own" = own inference,
labelled and reasoning checked.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | `queue-or-log` is step 39, twice | Before you read; In plain words | S | `docs/status.md` table: 39 queue-or-log | |
| 2 | Marz proposed a design of this kind in 2011 (Lambda name removed) | Batch beside stream | S | Marz post dated 13 October 2011; the unsourced clause is gone | |
| 3 | Two programs that must agree, marked as ours | Batch beside stream, ledger | Own | "We would add"; now in the own-reasoning list | |
| 4 | Delay traced to the scheduler; moved to micro-batches; a single system, 2026 | If it still fails | S | Saini: "The primary bottleneck was not computation, but scheduling delay and orchestration overhead"; "We moved to micro-batch streaming". Unreconciled figures are no longer quoted | |
| 5 | Micro-batch by default; about 100 ms at best; ledger link | In plain words; If it still fails; Sources | S | Spark streaming overview, now linked: "as low as 100 milliseconds" | |
| 6 | Batch started at least every F − 2R | Short answer | W | Arithmetic holds, but the line allows intervals under 2R, which breaks condition 2 (the test section and self-check give the range) | "started every 2R to F − 2R" |
| 7 | Make the run handle only what changed, or add machines, then measure | Short answer, Shrink, picture, alt, SVG | Own | Consistent in all five places | |
| 8 | A stream must meet F while it restarts and catches up | If it still fails | Own | In the ledger list | |
| 9 | Indexes on `received_at` and `(depot, day)` | What it costs | Own | Match the query's two filters; used in the recorded run | |
| 10 | Without `ON_ERROR_STOP` a failed run can report success | What it costs | Own | Research log section 6: two errors, then exit 0. Staff review reproduced it | |
| 11 | Set `since` an hour before the last successful start, to catch slow commits | What it costs | W | Catches only uploads that commit within an hour of their transaction's start | "to catch uploads that commit within an hour" |
| 12 | A repeat with the same scan time counts once; a rerun is safe | Bullets | Own | Same day, `count(DISTINCT parcel_id)`; recorded run agrees | |
| 13 | Two runs at once cannot both commit a day | Bullets | Own | Repeatable read on existing rows, primary key on new ones | |
| 14 | To fix the query, pause (counts against F), run with `-infinity`; it can fail without the pause; covers days that still have scans | Bullets | Own | Research log: rebuild beside an ordinary run failed, exit 3 | |
| 15 | Ledger: what was run on PostgreSQL 16 | Sources | S | Research log section 6 records each listed case (16.15) | |
| 16 | Batch saves when stream machines mostly wait and batch machines are given back | The machines | Own | Now states whose machines; sums unchanged | |
| 17 | 2021: off-peak on unused machines, close to free for a large fleet, or cheaper interruptible ones; authors at Google and elsewhere | The machines | S | Toil paper, "What is a Batch Job?" and benefits: "essentially free given a large enough deployment", "cheaper preemptible instances"; authors include Slack | |
| 18 | Runs miss deadlines as data grows; a tight schedule stacks or kills runs | Runs take longer | S | SRE ch. 25: "jobs that exceed their run deadline"; "stack up", "could be killed" | |
| 19 | The slowest piece sets the finish time (sentence repaired) | Runs take longer | S | SRE ch. 25: completion "blocked on the worst-case performance" | |
| 20 | Alarm on the age of the last successful run | Batch stops | Own | A job that never ran raises no error; holds. See ledger finding | |
| 21 | Fly.io account | Batch stops | S | 2 September 2026: never initialised its periodic job manager, about five hours, billing usage, restart and backfill | |
| 22 | Stale almost always better than wrong | Step reads input | S | Workbook ch. 13 | |
| 23 | Four to six hours' retention; raw copy one to two days; 9 minutes | Cannot go back; Read next | S | Bryant | |
| 24 | About 30 replay steps, rarely practised | Cannot go back | S | Schaaf transcript | |
| 25 | Tried 4 to 5 hours, chose one near the 99th percentile | Going deeper | S | Netflix talk: "experimented with different expiry states from 4 hours to 5 hours, and landed at a time" | |
| 26 | Restart from checkpoint duplicates; operations work: event time and state | Counts twice; Going deeper | S | Same talk | |
| 27 | Arora: warned against streaming everything; micro-batch may be cheaper if already invested in batch | Going deeper | S | Bryant: cautioned against "streaming all the things"; "already invested heavily in batch" | |
| 28 | Replay covers a bug; late records in a final figure call for the batch job | Going deeper | Own | Now agrees with the two conditions; in the ledger list | |
| 29 | Kafka discards after the grace period | What a stream keeps | S | Kafka 4.3 core concepts | |
| 30 | Toil paper authorship in the ledger | Sources | S | PDF title page | |

## Ledger findings

- Access levels match the research log. Saini stays at `partial read` on the
  page.
- The own-reasoning list says "Alarming on result age"; the page now says age
  of the last successful run. Change the ledger phrase.

## Link findings

All 16 external links returned 200 (the `sre.google` PDF redirects to
`static.googleusercontent.com`). Internal links and the three SVG files exist.

## Not checked

The SQL was not executed by me (download and extraction only); rows 9 to 15
rest on reading the SQL and on the run recorded in the research log. The
pictures were checked from SVG text, not rendered.
