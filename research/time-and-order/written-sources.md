# Research notes: "Why can machines not agree on the time?" (written sources)

Researcher pass over written sources for the building-block page `time-and-order` (step 19):
papers, lecture notes, operating system and time-service documentation, database documentation
and analyses. Talks and first-party incident reports are in the companion file
`talks-and-incidents.md`; its IDs (T1, T2, I1 to I3) are used here for cross-reference. Date of
access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain command-line client under
its default client name, and its text (converted with `w3m` or `pdftotext`) was read directly, not
through a summarising tool. Four web searches were used only to find candidates; nothing from a
search digest is evidence. Where only part of a document was read, the level is `partial read` and
the row says which part. Figures and diagrams did not survive text extraction; nothing that appears
only in a picture is cited. Requests carried no project, repository or personal name.

**Robots files.** Before fetching, the robots file of every site was read. What they said:

- `queue.acm.org`: the request for the robots file itself returned 403 with a challenge page.
  Treated as a refusal. **Nothing was fetched.** Sheehy's article is `could not access` (X1).
- `git.kernel.org`: lists AI clients by name, including this kind. **Refused. Nothing was fetched.**
  The kernel's 2012 leap second fix is `could not access` (X2).
- `aphyr.com`: refused AI clients when the `replication` page was researched (see
  `research/replication/written-sources.md`). Not retried. A search result pointed at a post there
  on timestamps; it was not opened (X3).
- `www.cockroachlabs.com`: names several AI clients, and gives each the same rules as everyone
  (`Allow: /` plus the common disallowed folders). The blog path is not disallowed. Read as no
  refusal. Its documentation address redirects to `docs.cockroachlabs.com`, whose robots file sets
  `Content-Signal: ai-train=yes, search=yes, ai-input=yes` and disallows only two technical paths.
- `blog.cloudflare.com`: `Allow: /` for everyone and
  `Content-Signal: ai-train=yes, search=yes, ai-input=yes`. No refusal.
- `github.com`: names AI clients and gives them a crawl delay and a list of disallowed paths (raw
  files, trees, commits, archives). A repository's front page is not among them. Only the front
  page of one repository was fetched (S20), one request.
- `lamport.azurewebsites.net`, `static.googleusercontent.com`, `chrony-project.org`: no robots file
  (404). No refusal.
