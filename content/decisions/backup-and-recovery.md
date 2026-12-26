---
title: "What can you lose, and for how long? Backups and recovery"
slug: backup-and-recovery
type: decision
stage: strategies
learned:
  - "Set a recovery point and recovery time for each kind of data, against each kind of failure."
  - "Work out how long a restore takes and compare it with your target."
  - "Keep a backup that a bad script or an intruder cannot delete, and prove that it restores."
summary: "For a database you cannot rebuild: a daily copy of its files plus its change log, both also copied where your everyday systems cannot delete them, and a tested restore."
minutes: 11
status: published
fact_check: pass          # round 1, 2026-12-26, reviews/backup-and-recovery/fact-check-1.md
comprehension: pass       # round 1, 2026-12-26, reviews/backup-and-recovery/comprehension-1.md
last_reviewed: 2026-12-26
---

# What can you lose, and for how long? Backups and recovery

## The short answer

**You only know once you have run a restore.** By default, for a database you
cannot rebuild: a daily copy of its files plus its change log saved
continuously, both also copied where your everyday systems cannot delete them,
and a restore test that runs automatically.

A replica is not a backup: it copies your mistakes. If losing a day is
acceptable (two, if one run fails), a daily backup is enough. If a restore takes
longer than you can be down, change the design or the promise.

## Before you read

- [Redundancy](redundancy.md): zones, regions, losing a machine.
- [Replication](../blocks/replication.md): replicas copy each write.
- [How databases work](../blocks/how-databases-work.md): changes are logged
  first.

## In plain words

You keep yesterday's copy of a document in a drawer. If someone ruins today's,
you take out the drawer copy. You lose the work done since, and the time it
takes to fetch it and check it.

A **backup** is that drawer copy: your data as it was at an earlier moment,
kept apart. Using it is a **restore**.

A replica is different. It follows the original, so a wrong delete or a corrupt
row reaches it too, probably before you can stop it. It helps when a machine
dies, and much less when the data itself is damaged.

Two limits say what you need. The **recovery point objective (RPO)** is how
much recent data you may lose, measured in time. The **recovery time objective
(RTO)** is how long you may be down before the harm is unacceptable.

![A timeline from top to bottom. The last good copy is taken. Writes after it are lost: this gap is the recovery point. Then the damage happens. The service is down while you restore: this gap is the recovery time.](../assets/backup-and-recovery/timeline.svg)

The targets are what you want. What you get is found by restoring: how old was
the newest record that came back, and how long did it take?

## When to choose what

### First: set the targets, per kind of data

Amazon Web Services (AWS) guidance says to set targets for each workload with
the business. It and Google Cloud's guidance both tie targets to the business
and say that tighter ones cost more.

Ask of each store: can it be rebuilt from another? A search index built from
your database may need no backup, only a rebuild you have timed. Orders, user
files and account records usually cannot be rebuilt.

One store can also need different answers for different failures. A dead disk
can be met by a replica. A wrong delete needs an earlier copy.

### Then: which protection

| Protection | What it gets you back | Its limit |
|---|---|---|
| **Soft delete** | A record marked deleted, not yet removed | Only deletes that go through it |
| **Periodic backup** | Data as of the last run | Loses everything since |
| **Point-in-time recovery** | The database at a chosen moment | Restores the whole database |
| **Delayed replica** | A copy running behind on purpose | Only mistakes caught in time |
| **Locked or offline copy** | A copy that survives deletion | Older, or slower to use |

With **soft delete**, your application hides the record and removes it for good
later. Google's book *Site Reliability Engineering* calls it the main defence
against developer mistakes.

**Point-in-time recovery** takes a full copy, then saves every later change
from the database's log. To recover, you load the copy and replay the log up to
just before the damage. Restore into a new server and keep the damaged one: it
holds the writes made since.

In PostgreSQL, the full copy must be a copy of the database's files (made with
`pg_basebackup`, for example), not a SQL dump such as `pg_dump`, because the
log cannot be replayed onto a dump. You need an unbroken run of saved log, and
you get back the whole database server, not one table or customer. If you keep
only a daily file copy, you still need the log written while it was taken (the
files change as they are copied, and the log makes them consistent), which
`pg_basebackup` includes by default.

A **delayed replica** applies changes late, say by an hour. A bad command
reaches it at once but waits in its log. If you notice within the hour, pause
replay immediately, and read the lost rows from the replica while it is paused.
Do not restart it, which clears the pause. Do not promote it (make it the main
database) as it stands, because that applies the waiting changes, the bad one
included.

