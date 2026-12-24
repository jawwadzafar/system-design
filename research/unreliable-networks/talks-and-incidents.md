# Research notes: "What can go wrong between two machines?" (talks, videos and incidents)

Researcher pass over conference talks, lectures and first-party incident reports for step 11 of
the path (slug `unreliable-networks`). Written sources are in `written-sources.md` and are
cross-referenced here as S-rows. Date of access for every URL: 2026-12-24.

**The honest limit.** No video or audio was watched or listened to. No official transcript was
found for any talk below. The strongest level reached for a talk here is `slides read`, and for one
lecture series the lecturer's own written notes.

**How sources were read.** Each page or PDF was downloaded with one plain request under a generic
client name and its text was read directly, not through a summarising tool. Nothing is cited from a
search digest. Slide text was read as extracted text: pictures and diagrams on slides were not
seen. Where a site refused the request the source is logged `could not access` and no other route
was tried.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Quotations are **for the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks and lectures

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Distributed Systems" lecture series (the distributed systems half of a course whose page lists 16 lectures in all), with published lecture notes | Martin Kleppmann | University of Cambridge, Computer Science Tripos Part IB, Michaelmas term 2021/22 | Course page: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/ ; notes: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | not stated on the pages read | partial read of the lecturer's own written version (S17 in the written notes); videos not watched | Raw text of the notes: sections 2.1, parts of 2.3 and 2.4. The course page was read to confirm the series exists and that the notes say videos accompany each section. |
| T2 | "An Analysis of Network-Partitioning Failures in Cloud Systems" (conference talk for the paper S13) | Ahmed Alquraan (first author; the page does not say in the text read who presented) | USENIX OSDI '18, October 2018, Carlsbad | https://www.usenix.org/conference/osdi18/presentation/alquraan ; slides linked from that page on the USENIX file host | not stated | slides read (the first eight of 24 slides; the rest not read) | Raw extracted slide text. The page also offers audio, which was not used. |
| T3 | "Fail-Slow at Scale: Evidence of Hardware Performance Faults in Large Production Systems" (conference talk for the paper S12) | Haryadi Gunawi and co-authors (presenter not captured) | USENIX FAST '18, February 2018, Oakland | https://www.usenix.org/conference/fast18/presentation/gunawi ; slides linked from that page on the USENIX file host | not stated | slides read (about the first nine of 34 slides) | Raw extracted slide text. |
| T4 | "Call Me Maybe: Carly Rae Jepsen and the Perils of Network Partitions" as listed by InfoQ under the address `partitioning-comparison` | Kyle Kingsbury | Strange Loop 2013; InfoQ page dated 19 November 2013 | https://www.infoq.com/presentations/partitioning-comparison/ | not captured | abstract only | The page's summary and speaker bio. No transcript is on the page. The talk title above is from memory; the page text I read gave only the summary, the speaker and the event. |
| T5 | Jepsen talks list | Kyle Kingsbury | 2014 to 2024 | https://jepsen.io/talks | not stated | abstract only | The list of talk titles only, to confirm the series exists. No talk was opened. |

### Incident reports (first-party)

| ID | Title | Author, organisation | Date of post | URL | Access level | How it was read |
|----|-------|----------------------|--------------|-----|--------------|-----------------|
| I1 | "October 21 post-incident analysis" | GitHub (author not captured) | 30 October 2018 (date from the address; incident 21 and 22 October 2018) | https://github.blog/2018-10-30-oct21-post-incident-analysis/ | partial read | Raw text: the summary, background, the whole incident timeline and the first two parts of "Next steps". The closing sections on technical initiatives were not read. |
| I2 | "Downtime last Saturday" | GitHub (author not captured) | 26 December 2012 (date from the address; incident 22 December 2012) | https://github.blog/2012-12-26-downtime-last-saturday/ | partial read | Raw text: background, "What went wrong?", "Fileserver impact" and the start of "Recovery". The closing sections were not read. |
| I3 | "A Byzantine failure in the real world" | Tom Lianza and Chris Snook, Cloudflare | 27 November 2020 (incident 2 November 2020) | https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/ | partial read | Raw text from the start through the timeline and "Redundant points of failure" into the closing discussion of Byzantine fault tolerance. The last paragraphs were cut off in my output. |
| I4 | Google Cloud Networking Incident #19009 | Google Cloud | incident 2 June 2019; report date not captured | https://status.cloud.google.com/incident/cloud-networking/19009 | partial read | Raw text: issue summary, root cause and remediation, prevention and follow-up, and the first lines of the detailed impact. |
| I5 | "Summary of the October 22, 2012 AWS Service Event in the US-East Region" | Amazon Web Services | incident 22 October 2012; undated beyond that | https://aws.amazon.com/message/680342/ | partial read | Raw text: the first section, on the primary event and its effect on block storage, as far as the memory-pressure paragraph. The sections on other services and on remediation were not read. |

