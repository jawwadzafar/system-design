# Backup and recovery (step 55): written sources

Question: what can you lose, and for how long? In scope: RPO and RTO, what
replication does not protect against, backup types and point-in-time recovery,
soft delete, immutability and isolation, restore testing. Out of scope:
redundancy, replication mechanics, region patterns (step 54).

Researched 2026-12-26. Robots files checked; pages and PDFs fetched with curl
(default client name) and the text read, often by section or search hit.
Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| B1 | Google, *Site Reliability Engineering*, ch. 26 "Data Integrity", https://sre.google/sre-book/data-integrity/ | partial read | Large parts, by search: backups and archives, replication, layers, soft delete, tiers, validation, testing, Gmail and Music cases |
| B2 | NIST SP 800-34 Rev. 1, *Contingency Planning Guide*, https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf | partial read | MTD, RTO and RPO definitions |
| B3 | PostgreSQL docs, "Continuous Archiving and PITR", https://www.postgresql.org/docs/current/continuous-archiving.html | partial read | PITR, base backups, archive_timeout, timelines |
| B4 | PostgreSQL docs, replication settings, recovery_min_apply_delay, https://www.postgresql.org/docs/current/runtime-config-replication.html | partial read | That setting |
| B5 | Google, *Building Secure and Reliable Systems*, ch. 9, https://google.github.io/building-secure-and-reliable-systems/raw/ch09.html | partial read | Error types, backup integrity, testing (search hits) |
| B6 | AWS whitepaper, DR options, backup and restore and pilot light, https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html | partial read | Those sections |
| B7 | CISA, *#StopRansomware Guide*, https://www.cisa.gov/stopransomware/ransomware-guide | partial read | Backup recommendations |
| B8 | US-CERT, *Data Backup Options*, https://www.cisa.gov/sites/default/files/publications/data_backup_options.pdf | partial read | The 3-2-1 rule |
| B9 | AWS, S3 Object Lock, https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html | partial read | Retention mode passages |
| B10 | AWS Backup Vault Lock, https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html | partial read | Lock modes and deletion |
| B11 | AWS, what S3 replication copies, https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html | partial read | Delete behaviour |
| B12 | Google Cloud, DR planning guide, reviewed 2024-07-05, https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide | partial read | RTO, RPO, cost and cold/warm/hot lines |
| B13 | AWS Prescriptive Guidance, multi-Region fundamental 1, https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/fundamental-1.html | partial read | RTO, RPO and tier tables |
| B14 | PostgreSQL docs, pg_basebackup, https://www.postgresql.org/docs/current/app-pgbasebackup.html | partial read | Read by the fact checker: the log method (`stream` by default) |
| B15 | PostgreSQL docs, administration functions, https://www.postgresql.org/docs/current/functions-admin.html | partial read | Read by the fact checker: pausing replay; promotion ends a pause |
| B16 | PostgreSQL source, REL_18_STABLE `xlogrecovery.c`, https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/access/transam/xlogrecovery.c | partial read | Read by the fact checker: the pause state starts as not paused |

Added 2026-12-26 after review. The fact checker (and, for the first four
points, the second staff reviewer) read these, not the writer:

