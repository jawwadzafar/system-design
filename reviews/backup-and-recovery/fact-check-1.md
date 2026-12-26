**Verdict: PASS**

# Fact check 1: backup-and-recovery

Checked 2026-12-26 against freshly downloaded sources, and both pictures.
58 claims: 26 supported, 9 supported with a wording fix, 23 own
inference, 0 not supported, 0 could not verify.

## Fixes that matter most

1. Form3 (48): the talk gives a designed process, not a restore that happened.
2. Atlassian (37, 40): 883 includes Atlassian's own sites; the gap was restoring
   many sites, not one.
3. Object Lock (23): closing the AWS account still removes locked objects.
4. Targets (6): "each workload" is AWS's wording, not found in the Google guide.
5. Smaller: 30, 36, 51, 57.

## Claims

| # | Claim | Where | Verdict | Source, passage | Fix or note |
|---|---|---|---|---|---|
| 1 | Default: daily file copy, continuous log, undeletable copy, tested restore; replica is not a backup | Summary, short answer | own inference | project reasoning; replica point SRE ch. 26 | Listed in the ours list. Holds. |
| 2 | Daily backup enough if losing a day (two if a run fails) is acceptable | Short answer | own inference | arithmetic | Holds; run time adds to it (stated under Rough numbers). |
| 3 | Replica copies wrong deletes and corrupt rows, likely before isolated; helps with dead machine | In plain words, check 1 | supported | SRE ch. 26, replication vs recoverability |  |
| 4 | RPO and RTO definitions | In plain words | supported | NIST SP 800-34, RPO/RTO definitions |  |
| 5 | Timeline picture and alt text | Figure 1 | own inference | matches the text | Holds. |
| 6 | AWS and Google Cloud both say: targets per workload with the business; tighter cost more | First: set the targets | supported with a wording fix | AWS multi-Region fundamental 1 says both. Google Cloud DR guide says smaller RTO/RPO usually cost more and starts from a business impact analysis; no 'each workload' passage found | Say AWS says per workload with the business; both tie targets to the business and say tighter costs more. |
| 7 | Ask whether a store can be rebuilt; dead disk vs wrong delete need different answers | First | own inference | project reasoning | Holds. |
| 8 | Protection table: five kinds and limits | Table | supported | SRE ch. 26; PG continuous-archiving; PG runtime-config-replication | Locked-copy row is own wording; holds. |
| 9 | Soft delete hides and purges later; book calls it main defence against developer mistakes | Which protection | supported | SRE ch. 26: primary defence against developer error |  |
| 10 | PITR: full copy, saved log, replay to just before damage | PITR | supported | PG continuous-archiving |  |
| 11 | Restore into a new server, keep the damaged one | PITR | own inference | project reasoning | Holds; listed. |
| 12 | Needs file-level copy (e.g. pg_basebackup), not pg_dump; a dump cannot take log replay | PITR | supported | PG continuous-archiving: dumps are logical and unusable for WAL replay |  |
| 13 | Needs unbroken log; restores whole cluster, not a subset | PITR, table | supported | PG continuous-archiving |  |
| 14 | A file copy alone still needs the log written during it; pg_basebackup includes it by default | PITR | supported | PG continuous-archiving (standalone hot backups); PG app-pgbasebackup: -X stream is the default |  |
| 15 | Delayed replica: command arrives at once, waits in log; pause replay; promotion applies waiting changes | Delayed replica | supported | PG runtime-config-replication (recovery_min_apply_delay: delay ends at promotion); functions-admin (pg_wal_replay_pause) | See staff note 2 below. |
| 16 | Decision picture, its alt and desc | Figure 2 | own inference | matches the text | Holds. |
| 17 | Large file sets may not copy in a day; old versions under a lock | Default | own inference | project reasoning | Holds; listed. |
| 18 | Steps 1-4: soft delete, daily copy + log, 30 days, locked separate account | Default | own inference | project reasoning | Holds. Google's 30 to 90 day line is consistent with the floor. |
| 19 | Step 5: restore automatically, check data, record time | Default | supported | SRE ch. 26, testing and validation |  |
| 20 | Step 6: alert on stale restored record or saved log and missing passes | Default | own inference | project reasoning | See staff notes 1 and 3. |
| 21 | Failed archiving fills the disk and can take the database down | Default 6 | supported | PG continuous-archiving: full pg_wal file system causes PANIC shutdown |  |
| 22 | Separate account limits a stolen login | Default | supported | AWS DR whitepaper: cross-account copies |  |
| 23 | Compliance mode stops every user incl. root until retention ends; governance bypassable | Default | supported with a wording fix | S3 Object Lock page. It also says closing the AWS account still removes the objects | Add: except by closing the whole AWS account. This matters for the intruder case. |
| 24 | Backup writer has no delete right; keys survive the same attack | Default | own inference | project reasoning | Holds; listed. |
| 25 | Storage: 60 TB + 1.5 TB, doubled; weekly about 11.5 TB | What it costs | own inference | recomputed: 30x2, 30x0.05, 5x2+1.5 | Correct. |
| 26 | Locked copy cannot be removed early; check erasure duties; erased records must not return | What it costs | supported | Object Lock; Vault Lock; BSRS ch. 9 (restoring data assumed destroyed) | Erasure-duty advice is own; holds. |
| 27 | Soft-delete cost, test machines, load | What it costs | own inference | project reasoning | Holds. |
| 28 | Restore needs infrastructure, settings, code; rehearse | What it costs | supported | AWS DR whitepaper; rehearsal is own |  |
| 29 | Daily only: about 24 h plus run; 27 h; +24 h after a failed run | Rough numbers | own inference | recomputed | Correct under the stated condition. |
| 30 | PostgreSQL sends the log in segments; quiet server holds changes; archive_timeout, a minute or so | Rough numbers | supported with a wording fix | PG continuous-archiving: says this of file archiving | Say 'log archiving sends'; streaming replication does not wait for a segment. |
| 31 | Intruder exposure = age of newest locked copy; rewind loses good writes | Rough numbers | own inference | project reasoning | Holds. |
| 32 | 2 TB/200 MB/s = 10,000 s, 167 min; 117 and 17 min; 394 and 294; 6.6 and 4.9 h; 'nearly three' h | Rough numbers, table | own inference | recomputed; speeds labelled supposed | All correct. |
| 33 | 31 Jan 2017: primary data folder removed while repairing replication | GitLab | supported | GitLab postmortem, timeline |  |
| 34 | Dumps failing on version mismatch; e-mails rejected; disk snapshots off for database servers | GitLab | supported | GitLab postmortem, broken recovery procedures |  |
| 35 | Manual snapshot about 6 h old saved them; about 18 h to copy on slow disks | GitLab | supported | GitLab postmortem, recovery |  |
| 36 | Changes made in those six hours were lost | GitLab | supported with a wording fix | GitLab postmortem: database changes 17:20-00:00 UTC lost; Git repositories and wikis were not | Say 'database changes'. |
| 37 | April 2022: wrong kind of ID; script deleted 883 customer sites | Atlassian | supported with a wording fix | Atlassian PIR: 883 sites, which the review says include Atlassian's own; 775 customers | Say '883 sites, belonging to 775 customers and Atlassian itself', or just '775 customers lost access'. |
| 38 | PITR backups existed; batch restore into shared stores not built | Atlassian | supported | Atlassian PIR: single-site recovery existed, large batches did not |  |
| 39 | Restores ran up to 14 days | Atlassian | supported | Atlassian PIR: outage up to 14 days for a subset |  |
| 40 | Defence: rehearse one customer; side copy, extract, write back; decide conflicts | Atlassian | supported with a wording fix | project reasoning. Atlassian PIR: Atlassian could already restore one site; the gap was many at once | Method is labelled and holds. Add 'then many at once', or the defence reads as if it would have been enough. |
| 41 | Hardest of 19 recoveries: slow corruption found weeks to months later | Older than backups | supported | SRE ch. 26 (corruption or deletion) |  |
| 42 | 30 days of copies, found day 45, none clean; check data, keep some longer | Older than backups | own inference | project reasoning; validation from SRE ch. 26 | Holds. |
| 43 | CISA: ransomware hunts reachable backups; keep offline, encrypted, tested | Attacker | supported | CISA guide, backup recommendations |  |
| 44 | Locked copy as substitute; close way in; restore side copy, do not overwrite | Attacker | own inference | project reasoning | Holds. The ours list names only the substitute; add the side-copy advice. |
| 45 | Restored DB, files, queue, provider disagree | Several stores | own inference | project reasoning | Holds. |
| 46 | Book: PITR across several data stores, other goals met, not then achievable | Several stores | supported | SRE ch. 26: across ACID and BASE stores, with uptime, latency, scale, velocity and cost goals |  |
| 47 | Store of truth; keep files longer; reconcile e-mails and payments | Several stores | own inference | project reasoning | Holds. |
| 48 | Two Form3 engineers described doing this with an outside party's reports after restoring from backup | Several stores | supported with a wording fix | Form3 transcript: a process they set up to ingest scheme reports if they fail over and restore; no real event is described | Say they 'described a process for doing this, for restoring onto their standby cloud'. |
| 49 | Put a copy outside region and provider account | Region/account | own inference | project reasoning | Reasonable, but not in the ours list; add it. UniSuper's same-region backups survived, so it does not itself show this. |
| 50 | 2024: blank setting; UniSuper private cloud deleted without notice; same-region backups and third-party software helped | Region/account | supported | Google Cloud post (names UniSuper) |  |
| 51 | S3 replication does not copy the delete marker by default | Bucket | supported with a wording fix | AWS replication page: true with the current (Filter) rule form; the older V1 form copies markers from user deletes | Add 'with current-style rules'. |
| 52 | That is one behaviour, not a promise about damaged or overwritten files | Bucket | own inference | project reasoning | Holds. |
| 53 | GitHub 2018: daily restore tests; rebuild still took hours | Testing | supported | GitHub analysis, backup paragraph |  |
| 54 | A test tells the recovery time; it does not shorten it | Testing | own inference | project reasoning | Holds as an opinion; not in the ours list. |
| 55 | Check answers: 6,000 s = 100 min; restore undid later writes | Check yourself | own inference | recomputed | Correct. |
| 56 | Read-next descriptions and times | Read next | supported | all four links open; times labelled estimates |  |
| 57 | Ledger note: three PG points not read by writer; default log not checked | Sources | supported with a wording fix | All now checked in the official pages (below) | Delete the note; add the pg_basebackup and admin-functions pages. |
| 58 | Figures not seen; no video watched | Sources | supported | research logs |  |

