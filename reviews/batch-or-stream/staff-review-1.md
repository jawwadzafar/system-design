**Verdict: FAIL**

Page: `content/decisions/batch-or-stream.md`. The SQL block was run as printed
on PostgreSQL 16 (throwaway container, 5 million scans, `psql -f`). The
pictures were checked from their SVG source (coordinates and labels), not
rendered: no renderer on this machine.

The rule itself holds: `T + 2R <= F` and `2R <= T` have a solution exactly
when `F >= 4R`. The sums (70/80 min, 26/28 h, 48/16/48 machine-hours, 20 to
100 min, 4 to 11 min) are right. Both errors are in running the job.

## Errors

### E1. A failed run looks like a good one, and scans can be lost for good

The page says to set `since` to "the start of the last good run, minus an
hour", and never says how to tell that a run was good. Run with
`psql -v since=... -f job.sql`, a serialization failure prints two `ERROR`
lines, then `ROLLBACK`, and **psql exits 0**. Reproduced.

Failing scenario: a daily job under cron. Tuesday's run hits an error and
exits 0, so Tuesday's start is recorded. Wednesday reads from Tuesday's start
minus an hour. Scans that arrived between Monday's run and an hour before
Tuesday's run are never in `changed` again (about 23 hours of them). Their
totals stay wrong unless a later scan happens to touch the same depot and day.

Smallest fix, one sentence after the block: "Run it with
`psql -v ON_ERROR_STOP=1`, and record a run's start only if it exits with 0."

### E2. The bug-fix rebuild fails on a live system

"A bug fix means running it with `since` set to `-infinity`." While the
rebuild runs, the schedule keeps going. Any incremental run that commits a
depot and day after the rebuild took its snapshot makes the rebuild's `DELETE`
fail with `could not serialize access due to concurrent delete`, and the whole
rebuild rolls back. Reproduced (rebuild slowed with `pg_sleep`, one ordinary
run committed during it). It exited 0.

Failing scenario: a rebuild takes 40 minutes, the job runs every 20. Every
attempt is rolled back, and without E1's fix the operator believes the bug is
fixed. "A rerun ... is safe" is true, but here rerunning never succeeds.

Smallest fix: "A bug fix means pausing the schedule, then running it with
`since` set to `-infinity`." (The pause counts against F. Say so, or leave it.)

## Gaps

- **G1. The SQL needs two indexes it does not name.** "Make each run handle
  only what changed" relies on indexes on `scans (received_at)` and
  `scans (depot, day)`. Without them both reads scan all history and R grows
  every month, which is what that section says it cures. Here: 0.55 s without,
  0.10 s with, at 5 million rows, and the gap widens with data. Add half a
  sentence to the "`scans` holds" paragraph.
- **G2. The short answer drops the schedule.** "F is at least four times R:
  batch." A reader with F = 24 h and R = 2 h runs it daily and gets 26 to 28 h,
  as the page's own Rough numbers show. Add "started at least every F − 2R".
- **G3. The "no" branch skips the cheapest lever and does not test the
  stream.** With F = 6 h and a 2 h run that already handles only new data or
  cannot be made to, the page sends the reader to a streaming engine, when
  more machines or more parallel work could bring R under 1.5 h. Branch 3 only
  offers "handle only what changed". Also, batch must meet F after one failed
  run, while the stream is never asked whether it meets F after a restart from
  a checkpoint. That is not the same basis. A sentence each is enough:
  "or give the run more machines", and "a stream must also meet F while it
  restarts and catches up".
- **G4. "Alarm on the age of the newest result" cannot be done with this
  table.** `depot_day` has no timestamp, and a quiet night changes no rows.
  Say "the age of the last successful run".
- **G5. Two different tests for keeping a batch path.** The rule says add one
  only when someone needs a fast number and a final one with late records.
  Going deeper says it turns on late records *or* undoing a bug. A reader with
  a stream and a bug gets no path from the first. Make the two agree (keeping
  raw records and replaying covers the bug).

## Notes

- `day` in UTC splits a local working day for a depot east or west of UTC
  (at +05:30, deliveries before 05:30 count as the day before). "Each depot
  delivered each day" probably means local days.
- A rebuild only touches depot and day pairs that still come out of `scans`.
  If the bug was in how `day` or `depot` was derived, old rows under the wrong
  key stay in `depot_day`.
- "A repeat adds nothing" is per depot and day. A repeat carrying a different
  scan time, on another day, counts again.
- The one-hour overlap assumes no upload transaction stays open longer than an
  hour (`now()` is the transaction's start).
- Summary, short answer, picture and self-check otherwise agree.
