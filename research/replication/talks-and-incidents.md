# Talks, videos and incidents: "How do copies of data stay in step?"

Research notes for the building-block page `replication` (step 14). Scope: conference talks,
lectures and first-party incident write-ups. Documentation, papers and analyses are in the
companion file `written-sources.md` (its IDs S1 to S23 are used here for cross-reference).
Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I cannot play media. Every talk below was
  reached through an official transcript, the speaker's own written version, or not at all.
- Every page listed as read was read **raw**: downloaded with a plain command-line client and the
  extracted text read directly (`w3m` for HTML, `pdftotext` for PDF). No fetch-tool digest is used
  as evidence. Three web searches were used to find candidates; their summaries are leads only and
  nothing from them is cited as fact.
- Robots files were read before fetching. `aphyr.com` refuses AI clients and was not fetched.
  `github.blog`, `www.infoq.com`, `about.gitlab.com` (for its blog) and `www.cl.cam.ac.uk` do not
  refuse. Details are at the top of `written-sources.md`.
- Several incidents were already read in full by the researcher of the published page
  `read-replicas`. Where I re-read only part of one this session, the row says so and gives both
  levels. Where I did not re-open one at all, it is listed as reused and tagged
  `[verified earlier: read-replicas]`.
- Video length is given only where a fetched page states it.
- Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker
  can find the passage. They are not for the page.
- Hostnames and people's names inside incident reports are not reproduced, except authors.

Tags: `[verified: read in source]`, `[verified earlier: read-replicas]`, `[unverified: memory]`,
`[derived]`.

## 1. Source access log

| # | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How it was read |
|---|-------|------------------|--------------------|------|-----|--------|------|--------------|-----------------|
| T1 | Relational Data at the Edge | Justin Kwan, Vignesh Ravichandran (Cloudflare) | QCon San Francisco 2023, published by InfoQ | recorded 2023; page dated 3 Apr 2024 | https://www.infoq.com/presentations/cloudflare-edge-database/ | 44:30 (stated on page) | 2 | `partial read` of the official transcript | raw. Read in full this session: the single-data-centre topology passage (primary, one synchronous replica, asynchronous replicas), the replication-lag passage, and the 2020 incident passage through the rebuild-time result. The rest of the transcript was only keyword-scanned. Video and slides not accessed. |
| T2 | Distributed Systems lecture series, lecture 5 "Replication" and the start of lecture 6 | Martin Kleppmann | University of Cambridge, Computer Science Tripos Part IB | notes for Michaelmas 2021/22; `research/library-survey.md` records the videos as 2020 recordings | notes: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf ; playlist address printed on the notes' title page: https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB | not stated on any page fetched | 2 | `partial read` of the lecturer's own written notes; the videos are `could not access` (cannot be watched) | raw. All of chapter 5 (slides 87 to 104), the opening of chapter 6 (slide 105), the passage at slides 109 and 110, and the passage at slides 132 to 134. These are lecture notes, not a transcript: the notes mark where each video section starts, which is the only evidence here that the videos cover the same material. The playlist page was not fetched. Same document as S18. |
| I1 | October 21 post-incident analysis | Jason Warner (GitHub) | GitHub Blog | 2018 (30 Oct; page shows "Updated December 19, 2021") | https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | 14 minutes reading time (stated on page) | 1 | `partial read` this session; `full text read` recorded in `research/read-replicas/talks-and-incidents.md` (I1 there) | raw. Re-read this session: the summary, the background on the MySQL setup and the failover manager, the timeline entries from 22:52 to 23:13 UTC on 21 October, "Resolving data inconsistencies", and technical initiatives 1 and 2. The later timeline was not re-read. Diagrams seen only as captions. The address redirects to a `blog.github.com` host that serves the same page. |
| I2 | GitHub availability this week | Jesse Newland (GitHub) | GitHub Blog | 2012 (14 Sep; page shows "Updated December 6, 2019") | https://github.blog/news-insights/the-library/github-availability-this-week/ | 8 minutes reading time (stated on page) | 1 | `partial read` | raw. Read in full: the opening, "First, some background", "Monday, September 10th", "Tuesday, September 11th", the three-cause summary and "In ops I trust". Not read: "Status Downtime on Tuesday, September 11th" and "Looking ahead". |
| I3 | MySQL High Availability at GitHub | Shlomi Noach (GitHub) | GitHub Blog | 2018 (20 Jun; page shows "Updated May 21, 2020") | https://github.blog/engineering/infrastructure/mysql-high-availability-at-github/ | 16 minutes reading time (stated on page) | 1 | `partial read` | raw. An engineering article, not an incident report; listed here because it is the "before" of I1. Read this session: the list of questions that opens the design discussion, the passage on virtual IPs and split brain, "Additional details", "orchestrator/raft failure detection", "Quicker advertisement", "Semi-synchronous replication" (first four paragraphs), "Limitations and drawbacks", "The results". Not read: the introduction, the description of the previous DNS-based setup, the component walk-through, the conclusion. Diagrams not seen. |
| I4 | Postmortem of database outage of January 31 | GitLab | GitLab Blog | 2017 (10 Feb) | https://about.gitlab.com/blog/postmortem-of-database-outage-of-january-31/ | not stated | 1 | `partial read` this session (keyword-matched lines); `full text read` recorded in `research/read-replicas/talks-and-incidents.md` (I2 there) | raw. This session I read only the lines on replication lag, removed log segments, the rebuild attempts, and the stated durations, to confirm the earlier notes. |
| R1 | Reused without re-opening: Cloudflare "A Byzantine failure in the real world" (27 Nov 2020); Razorpay "The Day of the RDS Multi-AZ Failover" (8 Jun 2020); Datadog "When failover isn't safe" (4 Jun 2026) | as named | company blogs | as given | see `research/read-replicas/talks-and-incidents.md`, rows I3, I4, I5 | as there | 1 | as recorded there | Not opened by me. Summarised in section 3 from that file, tagged `[verified earlier: read-replicas]`. |

