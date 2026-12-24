# Talks, videos and incidents: "Should you add read replicas?"

Research notes for the `read-replicas` page. Scope: conference talks, lectures and first-party
incident write-ups. Documentation, papers and engineering articles are in the companion file
`written-sources.md` (its IDs S1 to S20 are used here for cross-reference).
Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I cannot play media. Every talk below was
  reached through an official transcript, the speaker's own written version, or not at all.
- Every page listed as read was read **raw**: I downloaded the page and read the extracted text
  myself (`w3m` for HTML, `pdftotext` for PDF). No fetch-tool digest was used as evidence. Two web
  searches were used to find candidates; their result summaries are leads only and nothing from
  them is cited as fact.
- Video length is given only where a fetched page states it.
- Short quotes are under 25 words. Nothing is quoted at length.
- Hostnames that appear in the incident reports are deliberately not reproduced here.

## 1. Source access log

| # | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How |
|---|-------|------------------|--------------------|------|-----|--------|------|--------------|-----|
| T1 | Relational Data at the Edge | Justin Kwan, Vignesh Ravichandran (Cloudflare) | QCon San Francisco 2023, published by InfoQ | recorded 2023; page dated 3 Apr 2024 | https://www.infoq.com/presentations/cloudflare-edge-database/ | 44:30 (stated on page) | 2 | `partial read` of the official transcript | raw. The official InfoQ transcript is on the page (about 390 non-blank lines as extracted). Read in full: the single-data-centre topology passage, the replication-lag passage, and the 2020 incident passage through the resynchronisation fix (roughly a quarter of the transcript). The rest was only keyword-scanned. Video and slides not accessed. |
| T2 | Distributed Systems, lecture 5 "Replication" and start of lecture 6 | Martin Kleppmann | University of Cambridge, Computer Science Tripos Part IB | notes for Michaelmas 2021/22; the library survey records the videos as 2020 recordings | notes https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf ; playlist https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB (URL printed on the notes' title page) | not stated on any page fetched | 2 | `partial read` of the lecturer's own written notes | raw. Read the read-after-write passage (section 5.2, slide 97), the "Database leader replica" passage (5.3, slide 103) and the opening of chapter 6 on manual failover (slide 105). These are lecture notes, not a transcript. The playlist page was not fetched this session; its existence rests on the notes' title page and the library survey. Video not accessed. Same document as S20. |
| I1 | October 21 post-incident analysis | Jason Warner (GitHub) | GitHub Blog | 2018 (30 Oct; updated 19 Dec 2021) | https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | 14 minutes reading time (stated on page) | 1 | `full text read` | raw. Whole post: background, timeline, next steps, conclusion. Three diagrams seen only as their captions. |
| I2 | Postmortem of database outage of January 31 | GitLab (author name not captured; the text apologises "as GitLab's CEO") | GitLab Blog | 2017 (10 Feb) | https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ | not stated | 1 | `full text read` | raw. Whole analysis from the summary through "Improving recovery procedures" and the closing notes. The user-facing "Troubleshooting FAQ" at the end was read only in part. |
| I2b | GitLab.com database incident (the first, same-week report) | GitLab | GitLab Blog | 2017 (1 Feb, date from memory; not captured from the page) | https://about.gitlab.com/blog/gitlab-dot-com-database-incident/ | not stated | 1 | `partial read` | raw, keyword-matched lines only (about ten lines mentioning replication and lag). Used for one detail, flagged for re-check. |
| I3 | A Byzantine failure in the real world | Tom Lianza, Chris Snook (Cloudflare) | Cloudflare Blog | 2020 (27 Nov) | https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/ | 10 minute read (stated on page) | 1 | `partial read` | raw. Read from the start through the timeline, "Reduce Load, Leverage Redundancy", "The Dashboard", "Database Replica Rebuilt" and the first two paragraphs of "Redundant Points of Failure". The remaining closing paragraphs were not read. |
| I4 | The Day of the RDS Multi-AZ Failover | Rajeev Rai (Razorpay; name shown at the foot of the post) | Razorpay Engineering Blog | 2020 (8 Jun), about an incident in December 2019 | https://razorpay.com/blog/day-of-rds-multi-az-failover/ | 9 mins read (stated on page) | 1 | `full text read` | raw. Whole post. Three diagrams not seen. |
| I5 | When failover isn't safe: Building high-availability PostgreSQL on Kubernetes | Shree Sampath (Datadog) | Datadog Engineering Blog | 2026 (4 Jun) | https://www.datadoghq.com/blog/engineering/postgresql-ha-kubernetes | not stated | 1 | `partial read` | raw (the site's markdown rendition). Same document as S17. A planned failure exercise in staging, not a production incident; listed here because it documents a failure mode. |

