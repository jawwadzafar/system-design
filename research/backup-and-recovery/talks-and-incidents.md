# Backup and recovery (step 55): talks and incidents

Researched 2026-12-26. Robots files checked; pages and PDFs fetched with curl
(default client name). Nothing was watched or listened to.

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | Bennett (Google), *Tradeoffs in Resiliency: Managing the Burden of Data Recoverability*, SREcon18 Europe, https://www.usenix.org/conference/srecon18europe/presentation/bennett | slides read | Text of the slide PDF, first part (about 7,000 of 13,000 characters) |
| T2 | McFarlane and Holditch (Form3), QCon London 2026, https://www.infoq.com/presentations/form3-multicloud-architecture/ | partial read | Transcript passages on backup, restore and failover |
| T3 | Brush (Google), *Disaster Recovery Across a Million Pieces*, QCon San Francisco 2023, https://qconsf.com/presentation/oct2023/disaster-recovery-across-million-pieces | abstract only | Abstract and speaker interview |
| T3b | InfoQ news report of T3, https://www.infoq.com/news/2023/10/disaster-recovery-million-pieces/ | secondary summary | A reporter's account |
| T4 | Comellas and Butow (Dropbox), disaster recovery testing, QCon New York 2016, 45:11, https://www.infoq.com/presentations/dropbox-drt/ | abstract only | No transcript |
| I1 | GitLab, *Postmortem of database outage of January 31*, 2017, https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ | partial read | Timeline, broken recovery, restore. Robots file blocks AI clients only from certain folders, not this path |
| I2 | Atlassian, *Post-Incident Review on the April 2022 outage*, https://www.atlassian.com/blog/how-we-build/post-incident-review-april-2022-outage | partial read | Summary, restore approach, data loss, lessons |
| I3 | GitHub, *October 21 post-incident analysis*, 2018, https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | partial read | Backup and restore passages |
| I4 | Google Cloud, *Sharing details of a recent incident impacting one of our customers* (UniSuper), 2024, https://cloud.google.com/blog/products/infrastructure/details-of-google-cloud-gcve-incident | partial read | Search hits: cause, scope, backups |
| I5 | Google, Gmail blog, *Gmail back soon for everyone*, 2011, https://gmail.googleblog.com/2011/02/gmail-back-soon-for-everyone.html | partial read | Main post and first update |
| I6 | SRE book ch. 26, the Gmail and Google Music recoveries, https://sre.google/sre-book/data-integrity/ | partial read | Case study passages |
| X1 | OVHcloud newsroom on the Strasbourg fire | could not access | Robots file disallows an AI client. Press accounts seen only as search results; not used |

## What the talks teach
- Redundancy is not durability: corrupt writes and deletes replicate. A backup
  is not a restore, a restore is not a recovery; find out where backups are,
  which one you need, whether it holds what you expect and whether there is
  room to unpack it (T1, slides). [verified]
- A snapshot lives in the past, so most recoveries patch in partial data,
  merge newer data and repair dependencies (T1, slides; no narration).
  [verified as slide text]
- Restore time was the bottleneck of a real standby plan; after restoring from
  backup, gaps had to be reconciled from an outside party's reports (T2).
  [verified]
- Restoring many stores can leave them disagreeing; approaches are rebuild or
  restore and reconcile (T3 abstract). [verified as abstract]

## Real incidents
- **GitLab, 31 January 2017** (I1). An engineer removed the primary's database
  directory while repairing replication. pg_dump backups had been failing on a
  version mismatch, the failure emails were rejected so nobody knew, disk
  snapshots were not enabled for database servers, and replication was not
  meant for disaster recovery. Recovery used a manual snapshot about 6 hours
  old; copying took about 18 hours on slow disks.
- **Atlassian, April 2022** (I2). A script given site IDs in place of app IDs
  deleted 883 sites (775 customers). Backups existed with point-in-time
  recovery, but restoring many tenants into shared stores had not been built;
  restores ran up to 14 days. Fixes: soft delete everywhere, automated bulk
  restore, exercises.
- **GitHub, 2018** (I3). Restores were tested daily so duration was known, but
  a full cluster rebuild from remote storage still took hours; delayed
  replicas had covered earlier cases.
- **UniSuper on Google Cloud, 2024** (I4). A blank parameter in an internal
  tool set a fixed term, after which the private cloud was deleted without
  notice. Backups in Cloud Storage in the same region survived and, with
  third-party backup software, aided the restore.
- **Gmail, February 2011** (I5, I6). A storage software bug removed mail for
  0.02% of users despite multiple copies; restore came from offline tape and
  took days. Restores had been rehearsed.

## Numbers
| Number | Context | Source |
|---|---|---|
| Lost database changes from 17:20 to 00:00 UTC; about 18 h to copy | GitLab 2017 | I1 |
| About 300 GB already removed when stopped | GitLab | I1 |
| 883 sites, 775 customers, up to 14 days; no more than 5 minutes of data lost for any; 30-day retention | Atlassian 2022 | I2 |
| Backups every 4 hours | GitHub 2018 | I3 |
| 0.02% of users | Gmail 2011, first announcement | I5 |

Note: I2's "no more than 5 minutes" sits beside its own account of 57
customers first restored to an earlier point, later repaired. [verified]

## Watch or read next (none watched)
Beginner friendly: I1 (the clearest story of backups that did not exist);
T1 slides (short). Senior: I2 (restore as a capability at scale); I6;
T3 (abstract only seen; recommend with that caveat).

## Open items for the fact checker
- I5 updates give a smaller later figure (0.012% remaining); quote carefully.
- I6 Google Music counts, if used, need the surrounding text read.
- T3b is a reporter's summary and supports no claim alone.
