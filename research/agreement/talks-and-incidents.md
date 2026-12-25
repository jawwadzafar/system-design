# Research notes: "How do machines agree on one answer?" (talks, videos and incidents)

Researcher pass over conference talks, lectures and first-party incident reports for step 20 of
the path (slug `agreement`). Written sources are in `written-sources.md` and are cross-referenced
here as W-rows. Date of access for every URL: 2026-12-24.

**The honest limit.** No video or audio was watched or listened to. No official transcript was
found for any talk below. The strongest level reached for a talk here is `slides read`, and for one
lecture series the lecturer's own written notes.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name and its text was read directly, not through a
summarising tool. Two web searches were used only to find incident candidates; nothing is cited
from a search digest. Slide text was read as extracted text: pictures and diagrams on slides were
not seen. Robots files were read first for every host: `raft.github.io` has none (not-found);
`www.infoq.com`, `about.roblox.com` (where the old Roblox blog address now redirects),
`grafana.com`, `sre.google`, `www.elastic.co` and `www.cl.cam.ac.uk` have no rule against AI
clients or the paths used; `blog.cloudflare.com` allows everything outside three internal folders
and carries a content signal that says yes to search, AI input and AI training. No host refused.

Tags: `[verified: read in source]`, `[verified earlier: <file>]` (verified by the researcher of a
published page, not re-opened by me), `[unverified: memory]`, `[derived]`. Quotations are **for
the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks and lectures

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Designing for Understandability: the Raft Consensus Algorithm" | John Ousterhout (slides credit Diego Ongaro and John Ousterhout) | CS@Illinois Distinguished Lecture Series, August 2016 (slides dated 29 August 2016) | Listed on https://raft.github.io/ ; slides at https://raft.github.io/slides/uiuc2016.pdf | not stated on the pages read | `slides read` (the 29-page file, slides 1 to 23 as text; the last slides only skimmed) | Raw extracted slide text. Log diagrams came out as scattered numbers and were not relied on. The video was not watched. |
| T2 | Talk on Raft at Build Stuff 2015 (InfoQ title: "The Raft Consensus Algorithm") | Diego Ongaro | Build Stuff, November 2015; posted on InfoQ 2 March 2016 | https://www.infoq.com/presentations/raft-consensus-algorithm | 51:29 (stated on the InfoQ page) | `abstract only` | Raw text of the InfoQ page: the one-sentence summary, the speaker's biography, the date. The page text showed no transcript. Slides exist on the Raft site and were not fetched (T1 covers the same material by the same authors). |
| T3 | "Distributed Systems" lecture series, lecture 6 (consensus) and the two-phase commit part of lecture 7 | Martin Kleppmann | University of Cambridge, Computer Science Tripos Part IB, 2021/22 | Notes: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (course page and playlist confirmed by earlier research, see `research/library-survey.md`) | not stated | `partial read` of the lecturer's own written version (W15 in the written notes) | Raw extracted text of the notes: chapter 6 opening, 6.1, the start of 6.2, and slides 122 to 125 of 7.1. The videos were not watched. |
| T4 | Talk on Raft at the 2014 USENIX Annual Technical Conference | Diego Ongaro | USENIX ATC, June 2014 | https://www.usenix.org/conference/atc14/technical-sessions/presentation/ongaro (listed on the Raft site and in the library survey) | not stated | not opened this session | Listed only. The paper it presents is W1. Nothing rests on the talk. |

### Incident reports (first-party)

