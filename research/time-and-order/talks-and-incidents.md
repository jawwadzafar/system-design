# Talks, videos and incidents: "Why can machines not agree on the time?"

Research notes for the building-block page `time-and-order` (step 19). Scope: conference talks,
lectures and first-party incident write-ups. Papers, documentation and analyses are in the
companion file `written-sources.md` (its IDs S1 to S23 and X1 to X4 are used here for
cross-reference). Research date: 2026-12-24.

## How to read this file (honesty notes)

- **No video or audio was watched or listened to.** I cannot play media. Every talk below was
  reached through the speaker's own written version or the event's page, or not at all.
- Every page listed as read was read **raw**: downloaded with a plain command-line client under its
  default client name, and the extracted text read directly (`w3m` for HTML, `pdftotext` for PDF).
  No fetch-tool digest is used as evidence. Four web searches were used to find candidates; their
  summaries are leads only and nothing from them is cited as fact.
- Robots files were read before fetching. `queue.acm.org` (403 on the robots request),
  `git.kernel.org` (names AI clients) and `aphyr.com` (refused on an earlier page) were not
  fetched. `blog.cloudflare.com` sets a content signal of yes for AI input; `engineering.fb.com`,
  `googleblog.blogspot.com`, `www.infoq.com` and `www.cl.cam.ac.uk` do not refuse. Details are at
  the top of `written-sources.md`.
- Video length is given only where a fetched page states it.
- Lines beginning **Quote for checking** are short extracts (under 25 words) so the fact checker
  can find the passage. **They are for checking, not for the page.**
- Addresses of machines and people's names inside incident reports are not reproduced, except
  authors.

Tags: `[verified: read in source]`, `[verified earlier: <folder>]`, `[unverified: memory]`,
`[derived]`.

## 1. Source access log

| # | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access level | How it was read |
|---|-------|------------------|--------------------|------|-----|--------|------|--------------|-----------------|
| T1 | Distributed Systems lecture series, lecture 3 "Time, clocks, and ordering of events" and the first part of lecture 4 "Broadcast protocols and logical time" | Martin Kleppmann | University of Cambridge, Computer Science Tripos Part IB | notes for Michaelmas 2021/22; the library survey records the videos as 2020 recordings | notes: https://www.cl.cam.ac.uk/teaching/2122/ConcDisSys/dist-sys-notes.pdf ; playlist address printed on the notes' title page: https://www.youtube.com/playlist?list=PLeKd45zvjcDFUEv_ohr_HdUFe97RItdiB | not stated on any page fetched | 2 | `partial read` of the lecturer's own written notes; the videos are `could not access` (cannot be watched) | raw. All of chapter 3 (slides 42 to 64) and section 4.1 (slides 65 to 72), plus the passages listed under S4 in `written-sources.md`. The same source as S4; reused from `unreliable-networks` and `replication`, with new passages read. |
| T2 | How to Have Your Causality and Wall Clocks Too | Jon Moore (Comcast) | QCon San Francisco 2015, published by InfoQ | recorded 2015; page dated 10 Apr 2016 | https://www.infoq.com/presentations/coordination-protocol/ | 56:38 (stated on page) | 2 | `abstract only` | raw. The page carries a four-line summary and the speaker's biography. No transcript is on the page. Video and slides not accessed. |
| I1 | How and why the leap second affected Cloudflare DNS | John Graham-Cumming (Cloudflare) | Cloudflare Blog | 2017 (1 Jan) | https://blog.cloudflare.com/how-and-why-the-leap-second-affected-cloudflare-dns/ | 5 minute read (stated on page) | 1 | `full text read` | raw. Whole post including the code extract and the timeline. Two charts seen only as placeholders. |
| I2 | Time, technology and leaping seconds | Christopher Pascoe (Google, Site Reliability Engineer) | Google Official Blog | 2011 (15 Sep) | https://googleblog.blogspot.com/2011/09/time-technology-and-leaping-seconds.html | not stated | 1 | `partial read` | raw. Read in full: the paragraphs on why a repeated second is a problem, what was seen in 2005, the 2008 decision and the description of the smear. The closing paragraphs were skimmed. Not an incident report in form; it contains a first-party account of a small 2005 incident. |
| I3 | It's time to leave the leap second in the past | Oleg Obleukhov, Ahmad Byagowi (Meta) | Engineering at Meta | 2022 (25 Jul) | https://engineering.fb.com/2022/07/25/production-engineering/its-time-to-leave-the-leap-second-in-the-past/ | not stated | 1 for Meta's own practice and position; `secondary summary` for the two other companies' incidents it describes | `partial read` | raw. Read: "Leap of faith", "Smearing" (first half), "The negative impact of leap seconds", "Moving beyond the leap second". The middle section on kernel and daemon smearing mechanics was keyword-scanned. |
| R1 | Reused without re-opening: Jepsen's MongoDB analysis in which a node's clock was advanced two minutes | Kyle Kingsbury (Jepsen) | jepsen.io | 2017 | see `research/replication/written-sources.md`, number N20 and its source row | as there | 1 | as recorded there | Not opened by me. One line in section 3, tagged `[verified earlier: replication]`. |

