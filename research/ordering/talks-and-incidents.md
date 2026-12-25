# Research notes: "Does order matter, and how do you keep it?" (talks, videos and incidents)

Researcher pass over conference talks and first-party accounts for step 36 of the path (slug
`ordering`). Written sources are in `written-sources.md` and are cross-referenced here as W-rows.
Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For two talks the official
transcript on the conference publisher's page was read in part. No talk below is recorded as
watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Web searches were used only to find candidates; nothing is cited from a search digest.
Pictures, slides and charts inside the pages were not seen.

**Robots files** were read first for every host, and each address was checked against the rules.
`www.infoq.com`, `aws.amazon.com`, `riak.com`, `spike.sh` and `www.cl.cam.ac.uk`: no rule against
AI clients or the paths used. `blog.cloudflare.com`: a content signal that says yes to AI use.
No host used in this file refused. Hosts that refused are listed in the written notes.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

**Reading the incidents.** A search for first-party postmortems in which reordered messages or
last-write-wins lost data found few. What follows is: one engineering account of a replication
scheme that silently diverged (I1), one vendor's account of a user's lost updates (I2), one cloud
provider's summary in which a stale write replaced a newer one (I3), one test report (I4, not a
production incident) and one small postmortem of a sequencing bug (I5, a loose fit). The page
should present each as what it is.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Event-Driven Patterns for Cloud-Native Banking - What Works, What Hurts?" | Chris Tacey-Green (Head of Engineering at Investec, per the page) | InfoQ Dev Summit Munich 2025; published on InfoQ 20 Apr 2026 | https://www.infoq.com/presentations/patterns-payment-system/ | 51:25 (stated on the page) | `partial read` of the official transcript | Raw text of the transcript. Read: the passage that begins "The fourth thing that needs considering" (event ordering) to the summary, and the first question and answer. The rest of the transcript was not read, apart from the few paragraphs on versioning event schemas that sit just before the ordering passage. |
| T2 | "Opportunities and Pitfalls of Event-driven Utopia" | Bernd Ruecker | QCon New York 2019; published on InfoQ 7 Oct 2019 | https://www.infoq.com/presentations/event-driven-benefits-pitfalls/ | 50:36 (stated on the page) | `partial read` of the official transcript | Raw text. Read only the passage on how his company's workflow engine processes commands: an append-only log and a single thread. The rest was not read. |
| T3 | Distributed Systems lecture series, lecture 4 "Broadcast protocols and logical time" and lecture 5 "Replication" | Martin Kleppmann | University of Cambridge; notes for 2021/22, videos recorded 2020 per the library survey | Notes: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf | not stated on any page fetched | `partial read` of the lecturer's own written version | The notes are W20 in the written file, which lists the sections read. The videos were not watched. |

### First-party accounts

| ID | Title | Organisation, author | Date | URL | Tier | Access level | How it was read |
|----|-------|----------------------|------|-----|------|--------------|-----------------|
| I1 | "Introducing Quicksilver: Configuration Distribution at Internet Scale" | Cloudflare, Geoffrey Plouviez | 30 Mar 2020 | https://blog.cloudflare.com/introducing-quicksilver-configuration-distribution-at-internet-scale/ | 1 | `partial read` | Raw text. Read: the section on the old system's replication protocol, the paragraphs after it on replaying old logs and databases drifting apart, the section that introduces the sequence number, the paragraph with production volumes, and the paragraph on the hash over the log. The storage-engine comparison and its charts were not read. The page says "25 minute read". |
| I2 | "Clocks Are Bad, Or, Welcome to the Wonderful World of Distributed Systems" | Riak's vendor blog, John Daily | 12 Nov 2013 | https://riak.com/clocks-are-bad-or-welcome-to-distributed-systems/ | 1 | `partial read` | Raw text from the top through "Stopping Last Write Wins". The quoted first e-mail did not survive text extraction; the later quoted lines did. The closing sections were not read. A vendor's account of a user's report on a public mailing list, not the user's own postmortem. |
| I3 | "Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia (US-EAST-1) Region" | Amazon Web Services | event 19 to 20 Oct 2025 | https://aws.amazon.com/message/101925/ | 1 | `partial read` | **Reused source** (`distributed-locks` I2). Re-opened this session for the two paragraphs that describe the race between the two workers applying plans. Nothing else re-read. |
| I4 | Jepsen analysis: Bufstream 0.1.0 (torn transactions in the Kafka transaction protocol) | Jepsen, Kyle Kingsbury | 12 Nov 2024 | https://jepsen.io/analyses/bufstream-0.1.0 | 1 | `partial read` | As W24 in the written file. A test finding, listed here so the page does not present it as a production incident. |
| I5 | "Postmortem of escalations triggering out of order" | Spike (an incident-alerting service), signed "Kaushik" | 30 Jun 2025 | https://spike.sh/blog/postmortem-of-escalations-triggering-out-of-order/ | 1 | `full text read` | Raw text, whole post ("5 min read"). Its screenshots were not seen. |
| I6 | GitHub, "October 21 post-incident analysis" (2018) | GitHub | 2018 | see `research/replication/talks-and-incidents.md` | 1 | pointer only | Verified by earlier researchers. Two sites each accepted writes; the writes could not be merged into one order afterwards. Not re-opened. |

