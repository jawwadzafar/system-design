# Talks, videos and incidents: "What can one machine do?"

Researcher pass over conference talks, slide decks and first-party incident accounts for step 10
of the path (slug `one-machine`). Written sources are in `written-sources.md` (IDs W1 to W22
there). Date of access for every URL: 2026-12-24.

## How to read this file (honesty notes)

- **Nothing here was watched or listened to.** No video was opened. No talk is recorded as
  watched. The strongest level reached for any talk is `slides read`.
- Slides and pages were downloaded with a plain request, their text extracted with
  `pdftotext -layout` or `w3m -dump`, and read as raw text. No summarising tool's digest was used
  for any claim in this file. Slide images, photographs and charts were not seen.
- No official transcript was found for any talk, so no source is at `transcript read`.
- Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written
  notes. Quotations are for the fact checker to match, not for the page.
- Jeff Dean's two 2009 decks ("Numbers Everyone Should Know") were read for `estimate-load` and
  are logged in `research/estimate-load/talks-and-incidents.md` as T1 and T2. They are referred to
  here as EL-T1 and EL-T2 and were not re-opened.

---

## 1. Source access log

| ID | Title | Speaker / author | Event | Year | URL | Length stated on a fetched page | Tier | Access level | How it was read |
|----|-------|------------------|-------|------|-----|--------------------------------|------|--------------|-----------------|
| T1 | "Performance Analysis Methodology" (slides) | Brendan Gregg, then Lead Performance Engineer, Joyent | USENIX LISA '12 | December 2012 (slides dated 13 December 2012) | https://www.brendangregg.com/Slides/LISA2012_methodologies.pdf (the speaker's own site; event page https://www.usenix.org/conference/lisa12/performance-analysis-methodology) | not stated; the PDF has 135 pages | 1 | slides read | Raw text of the PDF. Read the title slide, the opening "Performance Issue" case (about 45 lines), the list of ten methodologies, and all the USE Method slides from the definition through "Saturation" and "Errors". The anti-method slides and the latency analysis example were skimmed only; the workload, drill-down and other method slides were not read. Diagrams are images. Video not watched. |
| T2 | "Scaling to Millions of Simultaneous Connections" (slides) | Rick Reed, WhatsApp | Erlang Factory SF | 30 March 2012 | http://www.erlang-factory.com/upload/presentations/558/efsf2012-whatsapp-scaling.pdf (the conference's own site) | not stated | 1 | slides read | Raw text of the PDF, slides 1 to 20: the problem, performance goals, standard server configuration, tools, results and general findings. The "Specific Scalability Fixes" slides after slide 20 were not read. Charts are images. Video not watched. |
| T3 | "How NOT to Measure Latency" | Gil Tene, Azul Systems | QCon (the page says only "QCon"); published on InfoQ 26 March 2016 | 2016 as published | https://www.infoq.com/presentations/latency-response-time/ | 54:23 | 2 | abstract only | Raw text of the InfoQ page: summary and speaker bio. The page offers slides and audio as downloads; neither was fetched. No transcript on the page. Video not watched. The speaker's own written account of the central idea is the wrk2 README (W20 in the written notes, partial read). |
| T4 | "LMAX - How to Do 100K TPS at Less than 1ms Latency" (title from memory; the fetched text gave the summary, not the title line) | Martin Thompson, Michael Barker | QCon, on InfoQ | 2010 (from memory) | https://www.infoq.com/presentations/LMAX/ | not captured | 2 | abstract only | Raw text of the InfoQ page: the summary paragraph only. No transcript on the page. Video not watched. Fowler's article on the same system (W19) was partly read. |
| T5 | "Scalability! But at what COST?" (workshop presentation) | Frank McSherry, Michael Isard, Derek G. Murray | HotOS XV, Kartause Ittingen, Switzerland | 19 May 2015, 9:30 to 10:00 | https://www.usenix.org/conference/hotos15/workshop-program/presentation/mcsherry | a 30-minute slot | 1 | abstract only | Raw text of the USENIX presentation page: title, slot, abstract, citation. The page links slides, which were not fetched. The paper itself is W5 in the written notes (full text read). |
| I1 | "Details of the Cloudflare outage on July 2, 2019" | John Graham-Cumming, Cloudflare | Cloudflare blog (first-party) | 12 July 2019 | https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ | "23 minute read" | 1 | partial read | Raw text. Read the opening section "The events of July 2" down to the start of the timeline, plus keyword-matched lines from the timeline, the list of what went wrong and the list of fixes. The appendix on regular expression backtracking was not read. Two charts are images, not seen. |
| I2 | A customer case inside T1 (memory exhausted, system paging) | Brendan Gregg | within the LISA '12 slides | 2012 | as T1 | | 1 | slides read | The "Performance Issue" slides at the start of T1. An anonymised case told by the engineer who worked it. |
| I3 | Let's Encrypt's primary database at over 90% CPU | Josh Aas, James Renken | Let's Encrypt blog (first-party) | 21 January 2021 | https://letsencrypt.org/2021/01/21/next-gen-database-servers | not stated | 1 | full text read | Same post as W15 in the written notes. Not an outage: a first-party account of running one machine near its limit. |