### Candidates discarded or not reached

| Candidate | Why it is not used |
|-----------|--------------------|
| Justin Sheehy, "There is No Now" (the ACM Queue article, and any conference talk of the same name) | `could not access`: the Queue site refused the robots request with 403. No talk page with a transcript was found. Nothing cited. |
| Kyle Kingsbury, "The trouble with timestamps" (aphyr.com) | `could not access`: the site refused AI clients when checked for an earlier page; not retried. A search digest summarised it; not used. |
| The Linux kernel commit and mailing list thread on the 2012 leap second timer bug | `could not access`: the kernel host's robots file refuses AI clients. |
| A Mozilla bug-tracker entry about a leap second script (surfaced by search) | First-party, but a bug thread, not an incident report; not opened. A lead only. |
| A status-page post by a data platform vendor attributing failed jobs to clock skew after a name-resolution fault at its database provider (surfaced by search) | The account is the customer's relay of a provider's analysis, so not first-party to the fault. Not opened. A lead only. |
| A slide deck, "Clock skew and other annoying realities in distributed systems" (Cassandra Summit 2016), on a slide-sharing site | Not the speaker's or employer's own site. Not opened. |
| Two "war story" pages about clock skew on a personal wiki | They read as training material, not as real incidents. Not opened. |
| A third-party blog series on clock drift seen in a Cassandra cluster | Vendor blog, surfaced by search with an eye-catching figure in the digest. Not opened; the figure is not used. |
| News coverage of a 2025 power cut at a national time laboratory | Journalism, not first-party. Not opened. |
| Talks by the Spanner or CockroachDB teams on TrueTime or hybrid clocks | None was confirmed with an official transcript this session. The papers and documentation (S2, S12 to S14) cover the content. Not recommended. |

Talk coverage is thin: one set of lecture notes and one abstract. The page's talk-shaped evidence
is the lecture notes; its incident evidence is one full first-party report (I1) and one small
first-party account (I2).

## 2. What each accessed source teaches

### T1. Kleppmann, lectures 3 and 4 (the written version)

The findings are recorded once, in `written-sources.md` under S4, to avoid two copies. In brief,
all `[verified: read in source]`:

- Physical clocks count seconds, logical clocks count events; quartz drift in parts per million;
  atomic clocks and satellite receivers as the better sources; UTC and leap seconds; why software
  mostly ignores leap seconds and what smearing is.
- How NTP estimates offset from four timestamps, why asymmetric delay breaks the estimate, and
  slew, step and panic.
- Time-of-day clock against monotonic clock, with the two-line code example of measuring elapsed
  time wrongly and rightly.
- The happens-before relation in three rules, concurrency as "neither before the other", and the
  example where a reply carries an earlier physical timestamp than the message it answers.
- Lamport clocks and vector clocks as a dozen lines of pseudocode each, with what each can and
  cannot tell you.

As a watch pick: the notes say each section has a matching video and print the playlist address.
The videos were not watched. The recommendation rests on the notes.

### T2. Moore, "How to Have Your Causality and Wall Clocks Too" (abstract only)

From the page summary only: the talk presents "distributed monotonic clocks", timestamps that
reflect causality while one component stays close to wall-clock time; it builds on hybrid logical
clock proposals and adds mechanisms to stop one runaway system clock from dragging a cluster's
logical clocks into the future. `[verified: read in source]` for the summary's wording; nothing
about the talk's content beyond that is known. Supports no claim on the page. The hazard it names
(a clock far ahead pulling others forward) is supported independently by S3.