### Discarded or failed candidates

| Candidate | Why it is not used |
|-----------|--------------------|
| "Event-Based Architectures: the Hard Parts" (InfoQ, https://www.infoq.com/presentations/event-driven-arch-challenges/) | Opened. Its transcript does not discuss ordering; nothing to cite. |
| "Stream All the Things: Patterns of Effective Data Stream Processing" (InfoQ, https://www.infoq.com/presentations/streaming-patterns/) | Opened. One passing mention of out-of-order events in joins, in the closing recap. Too thin to cite; belongs to step 47. |
| "Clock Skew and Other Annoying Realities in Distributed Systems" (PagerDuty, Cassandra Summit 2016) | Found by search on a slide-hosting site, uploaded by the organiser. Not the speaker's or employer's own copy; not fetched. |
| The LMAX team's own QCon talk on their architecture | Known only through Fowler's article (W23). Not looked for; no transcript confirmed. Not recommended. |
| A first-party postmortem of Kafka messages reordered in production (by retries, a change of partition count or a retry topic) | Three searches found only tutorials and unattributed blog posts. None is cited. |
| A talk devoted to message ordering with an official transcript | None found. T1 gives it a section; T2 a passage. |

---

## 2. What each accessed source teaches

### T1. Tacey-Green, event-driven banking (official transcript, partial)

- **Unordered is the default.** His claim: unless you configure it, cloud eventing technology does
  not keep events in order, which is why it can quote very large throughput figures, and retries
  with back-off do not keep order either. `[verified: read in source]`
  **Quote for checking:** "Unless you explicitly configure it, cloud-native eventing tech does
  not care about the order of your events."
- **Requiring order raises the stakes.** Once the design depends on order, a slip is a business
  error; his example is allowing two large payments because the balance had not yet been updated.
  `[verified: read in source]`
- **First approach: a version on each event.** Stamp each event of one aggregate (his example is
  one shopping cart) with a version: 1, 2, 3. The consumer's inbox checks it. If version 2 arrives
  and version 1 has not been seen, the consumer does not process it; it backs off and retries
  later. `[verified: read in source]`
- **What that costs.** In his words the consumer has now built a queue without using queueing
  technology, and it will scale less. He says the bank runs real systems this way where the order
  is needed. `[verified: read in source]`
  **Quote for checking:** "We've now essentially built a queue into our event-driven architecture
  without using queuing technologies."
- **Second approach: implicit ordering.** Let the domain refuse what it cannot yet do. A payment to
  a beneficiary is not processed until the beneficiary-created event has been seen; no version
  stamp is needed. He says one platform at the bank works this way and never needed stamps.
  `[verified: read in source]`
- **Where the version comes from (question from the audience).** Asked whether to use a counter
  from the database or a timestamp, he says both are used in practice; they chose the counter, and
  that brings competing writers, so the store needs a unique index on aggregate ID and version so
  that two events cannot both be number 2. `[verified: read in source]`
- Limits: one speaker describing one bank's practice; no measurements.

### T2. Ruecker, event-driven utopia (official transcript, one passage)

- **A log and one thread give an order for free.** Describing his company's workflow engine:
  commands are appended to a replicated log and executed against local state by a single thread.
  With one thread there are no competing writers, so no isolation machinery is needed, and
  replaying the log after a crash gives exactly the same result because the sequence is fixed.
  `[verified: read in source]`
  **Quote for checking:** "It's a single thread, it has a clear ordering. It will produce exactly
  the same result."
- He says he will return to how this scales; that part was not read. `[verified: read in source]`
  for the statement that he defers it. The usual answer (partition the log) is `[unverified:
  memory]` as far as this talk goes.

### T3. Kleppmann, lectures 4 and 5 (the lecturer's notes)

See W20 in the written file: the levels of delivery order, why total order makes a node wait, the
single-leader and timestamp approaches, and the table that matches each level to what the update
function must satisfy. The videos were not watched.

---

## 3. Real incidents and first-party accounts

### I1. Cloudflare: replication positioned by timestamp silently skipped changes

- **What it was.** Cloudflare distributed customer configuration to every data centre through a
  key-value store (Kyoto Tycoon) that replicated by shipping an ordered list of change records.
  A replica asked for changes "since" a timestamp. `[verified: read in source]`
- **What went wrong.** The post lists three ways the timestamp position failed. If one change
  failed to replicate unnoticed, the timestamp moved on and the change was never fetched. If a
  replica was down for days, the sender's older records had been cleaned up; it sent what it had
  from the nearest time and the replica missed the rest. If a replica stopped unexpectedly, its
  saved position was stale and on restart it replayed days of changes, so values from days
  earlier became visible again for a while. `[verified: read in source]`
  **Quote for checking:** "The client would not get all the updates it should and this is how we
  quietly end up with an inconsistent DB."
- They also saw databases drift apart for reasons they never identified.
  `[verified: read in source]`
- **The fix.** The replacement, Quicksilver, numbers every change with a counter that rises by
  one. A replica compares each number with the last one it applied, so a missing change is
  detected at once. The post notes this is only simple because writes do not happen everywhere:
  one data centre aggregates all writes and owns the counter. They later added a running hash over
  the log to catch entries lost or out of place. `[verified: read in source]`
  **Quote for checking:** "one of the oldest tricks in the book and included a monotonically
  increasing sequence number"
- **Scale stated.** About 2.5 trillion reads and 30 million writes a day across more than 90,000
  database instances (March 2020). `[verified: read in source]`
- **Why it matters for the page.** A timestamp says roughly where you are; a contiguous sequence
  number from a single writer says exactly what you have and what you lack. `[derived]`
- Not an outage report: an engineering account of a recurring fault and the redesign. No customer
  impact is quantified.

### I2. Riak: a user's updates vanished with node clocks 30 seconds apart

- **What happened.** A user reported on the product's mailing list that writes were being lost.
  It emerged that they were updates to existing objects: the update was accepted and the object
  kept its old value. `[verified: read in source]`
- **Mechanism.** The cluster was using the simplest conflict setting, in which the version with
  the later timestamp wins. The nodes' clocks were up to 30 seconds apart because time
  synchronisation was not working. An update stamped by a node whose clock was behind lost to the
  older value. `[verified: read in source]`
  **Quote for checking:** "The nodes were a bit out of synch (up to 30 seconds… looking into why
  ntp wasn’t working!)"
- The vendor's summary of the consequence: two updates to one object within the clock gap have an
  unpredictable outcome. `[verified: read in source]`
- **Fix and advice.** Immediate: repair and monitor time synchronisation. The vendor's stronger
  advice: stop using last-write-wins, keep conflicting versions and let the application resolve
  them; it planned to change the default accordingly in its next major version. It also warns
  against the setting that ignores timestamps altogether, since a node that missed a write still
  holds an older value that may win later. `[verified: read in source]`
- **Why it matters.** `research/time-and-order/` recorded that no production account of this loss
  had been found, only the rule and a hostile test. This is one, at second hand: the vendor
  relating a user's report, with no count of lost updates.

### I3. AWS, October 2025: an older plan applied over a newer one

- **Mechanism, in the provider's words re-read this session.** Workers apply numbered generations
  of a DNS plan. Before starting, a worker checks once that its plan is newer than the one in
  place. One worker was unusually delayed by retries. Meanwhile another applied a much newer plan
  and then cleaned up plans it judged old. The delayed worker then applied its old plan over the
  newer one; its check had been made long before and no longer held. The clean-up then deleted
  that old plan, which left the endpoint with no addresses. `[verified: read in source]`
  **Quote for checking:** "was stale by this time due to the unusually high delays in Enactor
  processing"
- **Why it belongs on this page.** The plans carried an order (their generation) and the system
  checked it, but the check and the write were separate steps with unbounded time between them.
  A version comparison protects only if it is part of the write. `[derived]`
- Impact, timeline and remediation are in `research/distributed-locks/talks-and-incidents.md`
  (its I2) and were not re-read.

### I4. Jepsen and Kafka's transaction protocol (a test, not an incident)

- A commit message from an earlier transaction, delayed in the network, arrived while a later
  transaction from the same client was open and committed part of it. The protocol has no
  per-client sequence number and no transaction number to tell the server which transaction a
  commit refers to. Reproduced against Bufstream and against Kafka with the official Java client.
  Details and quotations are under W24 in the written file. `[verified: read in source]`
- Present it as a test result from November 2024 under injected faults.

### I5. Spike: escalation steps fired at the wrong time (a loose fit)

- **What happened.** On 27 June 2025 an alerting service found that in escalation policies with
  more than four steps, and at least two alerts in step 3 or later, later steps could fire
  earlier than configured. One customer reported it. Every notification was still sent.
  `[verified: read in source]`
- **Mechanism.** After a step fires, the service queues only the next step. When a step held two
  alerts, each alert separately queued "the next step", both computing from the same starting
  time: the first queued step 4, the second queued step 5 at the time meant for step 4.
  `[verified: read in source]`
- **Fix.** Queue exactly one next step per escalation however many alerts a step holds. Follow-ups:
  more detailed logging of queue operations, a daily production test, and an automatic check that
  compares each step's actual time with its expected time. `[verified: read in source]`
- **Fit.** This is a sequencing bug in the application's own scheduling, not a broker delivering
  out of order. Useful only as a small, honest example that "what comes next" computed by two
  parallel actors from the same state goes wrong. `[derived]`

---

## 4. Numbers

| # | Number | Context | Source and date |
|---|--------|---------|-----------------|
| TN1 | About 30 million writes and 2.5 trillion reads a day; over 90,000 database instances | Cloudflare's configuration store, all writes through one data centre | I1, March 2020. Stated in prose. |
| TN2 | Up to 30 seconds | Clock difference between nodes in the Riak user's cluster | I2, November 2013. The user's own estimate as quoted by the vendor. |
| TN3 | Steps at 9:00, 9:05 and 9:15; the third ran at 9:05 | The reproduction in the Spike postmortem | I5, June 2025. An illustration from the post, not an impact figure. |
| TN4 | 51:25 | Length of T1 | Stated on the InfoQ page. |
| TN5 | 50:36 | Length of T2 | Stated on the InfoQ page. |

No number in this file was read only through a tool's digest.

---

## 5. Watch or read next

None of the talks below was watched.

**Beginner friendly**

- **Tacey-Green, "Event-Driven Patterns for Cloud-Native Banking" (T1).** 51:25 per the page; the
  ordering part is a few minutes near the end. One team's two working answers, explicit versions
  and implicit ordering, with the cost of each said plainly. Official transcript read in part.
- **Cloudflare, "Introducing Quicksilver" (I1).** A 25-minute read per the page; the replication
  sections are about a third of it. Shows a timestamp position failing and a sequence number
  replacing it. Read in part.
- **Kleppmann, lecture 4 (T3).** Length not stated on a fetched page. The cleanest statement of
  the levels of order. Only the notes were read.

**Senior**

- **Jepsen, "Bufstream 0.1.0" (I4).** A long written report. The torn-transaction section shows
  what a missing sequence number costs. Read in part.
- **Riak, "Clocks Are Bad" (I2).** A short post. A real lost-update case and the vendor's candid
  view of its own default. Read in part.

---

## 6. Open items for the fact checker

1. T1: confirm the event name and year. The page's "Recorded at" block names InfoQ Dev Summit
   Munich and a topic link says "InfoQ Dev Summit Munich 2025"; the publication date on InfoQ is
   20 April 2026.
2. T1 and T2 were read in part. Any claim about what else those talks say is unverified.
3. I1: confirm the three failure modes are described as things that happened, not only as
   possibilities. The post mixes "could" and "we regularly experienced"; the notes above follow
   its wording, and the page should not turn "could" into "did".
4. I2: the first quoted e-mail was not visible in the extracted text. The claim that the user
   first described the problem as lost writes rests on the vendor's framing sentence.
5. I3: only two paragraphs were re-read. Dates and impact come from the earlier notes.
6. I4 is a test report; I5 is a scheduling bug. Neither should be called an ordering outage.

---

## Could not source

- **A first-party production postmortem of broker messages delivered or processed out of order
  with stated customer impact.** None found. I1 to I3 are the nearest, and each is a different
  thing: silent divergence, a vendor relating a user's report, and a stale write.
- **A talk wholly about ordering with an official transcript.** None found.
- **The LMAX team's own talk** behind W23, and **the Cassandra Summit talk on clock skew**: not
  opened.
- **A measured before-and-after** for moving from ordered to unordered handling (or back) in a
  production system: none found.