Discarded or failed candidates:

- A GitHub MySQL high-availability talk on InfoQ: the URL I guessed from memory returned 404. I
  could not confirm such a presentation exists there. Dropped.
- "Autopsy of a MySQL automation disaster" (Jean-François Gagné): appeared in a search result as a
  slide deck on a slide-sharing site. The conference archive URL I tried returned 404, and the
  slides were not opened. Existence of the deck is confirmed only by the search listing; event and
  year are not confirmed. Not used. A possible lead for the owner.
- Second GitHub post about the October 2018 incident (a guessed URL): 404. Not used.
- Other InfoQ talks surfaced by search (Azure Cosmos DB, "Mind Your State for Your State of Mind",
  "Why Distributed Systems Are Hard"): seen only as search-result summaries, not opened, and
  off-centre for this page. Not used.
- MIT 6.5840 primary-backup lecture: not looked up this session.
- No educational-channel (tier 3) video was confirmed this session, so none is recommended.

## 2. What each accessed source teaches

### T1. Cloudflare, "Relational Data at the Edge" (QCon SF 2023, transcript)

- Their standard PostgreSQL cluster in one data centre is a primary, one synchronous replica and at
  least two asynchronous replicas. Losing an asynchronous replica does not affect applications.
  Losing the synchronous replica halts the application, by choice, so writes are never accepted
  without a second copy. On failover the synchronous replica is the one promoted.
  `[verified: read in transcript]`
- Replication lag becomes pronounced under heavy traffic. Named offenders: schemas with many
  redundant indexes (each write is amplified and all of it must be replicated), bulk jobs such as
  ETL, migrations and mass deletions, and autovacuum. `[verified: read in transcript]`
- They tell application teams to plan for up to 60 seconds of replication lag (an internal
  objective). `[verified: read in transcript]`
- Defences they list: split bulk writes into smaller batches; for read-after-write, read from the
  primary or the synchronous replica (or cache) directly after writing. They also mention, as a
  deliberately unsafe option, removing all replicas so there is nothing to lag.
  `[verified: read in transcript]`
- The speakers call physical streaming replication "all or nothing": the replica gets every block,
  with no way to choose what is replicated. `[verified: read in transcript]`
- The speakers' account of the 2020 incident is in section 3 (I3). One detail differs from the
  blog; see open items.

### T2. Kleppmann, Cambridge lecture notes (the written version of the lectures)

- Leader-based database replication is total-order broadcast of committed transactions: the leader
  fixes the commit order and followers apply the log in that order.
  `[verified: read in the notes]`
- Read-after-write consistency, stated carefully: after writing, the same client reads its value or
  a later one. The motivating example is a post that vanishes on refresh.
  `[verified: read in the notes]`
- Manual failover works for planned maintenance; for a sudden failure it is limited by how fast a
  person can respond, "several minutes" at best, during which no writes are processed. Automating
  the choice of a new leader safely is what consensus is for. `[verified: read in the notes]`
- The notes' own treatment of split brain is in the consensus chapter (a slide line says to prevent
  two leaders at the same time). Only that one line was seen. `[verified: single line]`

### I5. Datadog, failover exercise (see S17 for detail)

- With asynchronous failover candidates, a zone-level network slowdown left every standby too far
  behind to promote; the failover manager correctly refused, and the cluster had no writable
  primary until the network recovered. Fix: make the failover candidates synchronous and leave read
  replicas asynchronous and out of the promotion pool. `[verified: read in source]`

## 3. Real incidents

### I1. GitHub, 21 to 22 October 2018

**What happened.** Maintenance on network equipment cut the link between a US East Coast network
hub and the primary East Coast data centre for 43 seconds. Service was degraded for 24 hours and
11 minutes. `[verified: read in source]`

**Setup.** Several MySQL clusters, from hundreds of gigabytes to nearly five terabytes, each with
up to dozens of read replicas. Writes go to each cluster's primary; reads go to replicas "in the
vast majority of cases". A failover manager built on Raft handled promotion automatically.
`[verified: read in source]`

**Mechanism.**

1. During the partition the failover manager's nodes outside the East Coast data centre formed a
   quorum and promoted West Coast replicas to primary. When the link returned, applications began
   writing to the new West Coast primaries. `[verified: read in source]`