| ID | Title | Organisation, author | Date of incident; date published | URL | Access level | How it was read |
|----|-------|----------------------|----------------------------------|-----|--------------|-----------------|
| I1 | "Roblox Return to Service" | Roblox; by Daniel Sturman with Scott Delap, Max Ross and others from Roblox and HashiCorp | 28 to 31 October 2021; published 20 January 2022 | https://blog.roblox.com/2022/01/roblox-return-to-service-10-28-10-31-2021/ (redirects to about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021) | `partial read` | Raw text from the top through the first paragraphs of "Further Analysis and Changes Resulting from the Outage". The rest of that section and the closing sections were not read. Screenshots not seen. |
| I2 | "A Byzantine failure in the real world" | Cloudflare | 2 November 2020; published later that month (date not captured) | https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/ | `partial read` | Re-opened this session: the opening summary, the timeline entries at 14:43, 14:44 and 14:45 UTC, the section on Byzantine fault tolerance in part, and the postscript. The middle of the timeline (the database rebuild) rests on the `unreliable-networks` notes (its I3). |
| I3 | "How a production outage in Grafana Cloud's Hosted Prometheus service was caused by a bad etcd client setup" | Grafana Labs; Tom Wilkie | 16 March (the post is dated 2020-04-08; the year of the incident is not written beside the date and is taken to be 2020); published 8 April 2020 | https://grafana.com/blog/how-a-production-outage-in-grafana-clouds-hosted-prometheus-service-was-caused-by-a-bad-etcd-client-setup/ | `full text read` | Raw text of the whole post (a four-minute read, as the page states). |
| I4 | "Paxos Made Live", section 7 "Unexpected failures"; and the Chubby paper, section 4.1 | Google (Chandra, Griesemer, Redstone; Burrows) | papers of 2007 and 2006 | W5 and W6 in the written notes | `partial read` | As W5 and W6. Engineering papers that report their own production failures; listed here because they are the best first-party account of what goes wrong around a consensus system. |
| I5 | "The Global Chubby Planned Outage" (sidebar in the SRE book, chapter 4) | Google; Marc Alvidrez | 2016 book | https://sre.google/sre-book/service-level-objectives/ | `partial read` | Only the sidebar and the sentence that points to it (W18). |
| I6 | GitHub, "October 21 post-incident analysis" (2018) and "Downtime last Saturday" (2012) | GitHub | 21 October 2018; 10 and 11 September 2012 | see `research/replication/talks-and-incidents.md` (its I1 and I2) | reused, not re-opened | Verified by the `replication` researcher. Used here only as a pointer. |

### Discarded or failed candidates

| Candidate | Why it is not used |
|-----------|--------------------|
| Elastic, "Elastic Cloud Outage: Root Cause and Impact Analysis" (ZooKeeper quorum loss, April 2016) | `could not access`: the address redirects to the blog index and the article is not served. No archive tried. What a search digest said about it is not evidence. Elastic's two 2019 incident reports, also surfaced by the search, were not opened. |
| Heidi Howard, "Distributed consensus: Making impossible possible" (OSCON London 2016) | Listed with a slides link on the authors' Flexible Paxos page (W16). Not opened; no transcript known. A lead only. |
| The Raft and Paxos lecture videos from the Raft user study | Mentioned in W1 and T1 as available on YouTube. Not accessed; no transcript. |
| Talks on Raft listed on the Raft site at CoreOS Fest 2015, LinkedIn 2014, RICON West 2013, Strange Loop 2013 (Ben Johnson) and others | Existence confirmed by the Raft site's own list (W2). None opened. Leads only. |
| A third-party write-up of an etcd cluster losing quorum to disk latency (found by search on a blogging platform) | Not first-party to a named organisation that I could confirm, and the platform refuses AI clients in its robots file (recorded in earlier research). Not opened. |
| Kingsbury's talks and posts on aphyr.com | The site's robots file refuses AI clients (recorded in `replication` and `unreliable-networks`). Not requested. |
| MIT 6.5840 lectures on Raft | Course site confirmed in the library survey; the video set is unverified there. Not opened this session. |

---

## 2. What each accessed source teaches

### T1. Ousterhout and Ongaro, slides (August 2016)

- The talk's order is the page's order: what consensus gives (a group of machines acting as one
  that keeps serving when some fail), the replicated log feeding identical state machines, then
  election, normal operation, and the safety rule. `[verified: read in source]`
- One slide states the system "makes progress as long as any majority of servers are up" and the
  failure model as delayed or lost messages and fail-stop, not Byzantine. `[verified: read in
  source]`
- Terms slide: at most one leader per term; some terms have none; each machine keeps its own
  current term with no global view; a peer with a later term makes you update and revert to
  follower; an incoming message with an obsolete term gets an error reply. Its summary line:
  "Terms identify obsolete information". `[verified: read in source]`
- Election correctness slide separates the two halves cleanly. Safety: one vote per machine per
  term, kept on disk, and a majority needed to win. Liveness: random timeouts in a range from T
  to 2T (example 150 to 300 ms), which works well if T is much larger than the broadcast time.
  `[verified: read in source]`
