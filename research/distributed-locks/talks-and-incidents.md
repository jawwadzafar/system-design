# Research notes: "Do you need a lock, and can you trust it?" (talks and incidents)

> **Corrections after the page's first fact check (2026-12-25).** Three statements in these
> notes were found wrong against the sources and are not used on the page. The lock service
> paper calls its sequence numbers simple to use and gives slow-changing protocols, not cost,
> as the reason for its lock-delay. One company's failed lock came from an old version of a
> client library; it was not written in-house. One cloud provider's report speaks of newer and
> older plans, not numbered ones. See `reviews/distributed-locks/fact-check-1.md`.

Researcher pass over talks, videos and first-party incident reports for step 35 of the path (slug
`distributed-locks`). Written sources are in the companion file `written-sources.md`; its IDs
(W-rows, X-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**The honest limit.** Nothing was watched or listened to. No talk below is recorded as watched.
One talk was read through its slides only, and one through passages of the official transcript.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text read directly (HTML through
`w3m`, PDFs through `pdftotext`), not through a summarising tool. Five web searches were used to
find candidates; their digests are not evidence and nothing is cited from them. Pictures, charts
and slide images did not survive text extraction and are not described.

**Robots files.** Read for every host before fetching. `www.usenix.org` (disallows only
administrative and search paths, for everyone), `www.infoq.com` (whole-site refusals name two
unrelated crawlers only), `aws.amazon.com`, `github.blog` (the article is served from
`blog.github.com` after a redirect; both files have no rule against anyone), `making.close.com`
(disallows only data files) and `docs.publishing.service.gov.uk` do not refuse AI clients or the
paths used. No host used here refused. Hosts not requested because earlier steps recorded their
refusal: `aphyr.com`, `medium.com`, `netflixtechblog.com`, `queue.acm.org`.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Leader Election: Pitfalls and Alternatives" | Andrew Medworth (Google UK; Staff SRE per the page) | SREcon25 Europe/Middle East/Africa, Dublin, 8 October 2025 | https://www.usenix.org/conference/srecon25emea/presentation/medworth ; slides at https://www.usenix.org/system/files/srecon25emea_slides-medworth.pdf | 45-minute slot per the programme (11:00 to 11:45); no recording length stated | `slides read`, plus the abstract | Raw text of the conference page (abstract and speaker note) and of the slide PDF. The slides are mostly headings and pictures; the pictures were not seen. The video was not accessed. |
| T2 | "Scaling for the Known Unknown" | Suhail Patel (Monzo) | QCon London 2019; published on InfoQ 21 May 2019 | https://www.infoq.com/presentations/monzo-microservices-arch/ | 50:39 per the page | `partial read` of the official transcript | Raw page text. Read: the summary, and the two passages of the transcript that mention locking (the description of etcd in the platform, and the passage on atomic updates in relational databases). The rest of the transcript was not read. The video was not watched. |

### Incident reports (first-party)

| ID | Title | Organisation, author | Date of incident; date published | URL | Access level | How it was read |
|----|-------|----------------------|----------------------------------|-----|--------------|-----------------|
| I1 | "Downtime last Saturday" | GitHub; Mark Imbriaco | 22 December 2012; published 26 December 2012 (page also shows "Updated January 4, 2019") | https://github.blog/news-insights/the-library/downtime-last-saturday/ | `partial read` | Raw text. Read: the opening and background, the second half of "What went wrong?" (from the switch takeover onward), "Fileserver Impact", "Recovery" and "Where do we go from here?" in full. The first half of "What went wrong?" (the switch pairing detail) was not read. The `replication` researcher also read this report (its I2); re-opened here for the lock angle. |
| I2 | "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region" | AWS | 19 to 20 October 2025; publication date not captured | https://aws.amazon.com/message/101925/ | `partial read` | Raw text. Read: the opening summary, the DynamoDB section through the description of the race, the EC2 section's paragraphs on leases between the workflow manager and the physical servers, and the paragraph of changes at the end. The load balancer section and the other-services section were not read. The `how-consistent` researcher used this report (its I3) for a different point. |
| I3 | "Race to the Lock: A Postmortem Story" | Close; Alec Rosenbaum | incident date not stated; published 8 January 2021 | https://making.close.com/posts/race-to-the-lock/ | `full text read` | Raw text, whole post. Its charts were not seen; no value is taken from them except where the prose states it. |
| I4 | Chubby paper, sections 4.1 and 4.6 (outage counts; what client developers did) | Google; Mike Burrows | paper of 2006 | W5 in the written notes | `partial read` | As W5. An engineering paper reporting its own production record; listed here because it is the best first-hand account of a lock service as a dependency. |
| I5 | Jepsen analyses of etcd 3.4.3 and Hazelcast 3.8.3 (locks held twice under test) | Jepsen; Kyle Kingsbury | 2020; 2017 | W6 and W25 in the written notes | `partial read` | As W6 and W25. Test findings, not production incidents; listed so the page does not present them as incidents. |
| I6 | "Roblox Return to Service" (a Consul outage that stopped the platform) | Roblox | 28 to 31 October 2021; published 20 January 2022 | see `research/agreement/talks-and-incidents.md` (its I1) | reused, not re-opened | Verified by the `agreement` researcher. Used here only as a pointer. |
| I7 | GitHub, "October 21 post-incident analysis" (two data centres each took writes) | GitHub | 21 October 2018 | see `research/replication/talks-and-incidents.md` and `research/how-consistent/talks-and-incidents.md` (its I1) | reused, not re-opened | Verified by earlier researchers. Pointer only. |

### Discarded or failed candidates

| Candidate | Why it is not used |
|-----------|--------------------|
| The recording of T1 | Not accessed. The conference page links a video; no transcript is published. The "serious outage of a Google service" the abstract promises is therefore known only through three slide captions. |
| Kingsbury's Jepsen talks and his posts on aphyr.com | No transcripts on the talks page (recorded in `research/how-consistent/`); his own site refuses AI clients (recorded in earlier steps). Not requested. |
| Kleppmann's Cambridge lecture series | The published lecture notes were downloaded and searched: they do not treat leases or fencing (X4 in the written notes). The videos were not accessed. Not a source for this page. |
| GOV.UK, email-alert-api decision record 9, "Sidekiq Lost Job Recovery" | Opened and read in part. It is about recovering lost background jobs, not about a lock. Nothing used. |
| A GitLab incident review of pipelines stuck in a running state (March 2026) | Surfaced by a search. Not opened: the search listing did not show that a lock was involved. |
| Several posts about a cache-server lock expiring under a long job (on blogging platforms and personal sites) | Not first-party to a named organisation that could be confirmed; most are on hosts that refuse AI clients. Not opened. What the search digest said about them is not evidence. |
| InfoQ: an interview with Peter Bourgon (on avoiding locks and leader election at large scale), "The Anatomy of a Distributed System", "Relational Data at the Edge" | Surfaced by a search. Not opened. Leads only. |
| A first-party report of a lease expiring under a paused holder and a second holder corrupting data | None found. See "Could not source". |

---

## 2. What each accessed source teaches

### T1. Medworth, "Leader Election: Pitfalls and Alternatives" (slides and abstract only)

- The abstract says a reliable leader-elected service needs more than a proven consensus
  implementation and a plan for having no leader, and that the talk illustrates fencing with a
  serious outage of a Google service "which we thought was doing everything right". `[verified:
  read in source]` (abstract)
- A slide defines leader election as distributed locking for stateful services. `[verified: read
  in source]` (slides)
- A slide sets a language-level lock around an action beside an "if I am leader, act" check. The
  two look alike; the slides that follow, on timeouts and on the paused-holder problem, are about
  why they are not. The reading of the contrast is mine: the slide has no caption. `[derived]`
- Two slides credit the paused-holder problem and the fencing-token fix to Kleppmann's book
  (first edition, page 302). `[verified: read in source]` (slides)
- The outage example is labelled "Fencing flaw: example 2" and builds up three captions: clients
  re-resolved which instance was leader only when their connections broke; a slow initialisation
  blocked the notification that leadership had been lost; and a complex set of timeouts inhibited
  recovery. `[verified: read in source]` (slides) Nothing more about the outage (which service,
  when, what impact) is in the text read. It must not be described beyond those three captions.
- The summary slide lists: safety against liveness; "respect the election"; and defence in depth
  made of fencing tokens, awareness of leadership in key interfaces, and prompt reaction to losing
  leadership, with exiting immediately as the example. `[verified: read in source]` (slides)
- Operational topics named, with no text beyond the heading: aligning the leader's scope, service
  discovery, scaling, canary analysis. `[verified: read in source]` (slides)
- Alternatives named: externalising state, dynamic sharding (citing a 2016 paper on automatic
  sharding), fine-grained locking. `[verified: read in source]` (slides)
- Conclusion slide: leader election is a low-level primitive to use with care; consider
  higher-level abstractions first; valid uses include services that must have few dependencies.
  `[verified: read in source]` (slides)
- **Quote for checking:** "Low-level primitive: use with care!"

### T2. Patel, "Scaling for the Known Unknown" (two transcript passages)

- Monzo's platform, as described in 2019, used etcd for exclusive operations across its services;
  the speaker describes its locking as high-throughput and low-latency, and says a leader and
  majority agreement are close to a required property for locking. `[verified: read in source]`
- Locking is one of the things the company's service framework exports metrics for automatically,
  alongside remote calls and database queries. `[verified: read in source]`
- **Why it is here.** It is a practitioner's first-hand statement of the common position: put the
  lock in a consensus-backed store. It predates the Jepsen report on etcd's locks (W6, January
  2020) by about eight months. The talk says nothing, in the passages read, about fencing or about
  what happens when a holder pauses. That absence is an observation about two passages, not a
  claim about Monzo's systems. `[derived]`