### Fetches that failed

- `https://www.brendangregg.com/slides.html` (a guessed index page): HTTP 404. The slides for T1
  were found through a link on his methodology page instead.
- `queue.acm.org` (Gregg's and Jacobs's ACM Queue articles): HTTP 403 with a block page. Logged in
  the written notes. Not retried by another route.

### Candidates considered and not used

- The YouTube recordings of T1 and of Gregg's FISL13 talk "The USE Method" (both linked from his
  own pages): not opened, cannot be watched, no transcript sought from unofficial sources.
- Rick Reed's later talk on WhatsApp at Erlang Factory 2014: not confirmed by a fetched page in
  this pass, so not listed. `[unverified: memory]` that it exists.
- Neil Gunther's conference presentations on the Universal Scalability Law (listed in section 4
  of W6): that section was not read; none is listed here.
- Educational channels (tier 3) on latency numbers or queueing: none opened, none recommended.

---

## 2. What each accessed source teaches

### T1. Brendan Gregg, "Performance Analysis Methodology" (slides, 2012)

- States the method in three lines: for every resource check utilisation ("time resource was
  busy, or degree used"), saturation ("degree of queued extra work") and errors (T1; for
  checking). `[verified: read in source]`
- Lists the hardware resources to walk through: CPUs, main memory, network interfaces, storage
  devices, controllers, interconnects, and recommends finding or drawing the server's functional
  diagram and analysing "every component in the data path". `[verified: read in source]`
- Says the definition of utilisation depends on the kind of resource: time busy for an I/O
  resource such as a disk, space consumed for a capacity resource such as memory; storage devices
  are both. `[verified: read in source]`
- Gives thresholds: 100% is usually a bottleneck; "60%+ often a bottleneck for I/O resources",
  especially where high-priority work cannot interrupt lower-priority work, as on disks (T1; for
  checking). Note the written page (W1, updated 2017) says 70%. `[verified: read in source]`
- Warns about averaging intervals: 60% over five minutes may be 100% for three minutes and then
  idle. `[verified: read in source]`
- On saturation: "Any sustained non-zero value adds latency" (T1; for checking).
  `[verified: read in source]`
- Says errors are often easier to interpret and can be checked first.
  `[verified: read in source]`

### T2. Rick Reed, "Scaling to Millions of Simultaneous Connections" (slides, 2012)

- WhatsApp servers were initially loaded to about 200,000 connections each, and the cluster was
  "brittle in the face of failures/overloads". The goal set was one million connections a server.
  `[verified: read in source]`
- Standard server: dual six-core Westmere processors (24 logical CPUs), 100 GB of memory, SSD,
  two network cards, FreeBSD 8.3, Erlang R14B03. `[verified: read in source]`
- Results in order: first bottlenecks at about 425,000 connections; a first round of fixes
  reached one million; two million about a month later; a peak of 2.8 million during an
  unintended record in February 2012, with 571,000 packets a second and over 200,000 distribution
  messages a second, "before we intervened". Three million was not reached at the time of the
  talk. `[verified: read in source]`