- Commit slide: an entry is committed if it is safe to execute, which the slide spells as
  "Replicated on majority of servers by leader of its term". `[verified: read in source]` This is
  the precise wording the written notes ask the page to keep (item 26 there).
- Leader completeness slide: candidates send the index and term of their last entry; a voter
  refuses if its own log is more up to date; logs are ranked by last term, then last index.
  `[verified: read in source]`
- Evaluation and impact slides: a C++ implementation of 2000 lines; election converges quickly
  "even with 12-24 ms timeouts"; the paper was rejected three times before USENIX ATC 2014; 83
  implementations listed on the Raft page at the time. `[verified: read in source]` The last two
  are the speakers' own account, August 2016.
- The slide on Paxos's problems quotes a reviewer's joke about how few people understand Paxos.
  It is a joke on a slide, not evidence. Not for the page.

### T2. Ongaro at Build Stuff 2015 (InfoQ page only)

- The InfoQ summary says the talk introduces Raft as a consensus algorithm for managing a
  replicated log that separates the key elements of consensus and reduces the number of states to
  consider. `[verified: read in source]` Nothing else is known from the page. It supports the
  recommendation as a watch option only because the same speaker's slides (on the Raft site) and
  paper (W1) were read.

### T3. Kleppmann, lecture notes for lecture 6 and part of 7

Reported in full in the written notes (W15). The points a viewer would take from the lecture:

- Automatic failover is the question consensus answers; manual failover works for planned
  maintenance and is too slow for a crash. `[verified: read in source]`
- Agreeing on one value and delivering messages in one order are equivalent problems.
  `[verified: read in source]`
- One leader per term can be guaranteed; two leaders at the same moment in different terms cannot
  be prevented, so a leader must check with a quorum before every decision.
  `[verified: read in source]`
- The system model is stated carefully: partial synchrony, crash and recovery, clocks used only
  for timeouts, safety never depending on them. `[verified: read in source]`
- Atomic commit against consensus as a three-row comparison, and why two-phase commit blocks on
  its coordinator. `[verified: read in source]`

---

## 3. Real incidents

Each one is used on the page, if at all, for its mechanism. Dates, durations and counts are as the
reports state them.

### I1. Roblox, 28 to 31 October 2021: the consensus cluster everything depended on slowed down

- **What happened.** A 73-hour outage, starting 28 October and fully resolved 31 October 2021.
  The report says fifty million players use Roblox daily. `[verified: read in source]`
  **Quote for checking:** "Starting October 28th and fully resolving on October 31st, Roblox experienced a 73-hour outage."
- **Setup.** Over 18,000 servers and 170,000 containers, orchestrated with Nomad, Consul and
  Vault. One Consul cluster served service discovery, health checks, session locking and a
  key-value store. It had five voting members and five non-voting read replicas; one voter is
  the Raft leader. The report notes leader changes several times a day were not unusual.
  `[verified: read in source]`
- **Mechanism.** The cluster did not lose a majority of machines; it lost the ability to commit
  quickly. Write latency on Consul's key-value store, typically under 300 ms at the median, rose
  to 2 seconds. Services that could not get fresh answers from Consul could not find each other;
  Nomad could not schedule and Vault could not hand out secrets, because both depend on Consul.
  `[verified: read in source]`
  **Quote for checking:** "the system failed because Consul was a single point of failure, and Consul was not healthy" (I1).
- **Two causes, both below the consensus algorithm.** (1) A newer "streaming" feature in Consul,
  enabled more widely the day before, caused heavy contention on a single internal channel under
  very high read and write load together, which blocked writes. (2) The library Consul uses to
  store its Raft log (BoltDB) had a pathological cost in maintaining its list of free pages under
  this workload, which made some leaders slow. `[verified: read in source]`
- **What did not work.** Replacing one node on suspicion of slow hardware; replacing all nodes
  with machines of 128 cores (twice as many) and faster disks, after which the report says a
  majority of nodes still could not keep up with writes; restoring the cluster from a snapshot
  taken hours earlier; cutting the load on Consul and reintroducing it; going back to 64-core
  machines. `[verified: read in source]`
