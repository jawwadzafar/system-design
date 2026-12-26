**Verdict: FAIL**

# Staff review 1: backup-and-recovery

Sums check out (10,000 s; 350,000 MB in 7,000 s; totals 394 and 294; 6,000 s in
self-check 2). The structure is sound. Five errors stand, each with a small fix.
The SVGs were read as source; no renderer was available here.

## Errors

### E1. A daily SQL dump plus the saved log cannot be replayed

Lines 87-90 and default step 2 say "a full copy" or "daily full backup" plus the
change log. In PostgreSQL the log replays only onto a physical (file-level) copy.
`pg_dump` output cannot be used for continuous archiving.

Scenario: a team already runs a nightly `pg_dump`, adds log archiving and
believes it has point-in-time recovery. On the day, the log cannot be applied.

Fix, in the point-in-time paragraph: "The full copy must be a copy of the
database's files (`pg_basebackup` in PostgreSQL), not a SQL dump such as
`pg_dump`." Source: the PostgreSQL continuous archiving page, already cited.

### E2. The recovery point given holds only for losing the server

Lines 137-138: "With the log saved, the exposure is what has not yet left the
server."

- Wrong delete or bad script: rewinding the whole database to just before the
  damage loses every write since the damage. Noticed three hours late, the loss
  is three hours, unless you use the side-copy method.
- Intruder or lost account: the loss reaches back to the newest thing in the
  **locked** copy. Default step 4 says "Copy them" with no frequency. If log goes
  to the primary account continuously and to the locked account nightly, the
  loss is up to a day, not a minute. Managed services can do exactly this: AWS
  Backup copies of RDS continuous backups to another account are snapshots,
  without point-in-time recovery
  (https://docs.aws.amazon.com/aws-backup/latest/devguide/point-in-time-recovery.html).

Fix: narrow the sentence to "If you lose the server, the exposure is ...". Add:
"Against an intruder it is the age of the newest locked copy, so copy the log
there too, or accept the gap. After a wrong delete, rewinding the whole database
also loses the good writes made since."

### E3. The page never says to leave the damaged database alone

Line 88: "you load the copy and replay the log up to just before the damage."
It does not say where. A reader in a panic restores over the live database and
destroys the only record of the later good writes, and of anything needed if the
chosen time was wrong. Self-check 3 says "if you kept it", but the body never
tells the reader to keep it.

Fix, after that sentence: "Restore into a new server and keep the damaged one;
it holds the writes made since."

### E4. The delayed replica instruction can apply the bad command

Lines 92-94: "you stop it before the command arrives."

The command has already arrived; the replica holds it in its log and has not
applied it (the next sentence says it stores the waiting log). In PostgreSQL,
promoting a delayed standby ends the waiting, so it applies the rest, including
the bad command. A reader who "stops" the delay by failing over to the replica
loses the good copy. A restart after the hour has passed applies it too.
(https://www.postgresql.org/docs/current/runtime-config-replication.html,
already cited.)

Fix: "you have until it is applied: pause replay at once, and do not promote the
replica as it stands, because that applies the waiting changes."

### E5. The default's alerts stay quiet when backups stop

Step 6 alerts on the age of the last successful restore test. That is not the
age of the data.

Scenario: the nightly backup or the log archiving stops on 1 March. The automatic
test keeps restoring the newest copy it finds, from 28 February, and passes every
day. No alert fires. This is the GitLab failure the page describes, and its own
defence ("age of the newest restorable copy") is missing from the default. In
PostgreSQL there is a second effect: while archiving fails, `pg_wal` grows, and
a full disk takes the database down (same archiving page).

Fix step 6: "Alert when the newest record a restore test brings back, or the
newest saved log, is older than your recovery point allows, and when no test has
passed lately."

## Gaps

- **User files.** Line 68 names them as not rebuildable, but the default only
  fits a database. A daily full copy of a large file store may not finish in a
  day. Narrow the default to "for a database you cannot rebuild", or add one line
  on keeping old object versions, locked.
- **Storage of the default is not shown.** On the page's own numbers, 30 daily
  full copies of 2 TB are 60 TB plus 1.5 TB of log, and a second account doubles
  it. Weekly fulls need about 10 TB. The weekly/daily table argues only time,
  which makes daily look free. Add one sentence under the table.
- **The rebuild branch in the picture is a dead end.** "Time the rebuild" leads
  nowhere, so a rebuild that is too slow never reaches "change design or
  target". Say it in that box or in the text. The `desc` and alt text "Either
  way" should plainly refer to the two backup answers.

## Notes

- "Nearly 24 hours" for a daily backup: if the copy reflects the start of the
  run (as a dump does) and takes about three hours, the worst case is about 27.
- "Drop the log" still needs the log written while a physical copy was being
  taken. `pg_basebackup` includes it by default.
- The picture's "may you lose a day" could say that one failed run makes it two.
- "Damage found on day 45" means damage done on day 0. Say "done today and found
  45 days later".
- "Restore to a point before the intrusion" also discards all honest writes
  since. The side-copy advice applies there too.