- **Quote for checking:** "pretty much required property for locking."

---

## 3. Real incidents

### I1. GitHub, 22 December 2012: both nodes of a pair tried to take over, and shot each other

- **Setting.** File servers ran as active and passive pairs. Software on each pair used heartbeats
  to decide when to fail over, and before taking over, the standby cut power to its partner (the
  "shoot the other node" method) so that data could never be written on both. `[verified: read in
  source]`
- **Trigger.** A software update on network switches went wrong and traffic between access
  switches was blocked for roughly a minute and a half. `[verified: read in source]`
- **Mechanism.** Many pairs, placed in different racks on purpose, lost each other's heartbeats
  for longer than their timeout. Each side decided to take over and sent the power-off command to
  its partner. Some commands did not arrive because the network was the thing that was broken.
  When the network returned, a number of pairs had both nodes expecting to be active; the nodes
  then terminated each other and both ended up stopped. `[verified: read in source]`
- **What it cost.** No corruption is reported: the outcome was unavailability. Recovery meant
  working out, pair by pair, which node had been active (from central logs, and where those were
  inconclusive by starting a node without its file service and reading its local logs). That took
  over five hours and the site stayed in maintenance mode until every pair was recovered; service
  returned at 20:23 Pacific time. `[verified: read in source]`