- **What did.** Disabling streaming everywhere: when the change finished propagating at 15:51 on
  30 October the median key-value write time fell back to 300 ms. Then keeping the machines that
  made slow leaders from staying leader. Then a careful restart: caches redeployed, players let
  back in roughly 10% at a time, with 100% at 16:45 on Sunday 31 October, 73 hours after the
  start. `[verified: read in source]`
- **A detail for the page.** The report's own sentence about slow hardware: a consensus cluster
  can survive a member failing, but a member that is merely slow can drag down the whole. This is
  the grey failure of `unreliable-networks` meeting the leader bottleneck of 2.6 in the written
  notes. `[verified: read in source]`
  **Quote for checking:** "if hardware is merely slow rather than failing, it can impact overall Consul performance" (I1).
- **Also for the page.** Monitoring that would have helped the diagnosis itself depended on the
  affected systems. `[verified: read in source]`
- **Caution.** Clock times in the report are local to Roblox (a figure caption says PST); the
  report gives no time zone in the body text I read. Do not convert them. The stated follow-ups
  (moving to multiple availability zones and data centres, removing circular dependencies in
  monitoring) come from the summary list, which also says a single cluster serving several
  workloads made the impact worse; the detailed section on changes was not read.

### I2. Cloudflare, 2 November 2020: a member that could reach one peer and not the leader

- **What happened.** The API and dashboard were affected for six hours and 33 minutes.
  `[verified: read in source]`
- **Setup.** A three-member etcd cluster. One member sat in a rack whose switch began to
  half-work at 14:43 UTC. `[verified: read in source]`
- **Mechanism.** Member 1 (behind the bad switch) could not reach member 3, the leader, but could
  reach member 2. Member 2 could reach both. Member 1 kept starting elections and voting for
  itself; member 2 kept voting for member 3. The report says this produced ties that never
  promoted a leader member 1 could reach, and that elections block all writes until resolved, so
  the cluster was read-only until the switch recovered, six minutes after it failed.
  `[verified: read in source]`
  **Quote for checking:** "node 1 repeatedly initiated leader elections, voting for itself, while node 2 repeatedly voted for node 3" (I2).
- **Knock-on.** With the coordination cluster read-only, two database clusters could not confirm
  they had a healthy primary, and a replica was promoted automatically; the rebuilds that
  followed are what made six minutes into six and a half hours.
  `[verified earlier: research/unreliable-networks/talks-and-incidents.md]` for the rebuild
  detail; the promotion sentence was re-read this session. `[verified: read in source]`
- **What it shows for this page.** A majority (members 2 and 3) was up and connected the whole
  time, and the cluster still made no progress for six minutes. No decision was wrong; nothing
  was decided. That is the liveness half of the promise failing while the safety half holds,
  which is exactly the gap the impossibility result leaves and timeouts paper over (written
  notes, items 38 and 39). `[derived]`
- **A mechanism the report does not name.** In Raft as the paper describes it, a vote request
  with a higher term makes its receiver adopt that term, and a leader that sees a higher term
  steps down (W1, 5.1). A member that cannot hear the leader can therefore keep disrupting it.
  The paper describes a defence for the similar case of removed servers (W1, section 6), and
  etcd's v3.6 flag list shows a pre-vote option, on by default, described as preventing
  disruption when a partitioned member rejoins (W11). `[verified: read in source]` for those
  three facts. That this is what happened inside Cloudflare's cluster, and whether pre-vote was
  available or enabled there in 2020, is my inference. `[derived]`, not verified; do not state it
  on the page as fact.
- **Terminology caution.** The report calls the fault Byzantine. Its own postscript accepts that
  it is better described as an omission fault. `[verified: read in source]` The page should not
  call it Byzantine.

### I3. Grafana Labs, 16 March 2020: the election took ten seconds, the client took twelve minutes

- **What happened.** A partial outage of about 12 minutes writing to one region of a hosted
  metrics service; data was delayed, none lost. `[verified: read in source]`
- **Mechanism.** At 11:19:00 UTC the machine running the etcd leader was terminated abruptly by a
  scheduled Kubernetes upgrade. Another member became leader about 10 seconds later, as designed.
  About 60 seconds after that, two instances of a client service began timing out against etcd:
  their connection to the old leader's machine was stuck, because the machine had died without
  closing it. `[verified: read in source]`
  **Quote for checking:** "By design, another etcd replica automatically became the leader ~10 seconds later." (I3)