### Candidates discarded or not reached

| Candidate | Why it is not used |
|-----------|--------------------|
| Kyle Kingsbury's posts on aphyr.com (the 2013 to 2015 partition tests of Redis Sentinel, MongoDB, Elasticsearch and others) | `could not access`: the site's robots file refuses AI clients by name. Nothing fetched. A search result quoted a figure from one of these posts; it is not used. |
| Jepsen talks listed at https://jepsen.io/talks | Not opened this session. `research/how-consistent/talks-and-incidents.md` records the index as `abstract only`. No talk content is cited. |
| "Autopsy of a MySQL automation disaster" (Jean-François Gagné) | Surfaced by search as slides on a slide-sharing site, which is not the speaker's or employer's own site. Not opened. A lead for the owner: it appears to describe a failover that pointed traffic at an out-of-date replica. |
| GitLab production issue titled "PostgreSQL Split Brain" (work item 287 in GitLab's public production tracker) | Surfaced by search; first-party. Not opened (the tracker needs a browser to render). A lead only. |
| A dev.to post about duplicate primary keys after two PostgreSQL promotions | Surfaced by search. Author's organisation unknown, so not confirmed as first-party. Not opened. |
| InfoQ news item on Uber's MySQL failover moving "from minutes to seconds" (feed entry dated 11 Mar 2026) | Surfaced by search. A news summary of someone else's article, so `secondary summary` at best. Not opened. Uber's own article was not located. |
| A third-party blog post reproducing split brain on a Kubernetes PostgreSQL operator | Vendor blog about another project's software; not first-party to an incident. Not opened. |
| Kleppmann's conference talks (for example on transactions or on event logs) | None confirmed this session as bearing on replication with an official transcript. Not searched beyond the lecture notes. Not recommended. |
| A talk by a Kafka committer on replication and in-sync replicas | Looked for by search; none surfaced with an official transcript. The Kafka design documentation (S15) covers the content. |

Talk coverage is thin: one conference transcript (part) and one set of lecture notes. The page's
talk-shaped evidence is mostly incident reports.

## 2. What each accessed source teaches

### T1. Cloudflare, "Relational Data at the Edge" (transcript, part)

- **A real topology with the trade-offs said aloud.** Per data centre: one primary, one synchronous
  replica, at least two asynchronous replicas; the same again in other data centres. Losing an
  asynchronous replica affects nothing. Losing the synchronous replica halts the application,
  because they will not take writes without a second copy. On failover the synchronous replica is
  always the one promoted. `[verified: read in source]`
  **Quote for checking:** "if the synchronous replica goes down, we basically bring the entire application to a halt".
- They call this "semi-synchronous". Note it is not MySQL's meaning of the word (S8): there is no
  fallback to asynchronous here. `[verified: read in source]` for their usage; the comparison is
  `[derived]`.
- **What causes lag in practice.** Heavy write traffic; schemas with many indexes, because each
  write is amplified into several changes that must all be shipped; bulk jobs (data loads,
  migrations, mass deletions); and the database's own periodic storage clean-up.
  `[verified: read in source]`
- **A lag target.** They work to an internal objective of 60 seconds of replication lag and tell
  application teams to design for it. `[verified: read in source]`
  **Quote for checking:** "Internally, we target an SLO of 60 seconds of replication lag".
- **How they keep read-after-write.** Read from the primary or the synchronous replica straight
  after writing, or cache. `[verified: read in source]`
- **What the old leader must do after a failover.** It has to undo transactions it committed that
  the new leader never had, back to the point where the two histories forked, and then replay the
  new leader's log from there. The speakers compare it to undoing a branch.
  `[verified: read in source]`
  **Quote for checking:** "the old primary needs to actually begin undoing transactions that it has committed".
- **The choice when no synchronous replica is left.** Promote an asynchronous replica and risk
  losing data, or take more downtime and fail over to another region by hand. They took the
  downtime. `[verified: read in source]`
- **Resynchronising was the slow part.** The time went on copying 1.5 terabytes of log files to
  the old replica; after changing the procedure to copy only from the fork point, rebuilds went
  from over two hours to about five minutes. `[verified: read in source]`

### T2. Kleppmann, lecture notes, lecture 5 (the written version)

Covered in detail as S18 in `written-sources.md` (2.1, 2.2, 2.4, 2.5, 2.7). In brief, what the
notes give the page that the vendor manuals do not: `[verified: read in source]`

- A definition of replication and the remark that the whole problem is change.
- Why more replicas make reliability worse unless the system tolerates a faulty one, with a small
  probability table.
- Read-after-write stated as a property, with a two-replica example of it failing.
- Quorums built up from "2 out of 3", with the overlap argument, read repair, and what each
  quorum size tolerates.
- Leader-based replication explained as "one node imposes the order; followers apply in that
  order", with the requirement that applying a change be deterministic.
- Why a timeout cannot tell a dead leader from a slow network, so two nodes can both believe they
  lead.
- A worked example of quorum reads going backwards in time between two clients.

The notes say nothing about synchronous versus asynchronous shipping, lag as an operational
quantity, or what is lost at failover; those rest on the manuals and the incidents.

### I3. GitHub, "MySQL High Availability at GitHub" (article, part)

- **The questions a failover design must answer**, as GitHub listed them: how much outage is
  tolerable; how reliable is crash detection and can you live with premature failovers; does it
  work across data centres; what prevents or limits two servers both claiming to be primary; how
  much data loss is affordable. `[verified: read in source]`
  **Quote for checking:** "two servers claiming to be the primary of a given cluster, both independently and unknowingly to each other accepting writes".
- **Moving the writers is its own problem.** Moving a virtual IP address depends on the dead server
  releasing it, which a failed server may not do: two hosts can end up claiming the address, and
  existing connections to the old server are not cut. GitHub's replacement routes writes through a
  proxy that is told who the primary is and that drops old connections on change, so the dead
  primary's cooperation is not needed. `[verified: read in source]`
  **Quote for checking:** "The flow does not need the dead primary’s cooperation. It is largely ignored."
- **Deciding who decides.** The failover tool runs on several nodes in different data centres and
  only the node backed by a majority may act; no single data centre holds a majority. So when one
  data centre is cut off, the decision is made outside it, and a primary inside it is replaced.
  `[verified: read in source]`
- **Semi-synchronous replication as the loss defence, with a short fuse.** Timeout 500 ms, enabled
  only to replicas in the same data centre; failover is expected to be lossless within a data
  centre but that is not strictly enforced, and not expected when a whole data centre is lost.
  `[verified: read in source]`
  **Quote for checking:** "we expect (though do not strictly enforce) a lossless failover".
- **The gap they named in advance.** If a data centre is isolated with the primary inside it,
  applications in that data centre can still write to it, which may leave the two sides
  inconsistent when the network returns; they were working on a way to shut the old primary down
  from inside and accepted that a short split-brain window would remain.
  `[verified: read in source]`
  **Quote for checking:** "The operational cost of avoiding split-brains altogether is very high."
- Four months later, I1 happened along exactly that gap.

## 3. Real incidents

### I1. GitHub, 21 to 22 October 2018: failover across a partition left two sides with different writes

**What happened.** Maintenance on network equipment cut the link between a US East Coast network
hub and the primary East Coast data centre for 43 seconds. Service was degraded for 24 hours and
11 minutes. `[verified: read in source]`

**Setup.** Several MySQL clusters, each with a primary taking writes and many read replicas. A
failover manager, itself coordinated by majority vote among its own nodes, promoted replicas
automatically. `[verified: read in source]`

**Mechanism.**

1. During the 43 seconds, the failover manager's nodes outside the East Coast data centre formed a
   majority and promoted West Coast replicas to primary. When the link returned, applications
   began writing to the West Coast primaries. `[verified: read in source]`
2. The East Coast primaries held "a brief period of writes" that had never been copied west. The
   West Coast primaries then took new writes. Each side now had writes the other lacked.
   `[verified: read in source]`
   **Quote for checking:** "the database clusters in both data centers now contained writes that were not present in the other data center".
3. Because of that, failing straight back was unsafe, and the un-copied East Coast writes also
   blocked replication of the new writes back east. `[verified: read in source]`
4. By the time database engineers were planning recovery the West Coast side had taken nearly 40
   minutes of writes. GitHub chose to keep them and move forward from the West Coast state,
   accepting a long degradation, and to reconcile the East Coast leftovers afterwards.
   `[verified: read in source]`

**What was lost or left over.** The un-copied writes were saved from the old primaries' logs for
analysis. One of the busiest clusters had 954 such writes. GitHub was deciding which could be
reconciled automatically and which needed contact with users. `[verified: read in source]`
**Quote for checking:** "one of our busiest clusters had 954 writes in the affected window".

**Fix and follow-up.** First initiative listed: stop the failover manager promoting primaries
across regional boundaries. GitHub's own reading: electing a leader within a region is generally
safe; the sudden cross-country distance was the damage. `[verified: read in source]`

**Why it matters for this page.** It is the plain case of every step in "when the leader dies":
detection was correct by the tool's own rules (a majority could not see the leader), the choice of
new leader was lawful, the writers moved, and still asynchronous copying meant the old leader held
writes the new one did not. Nothing malfunctioned. The remaining recovery story (replica rebuilds,
lagging read replicas) is told on the published `read-replicas` page and its notes; do not repeat.

### I2. GitHub, 10 and 11 September 2012: failovers that should not have happened, then a stale node elected

**What happened.** Two outages in two days: one hour and 46 minutes of downtime and another hour
of badly degraded performance in total. `[verified: read in source]`

**Setup.** A three-node MySQL cluster installed the month before. A cluster manager moved the
"active" (read and write) role between nodes by health check, moving a virtual IP address. The
application used the active node for both reads and writes. `[verified: read in source]`

**Mechanism, day one (a slow leader taken for a dead one).**

1. A schema migration put unusually high load on the active database. The cluster manager's health
   checks on it failed. `[verified: read in source]`
2. The manager moved the active role to another node and stopped MySQL on the node it judged
   failed. `[verified: read in source]`
3. The new active node's memory cache of data was cold, so it performed badly under the site's
   full query load; its health checks failed in turn, and the role moved back.
   `[verified: read in source]`
4. The engineer put the cluster manager into a mode where it takes no automatic action. Service
   recovered as the cache warmed. `[verified: read in source]`

**Mechanism, day two (two elections, and the out-of-date node wins one).**

5. That manual mode had also stopped the standby from being repointed to the right leader, so the
   standby returned wrong query results. Turning automatic mode back on was the chosen remedy.
   `[verified: read in source]`
6. Doing so crashed a cluster-manager process and split the cluster's view of itself: two nodes
   rejected most messages from the third and the third rejected most from them. Although the
   cluster was configured to require a majority before acting, two leader elections were attempted
   without proper coordination. `[verified: read in source]`
   **Quote for checking:** "two simultaneous master election decisions were attempted without proper coordination".
7. In the two-node group the election was interrupted and MySQL was stopped. In the single-node
   group, that node was elected, at 8:19 in the morning. It was the node already known to be out of
   date. `[verified: read in source]`
8. The team powered that node off at 8:26 to stop further divergence, which took the whole site
   down. `[verified: read in source]`

**Consequences of seven minutes on a stale leader.** The application used identifiers generated by
MySQL to look up data in a second store. Records created in the window got identifiers that did
not line up across the two stores. Some events appeared on the wrong users' dashboards and some
new repositories were routed wrongly; 16 of those repositories were private and for seven minutes
were reachable by people who should not have had access. `[verified: read in source]`
**Quote for checking:** "the cross-data-store foreign key relationships became out of sync for records created during this window".

**Fix and follow-up.** Failover of the main database's active role was changed to happen only when
a member of the operations team starts it. `[verified: read in source]`
**Quote for checking:** "the answer would have been a resounding no".

**Why it matters for this page.** Three textbook failover faults in one report: a detector that
cannot tell overloaded from dead; a promoted node that is correct but not ready; and a stale node
becoming leader, where the harm came less from lost writes than from identifiers being issued by a
node with an older view. It also explains why some teams choose human-started failover. Six years
later the same company ran automatic failover again (I3) and met I1.

### I4. GitLab.com, 31 January 2017: a follower that fell off the log

Read in full by the `read-replicas` researcher; the mechanism lines were confirmed by me this
session.

**What happened.** While rebuilding a broken standby, an engineer deleted the primary's data
directory by mistake. GitLab.com was down for about 18 hours and lost about six hours of database
changes. `[verified earlier: read-replicas]`; the 18 hours and the 6-hour-old snapshot
`[verified: read in source]`.

**The replication part of the mechanism** (the only part this page needs):

1. Increased load made the secondary's replication fall behind. `[verified: read in source]`
2. Replication then failed outright, because the primary had already removed log segments the
   secondary still needed. With no archive of the log, the secondary could not resume and had to be
   rebuilt from a complete copy. `[verified: read in source]`
   **Quote for checking:** "The replication failed as WAL segments needed by the secondary were already removed from the primary."
3. The rebuild was manual, the copy tool sat silent, and settings had to be raised (the primary
   allowed only 3 replication connections by default) and the primary restarted.
   `[verified: read in source]`
4. The secondary's data had been wiped for the rebuild, so when the primary's data was deleted
   there was no second copy. `[verified earlier: read-replicas]`

**Why it matters for this page.** It shows the limit of "the follower just catches up": the leader
keeps only so much log. It also shows the moment of greatest exposure is while a follower is being
rebuilt. The backup failures in the same report belong to other pages.

### Reused from `read-replicas` without re-opening

All `[verified earlier: read-replicas]`; see `research/read-replicas/talks-and-incidents.md` for
the detail and the sources' addresses.

- **Cloudflare, 2 November 2020.** A partly failed network switch left the coordination service
  unable to elect a leader; two database clusters promoted their synchronous replicas cleanly, with
  no data lost; the new primary of one then had no usable replicas, because every replica had to be
  rebuilt after promotion, and was overloaded for hours. T1 above adds, from the speakers'
  transcript, that the alternative of promoting an asynchronous replica was rejected because it
  risked data loss. Lesson for this page: synchronous replication made the failover lossless and
  did nothing for availability afterwards.
- **Razorpay, December 2019.** A managed MySQL primary failed over to a standby kept by synchronous
  storage-level copying, while read replicas were fed separately through the binary log. Because of
  a durability setting, the read replicas had about five seconds of transactions the new primary
  lacked; the new primary reissued identifiers the replicas already held, and replication stopped
  on all five. Lesson for this page: two copying mechanisms can disagree after a failover, and
  reused identifiers are how the disagreement surfaces.
- **Datadog, published June 2026** (a planned failure exercise, not a production incident). With
  synchronous replication and growing lag, no replica was safe to promote and writes stalled.
  Lesson: the "no failover when one was needed" case.

## 4. Numbers

All read in raw text this session unless marked. Each is one organisation's report of one event or
one setup; none is a general figure.

| # | Number | What it measures | Source, date |
|---|--------|------------------|--------------|
| M1 | 43 seconds of lost connectivity; 24 hours 11 minutes of degraded service | GitHub, 21 to 22 Oct 2018 | I1, published 30 Oct 2018 |
| M2 | 954 writes not copied to the other side, on one of the busiest clusters | GitHub, same incident. "A few seconds" of writes per cluster. The cluster's write rate was not published. | I1, 2018 |
| M3 | Nearly 40 minutes of writes on the newly promoted side before recovery planning | GitHub, same incident (the text also says "30+ minutes") | I1, 2018 |
| M4 | Automated failover: between 10 and 13 seconds of total outage in most cases; up to 20 seconds less often; up to 25 seconds in extreme cases | GitHub MySQL, June 2018, with their failover tool, service registry and proxy layer. Total outage as they define it, detection included. Four months before I1. | I3, 20 Jun 2018 |
| M5 | Semi-synchronous timeout set to 500 ms | GitHub MySQL, June 2018, to replicas in the same data centre. MySQL's default is 10 seconds (S8). | I3, 2018 |
| M6 | One hour 46 minutes of downtime plus another hour of degraded performance, over two days | GitHub, 10 and 11 Sep 2012 | I2, 14 Sep 2012 |
| M7 | An out-of-date node was leader for seven minutes (elected 8:19, powered off 8:26); 16 private repositories were exposed during that window | GitHub, 11 Sep 2012 | I2, 2012 |
| M8 | Target of 60 seconds of replication lag | Cloudflare's internal objective for its PostgreSQL clusters, as stated in a 2023 talk. A target, not a measurement. | T1, page dated 3 Apr 2024 |
| M9 | 1.5 terabytes of log files copied to resynchronise the old leader; rebuild time cut from over two hours to about five minutes by copying only from the fork point | Cloudflare, about its November 2020 incident and the fix, as told in the 2023 talk. The speakers also say this is "like 5%" of the data previously copied. | T1 |
| M10 | API availability fell to 75%; dashboards became 80 times slower | Cloudflare, November 2020 incident, as told in the 2023 talk. The first-party blog post gives the duration (six hours 33 minutes, `[verified earlier: read-replicas]`). | T1 |
| M11 | About 18 hours down; about six hours of data lost; the primary allowed 3 replication connections by default | GitLab.com, 31 Jan 2017 | I4, 10 Feb 2017 |
| M12 | Failover took about 110 seconds; about five seconds of committed data missing from the new primary; five read replicas stopped; rebuild snapshot took six hours | Razorpay, December 2019 | `[verified earlier: read-replicas]` |

No number in this file was seen only through a tool's digest.

Derived, for the writer `[derived]`: I1's 954 writes over "a few seconds" suggests a few hundred
writes a second on that cluster. That is my inference, not GitHub's figure; do not print it as
theirs.

## 5. Watch or read next

**Beginner friendly**

1. **Read: GitHub, "GitHub availability this week"** (I2; 8 minutes, stated on page). Short,
   candid, and it contains three distinct failover faults in order. I read the incident sections
   in full.
2. **Read or watch: Kleppmann, Distributed Systems, lecture 5 "Replication"** (T2). The written
   notes are free and I read the whole chapter; the videos exist and were **not watched** (they
   cannot be, by me). Length of the videos not stated on any page fetched. The recommendation
   rests on the notes.

**Senior**

3. **Read: GitHub, "October 21 post-incident analysis"** (I1; 14 minutes, stated on page). The
   reference case of a correct failover that still split the data. Read in full by an earlier
   researcher, in part by me.
4. **Read: GitHub, "MySQL High Availability at GitHub"** (I3; 16 minutes, stated on page). Best
   read straight before I1: the design, its stated gap, then the gap opening. Read in part.
5. **Watch or read: Cloudflare, "Relational Data at the Edge"** (T1; 44:30, stated on page;
   official transcript on the page). A team explaining a synchronous-plus-asynchronous topology
   and what resynchronising an old leader costs. **Not watched**; about a quarter of the
   transcript read.

## 6. Open items for the fact checker

1. **I2's times are local (the post says PDT for the exposure window)**; I1's are UTC. Do not mix.
2. **I2: "memory cache of data was cold"** is my plain wording for the post's "cold InnoDB buffer
   pool". Check the page does not over-translate it.
3. **I1's level this session is `partial read`.** Any claim about its later timeline (replica
   catch-up, backlog) rests on the `read-replicas` notes, not on me.