### I2 as teaching material

Google's post explains, from an operator's seat, why a repeated second is dangerous for systems
that expect time to move forward, and why changing the time servers was preferred to auditing
every line of code that reads the clock. `[verified: read in source]`
**Quote for checking:** "expect that time always moves forwards".

## 3. Real incidents

### I1. Cloudflare DNS, leap second at the end of 2016

- **What happened.** At midnight UTC on 1 January 2017, inside Cloudflare's own DNS server
  software, a number that should never have been below zero went negative, and a little later the
  software panicked. Some DNS resolutions for some customer sites failed. Only customers using
  CNAME records were affected, on a small number of machines. `[verified: read in source]`
  **Quote for checking:** "a number went negative when it should always have been, at worst,
  zero".
- **Mechanism.** The software, written in Go, measured how long upstream resolvers took by
  subtracting two readings of `time.Now()`. That function did not guarantee monotonic time; Go at
  the time offered no monotonic source. During the leap second the time-of-day clock went back a
  second, and because the resolvers normally answer in a few milliseconds, the measured duration
  came out negative. The values were smoothed over several measurements, so after a few the
  smoothed value itself went negative. That value was later passed to a random-number function
  that panics on a negative argument. `[verified: read in source]`
  **Quote for checking:** "The root cause of the bug that affected our DNS service was the belief
  that time cannot go backwards."
- **Fix.** A small patch so that a backwards step makes the code forget the current measurements
  and start again, keeping negative values out of the selection code; then a restart of the DNS
  servers. The post's general advice: with a non-monotonic clock, always check whether a
  difference is negative. `[verified: read in source]`
- **Timeline and size.** Impact from 00:00 UTC; escalated at 00:10; confirmed at 00:34; fix on the
  most affected data centre at 01:23; impact ended 06:45 UTC. At peak about 0.2% of DNS queries
  were affected and under 1% of HTTP requests met an error. The company then had 102 data centres.
  `[verified: read in source]`
- **Why it fits this page.** It is the two-clocks lesson in one incident: a duration computed
  from the time-of-day clock. No distributed ordering was involved. It supports "use the
  monotonic clock for intervals", not the claims about ordering across machines.
- **Sequel.** The Go team's design document for adding monotonic readings to `time.Now` is dated
  the same month (S15). `[verified: read in source]` for the date; that it was prompted by this
  incident is not stated in the parts read. `[unverified: memory]`

### I2. Google, leap second of 2005 (small, told in 2011)

- **What happened.** Some of Google's clustered systems stopped accepting work "on a small scale"
  during the 2005 leap second. The post says the site and data were not affected.
  `[verified: read in source]`
  **Quote for checking:** "We saw some of our clustered systems stop accepting work on a small
  scale during the leap second in 2005".
- **Mechanism.** As given: computers handle a leap second by setting the clock back one second, so
  a second repeats; some systems built for data integrity refuse to work when their time looks
  sufficiently wrong. No more detail is given. `[verified: read in source]`
- **Fix.** For the leap second at the end of 2008, the internal time servers were changed to hide
  the leap and add it gradually over a window beforehand (the "leap smear"), so that no machine
  saw a repeated second and no application code needed auditing. `[verified: read in source]`
  The current form of the smear (24 hours, linear, noon to noon) is in S11.

### The 30 June 2012 leap second (no first-party account read)

- What is on record here is second-hand. Kleppmann's notes: a bug in the Linux kernel made the
  leap second likely to trigger a livelock in multithreaded processes, taking many Internet
  services down; a reboot did not clear it, but setting the system clock did (S4, citing two
  third-party accounts not opened). Meta's 2022 post: one large site was inaccessible for 30 to 40
  minutes when the change confused the kernel's high-resolution timer and locked up the machines'
  processors (I3, describing another company). `[verified: read in source]` for what S4 and I3
  say; the event itself is `secondary summary`.
- The kernel fix could not be read (X2). No affected company's own report was found.
- **Use on the page:** at most one sentence, attributed ("Kleppmann's notes describe..."), with no
  company's outage duration stated as fact.

### Clock error breaking a database (tests and vendor warnings, not incidents)

No first-party production postmortem was found in which a clock jump or skew corrupted or lost
data. What exists, in `written-sources.md`:

- Jepsen's Scylla test: lost acknowledged inserts with one second of injected skew (S22).
- Jepsen's CockroachDB test: stale reads possible once offset exceeds the database's threshold,
  and a window of a few seconds before a node shuts itself down (S21).
- CockroachDB's documentation: a suspended and migrated virtual machine can run briefly with a
  stale clock, allowing stale reads and writes derived from them (S13).
- Reused: Jepsen's MongoDB test, in which a primary's clock was advanced two minutes and the old
  replication protocol, which ordered by wall-clock time, lost acknowledged writes.
  `[verified earlier: replication]`

These are evidence that the failure is possible and how it looks. They are not evidence of how
often it happens. The page should call them tests and documentation, not incidents.

## 4. Numbers

All read in the source text this session.

| # | Figure | Context | Source |
|---|--------|---------|--------|
| TN1 | At peak about 0.2% of DNS queries affected; under 1% of HTTP requests met an error | Cloudflare, 1 January 2017, leap second | I1 |
| TN2 | Impact 00:00 to 06:45 UTC; most affected machines patched in 90 minutes | Same | I1 |
| TN3 | 102 data centres | Cloudflare's size at the time, January 2017 | I1 |
| TN4 | 24 leap seconds since 1972 | As of September 2011 | I2 |
| TN5 | 27 leap seconds; Meta smears over 17 hours | As of July 2022 | I3 |
| TN6 | A site inaccessible for 30 to 40 minutes, 2012 | Meta describing another company. Second-hand: **do not state as fact** | I3 |
| TN7 | Talk length 56:38 | Stated on the InfoQ page | T2 |

No number here was seen only in a tool's digest.

## 5. Watch or read next

Nothing below was watched. Each is recommended on the strength of text that was read.

Beginner friendly:

1. **Read: Cloudflare, "How and why the leap second affected Cloudflare DNS"** (I1). The page
   says a 5 minute read. One real outage from subtracting two readings of the wrong clock, with
   the code. Read in full.
2. **Read or watch: Kleppmann, Distributed Systems, lecture 3 "Time, clocks, and ordering of
   events"** (T1). The written notes for it are about ten pages; no page fetched states the video
   length. The notes were read; the video was not watched.

Senior:

3. **Read: Google, "Time, technology and leaping seconds"** (I2), with the current smear page
   (S11). Two short pages. Why a large operator chose to bend the clock instead of fixing every
   program. Partly read and fully read respectively.
4. **Watch: Jon Moore, "How to Have Your Causality and Wall Clocks Too"** (T2), 56:38 as stated
   on the page. Offered only as a lead: abstract read, no transcript, not watched. The ledger must
   say so if the page lists it; if the page has enough picks, leave it out.

## 6. Open items for the fact checker

- **I1 is the page's one full incident.** Re-check the two quotes, the 0.2% and under 1% figures,
  and the times. Note what it does and does not support (an interval measured with the
  time-of-day clock; nothing about ordering across machines).
- **The 2012 leap second** has no first-party source here. Any sentence about it must be
  attributed to Kleppmann's notes (S4) or Meta's post (I3) and must not name a company's outage
  as established fact.
- **I2's 2005 account** is one sentence in a 2011 post. It supports "some systems stopped
  accepting work", nothing more.
- **I3 is first-party only for Meta's own practice** (17-hour smear, its position on leap
  seconds). Its descriptions of other companies are second-hand.
- **T2 was not read beyond its abstract.** It supports no claim.
- **The link between I1 and Go's monotonic clock change** is from memory. The design document's
  date (S15) was read; the causal link and the release number were not.
- **No production incident of last-write-wins data loss was found.** If the page says "tests show"
  it is supported (S22); if it says "incidents show" it is not.

## 7. Could not source

- **Any conference talk with an official transcript** on clocks, logical time, hybrid clocks or
  TrueTime. None found.
- **Kleppmann's recorded lectures**: not watched (cannot be); only his notes were read.
- **Sheehy's "There is No Now"**, article or talk: the publisher's site refused.
- **Kingsbury's writing and talks on clocks**: his site refuses AI clients.
- **A first-party report of the 2012 leap second outages** from an affected company, and the
  kernel fix itself.
- **A first-party production postmortem of a clock jump or clock skew losing or corrupting data in
  a database.** Only tests and vendor documentation.
- **A first-party incident caused by a virtual machine pause or migration** moving a clock. Only
  the vendor's warning (S13).