2. The old East Coast primaries held a few seconds of writes that had never been replicated west.
   The new primaries then took writes of their own. Each side now had data the other lacked, so
   failing straight back was unsafe. `[verified: read in source]`
3. By the time database engineers were working on it, the West Coast had nearly 40 minutes of new
   writes. GitHub chose to keep them (fail forward) and accept a long degradation to protect data.
   `[verified: read in source]`
4. East Coast replicas had to be rebuilt from backups: multiple terabytes per cluster, hours each.
   `[verified: read in source]`
5. Once primaries were back on the East Coast (11:12 UTC on the 22nd), dozens of read replicas were
   still "multiple hours" behind. Because reads were spread across the pool, a request had a good
   chance of landing on a badly delayed replica, and users saw inconsistent data.
   `[verified: read in source]`
6. Catch-up was estimated by linear extrapolation and was wrong: it followed a decay curve, and by
   13:15 UTC, near peak traffic, lag was growing. Adding more read replicas spread the read load
   and allowed replication to catch up. Replicas were in sync by 16:24 UTC.
   `[verified: read in source]`

**Fix and follow-up.** Stop the failover manager promoting primaries across regions; move towards
serving from several data centres actively; invest in fault injection. Un-replicated writes were
recovered from the old primaries' binary logs for manual reconciliation.
`[verified: read in source]`

**Why it matters for the page.** Asynchronous replication plus automatic promotion can produce two
diverged primaries in under a minute; and read replicas that are also busy serving reads may fail
to catch up at all.

### I2. GitLab.com, 31 January 2017

**What happened.** The primary PostgreSQL database's data directory was deleted by mistake during
an attempt to rebuild the standby. GitLab.com was down for about 18 hours and lost about six hours
of database changes. `[verified: read in source]`

**Setup.** One primary and one secondary in hot-standby mode, the secondary used only for failover.
All load was on the primary. Trying out read load balancing across several servers was the task
under way in staging that day. `[verified: read in source]`

**Mechanism.**