- **What they changed.** The file servers' failover software is put into maintenance mode before
  any network change at the switching level; they acknowledged as a known problem that the
  messaging between the nodes of a pair depended on the network; and they said they would review
  every high-availability configuration. `[verified: read in source]`
- **Why it belongs on this page.** A heartbeat timeout is a lease in all but name: silence for long
  enough is taken as death. Here the fencing action (power off the other node) travelled over the
  same failed network as the heartbeats, so it could not be relied on. The Google SRE book uses
  this same shape as its first case study and calls the method conceptually unsound (W19).
  `[derived]` from I1 and W19. W1 cites this report for a 90-second network delay.
- **Quote for checking:** "This resulted in a race where the nodes terminated one another".

### I2. AWS, 19 to 20 October 2025: a check made before acting had gone stale by the time of acting

Two separate lessons from one report.

**(a) The stale check.**

- **Setting.** DynamoDB's DNS records were managed by automation in two parts: one produced
  numbered plans; the other, run as three independent instances in three zones for resilience,
  applied the newest plan to each endpoint. Each endpoint update was a transaction, so that
  concurrent appliers left each endpoint consistent. `[verified: read in source]`
- **Mechanism.** Before starting to apply a plan, an applier checked once that its plan was newer
  than the one last applied. One applier then ran unusually slowly, retrying on several
  endpoints. Meanwhile newer plans were produced, and a second applier applied one of them quickly
  and started its clean-up of old plans. The slow applier then wrote its much older plan over the
  newer one on the regional endpoint: its one-time check was out of date by then. The second
  applier's clean-up deleted that old plan as stale, which removed every address for the endpoint
  and left the system in a state the automation could not repair. `[verified: read in source]`