### The decision in one picture

![First: can the data be rebuilt from another store? If yes, time the rebuild, and if that is too slow, change the design or the target. If no: may you lose a day of writes, or two if a run fails? If yes, take daily backups. If no, take a daily file copy and add the change log for point-in-time recovery. For both backup answers, also copy everything kept, the log included, where it cannot be deleted, and test the restore. If the tested restore is too slow, change the design or the target.](../assets/backup-and-recovery/decision.svg)

### The default, spelled out

This is for a database. A large set of user files may not copy in a day; one
approach there is to keep old versions of each file, under a lock.

1. Soft delete what users and staff can delete, with a purge date.
2. Take a daily full copy of the database's files (not a SQL dump) and save the
   change log continuously.
3. Keep them at least 30 days, longer if damage could hide longer.
4. Copy both to a separate account, under a lock that stops deletion, the log
   as often as your recovery point needs. Check what your service copies: the
   log, or only snapshots (copies of the disks or data as of one moment).
5. Restore automatically and often, check the data and record the time taken.
6. Raise an alert in three cases. A restore test brings back nothing newer than
   your recovery point allows, measured at the time of the test. The newest log
   in the locked copy is older than that limit. No test has passed lately. In
   PostgreSQL, failed log archiving (saving the log elsewhere) also fills the
   disk, which can take the database down.

A separate account limits what a stolen login can reach. A lock goes further:
AWS's S3 file storage, in its **compliance mode**, stops every user, including
the account owner, from deleting a protected version until its retention ends,
except by closing the whole AWS account.
Its weaker governance mode can be bypassed by those given permission.

The job that writes backups should not have the right to delete them. Keep the
keys that decrypt them somewhere that survives the same attack.

## What it costs

- **Storage.** Every full copy and every day of log is kept until it expires,
  and the locked copy in a second account is paid for again. On the sizes in
  Rough numbers below, 30 days of daily 2 TB copies are 60 TB plus 1.5 TB of
  log, doubled by the second account. Weekly copies need about 11.5 TB (five
  copies and the log) before doubling, ignoring compression and incremental
  copies (which save only what changed).
- **A lock cuts both ways.** You cannot remove a locked copy early either, even
  to save money. Check any legal duty to erase data before choosing the period,
  and make sure a restore does not bring erased records back.
- **Soft-deleted data.** It takes space, every query must skip it, and somebody
  has to write and watch the job that purges it.
- **Restore testing.** It needs spare machines, automation and someone who acts
  on a failure.
- **Load.** Full backups read the whole store. Schedule them away from your
  busiest hours, and watch what they do to response times.
- **Practice.** Restoring also needs infrastructure, settings and code. Those
  must be recoverable too, and the people on call must have run the steps
  before the day they need them.

## Rough numbers

**Recovery point.** With only a daily backup, the worst loss is about 24 hours
plus the time a run takes, if the copy shows the data as it was when the run
started: a 3-hour run makes it
27. If last night's run failed unnoticed, add another 24.

With the log saved, **if you lose the server**, the exposure is what has not
yet left it. PostgreSQL's log archiving sends the log in segments (fixed-size
files, normally sent once full), so a quiet server can hold changes for long;
its `archive_timeout` setting limits this, and a minute or so is usually
reasonable. Against an intruder, the exposure is the age of the newest locked
copy. After a wrong delete, rewinding the whole database also loses every good
write made since.

**Recovery time.** We have no trustworthy general restore speed, so measure
yours. Suppose 2 TB of data copied at 200 MB a second: 2,000,000 ÷ 200 =
10,000 seconds, about 167 minutes. Suppose 50 GB of log a day, replayed at 50 MB
a second. A week of log is 350,000 MB, so 7,000 seconds or 117 minutes. A day
is 17 minutes.

| Step (minutes, supposed) | Weekly full copy | Daily full copy |
|---|---|---|
| Notice and decide | 30 | 30 |
| Prepare machines | 20 | 20 |
| Copy the data | 167 | 167 |
| Replay the log, worst case | 117 | 17 |
| Check the result | 60 | 60 |
| **Total** | **394** | **294** |

That is about 6.6 hours against 4.9. A one-hour target fails both ways, because
copying alone takes nearly three. Changing the design can mean, for example,
splitting the data so parts restore in parallel, if the copy speed allows it.