- **Detection and fix.** The alert reached the on-call engineer at 11:31; the affected instances
  were restarted at 11:32. Afterwards, keepalive probes were enabled in the etcd client, which
  the team showed prevents the stuck connection. `[verified: read in source]`
- **What it shows.** The consensus system did its job in seconds. The outage was in a client that
  could not tell that the machine it was talking to had gone: the dead-or-slow problem of
  `unreliable-networks`, one layer up. A leader change is something every client of such a
  system must expect. `[derived]`
- **Number caution.** "~10 seconds" is one election in one cluster, as reported in a postmortem,
  with the tilde in the original. It is longer than etcd's default election timeout of 1000 ms
  (written notes, N6); the report does not say what the cluster's timeout was set to. Do not
  present it as a typical etcd election time.

### I4. Google, Chubby on Paxos: the failures were around the algorithm

- **What the papers report.** In well over 100 machine-years of production the Paxos-based
  database behind Chubby met: a release with ten times as many worker threads that starved other
  threads, causing timeouts, rapid master failover and clients stampeding to each new master; a
  rollback that used an old snapshot by mistake and lost 15 hours of data; an upgrade that left a
  cell on a months-old snapshot for a few minutes and lost about 30 minutes of data; a mismatch
  between what the database promised on losing mastership and what Chubby assumed, fixed by
  adding epoch numbers; three occasions when one replica's data differed from the others, found
  by periodic checksums; and a kernel that could take seconds to flush a small log write (W5,
  section 7). `[verified: read in source]`
- **The authors' tally.** Three failures during upgrade or rollback, two from bugs since fixed,
  two from operator error, one from memory corruption (W5). `[verified: read in source]`
- **Chubby's outage figures.** 61 outages in 700 cell-days, most 15 seconds or less, 52 under 30
  seconds; the nine longer ones were network maintenance (4), suspected network connectivity (2),
  software errors (2) and overload (1) (W6, 4.1). `[verified: read in source]`
- **What it shows.** None of these is the algorithm deciding wrongly. They are leader churn under
  overload, operations around snapshots and upgrades, and slow disks. The page's "what it costs"
  and "how it fails" should say so.

### I5. Google, the global Chubby instance: too reliable to be depended on safely

- **What the sidebar says.** Global Chubby failed so rarely that other services came to assume it
  never would, and then could not function when it did. Google's remedy: if a quarter passes
  without a real failure taking availability below target, an outage is produced on purpose.
  `[verified: read in source]`
- **What it shows.** A consensus service is a dependency that can be unavailable (no majority, or
  an election in progress), and its users must be built to ride that out. A decision-page point;
  for the block, one sentence at most.

### I6. Reused from earlier pages (not re-opened)

- **GitHub, 21 October 2018.** A 43-second partition between data centres; the failover manager,
  which itself decides by majority among its own nodes, found a majority on one side and
  promoted databases there; each side then held writes the other lacked.
  `[verified earlier: research/replication/talks-and-incidents.md]` Useful as the contrast: the
  coordinator agreed correctly about who leads, while the data it led was replicated without
  agreement, so writes were still lost. Agreement about the leader does not by itself protect
  the log.
- **GitHub, September 2012.** Two leader elections attempted without proper coordination; a node
  known to be out of date was elected in a group of one.
  `[verified earlier: research/replication/talks-and-incidents.md]` The failure Raft's majority
  vote and up-to-date-log rule exist to prevent.

---

## 4. Numbers