1. A spike in database load (suspected spam, plus a background job hard-deleting a flagged
   account's data) made the secondary's replication fall behind. `[verified: read in source]`
2. The primary removed log segments the secondary still needed. With no log archive, the secondary
   could not resume and had to be rebuilt from a full copy. `[verified: read in source]`
3. The rebuild was manual and not well documented. The copy tool appeared to hang (it was waiting
   silently for the primary), and settings had to be changed and the primary restarted along the
   way. `[verified: read in source]`
4. An engineer, intending to clear the secondary's data directory again, ran the removal on the
   primary. About 300 GB was gone before it was stopped. `[verified: read in source]`
5. The secondary had already been wiped for the rebuild, so there was no copy to fail over to.
   Daily logical backups had been failing silently (a version mismatch, with failure e-mails
   rejected). Disk snapshots were not enabled for the database servers. Recovery used a snapshot
   taken by hand about six hours earlier for staging. `[verified: read in source]`

**Fix and follow-up.** Log archiving and point-in-time recovery, monitored and regularly tested
backups, hourly snapshots, a prompt that shows clearly which host you are on, documented
replication runbooks, an owner for data durability, and multiple secondaries with load balancing.
`[verified: read in source]`

**Why it matters for the page.** Lag under load can break replication, not just delay it; the
moment a replica is being rebuilt is the moment there is no standby; and a replica is not a backup.

### I3. Cloudflare, 2 November 2020

**What happened.** The API and dashboard were degraded for six hours and 33 minutes; the edge
network was unaffected. `[verified: read in source]`

**Setup.** Each database cluster had a primary, a synchronous replica and one or more asynchronous
replicas, with a matching cluster in a second data centre. A cluster manager used etcd for
coordination. `[verified: read in source]`

**Mechanism.**

1. A network switch partially failed for about six minutes. One of three etcd nodes sat behind it
   and could reach only one of its two peers, which produced repeated tied leader elections and
   left etcd read-only. `[verified: read in source]`
2. Unable to record that their primaries were healthy, two database clusters promoted their
   synchronous replicas. The promotions themselves were clean, with no data loss.
   `[verified: read in source]`
3. A defect in the cluster manager required every replica to be rebuilt after a promotion. One
   cluster recovered quickly. `[verified: read in source]`
4. The other served authentication for API and dashboard calls and was read-heavy, with one replica
   "heavily utilized to spare the primary the load". With no replica available, the new primary
   took all reads and writes and was overloaded. Because of the database's size, the rebuild took
   hours. `[verified: read in source]`
5. Mitigation: shed non-essential load, and manually steer read queries to replicas in the second
   data centre, which were outside the local failover and still healthy. Service returned to
   normal the moment the first rebuilt replica rejoined, at 21:20 UTC.
   `[verified: read in source]`

**Fix and follow-up.** Remove the need to rebuild replicas on promotion (the talk T1 says rebuild
time fell from more than two hours to about five minutes by resynchronising only from the point
where histories diverged); automate steering reads to the other data centre.
`[verified: read in source]` for the blog's stated intentions; the rebuild-time figures are from
the talk transcript.

**Why it matters for the page.** The cleanest example found of read replicas as a capacity
dependency: failover worked, no data was lost, and the system was still down because the primary
could not carry the reads alone.

### I4. Razorpay, December 2019

**What happened.** An RDS MySQL primary went through an automatic Multi-AZ failover that took about
110 seconds. Afterwards replication stopped on all five read replicas, and about five seconds of
committed data was missing from the new primary. `[verified: read in source]`

**Mechanism.**

1. The Multi-AZ standby is kept in step by synchronous replication at the storage layer, separate
   from the binary-log replication that feeds read replicas. `[verified: read in source]` (this is
   Razorpay's account of what AWS told them; S7 confirms only that the standby is synchronous and
   read replicas asynchronous).
2. The team had set the engine to flush its transaction log to disk once per second instead of at
   every commit, while the binary log was still flushed at every commit. So the last seconds of
   transactions reached the read replicas through the binary log but never reached the standby's
   storage. `[verified: read in source]`
3. After failover the new primary reissued auto-increment values the replicas already held.
   Replication stopped on every replica with duplicate-key errors. `[verified: read in source]`
4. All replica reads were moved to the primary to avoid serving wrong data, raising its CPU load by
   50%. Rebuilding the replicas needed a full snapshot of the new primary, which took six hours
   instead of the usual 15 to 20 minutes. `[verified: read in source]`
5. The missing rows were recovered by hand from binary logs and from snapshots of the old replicas.
   `[verified: read in source]`

**Fix.** Restore flush-at-every-commit on the primary. `[verified: read in source]`

**Why it matters for the page.** Replicas and the failover standby can be fed by different
mechanisms and disagree after a failover; and losing all replicas at once sends their load to the
primary for as long as the rebuild takes.

## 4. Numbers

All read in raw text unless marked. Each is one organisation's report of one event.

| # | Number | Context | Source, date |
|---|--------|---------|--------------|
| M1 | 43 seconds of lost connectivity led to 24 hours 11 minutes of degraded service | GitHub, 21 to 22 Oct 2018 | I1, 2018 |
| M2 | Clusters from hundreds of gigabytes to nearly five terabytes, each with up to dozens of read replicas | GitHub MySQL at the time | I1, 2018 |
| M3 | Nearly 40 minutes of writes taken by the newly promoted primaries before recovery planning began | GitHub | I1, 2018 |
| M4 | 954 un-replicated writes on one of the busiest clusters | GitHub; "a few seconds" of writes per cluster | I1, 2018 |
| M5 | Read replicas "multiple hours" behind about 12 hours into the incident; in sync about 5 hours after that (11:12 to 16:24 UTC) | GitHub; the second figure is my subtraction of two stated times | I1, 2018; `[derived]` for the interval |
| M6 | Backups every four hours; restoring multi-terabyte clusters took hours | GitHub | I1, 2018 |
| M7 | Over five million webhook events and 80 thousand Pages builds queued; about 200,000 webhook payloads dropped after outliving a time limit | GitHub backlog during recovery | I1, 2018 |
| M8 | About 300 GB deleted from the primary before the command was stopped | GitLab, 31 Jan 2017 | I2, 2017 |
| M9 | About 18 hours down; roughly six hours of data lost (17:20 to 23:30 UTC); at least 5,000 projects, 5,000 comments and about 700 user accounts affected | GitLab's own estimate. The summary paragraph gives the window's end as 00:00 UTC and a later section as 23:30 UTC | I2, 2017 |
| M10 | Copying the snapshot back took about 18 hours at around 60 Mbps | GitLab, slow network disks in staging | I2, 2017 |
| M11 | `max_wal_senders` raised from 3 to 32; `max_connections` had been 8000 and was cut to 2000 | GitLab, PostgreSQL 9.6 | I2, 2017 |
| M12 | Secondary was "about 4 GB" behind when the rebuild was attempted | GitLab. Seen only in a keyword-matched line of the first report. **Re-check before use.** | I2b, 2017 |
| M13 | 6 hours 33 minutes of impact; API success rate dipped to 75%; dashboard up to 80 times slower | Cloudflare, 2 Nov 2020 | I3, 2020 |
| M14 | Switch misbehaved for about six minutes | Cloudflare | I3, 2020 |
| M15 | Replica rebuild cut from over 2 hours to about 5 minutes; 1.5 terabytes of log files had been copied before the fix | Cloudflare, as told in the talk three years later | T1 transcript, recorded 2023 |
| M16 | Replication-lag objective of 60 seconds communicated to application teams | Cloudflare PostgreSQL | T1 transcript, recorded 2023 |
| M17 | "At least 5% of hardware at any given time is faulty" | Speaker's remark, no basis given. Do not print as a fact. | T1 transcript, recorded 2023 |
| M18 | Failover took about 110 seconds; the post says the provider's stated range is 60 to 120 seconds | Razorpay on RDS Multi-AZ, Dec 2019. The range is Razorpay's paraphrase, not read in AWS documentation this session. | I4, 2020 |
| M19 | 5 read replicas all stopped; 5 seconds of data missing; primary CPU up 50% with replica reads moved to it; replica rebuild 6 hours instead of 15 to 20 minutes | Razorpay | I4, 2020 |

No number in this file was read only through a tool's digest. M12 is the only one read from an
isolated line without its surrounding paragraph.

## 5. Watch or read next

Nothing here was watched. Recommendations rest on the transcript, notes or text described above.

**Beginner friendly**

1. **Read: GitLab, "Postmortem of database outage of January 31"** (I2; length not stated, roughly
   15 minutes by size). Plain language, no prior knowledge needed, and it teaches the single most
   useful lesson for someone adding a first replica: a replica is not a backup, and rebuilding one
   is a risky manual operation unless practised.
2. **Watch: Martin Kleppmann, Cambridge Distributed Systems, lecture 5 "Replication"** (T2; length
   not stated on any page fetched; **not watched**). Recommended on the strength of the lecturer's
   own notes for the same lecture, which explain read-after-write and leader-based replication
   clearly with small diagrams. The notes are a free companion text.

**Senior**

3. **Read: GitHub, "October 21 post-incident analysis"** (I1; 14 minutes, stated on page). The
   reference case for automated failover across an asynchronous boundary.
4. **Watch or read: Cloudflare, "Relational Data at the Edge", QCon SF 2023** (T1; 44:30, stated on
   page; **not watched**, transcript read in part). Covers a synchronous-plus-asynchronous replica
   topology, causes of lag, and the 2020 incident from the engineers' side. The InfoQ page carries
   a full transcript, so it can be read instead of watched.
5. **Read: Cloudflare, "A Byzantine failure in the real world"** (I3; 10 minutes, stated on page).
   Short, and the best illustration of read replicas becoming a capacity dependency.

## 6. Open items for the fact checker

1. **I3 versus T1.** The blog says the newly promoted primary was overloaded once it had no
   replicas. The talk, three years later, says the new primary failed a second time and that the
   team chose a manual failover to the standby region over promoting an asynchronous replica. The
   blog passages read do not mention a second failure or that choice. Prefer the blog for what
   happened; use the talk only for the rebuild-time figures (M15) and label them as from the talk.
2. **M9.** The GitLab postmortem gives two end times for the data-loss window (00:00 UTC in the
   summary, 23:30 UTC later). Pick one and say which paragraph it is from.
3. **M12** ("about 4 GB" behind) was read from a single matched line of the first report. Open the
   page and confirm before use. Also confirm that post's publication date.
4. **I2 authorship.** The author name was not captured from the page.
5. **M18.** The 60 to 120 second failover range is Razorpay's wording. Check current AWS
   documentation if the page wants to state a provider figure.
6. **I4's account of how Multi-AZ replication works** is Razorpay's retelling of support calls and
   describes the classic single-standby deployment as of 2019. Do not present it as AWS's current
   documented design without checking.
7. **T2.** The playlist page and individual lecture titles were not fetched this session. Confirm
   the lecture number and title for "Replication" before linking a specific video.
8. **T1.** Only about a quarter of the transcript was read closely. If the page leans on the talk
   for more than the passages listed, someone should read the rest. The owner could raise this
   entry by watching the talk and recording it as "watched by owner" with the date.
9. **The GitHub follow-up** (restricting cross-region promotion) is stated in I1 as an intention.
   Whether and when it was done was not verified.
10. Diagrams in I1, I3 and I4 were not seen; nothing here depends on them.