## How it fails

### The backups were not there

On 31 January 2017, GitLab reported, an engineer repairing replication removed
the primary (main) database's data folder. The scheduled database dumps had
been failing because of a version mismatch, and the failure e-mails were
rejected, so nobody knew. Disk snapshots were not turned on for the database
servers. A snapshot someone had taken by hand, about six hours old, saved them,
and copying it back took about 18 hours on slow disks. Database changes made in
those six hours were lost.

*Defence:* alert on the age of the newest restorable copy, not on a job
reporting failure. Silence must raise the alarm.

### The backup was fine, the restore was not built

In April 2022, Atlassian reported, a script given the wrong kind of ID deleted
883 sites, belonging to 775 customers and Atlassian itself. Backups with point-in-time recovery existed. Restoring many
customers into stores they shared with others had not been built, and restores
ran for up to 14 days.

*Defence:* rehearse bringing back **one customer**, then many at once. Our
suggestion: restore a side copy (a separate copy, away from the live system) to
just before the damage, extract that customer's rows and files, then write them
into the live system. Rolling the whole database back would undo everyone
else's later work. Decide in advance what wins where the customer has changed
something since.

### The damage is older than the backups

Google's book says the hardest cases in a study of 19 recoveries were slow
corruption, found weeks to months later. With 30 days of copies, damage done
today and found 45 days later has no clean copy left.

*Defence:* check the data regularly while old copies still exist, and keep some
copies longer.

### The attacker reaches the backups

The US Cybersecurity and Infrastructure Security Agency (CISA) warns that
**ransomware** (software that encrypts your data and demands payment) often
hunts for reachable backups.

*Defence:* CISA advises keeping them offline, encrypted and tested. A locked
copy in another account is our cloud substitute when offline is impractical,
not the same thing. Close the way in first. Then restore a side copy to a point before the
intrusion, and keep the live database: it may hold honest writes made since.

## Going deeper

**Several stores will not agree.** Restore a database to 10:00 while files, a
queue and a payment provider reflect 10:20, and records point at things that
disagree. Google's book said that point-in-time recovery across several data
stores, with its other goals also met, could not then be achieved.

So name one store as the truth for each fact. Rebuild what is derived from it,
and compare the rest afterwards. Keep deleted files longer than your database
can be rewound, so old rows do not point at missing files. Emails sent and
payments made cannot be restored away: reconcile them from the other side's
records. Two Form3 engineers described a process for doing this with an outside
party's reports, for restoring onto their standby cloud.

**A region or provider account can be the thing you lose.** Put a copy outside
both, according to what you must survive. In 2024 Google Cloud reported that a
blank setting in an internal tool led to a customer's private cloud (UniSuper's)
being deleted without notice. Backups in the same region survived and, with
third-party backup software, helped the restore.

**A copy of a bucket is not automatically a backup.** AWS's S3 replication does
not, by default with current-style rules, copy the marker that records a delete. That is one behaviour,
not a promise about damaged or overwritten files.

**Testing has a ceiling.** GitHub reported in 2018 that it tested restores
daily, so it knew how long they took, and rebuilding a large database cluster
still took hours. A test tells you the recovery time. It does not shorten it.

## Check yourself

<details>
<summary>1. Why is a replica not a backup?</summary>

It follows the original, so a wrong delete or corrupt row is copied to it. A
backup holds the data as it was earlier.

</details>

<details>
<summary>2. You have 600 GB, copy at 100 MB a second, and promise to be back in one hour. Can you?</summary>

No. 600,000 ÷ 100 = 6,000 seconds, or 100 minutes, before any replay or
checking. Change the design, such as splitting the data so parts restore in
parallel (if the copy speed allows it), or change the promise.

</details>

<details>
<summary>3. A script deleted one customer's records at 14:00. You restored the whole database to 13:59, and now others say orders are missing. What happened?</summary>

The restore undid every write after 13:59, not only the bad ones. Restore to a
side copy and bring back that customer alone. Recover the other orders from the
damaged database, if you kept it.

</details>

## Read or watch next