## PostgreSQL facts the writer did not read

All are correct in the current official docs.

| Fact | URL |
|---|---|
| SQL dumps cannot be used for log replay; a full `pg_wal` disk causes a shutdown | https://www.postgresql.org/docs/current/continuous-archiving.html |
| `pg_basebackup` includes the log by default (`-X stream`) | https://www.postgresql.org/docs/current/app-pgbasebackup.html |
| Promotion ends the apply delay | https://www.postgresql.org/docs/current/runtime-config-replication.html |
| Pausing replay; promotion ends a pause | https://www.postgresql.org/docs/current/functions-admin.html |

## Staff review 2 notes (non-blocking)

| Note | Factually right? |
|---|---|
| Step 6 does not say which copy's "newest saved log" | Yes. A stalled second-account copy need not fire an alert as written. |
| After pausing, read the lost rows from the replica | Yes, if `hot_standby` is on (the default): queries see a consistent snapshot while paused. It helps only if paused before the bad change was applied. |
| A restart clears the pause | Yes, but the docs pages do not say it. In the REL_18_STABLE source (`xlogrecovery.c`, https://github.com/postgres/postgres) the pause state is in shared memory, zeroed to "not paused" at start. |
| Step 6: a restored record's age, read literally, would alert between daily tests | Yes. It should be the record's age at the time of the test. |
| Attacker defence rewording | Style only. The current sentence is accurate. |

## Ledger

- Access levels match the research logs. No claim rests on memory or a summary
  alone. No talk is implied watched.
- The note under the table is now out of date (57). I read the `pg_basebackup`
  page and the relevant parts of the functions page (fact checker, 2026-12-26).
- "Our own reasoning" omits: the side-copy restore after an intrusion, the copy
  outside region and account, and the testing-does-not-shorten line.
- No copied passages or figures. Numbers carry their conditions. Incidents are
  first-party.

## Links

All external links on the page returned 200 (the GitHub one redirects to
`blog.github.com`). The three "Before you read" files and both images exist.

## Not checked

Nothing was left unverified. The pause-after-restart behaviour was read in
source code, not run.
