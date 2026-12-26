**Verdict: FAIL**

Staff review 1 of `content/decisions/queue-or-log.md` (step 39). SQL run on
PostgreSQL 16 in a throwaway container.

## Errors

### E1. Failed rows slow every claim, so the sign fires for the wrong reason

The table has only the primary key. Rows marked `failed` are kept, have the
oldest ids, and the claim must pass them to reach a waiting one.

Run: one waiting job, first claim 0.08 ms. With 200,000 `failed` rows in front,
vacuumed, no open transaction: 5.6 ms (sequential scan and sort, 200,000 rows
removed by filter), about 70 times. A long provider outage can leave such a
pile (see G1). The reader sees "ten times, long transactions ruled out" and
moves to a broker.

Smallest fix, after the table (the same run then took 0.07 ms):

```sql
CREATE INDEX ON jobs (id) WHERE state = 'waiting';
```

### E2. The sign has no floor

A claim on a small table takes well under a millisecond (0.02 to 0.08 ms of
execution in the run). Ten times that at peak is ordinary CPU or disk load,
and no job is late. Following the rule literally adds a second system to fix
nothing. Leach's test, which the ratio is borrowed from, ended at 0.1 s and
above.

Fix: add an absolute condition to the sign, everywhere it appears (short answer,
summary, section, table, picture, self-check), for example "and jobs wait
longer than you can accept". The self-check's 90 ms then needs that fact too.

### E3. The 30-second limit cannot be set as described

The page names no setting. A limit on a whole transaction is
`transaction_timeout`, new in PostgreSQL 17. On 16, the version the page says
it ran, `SHOW transaction_timeout` gives "unrecognized configuration
parameter". The likely substitute, `statement_timeout`, bounds one statement,
so a transaction of many short statements, or one left idle, stays open for
hours. The reader believes long transactions are ruled out and they are not.

Also, "no transaction on that database" taken literally kills migrations and
long reports.

Fix: say what is checked, not only what is set: when the claim is slow, no
transaction is older than 30 seconds (`xact_start` in `pg_stat_activity`). If
a limit is named, give `transaction_timeout` (17 and later; on older versions
`statement_timeout` plus `idle_in_transaction_session_timeout` does not bound
the whole transaction), and apply it to application roles. These names and the
version are in the research notes (written-sources.md, "Defences the sources
name"). Change the self-check's "set a timeout" to match.

### E4. "Both needs" loses the email on a crash

Earlier the job commits with the parcel update. Under "Both needs" the tracker
"writes each scan event once, to the log", with no word on how. A reader does
UPDATE, COMMIT, then produce. A crash between them leaves parcel 81 delivered,
no event, no email, no invoice. The outbox is mentioned only as a cost of a
queue broker.

Fix: one sentence: the event goes to the log through step 34's outbox. In the
same place say that it can arrive twice (the relay repeats, and the job maker
can crash between inserting and saving its place, step 18), so the handler must
be safe to repeat. "Once" is not what the reader gets. Note that the job row is
deleted on success, so a unique constraint on `jobs` does not stop a later
repeat.

This also covers a rewind: moving the job maker's place back re-inserts every
email job. The safe-to-repeat sentence should say so.

### E5. Self-check 2 is wrong twice

- "The new feature must read old ones", planned for next year, on a log whose
  default retention is 7 days (stated on this page). The old events are gone.
  Fix: "with retention set long enough to reach them", or say the feature gets
  older visits from the database.
- "Text a reminder for each visit" is work due later. The reader's job is
  claimed at once, because the table and claim have no due time, and the
  patient is "reminded" at booking. Fix: make it a confirmation text.

The same limit applies to "A log" under "must be read again": it holds only as
far as retention reaches. The body says so; the answer should too.

### E6. The disk comparison is not on one basis

The log is counted in 3 copies, the queue in 1. A replicated queue also holds
copies. Fix: 0.36 GB x 3 = 1.08 GB, or compare one copy of each (60.48 against
0.36 GB).

## Gaps

- **G1.** Nothing says what a worker does when the handler fails. As written
  the job waits for the sweep, is retried every five minutes or so, and after
  about 25 minutes is `failed`. A 30-minute email outage fails every job
  attempted in it, and no statement is given to put them back. One sentence
  would do.
- **G2.** Long transactions are not the only thing that holds the vacuum back:
  replication slots, a standby with `hot_standby_feedback`, and prepared
  transactions also do. "Ruled out" covers none of them.
- **G3.** The branches miss an event with one reader and no need to read it
  again. It is not a job by the page's definition (names no handler), nor the
  log case. Saying it is treated as a job would close it.
- **G4.** A reader down longer than retention loses events without an error
  from the writer (step 18 says so). For the email job maker this is lost mail.
  Say to alarm on its lag.
- **G5.** After moving to a broker, the outbox is again a table in the same
  database with rows deleted all day, so the long-transaction fault applies to
  it too.
- **G6.** "Move the jobs" does not say how: new jobs to the broker, workers
  drain the table.

## Notes

- Claim, two-worker behaviour and sweep are correct under the default read
  committed level. A slow worker's late `DELETE` is harmless.
- After a long transaction ends, claim time recovers only after a vacuum has
  run; "measure again" should follow that.
- An event the job maker cannot parse still stops its partition.
- Sums 65, 4,320,000, 8.64, 60.48 and 181.44 are right.
- Summary, short answer, table, picture and self-check 1 agree with each other.