- **Google, "Data Integrity"** (about an hour). The fullest treatment of
  recovery we read. [Read](https://sre.google/sre-book/data-integrity/)
- **PostgreSQL, "Continuous Archiving and PITR"** (about 20 minutes). Point-in-time
  recovery, concretely.
  [Read](https://www.postgresql.org/docs/current/continuous-archiving.html)
- **GitLab's postmortem** (about 15 minutes). Backups that did not exist.
  [Read](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/)
- **Atlassian's incident review** (about 30 minutes). Restoring at scale.
  [Read](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. Figures were not
seen. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Google, *Site Reliability Engineering*, [Data Integrity](https://sre.google/sre-book/data-integrity/) | partial read: large parts, by search | Replication copies mistakes; soft delete; slow corruption and the 19 recoveries; automated restore tests, their time and capacity, alerts; validating data; several data stores |
| NIST, [SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf) | partial read: definitions | Recovery point and time objectives |
| PostgreSQL, [Continuous archiving](https://www.postgresql.org/docs/current/continuous-archiving.html) | partial read; the fact checker also read the SQL dump and full-disk points | Point-in-time recovery, file copy rather than SQL dump, whole-server restore, segments, `archive_timeout`, disk filling when archiving fails |
| PostgreSQL, [Replication settings](https://www.postgresql.org/docs/current/runtime-config-replication.html) | partial read: one setting; also read by the fact checker | Delayed replica; promotion applies waiting changes |
| PostgreSQL, [pg_basebackup](https://www.postgresql.org/docs/current/app-pgbasebackup.html) | partial read: the log method, by the fact checker | The log is included by default |
| PostgreSQL, [Administration functions](https://www.postgresql.org/docs/current/functions-admin.html) | partial read: replay pause, by the fact checker | Pausing replay |
| PostgreSQL, [source, REL_18_STABLE `xlogrecovery.c`](https://github.com/postgres/postgres/blob/REL_18_STABLE/src/backend/access/transam/xlogrecovery.c) | partial read: pause state, by the fact checker | A restart clears the pause |
| Google, *Building Secure and Reliable Systems*, [chapter 9](https://google.github.io/building-secure-and-reliable-systems/raw/ch09.html) | partial read: search hits | Erased data must not return |
| AWS, [Disaster recovery options](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html) | partial read: backup sections | Backup frequency sets the recovery point; another account; restoring needs infrastructure and code |
| AWS, [Multi-Region fundamental 1](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/fundamental-1.html) | partial read | Targets set per workload with the business |
| Google Cloud, [DR planning guide](https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide), 2024 | partial read | Tighter targets cost more |
| CISA, [StopRansomware Guide](https://www.cisa.gov/stopransomware/ransomware-guide) | partial read: backup recommendations | Ransomware and backups |
| AWS, [S3 Object Lock](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-lock.html) | partial read: retention modes | Compliance and governance modes |
| AWS, [Backup Vault Lock](https://docs.aws.amazon.com/aws-backup/latest/devguide/vault-lock.html) | partial read: lock modes | Deletion under a lock |
| AWS, [What S3 replication copies](https://docs.aws.amazon.com/AmazonS3/latest/userguide/replication-what-is-isnot-replicated.html) | partial read: delete behaviour | Delete markers |
| GitLab, [Database outage postmortem](https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/), 2017 | partial read: timeline, recovery, restore | The 2017 incident |
| Atlassian, [April 2022 review](https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage) | partial read: summary, restore, lessons | The 2022 incident |
| GitHub, [October 21 analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | partial read: backup passages | Daily restore tests; rebuild time |
| Google Cloud, [UniSuper incident](https://cloud.google.com/blog/products/infrastructure/details-of-google-cloud-gcve-incident), 2024 | partial read: search hits | The 2024 incident |
| McFarlane and Holditch, [Form3 talk](https://www.infoq.com/presentations/form3-multicloud-architecture/), 2026 | partial read: parts of the transcript | Reconciling after a restore |

**Our own reasoning, not taken from a source:**

- The drawer comparison, measuring achieved targets by the newest record and
  the elapsed time, and asking whether a store can be rebuilt.
- The default as a set, the 30-day floor, the alerts, old file versions, pausing
  replay, keeping the damaged server, checking what a service copies, the
  writer having no delete right, and where to keep keys.
- The costs of locks, soft delete and load.
- All the recovery time, recovery point and storage sums, and the day-45 example.
- The one-customer method, naming a store of truth, keeping files longer, the
  locked copy as a substitute for offline, and the check questions.
- Restoring a side copy after an intrusion, putting a copy outside the region and
  provider account, and that testing does not shorten a restore.

The research notes for this page are kept in the project repository.
