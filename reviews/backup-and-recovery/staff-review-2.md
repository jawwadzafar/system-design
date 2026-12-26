**Verdict: PASS**

# Staff review 2: backup-and-recovery

All five errors are fixed, and I found no new error in the changed text.

## Errors from review 1

- **E1, SQL dump: fixed.** The page now requires a copy of the database's files
  and rules out `pg_dump`. Default step 2 and the picture match.
- **E2, recovery point: fixed.** Server loss, intruder and wrong delete are
  stated separately. Step 4 copies the log to the locked account as often as the
  recovery point needs.
- **E3, keep the damaged server: fixed.** Said in the point-in-time paragraph.
- **E4, delayed replica: fixed.** The command has arrived, replay is paused, and
  the replica is not promoted as it stands.
- **E5, stale backups: fixed.** Step 6 alerts on the age of the restored record
  and of the saved log, on missing test passes, and mentions the full disk.

The three gaps are also closed: user files, storage cost (61.5 TB and 11.5 TB
check out) and the rebuild branch.

## PostgreSQL facts, now checked by me

- `pg_dump` and `pg_dumpall` cannot be used for continuous archiving
  (https://www.postgresql.org/docs/current/continuous-archiving.html).
- A full disk from failed archiving shuts the server down (same page).
- `pg_basebackup` includes the log by default, method `stream`
  (https://www.postgresql.org/docs/current/app-pgbasebackup.html).
- Promotion ends the apply delay
  (https://www.postgresql.org/docs/current/runtime-config-replication.html).

The paragraph under the Sources table ("reported by a reviewer ... the writer
did not read them ... not checked in our notes") can go. Add these points to the
research notes, add the `pg_basebackup` page to the table, and widen the two
existing rows. That is for the writer and fact checker.

## Gaps (not blocking, one line each)

- **Step 6 and the locked copy.** "The newest saved log" does not say which copy.
  If the copy to the second account stops while primary archiving works, no alert
  need fire. Say "the newest log in the locked copy".
- **After pausing the replica.** The page says what not to do, not what to do.
  Add: "read the lost rows from it while it is paused". A restart clears the
  pause, so do not restart it.

## Notes

- Step 6: the age of a restored record is measured at the time of the test.
  With a recovery point of minutes and a daily test, read literally it would
  alert between tests.
- Attacker defence: "overwriting the live database would also discard the honest
  writes" reads better as "keep the live database: it may hold honest writes made
  since".