- `research.google`, `www.cl.cam.ac.uk`, `cse.buffalo.edu`, `www.allthingsdistributed.com`,
  `cassandra.apache.org` (allows `/doc/latest`), `docs.riak.com` (disallows only old version
  paths), `man7.org`, `www.ntp.org`, `developers.google.com`, `docs.cloud.google.com`,
  `go.googlesource.com`, `engineering.fb.com`, `docs.aws.amazon.com`, `aws.amazon.com` (blog posts
  are not disallowed), `jepsen.io` (disallows only `/llm/`), `googleblog.blogspot.com`,
  `www.infoq.com`: no rule against AI clients and none of the paths used is disallowed.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[verified earlier: <folder>]`: verified by the researcher of a published page and not re-opened
  by me.
- `[unverified: memory]`: from model memory, not checked against a source.
- `[derived]`: my own arithmetic or logic.

Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker can
find the passage. **They are for checking, not for the page.**

Vocabulary: the sources say "time-of-day clock", "real-time clock", "wall clock" and "physical
clock" for roughly the same thing. These notes say "time-of-day clock" for the clock a program
reads and "monotonic clock" for the interval clock. "Offset" and "skew" both mean the difference
between two clocks at one moment; "drift" is the rate at which a clock runs fast or slow.

Reused from published pages: S5 (Dynamo, read for `replication`), S6 (Cassandra, read for
`replication`) and S4 (Kleppmann's notes, read for `unreliable-networks` and `replication`). All
three were re-opened this session for the passages on clocks, which the earlier pages did not read.

Gate check: tier 1 or 2 sources at `full text read` or `partial read`: S1 to S23 (twenty-three).

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Time, Clocks, and the Ordering of Events in a Distributed System (CACM 21(7)) | Leslie Lamport | 1978 | https://lamport.azurewebsites.net/pubs/time-clocks.pdf | 1 | `partial read` | The author's own copy, a scan with a text layer. Read: abstract, Introduction, The Partial Ordering, Logical Clocks, Ordering the Events Totally, Anomalous Behavior, and Physical Clocks up to the start of the synchronisation algorithm. Not read: the rest of the physical clock algorithm, the theorem and the appendix proof. Figures not seen. The scan garbles symbols: arrows and Greek letters came out as noise, so formulas were read in context only (see 4). |
| S2 | Spanner: Google's Globally-Distributed Database (OSDI 2012) | Corbett, Dean, Epstein, Fikes and others (Google) | 2012 | https://static.googleusercontent.com/media/research.google.com/en//archive/spanner-osdi2012.pdf (the file linked from Google Research's page for the paper) | 1 | `partial read` | Abstract and introduction; all of section 3 "TrueTime"; in 4.1.2 the external-consistency invariant, the Start rule and the Commit Wait rule; the commit-wait sentence of 4.2.1; one sentence of 5.1 (commit wait about 5 ms); all of 5.3 "TrueTime"; the closing paragraph of section 7. Not read: sections 2, 4.1.3 onward except as stated, 4.2.2 to 4.2.4, 5.2, 5.4, 6. Figure 6 seen only as its caption. The symbol for the error bound did not extract; it is written "epsilon" below. |
| S3 | Logical Physical Clocks and Consistent Snapshots in Globally Distributed Databases (technical report 2014-04) | Kulkarni, Demirbas, Madeppa, Avva, Leone | 2014 | https://cse.buffalo.edu/tech-reports/2014-04.pdf (the second author's university) | 1 | `partial read` | Abstract; all of section 1 (the history of logical, vector, physical, TrueTime and hybrid clocks, and the contributions); 3.1 problem statement; 3.3 the algorithm (Figure 5 as text) and its explanation; Corollaries 1 to 4 as stated; section 4 on resilience; the opening results of section 5. Not read: proofs, section 6, related work. Figures not seen. |
| S4 | Distributed Systems lecture notes (University of Cambridge, Michaelmas 2021/22) | Martin Kleppmann | 2021 | https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf (the author's department at the time) | 2 | `partial read` | **Reused source, new passages.** Read in full this session: all of chapter 3 "Time, clocks, and ordering of events" (3.1, 3.2, 3.3; slides 42 to 64) and all of 4.1 "Logical time" (slides 65 to 72); the paragraph on execution pauses under slide 36; the text under slide 95 on last writer wins and vector clocks; the text around slides 156 to 158 on commit timestamps and TrueTime. Slides are in the PDF as text; pictures on them were not seen. |
| S5 | Dynamo: Amazon's Highly Available Key-value Store (SOSP '07) | DeCandia and others (Amazon) | 2007 | https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf | 1 | `partial read` | **Reused source** (`research/replication/written-sources.md`, S12 there). Re-opened this session for section 4.4 "Data Versioning" in full (vector clocks, the D1 to D5 example, clock truncation) and the "timestamp based reconciliation" paragraph of section 6. Two-column extraction interleaved a few lines. Figure 3 not seen. |
| S6 | Apache Cassandra documentation, "Dynamo" architecture page | Apache Cassandra project | "latest" docs, undated | https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html | 1 | `partial read` | **Reused source** (S13 in the replication notes). Re-read this session: the "Data Versioning" section (two paragraphs) and the sentence contrasting Cassandra with the Dynamo paper's vector clocks. |
| S7 | Riak KV documentation, "Causal Context" | Riak documentation authors (publisher as named on docs.riak.com; not checked) | "latest" docs, undated | https://docs.riak.com/riak/kv/latest/learn/concepts/causal-context/index.html | 1 | `partial read` | From the top through "Dotted Version Vectors", "DVVs Versus Vector Clocks" and the start of "Usage". The closing sections (sibling explosion details, further links) were not read. |
| S8 | `clock_getres(2)` / `clock_gettime(2)`, Linux man-pages | Linux man-pages project | page as served on the access date; it cites POSIX.1-2024 | https://man7.org/linux/man-pages/man2/clock_gettime.2.html | 1 | `partial read` | The description of every clock from `CLOCK_REALTIME` through `CLOCK_BOOTTIME`, and the lines on setting the clock. Not read: per-process CPU clocks, errors, the example program. |
| S9 | chrony Frequently Asked Questions | chrony project | undated; mentions features "since version 4.8" | https://chrony-project.org/faq.html | 1 | `partial read` | The paragraph on `maxdrift` (typical drift), and all of answer 7.2 "How accurate is my system clock?". The rest was only keyword-scanned. |
| S10 | NTP FAQ, section 5 "How does it work?" | Network Time Foundation (ntp.org) | page says "Last update: June 27, 2022" | https://www.ntp.org/ntpfaq/ntp-s-algo/ | 1 | `partial read` | The answer on how accurate a clock will be (section 5.1.3, first answer) in full; the paragraph on slewing, stepping and rejecting huge offsets; the list of system calls used to step or slew. Much of the FAQ text is old (it mentions a Pentium PC); see 4. |
| S11 | Google Public NTP: Leap Smear | Google | page says "Last updated 2023-10-23 UTC" | https://developers.google.com/time/smear | 1 | `full text read` | Whole page, including the worked example table. |
| S12 | CockroachDB documentation, "Transaction Layer" | Cockroach Labs | stable docs, version v26.4 in page links | https://www.cockroachlabs.com/docs/stable/architecture/transaction-layer (redirects to docs.cockroachlabs.com) | 1 | `partial read` | "Time and hybrid logical clocks", "Max clock offset enforcement", the list item on reads within the uncertainty window, and "How non-blocking transactions work". The rest of this long page was not read. |
| S13 | CockroachDB documentation, "Operational FAQs" | Cockroach Labs | stable docs, v26.4 | https://www.cockroachlabs.com/docs/stable/operational-faqs (redirects as above) | 1 | `partial read` | "What happens when node clocks are not properly synchronized?" with its Considerations and tutorial table, and "How can I tell how well node clocks are synchronized?". Nothing else. |
| S14 | Living Without Atomic Clocks: Where CockroachDB and Spanner Diverge | Spencer Kimball, Irfan Sharif (Cockroach Labs) | page says "Published on January 27, 2022" (an updated edition of an older post; the original date is not on the page) | https://www.cockroachlabs.com/blog/living-without-atomic-clocks/ | 1 | `full text read` | Whole article. One figure seen only as its caption. |
| S15 | Proposal: Monotonic Elapsed Time Measurements in Go (design document 12914) | Russ Cox (Go team) | "Last updated: January 26, 2017" | https://go.googlesource.com/proposal/+/master/design/12914-monotonic.md | 1 | `partial read` | Abstract and the Background sections "Clocks", "Computer clocks" and the start of "Go time". The proposal, rationale and compatibility sections were not read. |
| S16 | Precision Time Protocol at Meta | Oleg Obleukhov, Ahmad Byagowi (Meta) | 2022 (21 Nov; a section marked updated 2/2024) | https://engineering.fb.com/2022/11/21/production-engineering/precision-time-protocol-at-meta/ | 1 | `partial read` | The introduction and "The case for PTP" in full; the client section's example output of the uncertainty window; the monitoring paragraph comparing NTP, PTP and PPS. The architecture sections between were keyword-scanned only. Charts not seen. |
| S17 | Building a more accurate time service at Facebook scale | Oleg Obleukhov (Facebook) | 2020 (18 Mar) | https://engineering.fb.com/2020/03/18/production-engineering/ntp-service/ | 1 | `partial read` | The introduction, the leap second and architecture paragraphs, and the passages comparing `ntpd` with chrony (daemon estimates and the measurements with a pulse-per-second signal). Charts not seen; only the prose that states their result is cited. |
| S18 | Amazon EC2 User Guide, "Precision clock and time synchronization on your EC2 instance" | Amazon Web Services | undated | https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/set-time.html | 1 | `full text read` | Whole page (it is short). The sub-pages it links to were not opened. It states no accuracy figure. |
| S19 | It's About Time: Microsecond-Accurate Clocks on Amazon EC2 Instances | Josh Levinson, Julien Ridoux (AWS; posted by Chris Munns) | 2023 (16 Nov) | https://aws.amazon.com/blogs/compute/its-about-time-microsecond-accurate-clocks-on-amazon-ec2-instances/ | 1 | `partial read` | The opening three paragraphs and the "ClockBound" section. The set-up instructions between were keyword-scanned only. |
| S20 | ClockBound, repository front page (README) | Amazon Web Services | as served on the access date | https://github.com/aws/clock-bound | 1 | `partial read` | The overview, "Reasons to use ClockBound" and "The Clock Error Bound" with its formula. Build and usage sections not read. The figure not seen. |
| S21 | Jepsen analysis: CockroachDB beta-20160829 | Kyle Kingsbury (Jepsen) | 2017 (16 Feb; testing done October 2016) | https://jepsen.io/analyses/cockroachdb-beta-20160829 | 1 | `partial read` | The opening, the background comparison with Spanner, the summary of the register test, and the Discussion's first four paragraphs. The individual anomalies found were not read and are not cited. |
| S22 | Jepsen analysis: Scylla 4.2-rc3 | Kyle Kingsbury (Jepsen) | 2020 (23 Dec) | https://jepsen.io/analyses/scylla-4.2-rc3 | 1 | `partial read` | The background paragraphs on last-write-wins, section 3.1 "Destructive INSERTs" through its first two "surprising" reasons, and the Discussion paragraph on last-write-wins behaviours. The lightweight-transaction findings were not read. |
| S23 | Spanner documentation, "Spanner: TrueTime and external consistency" | Google Cloud | page says "Last updated 2026-12-17 UTC" | https://cloud.google.com/spanner/docs/true-time-external-consistency (redirects to docs.cloud.google.com) | 1 | `partial read` | The paragraphs on proper timestamping, TrueTime and commit wait, and the opening of "External consistency". The rest not read. |
| X1 | There is No Now (ACM Queue 13(3)) | Justin Sheehy | 2015 | https://queue.acm.org/detail.cfm?id=2745385 | 1 | `could not access` | The site's robots file request returned 403. Not fetched. No author-hosted copy was looked for beyond one search that showed none. Supports no claim. |
| X2 | Linux kernel fix for the 2012 leap second timer bug | kernel developers | 2012 | git.kernel.org | 1 | `could not access` | The host's robots file refuses AI clients by name. Not fetched. |
| X3 | "The trouble with timestamps" | Kyle Kingsbury | 2013 | aphyr.com | 2 | `could not access` | Refused AI clients when checked for an earlier page; not retried. A search digest summarised it; that summary is not used. |
| X4 | chrony, "Comparison of NTP implementations" | chrony project | undated | https://chrony-project.org/comparison.html | 1 | `partial read` (one paragraph) | Only the paragraph saying its accuracy table comes from a simulated Linux environment, 100 simulations, values in microseconds. The table did not extract reliably. **No number is taken from it.** |
| B1 | Designing Data-Intensive Applications, chapter on the trouble with distributed systems (unreliable clocks) | Martin Kleppmann (1st ed. 2017; 2nd ed. 2026 with Chris Riccomini) | 2017 / 2026 | https://dataintensive.net/ | 2 | `model memory` | Not opened. Paid. Supports no claim. |
| B2 | Patterns of Distributed Systems (Lamport Clock, Hybrid Clock, Clock-Bound Wait, Version Vector patterns) | Unmesh Joshi | 2023 | https://martinfowler.com/books/patterns-distributed.html | 2 | `model memory` | Not opened this session. The library survey says the pattern summaries are free on that site; a lead for a reading pick, to be opened before it is recommended. Supports no claim. |

---

## 2. Findings

### 2.1 What it is and why (for "The short version" and "In plain words")

- **Time is derived from order, and across machines order is only partial.** Lamport opens by
  saying the idea of time comes from the more basic idea of the order in which events happen, and
  that in a distributed system it is sometimes impossible to say which of two events came first.
  (S1) `[verified: read in source]`
  **Quote for checking:** "In a distributed system, it is sometimes impossible to say that one of
  two events occurred first."
- **Each machine has its own clock, and no clock is the reference.** Cockroach Labs put it for
  practitioners: each node keeps its own view of time from its own clock device, which is rarely
  in step with the others. (S14) `[verified: read in source]`
  **Quote for checking:** "there’s no “absolute” time to refer to".
- **A system must be specified in terms of events it can observe.** Lamport: a specification in
  terms of physical time needs real clocks in the system, and real clocks are not perfectly
  accurate; so he defines "happened before" without physical clocks. (S1)
  `[verified: read in source]`
- **What programs use time for.** Kleppmann's list: schedulers, timeouts, failure detectors, retry
  timers; performance measurement; recording when something happened; data valid for a limited
  time, such as cache entries; and deciding the order of events across nodes. The page's subject is
  the last one, and the hazard is using the tool for the first four to do it. (S4)
  `[verified: read in source]`
- **Two families of clock.** Physical clocks count seconds; logical clocks count events. (S4)
  `[verified: read in source]`

### 2.2 The two clocks on one machine (for "How it works", part 1)

- **Time-of-day clock.** On Linux this is `CLOCK_REALTIME`: settable, system-wide, counts seconds
  since 1970-01-01 00:00:00 UTC but ignores leap seconds. It is affected by discontinuous jumps
  (an administrator setting the clock) and by the frequency adjustments a time daemon makes. (S8)
  `[verified: read in source]`
  **Quote for checking:** "This clock is affected by discontinuous jumps in the system time".
- **Monotonic clock.** `CLOCK_MONOTONIC`: cannot be set, counts from "some unspecified point in
  the past" (on Linux, since boot), is not affected by jumps in system time but is affected by
  frequency adjustments, and does not count time while the system is suspended. Consecutive
  readings never go backwards, though two may be equal. (S8) `[verified: read in source]`
  **Quote for checking:** "guarantee that the time returned by consecutive calls will not go
  backwards".
- **Variants worth one clause.** `CLOCK_MONOTONIC_RAW` is not subject to frequency adjustment;
  `CLOCK_BOOTTIME` is like the monotonic clock but includes suspended time; `CLOCK_TAI` counts leap
  seconds and so has no leap adjustment, but needs help from the time daemon. (S8)
  `[verified: read in source]`
- **Which to use for what.** Kleppmann: a time-of-day clock may jump forwards or backwards when
  the time daemon steps it, so a difference of two readings can be far too large or negative; it
  is not suitable for measuring elapsed time. A monotonic clock always moves forward and only its
  rate is adjusted, so it is the one for elapsed time, timeouts and durations. Its value means
  nothing by itself and cannot be compared across machines. (S4) `[verified: read in source]`
  **Quote for checking:** "It does not make sense to compare monotonic clock timestamps across
  different nodes."
- **The same split in languages.** Java: `System.currentTimeMillis()` is time-of-day,
  `System.nanoTime()` is monotonic (S4). The Go design document states the rule in one line and
  says C, Java and Python (since 3.3, `time.monotonic`) expose both. (S15)
  `[verified: read in source]`
  **Quote for checking:** "The wall clock is for telling time; the monotonic clock is for
  measuring time."
- **Why a clock gets reset at all.** Russ Cox's account: resetting makes a clock better for
  telling the time and useless, at that moment, for measuring it. Small regular rate adjustments
  avoid visible resets, but two things defeat that: a clock that is very wrong at start-up (the
  only fix is a reset), and leap seconds, which most systems handle by resetting the clock to
  repeat a second. (S15) `[verified: read in source]`
- **Go did not use the monotonic clock in `time.Now` in January 2017.** The design document says
  the functions then read only the wall clock, and proposes adding a monotonic reading. (S15)
  `[verified: read in source]` That a later Go release shipped the change, and which release, was
  not read. `[unverified: memory]` (Go 1.9, from memory.) Meta's 2022 post says Go "relies on a
  monotonic clock" and is less exposed in most cases (I3). `[verified: read in source]`

### 2.3 Why clocks on different machines differ (for "How it works", part 2, and "Rough numbers")

- **Quartz drifts.** Computers count the cycles of a quartz crystal. Manufacturing differences
  make some run fast and some slow, and the frequency changes with temperature. The rate of error
  is drift, measured in parts per million. (S4) `[verified: read in source]`
  **Quote for checking:** "1 ppm = 1 microsecond/second = 86 ms/day = 32 s/year".
- **How much.** Kleppmann's slide: most computer clocks are correct to within about 50 ppm. (S4)
  chrony's FAQ: a typical computer clock drifts by less than 100 ppm, "but much larger drifts are
  possible (e.g. in some virtual machines)", and frequency can change with crystal ageing,
  recalibration between reboots, or a migrated virtual machine. (S9) Spanner assumes a worst case
  of 200 microseconds per second (200 ppm) between synchronisations. (S2) The NTP FAQ quotes one
  observer's oscillator at about 2 ppm per degree Celsius. (S10) All `[verified: read in source]`
- **NTP in one paragraph.** A machine asks a server with a better time source. Servers form
  layers: stratum 0 is an atomic clock or satellite receiver, stratum 1 is synchronised directly
  to one, stratum 2 to stratum 1, and so on. The client takes several samples from several servers
  and filters outliers. (S4) `[verified: read in source]`
- **How the offset is estimated, and where the error hides.** Four timestamps: client send (t1),
  server receive (t2), server send (t3), client receive (t4). Round-trip network delay is
  (t4 − t1) − (t3 − t2); the client assumes half of it each way. The estimate is only right if the
  delay is the same in both directions, and the network gives no way to tell. (S4) chrony's FAQ
  says the same from the operator's side: a clock whose measured offset is stable to nanoseconds
  can still be off by milliseconds because of asymmetric routing or queueing; the worst case from
  asymmetry is half the round-trip delay. (S9) `[verified: read in source]`
  **Quote for checking:** "it could be off by milliseconds due to asymmetric network delay".
- **A machine can state its own worst-case error.** NTP carries "root delay" (round trips summed
  along the path to the primary source) and "root dispersion" (error from clock instability). The
  estimated maximum error, "root distance", is root dispersion plus half the root delay. (S9)
  AWS's ClockBound uses the same ingredients: clock error bound = |local offset| + root dispersion
  + root delay / 2. (S20) `[verified: read in source]`
- **Slew, step, panic.** Small offsets are corrected by running the clock slightly fast or slow
  (slewing); larger ones by setting the clock (stepping), which is the moment a time-of-day clock
  jumps; huge ones are refused. Kleppmann's slide gives thresholds for the reference `ntpd`: slew
  below 125 ms at up to 500 ppm, step from 125 ms to 1,000 s, and above 1,000 s do nothing and
  leave it to an operator. (S4) The NTP FAQ gives the step threshold as 128 ms and says standard
  Linux slews at 0.5 ms per second. (S10) See 4 for the 125/128 difference.
  `[verified: read in source]`
- **Running NTP does not mean the clock is right.** A client that has refused a huge offset stays
  wrong until someone notices. (S4) `[verified: read in source]`
  **Quote for checking:** "Systems that rely on clock sync need to monitor clock skew!"
- **Leap seconds.** UTC is atomic time with corrections for the Earth's rotation. At the end of
  30 June or 31 December a second may be inserted (23:59:60) or, in principle, removed; this is
  announced months ahead. A UTC day can therefore be 86,399, 86,400 or 86,401 seconds. Unix time
  and POSIX ignore leap seconds. (S4) `[verified: read in source]` Most computers cannot represent
  23:59:60, so they reset the clock and repeat 23:59:59; a reading taken 10 ms after another can
  be 990 ms earlier. (S15) `[verified: read in source]`
- **Smearing.** Instead of a step, run all clocks slightly slow for hours so the extra second is
  absorbed. Google has done this since 2008 and proposes a standard: a 24-hour linear smear from
  noon to noon UTC, a frequency change of about 11.6 ppm, at most about half a second from UTC at
  the moment of the leap. Amazon uses the same smear. (S11) `[verified: read in source]`
  **Quote for checking:** "The change for the smear is about 11.6 ppm."
- **Smears differ, and mixing them is an error source.** Meta smears over 17 hours starting at
  the leap, with a different curve (I3). CockroachDB's documentation requires all nodes to use
  sources that smear the same way, and says the Google and Amazon services are compatible with
  each other but not with the default NTP pool, which does not smear. (S13) AWS adds that its PTP
  hardware clock does not smear, and advises against mixing smeared and unsmeared sources during a
  leap second. (S18) `[verified: read in source]`
- **Leap seconds are being retired.** The Linux man page says they "are planned to be
  discontinued" and that TAI will likely stay exactly 37 seconds ahead of the realtime clock for
  many years. (S8) AWS says the 27th General Conference on Weights and Measures decided to abandon
  leap seconds "by or before 2035". (S18) `[verified: read in source]` The resolution itself was
  not opened.
- **Pauses.** A process can stop for a while without knowing it: operating system scheduling,
  stop-the-world garbage collection, page faults. To the paused node time stands still while
  everyone else carries on. (S4) `[verified: read in source]` Kleppmann adds that such pauses on
  large heaps "can be as long as several minutes", citing a third party; that figure is
  second-hand here. For virtual machines: the monotonic clock does not count suspended time (S8);
  CockroachDB's documentation describes a live migration (vMotion) that suspends a virtual
  machine, moves it and resumes it, leaving the database "out of sync for a short period before it
  jumps to the correct time", during which a client could read stale data and write data derived
  from it (S13); Jepsen lists "VM, IO, or GC pauses" among the causes of clock error on commodity
  and cloud machines (S21). `[verified: read in source]`
  **Quote for checking:** "This can happen when using vMotion, which can suspend a VM running
  CockroachDB".
- **The check that reads a clock and then acts is unsafe across a pause.** A node can read the
  time, be paused, and act on a reading that is now stale. This is the lease and fencing argument
  already on the `replication` page (its S23); it was not re-read. `[verified earlier:
  replication]`

### 2.4 Why "the latest timestamp wins" loses data (for "How it works", part 3, and "How it fails")

- **The rule.** Cassandra stamps every mutation with a timestamp from the client's clock or, if
  the client sends none, the coordinator node's clock, and resolves by last write wins. (S6)
  `[verified: read in source]`
  **Quote for checking:** "Cassandra’s correctness does depend on these clocks".
- **Timestamps can contradict cause and effect even when clocks are synchronised.** Kleppmann's
  example: A sends a message stamped from A's clock; B replies, stamped from B's clock; A's clock
  is slightly ahead, so the reply carries an earlier timestamp than the message it answers. (S4)
  `[verified: read in source]`
  **Quote for checking:** "Problem: even with synced clocks, t2 < t1 is possible."
- **Last writer wins discards.** With any total order on timestamps, the update with the greatest
  timestamp takes effect and concurrent updates to the same key with lower timestamps are thrown
  away. Kleppmann marks it on the slide. (S4) `[verified: read in source]`
  **Quote for checking:** "Keep v2 and discard v1 if t2 > t1 . Note: data loss!"
- **Two separate losses, worth keeping apart on the page.** (a) Two truly concurrent writes: one
  is dropped whatever the clocks say; that is what the rule means. (b) A later write that happens
  to get a lower timestamp, because its writer's clock is behind: the newer value is dropped and
  the older one kept, and no error is raised. (a) is from S4; (b) follows from S4's example and is
  shown by test in S22. `[derived]` for the framing.
- **Measured in a test.** Jepsen, testing Scylla (a Cassandra-compatible database) with injected
  clock skew, saw acknowledged inserts lost; more skew lost more, and a skew of one second was
  enough. An insert given a higher timestamp than a later update silently cancels the update,
  whatever the real-time order, and a stronger consistency level does not prevent it. (S22)
  `[verified: read in source]`
  **Quote for checking:** "even skews as small as one second resulted in lost updates".
  **Quote for checking:** "choosing consistency level QUORUM or ALL does nothing to prevent it".
  Conditions: a deliberately hostile test in 2020, synthetic skew, one workload. It shows the loss
  is possible, not how often it happens in production.
- **Dynamo offers the same rule as an option and names where it fits.** "Timestamp based
  reconciliation": the object with the largest physical timestamp is chosen; the service holding
  customers' session information is given as a good fit. (S5) `[verified: read in source]`
- **Riak's documentation recommends against it.** With `allow_mult` false, Riak resolves by
  timestamp; the documentation recommends setting it to true so that concurrent writes are kept as
  siblings. (S7) `[verified: read in source]`
- **A database with clock-based ordering states its limit.** CockroachDB: if a node's clock is
  out of step by more than the configured bound, "single-key linearizability between causally
  dependent transactions" can be violated. (S12, S13) Its blog walks an example: one node's clock
  lags by 100 ms; a transaction that starts after another has committed, on the lagging node,
  receives an earlier timestamp and appears to have happened first. They call it "causal reverse".
  (S14) `[verified: read in source]`

### 2.5 Ordering without clocks: happened-before and logical clocks (for "How it works", part 4)

- **Happened-before, three rules.** (1) Two events in the same process: the earlier happened
  before the later. (2) Sending a message happened before receiving it. (3) It is transitive. Two
  distinct events where neither happened before the other are concurrent. (S1, restated in S4)
  `[verified: read in source]`
  **Quote for checking:** "Two events are concurrent if neither can causally affect the other."
- **"Concurrent" does not mean "at the same time".** It means no chain of messages leads from one
  to the other, so neither could have influenced the other. (S4) Lamport: a → b means a could
  causally affect b; and he considers only messages actually sent. (S1)
  `[verified: read in source]`
- **A logical clock is a counter.** Lamport: a clock is "just a way of assigning a number to an
  event"; it can be a counter with no timing mechanism. The condition it must meet: if a happened
  before b, then C(a) < C(b). (S1) `[verified: read in source]`
- **The two rules of the algorithm.** Each process increments its counter between successive
  events. Every message carries the sender's counter; on receipt the receiver sets its counter
  above both its own value and the one in the message. (S1) Kleppmann's version: on receipt,
  t := max(t, t′) + 1. (S4) `[verified: read in source]`
- **What it tells you and what it does not.** If a happened before b then L(a) < L(b). The
  converse is false: from L(a) < L(b) you learn only that b did not happen before a; a may have
  happened before b, or they may be concurrent. Two different events can have the same number.
  (S4) Lamport gives the reason the converse cannot hold. (S1) `[verified: read in source]`
  **Quote for checking:** "However, L(a) < L(b) does not imply a → b".
- **A total order by breaking ties.** Order by counter, then by a fixed order on process names.
  Every pair of events is now ordered, and the order never contradicts happened-before; but
  concurrent events are placed arbitrarily, and different valid clocks give different total
  orders. Only the partial order is determined by the events themselves. (S1, S4)
  `[verified: read in source]`
  **Quote for checking:** "It is only the partial ordering which is uniquely determined by the
  system of events."
- **Why Lamport wanted the total order.** So that every process applies the same commands in the
  same order: the state machine idea. His version needs every process to take part, so one failed
  process halts it; he says failure is outside the paper. (S1) `[verified: read in source]` This
  is the bridge to the next step (consensus): one sentence on the page, no more.
- **Lamport's own limit: the system cannot see order made outside it.** A person issues request A,
  then telephones a friend who issues request B elsewhere; B may get the lower number, because the
  phone call is not a message in the system. Two cures: carry the timestamp across by hand, or use
  physical clocks that are synchronised tightly enough. (S1) `[verified: read in source]`
  **Quote for checking:** "that precedence information is based on messages external to the
  system" (the scan prints the word as "informatiori").
  Kleppmann makes the same point for transactions: logical timestamps cannot give an order that
  respects real time when the link between two transactions runs through a user. (S4)
  `[verified: read in source]` This is the reason TrueTime exists (2.8).
- **A logical clock says nothing about wall time.** You cannot ask it "what was the state at
  09:00?". The hybrid clock paper lists this as its first objection to logical clocks. (S3)
  `[verified: read in source]`

### 2.6 Detecting concurrency: vector clocks and version vectors (for "How it works", part 5)

- **A vector clock is one counter per node.** Each node increments its own entry on every event,
  attaches the whole vector to each message, and on receipt takes the element-wise maximum and
  then increments its own entry. (S4) `[verified: read in source]`
- **Comparison.** One vector is less than or equal to another if every entry is; strictly less if
  also not equal; if each is greater somewhere, they are incomparable. This order matches
  happened-before exactly: V(a) < V(b) if and only if a happened before b, and incomparable if and
  only if concurrent. (S4) `[verified: read in source]`
  **Quote for checking:** "the vector clock algorithm provides us with a mechanism for computing
  the happens-before relation in practice".
- **In a database: one clock per stored version.** Dynamo attaches a list of (node, counter) pairs
  to every version of every object. If every counter in one version's clock is less than or equal
  to the other's, the first is an ancestor and can be forgotten; otherwise the versions conflict
  and both are kept and returned to the client to reconcile. A client must pass back the context
  from its earlier read when it writes. (S5) `[verified: read in source]`
  **Quote for checking:** "A vector clock is effectively a list of (node, counter) pairs."
- **Dynamo's worked example, usable as the page's small picture** (in our own drawing): versions
  D1 [(Sx,1)], D2 [(Sx,2)], then D3 [(Sx,2),(Sy,1)] and D4 [(Sx,2),(Sz,1)] written through
  different servers from D2; neither descends from the other, so both are returned; the reconciled
  D5 written through Sx is [(Sx,3),(Sy,1),(Sz,1)]. (S5) `[verified: read in source]`
- **The cost: size.** Kleppmann: every client or node needs an entry, and with many clients the
  vector can take more space than the data. (S4) The hybrid clock paper calls the space cost, on
  the order of the number of nodes, prohibitive. (S3) Dynamo truncates: when the list reaches a
  threshold ("say 10") the oldest pair is dropped, which can make ancestry undecidable; the paper
  says this had not surfaced in production. (S5) `[verified: read in source]`
- **Version vectors in Riak.** Riak attaches "causal context" to every object: vector clocks
  originally, dotted version vectors (recommended from version 2.0). The difference: a plain
  vector clock detects that updates were concurrent but cannot tie each stored value to the update
  that made it, so siblings can be duplicated and multiply ("sibling explosion"); a dotted version
  vector marks each value with the single event that created it, so duplicates are removed and the
  number of siblings stays proportional to the number of concurrent updates. The client flow is
  unchanged: read, keep the opaque context, send it back with the write. (S7)
  `[verified: read in source]`
  **Quote for checking:** "vector clocks have no sense of chronological time".
- **Detecting a conflict is not resolving it.** The vector tells you two changes were concurrent;
  what to do then (keep both, merge, pick one) is the application's or a merge rule's job. (S5,
  S7, S4) `[verified: read in source]` Merging rules belong to a later page; one sentence.
- **Naming.** The sources use "vector clock" both for clocks on events (S4) and for versions of
  stored objects (S5, S7). The distinction usually drawn, that a version vector counts updates per
  replica to one item while a vector clock counts all events at a process, was not read in any
  source this session. `[unverified: memory]` The page should define the term it uses and not
  claim a formal distinction on these sources.

### 2.7 Hybrid logical clocks, in outline (for "How it works", part 6, or "Going deeper")

- **The aim.** One timestamp that respects happened-before like a logical clock, stays close to
  physical time, and is no bigger than a physical timestamp. (S3) `[verified: read in source]`
  **Quote for checking:** "HLC captures the causality relationship like logical clocks".
- **The shape.** Two parts: `l`, the largest physical time this node has seen (its own clock or
  one carried on a message), and `c`, a counter used only to order events that share the same `l`.
  On a local or send event: `l` becomes the maximum of the old `l` and the physical clock; if `l`
  did not move, `c` goes up by one, otherwise `c` resets to zero. On receive: the same, with the
  message's `l` included in the maximum. Timestamps compare by `l`, then `c`. (S3)
  `[verified: read in source]`
- **Bounds the paper proves.** `l` is never behind the node's physical clock and is ahead of it by
  no more than the clock synchronisation error; `c` is bounded (and in the authors' runs was 4 or
  less for more than 99% of events). It fits the 64-bit NTP timestamp format. (S3)
  `[verified: read in source]` for the statements; the proofs were not read.
- **What it does not do.** Like a Lamport clock it does not detect concurrency: the paper's own
  table says equal logical timestamps imply concurrency but an ordering of timestamps does not
  imply happened-before. (S3) `[verified: read in source]` for logical clocks; that the same
  holds for the hybrid clock is `[derived]` from its being a scalar order.
- **In use.** CockroachDB: every transaction timestamp is a hybrid logical clock value, with a
  physical part close to wall time and a logical part to separate events with the same physical
  part; nodes attach it to requests and update their clock from what they receive. (S12)
  `[verified: read in source]`
  **Quote for checking:** "HLC time is always greater than or equal to the wall time".
- **It still needs clocks to be roughly right.** CockroachDB sets a maximum clock offset: default
  500 ms, 250 ms recommended for new multi-region clusters. A node that finds its clock out of
  step with at least half the other nodes by 80% of that maximum shuts itself down. (S12, S13)
  `[verified: read in source]`
  **Quote for checking:** "This offset defaults to 500ms but can be changed via the --max-offset
  flag".
- **How the bound is used.** A transaction takes a provisional timestamp and treats the interval
  from it to it plus the maximum offset as uncertain. If a read meets a value stamped inside that
  interval, the database cannot tell whether it was committed before the transaction began, so it
  restarts the read at a later timestamp. (S14) `[verified: read in source]`
  **Quote for checking:** "While Spanner always waits after writes, CockroachDB sometimes retries
  reads."
- **A runaway clock can drag others forward.** The paper has a rule to ignore messages whose
  timestamp is too far ahead of the local physical clock (S3). The abstract of T2 (a talk, not
  read) names the same hazard. `[verified: read in source]` for S3.

### 2.8 The other route: bound the error and wait it out (TrueTime, in outline)

- **The interface.** `TT.now()` returns an interval [earliest, latest] guaranteed to contain the
  absolute time at which it was called; `TT.after(t)` and `TT.before(t)` say whether t has
  definitely passed or definitely not arrived. Half the interval's width is the error bound,
  epsilon. (S2) `[verified: read in source]`
  **Quote for checking:** "an interval with bounded time uncertainty (unlike standard time
  interfaces that give clients no notion of uncertainty)".
- **How the bound is kept small.** Time master machines in each data centre, most with GPS
  receivers and some with atomic clocks (two kinds because they fail differently); a daemon on
  every machine polls several masters, rejects liars, and between polls widens its own uncertainty
  by an assumed worst-case drift. Machines whose clocks drift more than the bound are removed.
  (S2) `[verified: read in source]`
- **Stated figures.** Epsilon is a sawtooth "varying from about 1 to 7 ms over each poll
  interval", so about 4 ms on average; the poll interval is 30 seconds and the applied drift rate
  200 microseconds per second, which accounts for 0 to 6 ms; the remaining 1 ms is communication
  delay to the masters. The introduction says uncertainty is "generally less than 10ms". (S2)
  `[verified: read in source]`
  **Quote for checking:** "varying from about 1 to 7 ms over each poll interval".
- **Commit wait.** The coordinator picks a commit timestamp no less than `TT.now().latest`, then
  waits until `TT.after(timestamp)` is true before letting anyone see the data. This makes the
  timestamp earlier than the real commit time on every machine, so a transaction that starts
  after another has committed always gets a larger timestamp. The expected wait is at least twice
  the average epsilon, and usually overlaps with replication. In a one-replica benchmark the wait
  was about 5 ms. (S2) `[verified: read in source]`
  **Quote for checking:** "the expected wait is at least 2 *" (the symbol for average epsilon
  follows and did not extract).
- **The trade stated by its authors.** (S2) `[verified: read in source]`
  **Quote for checking:** "If the uncertainty is large, Spanner slows down to wait out that
  uncertainty."
- **Is the bound trustworthy?** The paper's answer: the serious failure would be a local clock
  drifting faster than 200 microseconds per second; their machine statistics show bad CPUs are six
  times more likely than bad clocks. (S2) `[verified: read in source]`
- **Tail.** Epsilon measured just after polling is mostly from network delay to the masters;
  spikes came from network congestion and from two time masters being shut down for maintenance
  (about an hour, 13 April of the measurement year). (S2) `[verified: read in source]` The
  percentile values are in a chart not seen and are not cited.
- **Today's wording.** Google Cloud's documentation says commit wait "typically takes a few
  milliseconds" and usually overlaps replication. (S23, page updated 2026-12-17)
  `[verified: read in source]` It gives no epsilon value.
- **You can wait without atomic clocks, at a price.** Cockroach Labs: nothing about waiting out
  the uncertainty needs atomic clocks; any system could wait out its maximum offset, but waiting
  an NTP-sized offset on every write is impractical. (S14) `[verified: read in source]`
  CockroachDB does use a commit wait for its "non-blocking" (global) transactions. (S12)
  `[verified: read in source]`
- **The idea spreading.** Meta exposes a "Window of Uncertainty" from PTP-synchronised clocks and
  uses it the same way (a read blocks until its timestamp plus the window). (S16) AWS publishes
  ClockBound, which returns an earliest and latest time for every reading. (S19, S20)
  `[verified: read in source]`
  **Quote for checking:** "However accurate, a clock is never perfect."

### 2.9 What it costs (for "What it costs")

Each answer to "what orders the events" has a price. All `[verified: read in source]` unless
tagged.

| Scheme | What you give up | Source |
|---|---|---|
| Time-of-day timestamp | Correct order whenever clocks disagree by more than the gap between events; silent loss under last write wins | S4, S6, S22 |
| Lamport clock | Any relation to wall time; cannot tell concurrent from ordered; blind to order made outside the system; the counter must ride on every message | S1, S3, S4 |
| Vector clock or version vector | Space that grows with the number of writers; siblings the application must merge; truncation can lose ancestry | S4, S5, S7 |
| Hybrid logical clock | Still needs a bound on clock offset; nodes outside it must be removed; reads inside the uncertainty interval restart | S3, S12, S13, S14 |
| Bounded clock and commit wait | Special time infrastructure, and a wait of about twice the error bound on every commit | S2, S14 |
| A single sequencer or consensus | Out of scope here (next step). One sentence: an order agreed by messages, not by clocks. Kleppmann notes a single timestamp server is a single point of failure and slow across continents. | S4 |

### 2.10 How it fails (for "How it fails")

| Failure | How it shows itself | Source |
|---|---|---|
| Elapsed time measured with the time-of-day clock | A negative or huge duration when the clock is stepped or a leap second repeats; crashes in code that assumed non-negative | S4, S15, I1 |
| Last write wins with skewed clocks | A newer value silently replaced by an older one; no error anywhere | S4, S6, S22 |
| Asymmetric network path | Daemon reports a tiny offset while the true error is milliseconds | S4, S9 |
| Time daemon stuck after refusing a huge offset | Clock stays wrong; nothing fails until something compares times | S4 |
| Leap second handled as a step | A repeated second; time goes backwards by up to a second | S15, I1, I2 |
| Mixed smears | Two machines up to about half a second apart for hours around a leap | S11, S13, S18 |
| Virtual machine paused or migrated | Clock stale on resume, then jumps; stale reads possible in a database that trusts it | S13, S8 |
| Clock offset beyond a database's configured bound | Stale reads or reversed order; the node shuts itself down, with a window of a few seconds before it does | S13, S21 |
| Vector clock grows or siblings multiply | Large metadata, slow reads | S4, S7 |

Defences named in the sources: use the monotonic clock for durations (S4, S15); check for a
negative difference when you cannot (I1); monitor offset and alert (S4, S13); one smearing policy
everywhere (S13); treat a timestamp as an interval and compare intervals (S2, S20).

### 2.11 Going deeper (the open arguments)

- **Is last write wins ever acceptable?** Dynamo offers it for session data (S5). Cassandra uses
  it for everything and resolves per column, which removes some conflicts (S6). Riak recommends
  against it (S7). Kleppmann sets students an exercise to critique a vendor's defence of physical
  timestamps over vector clocks (S4, exercise 17). The page can report the positions; the choice
  is the later `ordering` page's.
- **Serializable but not externally consistent.** CockroachDB accepts that two transactions on
  disjoint keys can be ordered against real time ("causal reverse") and argues it rarely matters;
  Jepsen describes this as weaker than Spanner and says strict ordering would mean blocking for
  the full offset more often, with clocks "an order of magnitude less precise than Spanner's".
  (S14, S21) `[verified: read in source]`
- **A self-shutdown is not instant.** Jepsen: there is always a window of a few seconds in which
  anomalies can occur before a node notices its clock and stops. (S21)
  `[verified: read in source]`
- **Tighter clocks make the wait cheap.** Spanner's closing remark is that as clock bounds
  tighten, stronger guarantees cost less. (S2) Meta reports its PTP clocks give a window measured
  in hundreds of nanoseconds, and AWS offers "low double-digit microsecond" accuracy (see 3).
  `[verified: read in source]`
  **Quote for checking:** "we should no longer depend on loosely synchronized clocks and weak time
  APIs in designing distributed algorithms".
- **Lamport noticed the relativity parallel.** Whether two separated events are ordered depends on
  whether a signal could pass between them; he says the definition will look natural to anyone who
  knows special relativity. (S1, S4) `[verified: read in source]` Colour, not load-bearing.

---

## 3. Numbers

Every figure below was read in the source text unless marked. Conditions are part of the number.

| # | Figure | What it measures, when, conditions | Source |
|---|--------|-------------------------------------|--------|
| N1 | 1 ppm = 1 microsecond per second = 86 ms per day = 32 s per year | Unit conversion on a lecture slide, 2021 | S4 |
| N2 | "Most computer clocks correct within ≈ 50 ppm" | Lecture slide, 2021; no measurement cited | S4 |
| N3 | A typical computer clock drifts by less than 100 ppm; much larger possible, for example in some virtual machines | chrony FAQ, undated (current site); a rule of thumb, not a measurement | S9 |
| N4 | 200 microseconds per second (200 ppm) | Spanner's assumed worst-case drift between polls, 2012; chosen to be safe, not observed | S2 |
| N5 | About 2 ppm per degree Celsius | One observer's FreeBSD machine, quoted in the NTP FAQ; old, undated | S10 |
| N6 | NTP "reduces clock skew to a few milliseconds in good network conditions, but can be much worse" | Lecture slide, 2021 | S4 |
| N7 | Typical accuracy on the Internet "from about 5ms to 100ms"; within one millisecond on one quiet subnet | NTP FAQ; page updated 2022 but the text is much older | S10 |
| N8 | "tens of milliseconds over the public Internet", one millisecond on a local network in ideal conditions, errors of "100 ms or more" from asymmetric routes and congestion | Hybrid logical clocks paper, 2014, stated as background without its own measurement | S3 |
| N9 | Accuracy "generally within 10 ms with ntpd"; a 10-minute measurement gave about 3.5 ms offset, at times 10 ms; after moving to chrony, estimated error in the hundreds of microseconds | Facebook's own fleet and timing lab, published March 2020 | S17 |
| N10 | The work improved accuracy "from 10 milliseconds to 100 microseconds" | Same post's summary of N9 | S17 |
| N11 | Over 24 hours PTP and PPS varied by roughly less than 100 nanoseconds "when NTP stays within 8 microseconds" | Meta's monitoring of one time appliance (a dedicated time server, not a fleet machine), published November 2022 | S16 |
| N12 | Example uncertainty window of 694 nanoseconds | One sample reading from Meta's PTP client, June 2022 | S16 |
| N13 | Roughly 100 times difference | Meta's experiment comparing commit-wait reads on PTP-backed and NTP-backed clusters, 2022; the chart was not seen, only the sentence | S16 |
| N14 | Amazon Time Sync: customers had "one millisecond clock accuracy"; the improved service is "designed to deliver clock accuracy in the low double-digit microsecond range" on supported instances | AWS announcement, 16 November 2023; a design target, on supported instance types | S19 |
| N15 | Slew below 125 ms at up to 500 ppm (in step within about 5 minutes); step from 125 ms to 1,000 s; above 1,000 s do nothing | Lecture slide describing the reference NTP daemon, 2021 | S4 |
| N16 | Step if off by more than 128 ms; standard Linux slews at 0.5 ms per second | NTP FAQ | S10 |
| N17 | Leap smear: 24 hours, about 11.6 ppm, each smeared second about 11.6 microseconds long; just under 0.5 s from UTC at the leap | Google's proposed standard smear, page updated October 2023 | S11 |
| N18 | Google's earlier smears ran 20 hours (2008 cosine; 2012, 2015, 2016 linear) | Same page | S11 |
| N19 | Meta smears over 17 hours | Meta, July 2022 | I3 |
| N20 | TAI is 37 seconds ahead of the realtime clock; 27 leap seconds so far | Linux man page (current); Meta 2022. Both hold since the last leap second at the end of 2016 | S8, I3 |
| N21 | Leap seconds to be abandoned "by or before 2035" | AWS documentation reporting the 27th General Conference on Weights and Measures | S18 |
| N22 | TrueTime epsilon about 1 to 7 ms over each 30-second poll interval, about 4 ms on average; "generally less than 10ms" | Google production, as published in 2012 | S2 |
| N23 | Commit wait at least twice the average epsilon; about 5 ms in a one-replica benchmark | Spanner, 2012 | S2 |
| N24 | Commit wait "typically takes a few milliseconds" | Google Cloud documentation, updated December 2026; no epsilon given | S23 |
| N25 | Bad CPUs six times more likely than bad clocks | Google machine statistics, 2012 | S2 |
| N26 | CockroachDB maximum clock offset: default 500 ms; 250 ms recommended for new multi-region clusters; a node shuts down at 80% of the maximum against at least half the other nodes | Documentation v26.4, read December 2026 | S12, S13 |
| N27 | The same setting defaulted to 250 ms | Jepsen, tested October 2016, published February 2017 | S21 |
| N28 | "using NTP for clock synchronization is likely to give somewhere between 100ms and 250ms" | Cockroach Labs blog (page dated January 2022); a conservative planning figure for an upper bound, not a measurement of typical error | S14 |
| N29 | Hybrid logical clock counter was 4 or less for more than 99% of events | Authors' experiments, 2014 | S3 |
| N30 | Dynamo truncates a vector clock at a threshold of "say 10" pairs | Amazon, 2007 | S5 |
| N31 | Lost updates with clock skew as small as one second | Jepsen test of Scylla 4.2-rc3, December 2020, synthetic skew | S22 |

Derived arithmetic (label as derived on the page):

- 50 ppm is 50 microseconds per second, so about 4.3 seconds a day and about 26 minutes a year if
  never corrected (50 × 86.4 ms; 50 × 32 s). `[derived]` from N1 and N2.
- 100 ppm is about 8.6 seconds a day. `[derived]` from N1 and N3.
- 200 ppm over 30 seconds is 6 ms. The paper states this itself (N22); no derivation needed.
- One second spread over 86,400 seconds is about 11.57 ppm, which matches N17. `[derived]`
- Slewing at 500 ppm removes 0.5 ms per second, so a 125 ms offset takes about 250 seconds, a
  little over 4 minutes, consistent with the slide's "≈ 5 minutes". `[derived]` from N15.
- 80% of 500 ms is 400 ms; 80% of 250 ms is 200 ms. `[derived]` from N26.
- Order-of-magnitude ladder for the page, each rung from a row above: public Internet NTP, tens of
  milliseconds (N7, N8); NTP inside a data centre, around a millisecond to ten (N6, N9, N14);
  TrueTime in 2012, single-digit milliseconds (N22); tuned NTP or cloud time service today, tens
  to hundreds of microseconds (N9, N14); PTP with dedicated hardware, under a microsecond (N11,
  N12). `[derived]` as a summary; each rung keeps its own date and conditions.

---

## 4. Disagreements and open questions

- **How good is NTP?** The sources do not agree, because they measure different things in
  different years. "A few milliseconds" in good conditions (S4); 5 to 100 ms on the Internet
  (S10, old text); tens of milliseconds, sometimes 100 ms or more (S3, 2014); within 10 ms with
  `ntpd` and hundreds of microseconds with chrony inside one company's network (S17, 2020);
  "100ms to 250ms" as a bound to plan for (S14). The page should give a range with the condition
  attached to each end and should not present S14's figure as typical error.
- **125 ms or 128 ms.** Kleppmann's slide says 125 ms for the step threshold (S4); the NTP FAQ
  says 128 ms (S10). The NTP specification was not opened. Use "about an eighth of a second" or
  cite one source by name.
- **Spanner's wait: 7 ms or twice epsilon?** The paper says the expected wait is at least twice
  the average epsilon (so about 8 ms from its own 4 ms average), and measures about 5 ms in one
  benchmark (S2). Cockroach Labs simplifies to "it must wait 7ms" (S14). Kleppmann describes the
  wait as the width of the interval, which is twice epsilon (S4). Follow the paper.
- **CockroachDB's default offset changed.** 250 ms in 2016 (S21), 500 ms in current documentation
  with 250 ms recommended for multi-region (S13). The blog says a node terminates if the maximum
  offset is exceeded (S14); the documentation says at 80% of it, against at least half the nodes
  (S12). Follow the documentation and date it.
- **Lamport's drift figure is unreadable in the scan.** The paper gives a bound on the rate error
  of "typical crystal controlled clocks", but the exponent did not survive the text layer. Not
  cited. The fact checker, reading the PDF as an image, may be able to confirm it (believed to be
  one part in a million, `[unverified: memory]`).
- **The leap second count** differs by date: 24 in Google's 2011 post (I2), 27 in Meta's 2022 post
  (I3), and a 37-second TAI offset in the man page (S8), which includes the 10-second offset at
  the start of 1972. `[derived]` for the reconciliation: 10 + 27 = 37.
- **Vector clock or version vector.** Not settled by these sources (see 2.6).
- **Does a hybrid logical clock detect concurrency?** No source read says so in terms. Treated as
  "no", by derivation. The search digest for one third-party page said the same; it was not
  opened.
- **Kleppmann's "several minutes" for garbage collection pauses** is cited by him to a third party
  not opened here. Use without the figure, or attribute it to his notes.
- **Which Go release added monotonic readings** was not read.
- **The S14 post's original date.** The page shows January 2022 and names two authors; the piece
  is known to be older (`[unverified: memory]`: 2016). Cite the date on the page and say
  "as published".

---

## 5. Further reading picks

1. **Kleppmann, Distributed Systems lecture notes, chapter 3 and section 4.1** (S4). About sixteen
   pages. The clearest free path from quartz crystals to vector clocks, with the algorithms in a
   few lines each. Beginner to intermediate. Read in full.
2. **Lamport, "Time, Clocks, and the Ordering of Events in a Distributed System"** (S1). Eight
   pages. The first four are readable by anyone on this page and contain the whole idea. Read to
   the physical clocks section.
3. **Corbett and others, "Spanner", section 3 and section 5.3** (S2). About two pages of a
   fourteen-page paper. How to turn clock error into a number you can wait out. Senior. Read.
4. **Cockroach Labs, "Living Without Atomic Clocks"** (S14). A short article. The same problem
   without special hardware, and what is given up. Intermediate. Read in full.
5. **Russ Cox, "Monotonic Elapsed Time Measurements in Go", Background section** (S15). A few
   minutes. The best plain account of why there are two clocks. Beginner. Background read.
6. **Kulkarni and others, "Logical Physical Clocks"** (S3). Section 1 is a two-page history of
   every clock scheme on this page. Senior. Partly read.

Not offered as a pick: Sheehy's "There is No Now" (X1), because it could not be opened and so
cannot be recommended on what it says.

---

## 6. Could not source

- **Sheehy, "There is No Now" (ACM Queue)**: the site refused the robots request (403). Not read.
  The page's framing sentence ("no shared now") rests on S1, S4 and S14 instead.
- **The Linux kernel's 2012 leap second bug at first hand**: the kernel's host refuses AI clients.
  Only second-hand descriptions (S4, I3).
- **A first-party report of the 30 June 2012 leap second outages** (the affected sites' own
  accounts): none found. See `talks-and-incidents.md`.
- **A first-party production postmortem of data lost through last-write-wins and clock skew**:
  none found. The evidence is the documented rule (S6), the mechanism (S4) and a hostile test
  (S22).
- **Kingsbury's post on timestamps** (X3): refused.
- **A measured distribution of quartz drift across a server fleet**: none read. Only rules of
  thumb (N2, N3) and an assumed worst case (N4).
- **A current TrueTime epsilon**: Google Cloud's page gives only "a few milliseconds" for commit
  wait (N24). The 1 to 7 ms figure is from 2012.
- **The NTP specification's own thresholds, and a current ntp.org accuracy statement**: the FAQ
  text is old; the specification was not opened.
- **The original vector clock papers (Fidge, Mattern, 1988) and the version vector paper (Parker
  and others, 1983)**: not opened. S3 gives the 1988 date for vector clocks.
- **The formal difference between a vector clock and a version vector**: not in any source read.
- **The General Conference on Weights and Measures resolution on leap seconds**: reported by AWS
  (S18), not opened.
- **Paid books** (B1, B2): `model memory`; support nothing.