| # | Number | Source, date | Context and caution |
|---|--------|--------------|---------------------|
| M1 | 73 hours of outage, 28 to 31 October 2021 | I1, published 20 January 2022 | Whole-service outage; the consensus cluster was unhealthy, not without a majority of machines. |
| M2 | Consul key-value write time at the median: typically under 300 ms, 2 seconds during the incident; back to 300 ms at 15:51 on 30 October | I1 | Roblox's own metric for its cluster. The report elsewhere shows a normal reading of 30.6 ms on a dashboard after the incident; "under 300 ms" is its stated threshold for normal. |
| M3 | Consul cluster: 5 voters and 5 non-voters; estate of over 18,000 servers and 170,000 containers | I1 | As of the report. |
| M4 | Replacement machines: 128 cores, "a 2x increase" | I1 | Did not help; the report says it may have hurt. |
| M5 | Six hours and 33 minutes of impact; the switch misbehaved for six minutes from 14:43 UTC; etcd errors from 14:44 UTC | I2, incident of 2 November 2020 | Three-member cluster. API success as low as 75% is in the earlier notes, not re-read. |
| M6 | New etcd leader "~10 seconds" after the old one's machine was terminated at 11:19:00 UTC; client errors began about 60 seconds later; alert at 11:31; fix at 11:32; total about 12 minutes | I3, incident of 16 March, post dated 8 April 2020 | One event. See the caution under I3. |
| M7 | 61 outages in 700 cell-days; 52 under 30 s; nine longer | W6, 2006 | Google's Chubby cells. Same as N16 in the written notes. |
| M8 | Over 100 machine-years; 15 hours and about 30 minutes of data lost in two operational mistakes | W5, 2007 | Same as N17 in the written notes. |
| M9 | Talk length 51:29 | T2, InfoQ page | The only talk length a fetched page states. |
| M10 | Election timeouts chosen in a range from T to 2T, example 150 to 300 ms; "12-24 ms" still converges | T1, slides of August 2016 | Slide text; the paper (W1) is the source to cite. |

No number here was read only through a tool's digest.

---

## 5. Watch or read next

**Beginner friendly**

1. **Kleppmann, Cambridge lecture 6 on consensus** (T3). Video not watched; length not stated on
   the pages read. Recommended on the strength of the lecturer's own notes for the lecture, which
   were read in part: they move from "one leader" to terms and quorums in small steps.
2. **Ousterhout, "Designing for Understandability: the Raft Consensus Algorithm"** (T1). Video
   not watched; length not stated. The slides were read: the talk follows election, normal
   operation and the safety rule in the order this page does.

**Senior**

3. **Ongaro, Raft at Build Stuff 2015** (T2), 51:29 on InfoQ. Not watched, no transcript found.
   Recommended only as the algorithm's co-author presenting it; the page description supports no
   more than that.
4. **Roblox, "Roblox Return to Service"** (I1). A long read (length not stated on the page). The
   most detailed first-party account found of a consensus-backed coordination service as a
   single point of failure. Read in part.
5. **Chandra, Griesemer and Redstone, "Paxos Made Live", section 7** (I4). Two pages. What failed
   in production around a correct algorithm. Read.

---

## 6. Open items for the fact checker

1. I1: the 73 hours, the 300 ms and 2 second figures, 15:51 on 30 October, and the two root
   causes, against the report. Check whether the body text gives a time zone.
2. I2: the three-member reachability description and "read-only until the faulty switch
   recovered" against the report; confirm the page does not use the word Byzantine and does not
   assert the pre-vote inference.
3. I3: the year of the incident. The post is dated 2020-04-08 and says "March 16" without a year.
4. I3: that "~10 seconds" is quoted with its tilde and as a single event.
5. I4: the tally of failures against W5 section 7 and the outage breakdown against W6 section 4.1.
6. T1: that "Replicated on majority of servers by leader of its term" is on the commit slide.
7. T2: that the InfoQ page has no transcript (I saw none in the page text; a transcript loaded
   by script would not have appeared).

---

## Could not source

- **A first-party report of an etcd or ZooKeeper cluster stopped by losing a majority of its
  machines.** Elastic's April 2016 report would have been one; its address no longer serves it.
  Not replaced. The incidents read show the neighbouring failures: no progress with a majority
  up (I2), a slow cluster with all members up (I1), and a client stuck after a clean election
  (I3).
- **A first-party incident in which a consensus implementation decided wrongly** (two different
  committed values). None found among sources that could be read. Jepsen analyses of specific
  products exist and were not opened this session, apart from the reused MongoDB one.
- **A transcript of any Raft or Paxos talk.** None found. No talk is recorded above `slides read`.
- **Any talk by Lamport, or the user-study lecture videos.** Not accessed.
- **Lengths of T1, T3 and T4.** Not stated on the pages read.