### Discarded or failed candidates

| Candidate | Why it was wanted | Outcome |
|-----------|-------------------|---------|
| Kyle Kingsbury's written Jepsen posts on aphyr.com (2013) | The speaker's own written version of T4 | `could not access`: the site's robots file refuses this kind of client. Pages fetched before that was noticed were deleted and are not used. |
| AWS, "Summary of the Amazon EC2 and Amazon RDS Service Disruption in the US East Region" (April 2011) | A cloud network partition with a re-mirroring storm | Already researched for `timeouts-and-retries` (its I2). Not re-read; S7 in the written notes retells it. Cross-reference only. |
| AWS, "Summary of the AWS Service Event in the Northern Virginia Region" (December 2021) | Network congestion incident | Already researched for `timeouts-and-retries` (its I3). Not re-read. |
| Twilio billing incident, July 2013 | Partition followed by resynchronisation overload | Known only through S7's retelling. The first-party post was not searched for. Lead only. |
| A HotOS '17 talk or slides for the grey failure paper (S11) | Would pair with the paper | Not searched for. The paper is six pages and was read in full. |
| Educational videos on the two-generals problem | Beginner watch option | None confirmed from an official page in this pass. Not recommended. |

---

## 2. What each accessed source teaches

### T1. Kleppmann, Cambridge lecture notes (the written version of the lectures)

- Two generals is presented as "a model of networks": the only way to know something about
  another node is to have it communicated, and a sender learns a message arrived only from a reply
  (S17). `[verified: read in source]`
- The notes then apply it to a shop and a payment service talking by remote call, and are careful
  to say the example does not exactly match the problem because a payment can be refunded (S17).
  `[verified: read in source]`
- Failure detection by timeout cannot separate a crashed node from an unresponsive one, a lost
  message or a delayed message (S17). `[verified: read in source]`
- Detail and quotations are in the written notes, findings 8, 9, 14 to 17, 20 and 21.
- The videos were not watched. Anything a lecture says beyond the notes is unknown to this pass.

### T2. Alquraan and others, OSDI '18 slides

- The slides' headline: partition failures are "catastrophic, silent, and deterministic", and
  partial partitions cause a surprisingly large share. `[verified: read in source]` (slides)
- The worked example on the slides is a dirty read: after a partition a minority side still has a
  node acting as master, accepts a write, and serves it to a reader, though the write is later
  thrown away. The slide text names the system; I read the example only as slide fragments, so the
  detail needs checking against the paper. `[verified: read in source]` for the outline only.