- SQL dumps cannot be used for log replay, and a full `pg_wal` disk shuts the
  server down (B3, https://www.postgresql.org/docs/current/continuous-archiving.html).
- `pg_basebackup` includes the log by default (B14).
- Promotion ends the apply delay (B4,
  https://www.postgresql.org/docs/current/runtime-config-replication.html).
- Replay can be paused, and promotion ends a pause (B15, fact checker only).
- A restart clears the pause; the docs pages do not say it (B16, fact checker
  only).

## Findings

### What it is and why
- RPO: the point before a disruption to which data can be recovered, that is,
  how much loss is tolerable. RTO: how long a resource may be down before the
  harm is unacceptable, kept under the maximum tolerable downtime (B2).
  [verified: read in source]
- Set both per workload with the business; tighter targets cost more (B13,
  B12). [verified: read in source]
- Replication is not recoverability: a corrupt row or wrong delete reaches
  every replica, likely before you can isolate it (B1).
  [verified: read in source]
- What matters is restoring, not having backups; an archive (kept for audit)
  is not a backup you can load back in time (B1, B5).
  [verified: read in source]

### What goes wrong with data
- Causes: user action, operator error, application bugs, infrastructure
  defects, hardware, site loss (B1); also deliberate attackers and insiders
  (B5). [verified: read in source]
- In a study of 19 Google recoveries the commonest user-visible losses were
  deletion or broken references from software bugs; the hardest were slow
  corruption found weeks to months later (B1). [verified: read in source]

### Options and when each fits
- Soft delete (mark now, purge later) is the main defence against developer
  error, second against user error; common delays 15 to 60 days (B1).
  [verified: read in source]
- Periodic backups set the recovery point by their frequency (B6).
  [verified: read in source]
- Point-in-time recovery: a base backup plus an unbroken sequence of archived
  log, replayed to a chosen moment. It restores a whole database cluster, not
  a subset, and needs much archive storage (B3). [verified: read in source]
- Log archiving only ships finished segments, so a quiet server can hold
  unarchived commits for long; archive_timeout bounds this (B3).
  [verified: read in source]
- A delayed standby replays commits late, leaving a window to catch a
  mistake; it costs log storage on the standby (B4). [verified: read in source]
- Tiers: frequent quick copies near the data, fewer in other storage, and
  further ones offline or off site, each guarding against failures that the
  one before shares (B1). [verified: read in source]
- 3-2-1: three copies, two kinds of media, one off site (B8).
  [verified: read in source]

### Keeping backups from being destroyed
- Ransomware often hunts for reachable backups; keep them offline, encrypted
  and tested (B7). [verified: read in source]
- Object Lock compliance mode stops any user, including the root account,
  from deleting a protected version until retention ends; governance mode can
  be bypassed with permission (B9, B10). [verified: read in source]
- S3 replication does not copy delete markers by default, and lifecycle
  deletions are not replicated as markers (B11). [verified: read in source]
- Copies in another account limit the damage of a compromised one (B6).
  [verified: read in source]
- Backups need the same integrity protection as primary data (B5).
  [verified: read in source]
- Restores must not bring back data that was meant to be destroyed (B5).
  [verified: read in source]

### Testing
- Recovery is only known to work if you actually do it; automate full
  restore tests, run them continually and alert when they stop succeeding
  (B1). [verified: read in source]
- Check restore time and machine capacity, not only success (B1).
  [verified: read in source]
- Validate data out of band to find corruption while backups still reach
  back far enough (B1). [verified: read in source]
- Restoring needs infrastructure, configuration and code too (B6).
  [verified: read in source]

## Numbers
| Number | Conditions | Source |
|---|---|---|
| Backup retention 30 to 90 days | Where Google drew the line for many services | B1 |
| Soft delete 15, 30, 45 or 60 days | Common choices | B1 |
| archive_timeout of "a minute or so" is usually reasonable | PostgreSQL | B3 |
| Tiers: RTO 15 min and RPO 5 min; 15 min to 6 h and 2 h; 6 h to days and 24 h | An example table, not a standard | B13 |

Derived: with a daily backup and no log archiving, the worst case loses nearly
24 hours; a bad change found after the retention period cannot be undone from
backups. [derived]

## Disagreements and open questions
- B1 says point-in-time recovery across several datastores, with all other
  goals met, is not achievable today (at the time of writing); single-database
  PITR (B3) is routine. Keep the scope clear.
- B8's 3-2-1 is aimed at individuals and small organisations.
- No source gave a general restore speed; do not invent one.

## Further reading
- B1: the one to read; long, about an hour (estimate).
- B3: how point-in-time recovery works, concretely.
- B5, chapter 9: recovery under attack.
- B7, backup section: short checklist.
