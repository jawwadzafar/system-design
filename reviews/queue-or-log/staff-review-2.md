**Verdict: FAIL**

Staff review 2 of `content/decisions/queue-or-log.md`. Page and pictures' text
read again; the run log in the research notes read, SQL not rerun.

## Errors from review 1

- **E1, failed rows slow claims: fixed.** Partial index added; the run log
  shows it used past 200,000 failed rows.
- **E2, no floor: fixed.** The sign now needs jobs to wait too long. See E7 for
  what that part still lets through.
- **E3, 30-second limit: fixed.** The limit is gone. The clean-up is now checked
  directly with `VACUUM`, and `transaction_timeout` carries its version.
- **E4, event lost on a crash: fixed.** Outbox, repeats, rewind and lag alarm
  are all there.
- **E5, self-check 2: fixed.**
- **E6, disk comparison: fixed.** One copy.

G1, G3, G4 and G5 are closed.

## New error

### E7. The sign can be met when more workers are the answer

The three parts are each true in an ordinary busy hour with too few workers.
The email provider answers slowly at peak, so five workers fall behind and jobs
wait longer than accepted. The same peak loads the database, and the median
claim goes from 0.4 ms to 4 ms. Clean-up is fine. The page says move to a queue
broker. The broker changes nothing, because the time is spent in the handler:
a few milliseconds of claim cannot make jobs wait minutes.

Smallest fix, part 1, and the same words wherever the sign appears (short
answer, summary, picture, self-check 1): "Jobs wait longer than you accept,
and adding workers does not shorten the wait."

## The rest of the new sign

The `VACUUM` check is sound. The phrase and the order (check, fix or vacuum,
time again) work, and "far more than a few seconds of finished jobs" leaves
room for each job leaving more than one dead row version. Self-check 3 follows
from it (thousands against tens). The requeue statement and the five to six
minute timing are right.

## Gaps and notes (none blocks)

- "Something old is stopping the clean-up" gives no way to find it. Name the
  three views: `pg_stat_activity` (`xact_start`), `pg_replication_slots`,
  `pg_prepared_xacts`.
- `transaction_timeout` set for the whole database would also cut migrations
  and long reports; "for application roles" would cover it. Nothing is offered
  before PostgreSQL 17.
- The requeue also revives jobs that fail for good (a bad address); they will
  be `failed` again after five tries. Harmless.
- "Our own reasoning" mentions "the table and the picture". The decision table
  is no longer on the page; if "table" meant that one, delete the words.