- **Impact stated.** Increased DynamoDB error rates in one region from 11:48 PM on 19 October to
  2:40 AM on 20 October (Pacific time), with knock-on effects on other services until 2:20 PM.
  `[verified: read in source]`
- **What they changed.** The automation was disabled worldwide; before re-enabling it they will
  fix the race and add protections against applying incorrect plans. `[verified: read in source]`
- **Why it belongs here.** There is no lock by name in this account. It is the same failure as a
  paused lease holder: a process confirms it is entitled to act, is delayed, and acts after the
  confirmation has stopped being true. The plans even had generation numbers; what was missing was
  the comparison at the moment of the write. That is exactly what a fencing check or a conditional
  write supplies. `[derived]` The report does not use the words "fencing" or "conditional write",
  and the page must not attribute them to it.
- **Quote for checking:** "was stale by this time due to the unusually high delays in Enactor
  processing."

**(b) Leases that could not be re-established.**

- **Setting.** A subsystem that manages the physical servers behind EC2 holds a lease for each
  server it manages, and renews it through a state check every few minutes. That check depended on
  DynamoDB. `[verified: read in source]`
- **Mechanism.** While DynamoDB was unreachable, the checks failed and leases slowly timed out.
  Running instances were not affected, but a server without a lease is not a candidate for new
  launches. When DynamoDB recovered, the subsystem tried to re-establish leases for the whole
  fleet at once; the work took long enough that attempts timed out before finishing and were
  queued again. The report calls the result congestive collapse. There was no established recovery
  procedure. `[verified: read in source]`
- **Recovery.** Engineers throttled incoming work and restarted hosts selectively from 4:14 AM;
  all leases were re-established by 5:28 AM. `[verified: read in source]`
- **Why it belongs here.** A lease turns an outage of whatever the renewal depends on into mass
  expiry, and mass expiry into a reacquisition storm when the dependency returns. The lease limit
  that protects against a dead holder becomes the deadline the recovery cannot meet. `[derived]`
- **Quote for checking:** "efforts to establish new droplet leases took long enough that the work
  could not be completed before they timed out."

### I3. Close, published January 2021: a home-made cache-server lock that stopped releasing

- **Setting.** Application code took a lock in a cache server around calls to outside services.
  The lock class had been copied from an old version of a client library and used the older
  pattern: store an expiry timestamp as the key's value, and let a contender overwrite it if the
  stored timestamp has passed. Locks expired after at most 60 seconds; waiters polled every 100
  milliseconds by default. `[verified: read in source]`
- **Trigger.** A burst of abusive requests (the chart's scale is said to top out at 1,000 a
  minute) put many waiters on the same lock at once. `[verified: read in source]`
- **Mechanism.** Under that contention a waiter could read the key, be descheduled, and later
  overwrite the key with a timestamp computed before a different process had acquired the lock.
  The waiter correctly concluded it had not acquired the lock, but it had already changed the
  stored value. The real holder's release code compared the stored value with its own expiry, saw
  an older one, assumed its lock had already expired and been taken by someone else, and did not
  delete the key. The lock then stayed held until its 60-second expiry. `[verified: read in
  source]`