4. **T1 against the Cloudflare blog post.** The talk and the 2020 post describe the coordination
   failure in slightly different words (the talk says a deadlock with the cluster going read-only;
   the earlier notes say repeated tied elections). Neither detail is needed on this page; if used,
   take it from the blog post, which is the incident report proper.
5. **M4 and M5** were verified by the earlier researcher and re-read by me; they are GitHub's
   figures for June 2018 and say nothing about today.
6. **M10** comes only from the talk transcript. Mark it as the speakers' account.
7. **"Semi-synchronous" in T1** is the speakers' word for their topology and differs from MySQL's
   feature of that name. The page should not let the two blur.
8. **No talk was watched.** T2's videos are recommended on the strength of the lecturer's notes;
   the ledger must say so.
9. The dates "Updated December 19, 2021", "Updated December 6, 2019" and "Updated May 21, 2020"
   are as the pages display them; what was changed is not stated.

## 7. Could not source

- **A talk with an official transcript whose subject is replication itself** (log shipping,
  synchronous against asynchronous, failover) beyond T1's partial coverage. None was found in the
  time given.
- **Kleppmann's lecture videos and any conference talk of his on replication**: not watched; only
  the notes were read.
- **Kingsbury's aphyr.com write-ups of writes lost at failover** (Redis Sentinel, early MongoDB,
  Elasticsearch): refused by the site's robots file. The jepsen.io analyses in
  `written-sources.md` (S19, S20, S21) stand in for them.
- **A first-party incident report caused by a multi-leader write conflict**, and one caused by a
  stale or lost quorum operation in a leaderless store. None found.
- **A first-party report of the "stale replica promoted" kind other than I2.** A slide deck on a
  third-party hosting site was found and not used.
- **A first-party PostgreSQL split-brain report**: one lead in GitLab's public issue tracker, not
  opened.