- The lesson stated on the slides: "Contention, contention, contention"; every step from 200,000
  to two million was a contention fix, some in the application and most as patches to the Erlang
  runtime (T2; for checking). `[verified: read in source]` This is a measured instance of the
  contention term in Gunther's law (W6). `[derived]`
- How the limit was found: synthetic load was of "limited value for user-facing systems"; the
  team duplicated production traffic to a test server and, most usefully, diverted extra
  production load onto one server until it showed strain. `[verified: read in source]`
- CPU utilisation above 85% across 24 logical CPUs is reported as a sign of good multi-core
  scaling in that system. `[verified: read in source]`

### T3. Gil Tene, "How NOT to Measure Latency" (abstract only)

- The page's summary says the talk covers methods for measuring, reporting and investigating
  latency and common pitfalls, with garbage-collected environments as a special case.
  `[verified: read in source]` for the summary only.
- The content of the talk is `[unverified]`. The coordinated-omission argument on the page should
  be cited to the wrk2 README (W20), which was read, not to this talk.

### T4. Thompson and Barker on LMAX (abstract only)

- The page's summary says the system handles over 100,000 transactions a second at under one
  millisecond of latency, and lists as advice: understand the platform, model the domain, choose
  data structures wisely, and "run business logic on a single thread" (T4; for checking).
  `[verified: read in source]` for the summary only. Detailed claims come from W19.

### T5. McSherry and others at HotOS (abstract only)

- The abstract matches the paper's. Everything used comes from the paper (W5).

---

## 3. Real incidents

### I1. Cloudflare, 2 July 2019: every serving core exhausted at once

- **What happened.** A new firewall rule was deployed worldwide. It contained a regular expression
  that "backtracked enormously" and exhausted the CPU on every core handling web traffic across
  the network (I1; for checking). Visitors saw 502 errors; the post says the service "went down
  for 27 minutes" and reports an internal message that 80% of traffic had been lost.
  `[verified: read in source]`
- **The mechanism.** The request path is CPU-bound work on a fixed number of cores. One
  pathological piece of work per request raised the cost of every request until the CPUs
  dedicated to serving were at "nearly 100%". The front-line servers still had cores free but
  could not reach the processes behind them. `[verified: read in source]`
- **How it showed itself.** Synthetic test failures, a global traffic-drop alert, widespread 502s,
  and reports of CPU exhaustion from many locations. The post lists that the first traffic-drop
  alert "took too long to fire". `[verified: read in source]`
- **The fix.** A global kill of the firewall rules at 14:07, with traffic and CPU back to expected
  levels by 14:09. Afterwards: restore a CPU-usage protection that had been removed, inspect the
  existing rules for backtracking, and replace "the underlying technology used" for regular
  expressions (the post lists as a cause that the engine "didn't have complexity guarantees"; for
  checking). `[verified: read in source]`
- **Why it belongs on this page.** It is the clearest first-party case of one resource (processor)
  reaching 100% and throughput collapsing, and of the cost per request, not the request rate,
  being what changed. `[derived]`

### I2. Gregg's customer case: memory, not the suspect

- **What happened.** A customer's database was slow and the suspicion was elsewhere. Walking the
  resources took under five minutes: CPU and network lightly used; available memory exhausted and
  the system paging; the disk showing periodic bursts of 100% utilisation (T1).
  `[verified: read in source]`
- **The mechanism, confirmed in about an hour by tracing.** Pages that had been pushed out of
  memory had to be read back from disk; in the worst case an application thread spent 97% of its
  time blocked on disk, and some `fsync()` calls took up to 1,000 ms (T1).
  `[verified: read in source]`
- **Why it belongs on this page.** It shows memory exhaustion presenting as a disk problem, and
  the checklist finding it quickly. Anonymised; the slide gives no date or customer.

### I3. Let's Encrypt: one database server at over 90%

- Before replacement, the primary database server's CPU averaged over 90% for a week and the
  median API request took about 90 ms. After moving to a machine with 2.7 times the cores, CPU
  was about 25% and the median about 9 ms (I3). `[verified: read in source]`
- The post says the old hardware "was regularly being pushed to its limits" and that poor
  database performance "can cause API errors and timeouts" (I3; for checking).
  `[verified: read in source]`
- Not an outage. Useful as a named, dated case of high utilisation and long response times
  together. The post does not separate the queueing effect from the faster hardware.