- **Effect.** A section that normally took about half a second (the post's figure for the outside
  call) now took up to a minute per turn. Requests piled up, memory grew, and Kubernetes nodes ran
  out of memory and had to be drained and replaced. The post says there was no customer impact
  because it happened in a quiet period. `[verified: read in source]`
- **Fix.** Switch to the client library's current lock, which relies on the key's own expiry.
  The post recommends W1 as follow-up reading. `[verified: read in source]`
- **Why it belongs here.** It is the honest shape of most lock incidents a small team will have:
  not two holders, but a lock that fails to release and silently turns a fast path into a
  60-second queue. It also shows two details the vendor page warns about (W3): the release must
  prove ownership, and a lock's "timeout" setting may be only an expiry, not a limit on how long a
  caller waits. `[derived]` from I3 and W3.
- **Quote for checking:** "the timeout parameter of Lock doesn't actually time out the blocking
  call."

### I4. Chubby in production (2006 paper): the lock service as a dependency

Details and numbers are in the written notes (W5, sections 2.8 and 3 there). In brief:
`[verified: read in source]` for each.

- Over 700 cell-days, 61 outages; most were 15 seconds or shorter, and the paper says most
  applications were not significantly affected by outages under 30 seconds.
- One system of hundreds of machines began recovery procedures lasting tens of minutes each time
  the lock service elected a new master, multiplying one short failure by about a hundred in time
  and in machines affected.
- Many developers chose to crash their applications when told a master fail-over had happened,
  where the intent had been for them to re-check state.
- The team's responses: design reviews of how projects planned to use the service, libraries that
  shield applications from short outages, and using each outage review to reduce applications'
  dependence.

### I5. Tests, not incidents: locks held twice under Jepsen

- etcd 3.4.3 (2020): two processes held one lock in healthy clusters; about 18% of acknowledged
  updates lost in one configuration (conditions in the written notes, section 3). `[verified: read
  in source]` (W6)
- Hazelcast 3.8.3 (2017): with majority protection on and no lease time, several clients acquired
  a held lock as soon as a partition began. `[verified: read in source]` (W25) The vendor's later
  fenced lock (W23, W24) is its response; the Jepsen report on that later version was not read.

### Pointers to incidents already researched

- **Roblox, October 2021** (I6): the consensus cluster that everything used for discovery, health
  and locking slowed down and the platform was down for 73 hours. Read by the `agreement`
  researcher. It is the strongest "lock service outage stopped the system" case in the repository;
  this file adds nothing to it.
- **GitHub, October 2018** (I7): after a 43-second partition, both sites had taken writes. Read by
  the `replication` and `how-consistent` researchers.

---

## 4. Numbers

| Number | Context | Source, date | Verified how |
|---|---|---|---|
| Roughly a minute and a half of blocked traffic between access switches | The network event that made heartbeats time out | I1, incident of 22 Dec 2012 | Raw text |
| Over five hours to recover the file-server pairs; service back at 20:23 Pacific | Manual identification of the previously active node in each pair | I1 | Raw text |
| 2 seconds | How long a switch waited for a peer link to return before assuming its peer dead | I1 | Raw text |
| DynamoDB errors from 11:48 PM 19 Oct to 2:40 AM 20 Oct 2025 (Pacific); whole event to 2:20 PM | One region | I2 | Raw text |
| Lease recovery: throttling and restarts from 4:14 AM; all leases back by 5:28 AM | EC2's server-management subsystem, same event | I2 | Raw text |
| Three independent appliers, one per zone | The DNS automation's design | I2 | Raw text |
| Lock expiry at most 60 s; waiters poll every 100 ms; outside call about 500 ms on average | The application's lock and the call it guarded | I3, published 8 Jan 2021 | Raw text |
| Up to 1,000 requests a minute from one user | The abusive burst; stated in prose as the top of a chart's scale | I3 | Raw text of the sentence; the chart was not seen |
| 61 outages in 700 cell-days; 52 under 30 s | Chubby | I4 (W5) | Raw text; see the written notes for conditions |
| About 18% of acknowledged updates lost | etcd lock under test, two-second lease, pauses every five seconds | I5 (W6), 30 Jan 2020 | Raw text; see the written notes for conditions |
| 50:39 | Length of T2's recording as shown on its page | T2 | Raw text |