- The slides give partition frequencies ("once every two weeks at Google", "70% of downtime at
  Microsoft", "once every 4 days at CENIC") citing three other papers. These are second-hand, and
  the Google figure disagrees with the paper's own text. See the open items.

### T3. Gunawi and others, FAST '18 slides

- The slides open with an operator's story of a one-gigabit network card that began sending at
  about one kilobit per second and slowed a 100-node cluster to a crawl. `[verified: read in
  source]` (slides) Quote for checking: "a 1Gb NIC card on a machine that suddenly only transmits
  at 1 kbps".
- They place fail-slow beside the older failure models (fail-stop, fail-partial, fail-transient)
  and name the earlier terms for the same thing: fail-stutter, gray failure, limp mode.
  `[verified: read in source]` (slides)
- The reports are engineers' recollections, 2000 to 2017, "mostly after 2010", with no
  hardware-level logs and no statistical analysis: the slides state this limitation themselves.
  `[verified: read in source]` (slides)

### T4, T5. Kingsbury's talks

- Confirmed to exist. T4's page summary says the talk covers how some distributed systems behave
  under partition. Nothing else was read, so these teach nothing to this pass and support no
  claim. `[verified: read in source]` for existence only.

---

## 3. Real incidents

Each is first-party. "Mechanism" is the part this page needs.

### I1. GitHub, 21 October 2018: a 43-second partition, a day of degraded service

- **What happened.** Maintenance to replace failing optical equipment cut the link between
  GitHub's US East Coast network hub and its primary East Coast data centre. Connectivity came
  back in 43 seconds. Service was degraded for 24 hours and 11 minutes. `[verified: read in source]`
- **Mechanism.** During the 43 seconds the database failover manager, which decides by majority
  vote among its own nodes, lost the ones in the primary data centre; the remaining nodes formed a
  majority and promoted databases on the West Coast. When the link returned, each side held writes
  the other did not have, so neither could simply be made the copy of the other.
  `[verified: read in source]`
- **Why it lasted.** The application in the East could not tolerate the added latency of
  cross-country round trips for most database calls, and restoring consistent copies meant
  restoring multi-terabyte backups. GitHub chose data integrity over speed of recovery.
  `[verified: read in source]`
- **Scale of the divergence.** The unreplicated writes were few: the report gives 954 writes for
  one of its busiest clusters. `[verified: read in source]`
- **Fix.** Restore from backup, re-establish replication, fail back; then work through a backlog of
  over five million webhook events and 80 thousand Pages builds. About 200,000 webhook payloads
  had outlived an internal time limit and were dropped. `[verified: read in source]`
- **What it shows for this page.** The failure detector was right by its own rules (the primary
  site really was unreachable) and the outcome was still two diverged copies. A partition shorter
  than a minute was enough.
- Quote for checking: "Connectivity between these locations was restored in 43 seconds".

### I2. GitHub, 22 December 2012: a 90-second freeze, both halves of each pair shut down

- **What happened.** During a switch software upgrade, a vendor terminated an agent on one of a
  pair of aggregation switches to collect diagnostics. `[verified: read in source]`
- **Mechanism, first stage: a detector reading two signals that disagreed.** The peer switch waits
  5 seconds for heartbeats from its partner; it also watches the links between them. With the
  agent dead the heartbeats stopped, but the links stayed up because the dead agent could not
  reset them. Heartbeat silent, link alive: the peer concluded its partner was running but
  inconsistent and took the more disruptive failover path. Traffic between access switches was
  blocked for roughly a minute and a half. `[verified: read in source]`
- **Mechanism, second stage: each side of a pair declares the other dead.** File servers ran as
  active and standby pairs. During the freeze many exceeded their heartbeat timeouts; each decided
  to take over and issued a command to power off its partner. Some of those commands were not
  delivered during the freeze. When the network came back, pairs were found with both nodes
  believing they were active, and they then shut each other down. `[verified: read in source]`
- **Fix.** Maintenance mode, downgrade the switches, then work out pair by pair which node had been
  active, in some cases by booting a node alone and reading its logs. Recovery took over five
  hours. `[verified: read in source]`
- **What it shows.** The four message faults in one incident: heartbeats lost, commands delayed
  and delivered late, and two machines each unable to tell "partner dead" from "network frozen".
- Quote for checking: "This resulted in a race where the nodes terminated one another".

### I3. Cloudflare, 2 November 2020: a switch that half-worked

- **What happened.** A network switch entered a partly working state for six minutes: some of its
  control protocols kept running while it failed to forward all packets. The API and dashboard
  were affected for six hours and 33 minutes; API success dipped as low as 75% and the dashboard
  was up to 80 times slower. `[verified: read in source]`
- **Mechanism.** Because the switch still looked alive to the link-bundling protocol, traffic was
  not moved to its healthy twin; servers saw trouble on only some of their traffic. The report
  says a full failure would have been handled: all traffic would have moved to the peer. One of
  three nodes in a coordination cluster sat behind the bad switch. Node 1 could not reach node 3
  (the leader) but could reach node 2; node 2 could reach both. Node 1 kept calling elections;
  node 2 kept voting for node 3. The cluster became read-only until the switch recovered.
  `[verified: read in source]`
- **Knock-on.** The database cluster manager, unable to confirm a healthy primary through the
  read-only coordination cluster, promoted a replica. Promotion forced every replica to be
  rebuilt; one busy database then had no replica to share its reads and was overloaded for hours.
  `[verified: read in source]`
- **Fix and lesson they draw.** Shed load, send some reads to another data centre, wait for a
  replica to rebuild (done at 21:20 UTC). Afterwards they slowed the trigger for automatic
  promotion, saying that for at least one database "the cure may be worse than the disease".
  `[verified: read in source]`
- **What it shows.** Grey failure and a partial partition together: nothing was fully down. Quote
  for checking: "no system fully failed—each entered a degraded state".
- **Terminology caution.** The report calls this a Byzantine fault. See the written notes,
  disagreement 4.

### I4. Google Cloud, 2 June 2019: capacity lost, congestion, tools starved

- **What happened.** Elevated packet loss from network congestion across several US regions for
  between 3 hours 19 minutes and 4 hours 25 minutes. `[verified: read in source]`
- **Mechanism.** A maintenance event's automation descheduled the network control-plane jobs in
  several physical locations at once, through two misconfigurations and one bug. The network kept
  running without its control plane for "several minutes" by design, then routes between the
  affected locations were withdrawn and capacity fell sharply. `[verified: read in source]`
- **Why it lasted.** The tools engineers needed were competing for the same congested network;
  configuration data had to be rebuilt. Root cause identified at 13:01, new configuration from
  14:03, capacity recovering from 15:19, full service 16:10 (all US Pacific time).
  `[verified: read in source]`
- **What it shows.** Not a clean partition: a slow, lossy network in which some regions were
  unreachable and others merely degraded. The people fixing it were inside the same failure.
- Quote for checking: "Debugging the problem was significantly hampered by failure of tools
  competing over use of the now-congested network."

### I5. AWS, 22 October 2012: a failed connection that slowly became an outage

- **What happened.** A small number of block-storage volumes in one availability zone showed
  degraded performance and some became stuck, starting 10:00 AM PDT. `[verified: read in source]`
- **Mechanism.** A data-collection server had been replaced the week before; the name-service
  update did not reach every internal server, so some storage servers kept trying to contact the
  dead one. The collection system was built to tolerate missing data, so nothing alarmed. But the
  reporting agent, instead of handling the failed connection cleanly, kept retrying in a way that
  leaked memory. Days later the storage servers were short enough of memory that they could not
  keep up with requests. `[verified: read in source]`
- **What it shows.** A remote call that fails forever, with no limit and no clean handling, on a
  path nobody considered important. The servers did not die: they got slow. The grey failure paper
  (S11) cites this report as an example. `[verified: read in source]` for the citation, which is
  reference 3 in S11.
- **Not read.** The later sections, including how throttling during recovery affected customers.

---

## 4. Numbers

| # | Number | Source | Date | Context |
|---|--------|--------|------|---------|
| TN1 | Partition of 43 seconds; degraded service 24 hours 11 minutes | I1 | 21 to 22 October 2018 | GitHub's own figures. Read in raw text. |
| TN2 | West Coast databases took writes for nearly 40 minutes before the team decided; 954 unreplicated writes on one busy cluster | I1 | as above | Read in raw text. |
| TN3 | Over five million webhook events and 80 thousand Pages builds queued; about 200,000 payloads dropped after outliving an internal time limit | I1 | as above | Read in raw text. |
| TN4 | Peer-switch heartbeat timeout 5 seconds; link-down wait 2 seconds; traffic blocked "roughly a minute and a half"; recovery over five hours | I2 | 22 December 2012 | Read in raw text. S7 in the written notes gives the freeze as 90 seconds. |
| TN5 | Switch partly failed for six minutes from 14:43 UTC; impact six hours 33 minutes; API success as low as 75%; dashboard up to 80 times slower; replica rebuilt 21:20 UTC | I3 | 2 November 2020 | Cloudflare's own figures. Read in raw text. |
| TN6 | Packet loss for 3 hours 19 minutes to 4 hours 25 minutes depending on region; engineers alerted two minutes after impact began | I4 | 2 June 2019 | Read in raw text. |
| TN7 | Start 10:00 AM PDT; one of five availability zones in the region | I5 | 22 October 2012 | Read in raw text. Later times in the report were not read in context and are not listed. |
| TN8 | A one-gigabit card sending at one kilobit per second; a 100-node cluster slowed | T3 | reports from 2000 to 2017 | One operator's anecdote on a slide. Illustration, not a statistic. |
| TN9 | "Once every two weeks at Google", "70% of downtime at Microsoft", "once every 4 days at CENIC" | T2 | slides 2018, citing papers of 2016, 2011, 2010 | Second-hand on a slide. Not verified in the cited papers. Do not use without re-checking. |

No number here was seen only through a tool's digest.

---

## 5. Watch or read next

None of the talks below was watched or listened to.

**Beginner friendly**

1. Martin Kleppmann, Cambridge "Distributed Systems" lectures, section 2 (T1). Length not stated on
   the pages read. Recommended on the strength of the lecture notes, which were read: two
   generals, timing models and failure detectors in plain terms.
2. Cloudflare, "A Byzantine failure in the real world" (I3). The page states a 10 minute read. A
   half-working switch followed step by step.
3. GitHub, "October 21 post-incident analysis" (I1). Length not stated. A 43-second partition and
   what it cost, with a full timeline.

**Senior**

4. Alquraan and others, OSDI '18 talk (T2). Length not stated; slides and audio are on the USENIX
   page. Only the first slides were read. What partitions break inside well-known databases.
5. Gunawi and others, FAST '18 talk (T3). Length not stated. Only the first slides were read. The
   evidence that hardware gets slow rather than dying.

Kyle Kingsbury's Jepsen talks (T4, T5) are confirmed to exist but no content was read, so they are
not recommended here on evidence. The owner could raise them by watching one.

---

## 6. Open items for the fact checker

1. I1 and I2: the post dates are taken from the addresses, not from text on the page. Confirm.
2. I3: confirm the node numbering in the partial partition (which node was behind the bad switch,
   which was leader) against the post before the page draws it.
3. I2 and S7 describe the same incident; I2 says "roughly a minute and a half", S7 says 90 seconds.
   Use I2's wording.
4. T2's slide figures (TN9) are second-hand and inconsistent with the paper's text. The page should
   not carry a partition rate for Google.
5. T2's dirty-read example was read only as slide fragments. If the page uses it, check it against
   the paper (S13).
6. I5 was read only in its first section. Do not state its duration or customer impact from these
   notes.
7. T4's talk title is from memory; only the summary, speaker and event were read on the InfoQ page.
8. Every talk is at `slides read` or below. No claim on the page may rest on a talk alone; each
   claim above that matters is also in a paper or incident report that was read.

---

## Could not source

- An official transcript for any talk on this topic. None was found; no talk is recorded above
  `slides read`.
- Kyle Kingsbury's own written versions of the Jepsen talks on aphyr.com: the site refuses this
  kind of client.
- A first-party incident report in which a provider itself measures how long a grey failure went
  undetected by its health checks. I3 and I5 describe the mechanism without that measurement.
- The first-party reports behind several stories retold in Bailis and Kingsbury (Twilio 2013,
  the network card that dropped inbound packets, the hosting-provider cases): not opened, so they
  remain leads.
- Video lengths for T1 to T5: no fetched page states them.