---

## 4. Numbers

| Number | Source | Date | Context |
|---|---|---|---|
| "60%+ often a bottleneck for I/O resources" | T1 | December 2012 | Rule of thumb on a slide. The 2017 written page says 70% (W1). |
| About 200,000 connections a server at the start; bottlenecks at about 425,000; then 1 million; 2 million a month later | T2 | 2011 to early 2012 | WhatsApp chat servers, configuration below. |
| Peak 2.8 million connections on one server, 571,000 packets/s, over 200,000 distribution messages/s | T2 | February 2012 | An unintended peak; the team stepped in. 24 logical CPUs, 100 GB memory, FreeBSD 8.3, Erlang R14B03. |
| Over 85% CPU utilisation across 24 logical CPUs | T2 | 2012 | Cited as evidence of multi-core scaling in that system. |
| Worst-case thread 97% of time blocked on disk; `fsync()` up to 1,000 ms | T1 (I2) | 2012 | One anonymised customer case. |
| Outage of 27 minutes; 80% of traffic lost; serving CPUs at nearly 100% | I1 | 2 July 2019 | Cloudflare, worldwide. The 80% figure is a spoken report quoted in the post. |
| Over 100,000 transactions a second at under 1 ms | T4 | 2010 (year from memory) | From the talk's summary on InfoQ only. Mark for re-checking before use. |
| Talk length 54:23 | T3 | page read 2026-12-24 | Stated on the InfoQ page. |

All figures above were read in raw source text, not in a digest. None was taken from a chart.

---

## 5. Watch or read next

None of these was watched. Each recommendation rests on the slides, abstract or written version
named.

**Beginner friendly**

1. **Brendan Gregg, "Performance Analysis Methodology", LISA '12** (T1). Slides read (135 pages);
   video not watched and its length is not stated on a page I fetched. The USE method with a
   worked case at the start.
2. **Cloudflare, "Details of the Cloudflare outage on July 2, 2019"** (I1). The page states a
   23-minute read. What processor exhaustion looks like from the inside.

**Senior**

3. **Gil Tene, "How NOT to Measure Latency"** (T3). 54:23 as stated on the InfoQ page. Abstract
   only was read; recommended on the strength of the author's own written account in the wrk2
   README (W20). Why most load tests under-report slow responses.
4. **Rick Reed, "Scaling to Millions of Simultaneous Connections"** (T2). Slides read (first 20);
   length not stated. A real team pushing one server from 200,000 to 2.8 million connections, and
   what stood in the way.
5. **McSherry, Isard and Murray, "Scalability! But at what COST?"** (T5). A 30-minute slot.
   Abstract only for the talk; the five-page paper (W5) was read in full and is the better use of
   time.

---

## 6. Open items for the fact checker

1. T1 and W1 give different thresholds (60% and 70%) from the same author five years apart. If
   the page quotes one, check it against the source named.
2. T2's numbers come from slide text; the chart of CPU against connections was not seen. Do not
   cite a per-connection cost from it.
3. T2 and W16 describe the same servers a few months apart (2.28 million sockets in January 2012
   in W16; a 2.8 million peak in February 2012 in T2). They are consistent, but the operating
   system version differs between them (8.2 in W16, 8.3 in T2).
4. I1: the timeline and the appendix were not read in full. The 27 minutes, the 80% and the
   14:07 and 14:09 times were each read in the post; the start time was not captured.
5. T3 and T4 are abstract only. No claim on the page may rest on them. T4's title and year are
   from memory.
6. I3's before-and-after figures are from prose; the charts were not seen.
7. Dean's decks (EL-T1, EL-T2) were not re-opened today; their values are as recorded in the
   `estimate-load` notes.

---

## 7. Could not source

- A transcript of any talk listed. Every talk is at `slides read` or `abstract only`.
- A first-party incident report in which a single machine's disk filled or its memory ran out and
  the organisation is named. I2 is real but anonymised.
- A first-party incident showing an event loop stalled by one blocking call.
- A talk on queueing for engineers with an official transcript.
- Rick Reed's 2014 follow-up talk and Neil Gunther's own presentations: not confirmed or not
  read.