No number in this file was read only through a tool's digest.

---

## 5. Watch or read next

Nothing here was watched.

**Beginner friendly**

1. **Close, "Race to the Lock: A Postmortem Story" (I3).** A short read, about 1,500 words with
   code. Read in full. A real team, a real cache-server lock, and a bug that is easy to follow
   line by line.
2. **GitHub, "Downtime last Saturday" (I1).** About nine minutes by the page's own estimate. Read
   in part. Shows, without theory, what happens when two nodes each decide the other is dead.

**Senior**

3. **Medworth, "Leader Election: Pitfalls and Alternatives", SREcon25 EMEA (T1).** A 45-minute
   slot. **Not watched; slides and abstract only.** Recommended on the strength of the abstract
   (fencing illustrated by a Google outage) and the slide outline. The slides alone do not carry
   the story; the recording would have to be watched to use it.
4. **AWS, summary of the October 2025 DynamoDB disruption (I2).** A long read. Read in part. The
   DynamoDB section is the clearest first-party account found of a stale check under delay; the
   EC2 section shows lease recovery failing at scale.
5. **Patel, "Scaling for the Known Unknown", QCon London 2019 (T2).** 50:39 per the page. **Not
   watched; two transcript passages read.** Listed for readers who want to see where a lock store
   sits in a real platform, not for the lock argument itself.

---

## 6. Open items for the fact checker

- **I2 is used by analogy.** The report describes a race between two appliers with a stale
  one-time check. It never says "lock", "lease" (in that section), "fencing" or "conditional
  write". The page may say what happened and may say, in its own voice, that a check at write
  time is the defence; it must not say AWS said so.
- **I2's publication date** was not captured. The EC2 lease section and the DNS section are
  separate subsystems; do not merge them into one story.
- **I1: split brain did not happen.** The pairs ended with both nodes stopped, not both writing.
  The report says both nodes "expected to be active"; do not write that both wrote data.
- **I1's first half of "What went wrong?"** was not read. The 2-second figure is from the half
  that was.
- **T1 is `slides read`.** The three captions about the outage are all that is known. Do not name
  the service, date or impact. The contrast between a language lock and an "am I leader" check is
  my reading of a caption-less slide.
- **T2 is two passages.** The transcript says "Rough Consensus Algorithm" where Raft is evidently
  meant; do not quote that phrase. Do not infer anything about how Monzo fences.
- **I3's incident date** is not given in the post; only the publication date is.
- **I3's mechanism** is intricate. Re-read the post's two annotated code listings before the page
  states it in one sentence.
- **W1 says 90 seconds; I1 says roughly a minute and a half.** Consistent; cite I1 for the figure.

---

## Could not source

- **A first-party report in which a lease expired under a paused or slow holder and a second
  holder then corrupted or duplicated data.** The mechanism is described by W1, W20 and W23,
  reproduced under test by W6, and promised by T1's abstract, but no organisation's own incident
  report with that exact shape was found on a host that could be read. Candidates surfaced by
  search were third-party posts or on refusing hosts.
- **A first-party account of the multi-server cache locking algorithm failing in production.**
  None found.
- **The Google outage in T1.** Only slide captions.
- **Any talk on this subject at `transcript read`.** T2's transcript exists but only two passages
  bear on locks. No conference talk devoted to distributed locking with a published transcript was
  found.
- **Kingsbury's own talks and posts.** Refusing host; no transcripts.
- **An incident where two Kubernetes controllers led at once.** Searched; nothing first-party
  found. The library's own comment (W14) is the only evidence that it can happen.
