# Talks, videos and incidents: "How does a database store and find data?"

Researcher pass over conference talks, slide decks and first-party incident accounts for step 12
of the path (slug `how-databases-work`). Written sources are in `written-sources.md` (IDs W1 to
W32 there). Date of access for every URL: 2026-12-24.

## How to read this file (honesty notes)

- **Nothing here was watched or listened to.** No video was opened. No talk is recorded as
  watched.
- Pages and slide PDFs were downloaded with a plain request, converted with `w3m -dump` or
  `pdftotext -layout`, and read as raw text. No summarising tool's digest supports any claim. A
  web search tool was used only to find candidates; its summaries are not evidence.
- One official transcript exists among these sources (T1). It was read in part, not in full, so
  its level is `partial read` and not `transcript read`.
- Slide images, diagrams, charts and code screenshots were not seen.
- Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are for the
  fact checker to match, not for the page.

---

## 1. Source access log

| ID | Title | Speaker / author | Event | Year | URL | Length stated on a fetched page | Tier | Access level | How it was read |
|----|-------|------------------|-------|------|-----|--------------------------------|------|--------------|-----------------|
| T1 | "Algorithms Behind Modern Storage Systems" | Alex Petrov (Apache Cassandra committer; author of *Database Internals*) | QCon San Francisco 2018, published on InfoQ | 2018 (event year from the QCon address; InfoQ publication date not captured) | https://www.infoq.com/presentations/storage-algorithms/ | 49:02 | 2 | partial read | Raw text of the InfoQ page, which carries an official transcript. Read in full: the summary, the closing B-tree summary, and the passage on read, update and memory overhead. Read as keyword-matched lines cut at about 420 characters each: the LSM tree section and the B-tree anatomy section. The opening, the questions at the end and everything between matches were not read. Video not watched. |
| T2 | "LSM tree vs. B-Tree: RocksDB and WiredTiger for Cloud-Native Distributed Databases" (slides) | Franck Pachot, Developer Advocate, MongoDB | FOSDEM 2026 | 2026 (the file name carries the date 31 January 2026) | https://fosdem.org/2026/events/attachments/TCWURN-lsm-vs-btree-rocksdb-wiredtiger/slides/267165/20260131_wmq1gjp.pdf (the conference's own site) | not stated | 2 | slides read | Raw text of the PDF, in part: the title and first dozen slides (why a sorted structure is needed, blocks linked by pointers) and keyword-matched lines from the comparison slides. Most slides are worked pictures made of text and were skimmed, not studied. The event page address I tried returned HTTP 404, so the abstract was not read. Video not watched. The speaker works for a database vendor. |
| T3 | "PostgreSQL Internals Through Pictures" (slides) | Bruce Momjian | The author's own presentations page; given at many events | "Last updated: October 2026" on the title slide | https://momjian.us/main/writings/pgsql/internalpics.pdf | not stated; 73 slides | 2 | slides read | Raw text of the PDF, in part: the title slide and keyword-matched slide titles in the optimizer section (the list of scan methods; "BTree Index Scan", "BTree Index-Only Scan", "Bitmap Index Scan", "An Index Can Be Used to Eliminate the Sort"). The pictures, which are the substance of the deck, are images and were not seen. Not watched. |
| T4 | Mark Callaghan's talk at Highload (title not captured) | Mark Callaghan | Highload | not captured | A YouTube link given in the RocksDB Tuning Guide (W28); not opened | not known | 2 | could not access | Nothing was fetched. Known only because the RocksDB wiki says "we strongly recommend" it for the three amplification factors. Title, year and length are unconfirmed. |
| T5 | CMU 15-445 "Intro to Database Systems" lecture notes on indexes | CMU Database Group | course | 2025 | `15445.courses.cs.cmu.edu` | | 3 | could not access | Connection timed out after 60 seconds. The library survey records the same failure on earlier days. |
| I1 | "2020-10-24: Increased backend errors - GitLab.com Down" (production incident issue 2885) | GitLab infrastructure team | GitLab's public production tracker (first-party) | 24 October 2020 | https://gitlab.com/gitlab-com/gl-infra/production/-/work_items/2885 | not stated | 1 | partial read | Raw text of the issue as served without scripts: the summary, the timeline, and the incident review summary with duration and services affected. The later review sections (detection, response, corrective actions) and comments were not read. Graphs are images. |
| I2 | "Delayed Start Compute Operations – Triggering Event" | Mihai Bojin, Matt Sherman (Neon) | Neon blog (first-party), part of a post-mortem series | 30 May 2025; outage 16 May 2025 | https://neon.com/blog/delayed-start-compute-operations-triggering-event | not stated | 1 | partial read | Raw text: the summary, "Architecture", "Chain of events", and the first two remediation items. The remaining improvements and the top-level post-mortem it links were not read. The code diff is an image. |
| I3 | "When the Postgres query planner goes rogue" | Nick Van Wiggeren (PlanetScale) | PlanetScale blog (vendor account of a customer's incident) | 13 July 2026 | https://planetscale.com/blog/when-the-postgres-query-planner-goes-rogue | not stated | 1 | partial read | Raw text: every prose line longer than about 60 characters, which is nearly the whole post; several were cut at 900 characters. Graphs are images. The post promotes a product feature, and the customer is not named. |
| I4 | "How Discord Stores Trillions of Messages" | Bo Ingram (Discord) | Discord blog (first-party) | 6 March 2023 | https://discord.com/blog/how-discord-stores-trillions-of-messages | not stated | 1 | partial read (this session) | The passage on hot partitions and falling behind on compactions was re-read from the text fetched for `research/which-database/`, where the whole post is logged as full text read (S4 there). |
| I5 | "Fsync Errors" | PostgreSQL wiki contributors (project wiki) | PostgreSQL wiki (first-party to the project) | covers 2018; page revision not dated in the text read | https://wiki.postgresql.org/wiki/Fsync_Errors | not stated | 1 | partial read | Raw text: the introduction, "Current status", the list of articles, and the closing "History and notes". The per-operating-system research notes in the middle were not read. |

### Fetches that failed or were refused

- **Samsara Engineering, "How we prevented missing SQL indexes"** (`medium.com`): HTTP 403.
  `could not access`. Not worked around. What a search tool's summary said about it (deploys with
  unindexed queries causing outages) is not used.
- **FOSDEM 2026 event page** for T2 at the address I guessed: HTTP 404. A different address
  appeared in search results and was not tried.
- **T5**: timeout, as above.

### Candidates discarded

- Several personal Medium and dev.to posts about a missing index: not first-party engineering
  accounts with enough detail, several behind a member wall. Not opened.
- A Substack post dissecting a GitHub outage "due to creating an index": third-party and
  speculative by a search summary's description. Not opened.
- A user-forum thread on a ScyllaDB "compaction storm": a question, not an incident report.
- ScyllaDB, "Scylla leverages control theory" (2018): downloaded, not read. Not cited.
- Swiggy, "Indexing Gone Wrong": seen only in search results. Not opened.

---

## 2. What each accessed source teaches

### T1, Petrov, "Algorithms Behind Modern Storage Systems" (partial read of the transcript)

- He frames the two designs by one property: LSM files are immutable (written once, never
  changed, later deleted), B-tree pages are mutable (updated in place).
  `[verified: read in source]`
- LSM: writes are batched in a sorted in-memory table and flushed sequentially, so inserts,
  updates and deletes "do not require random IO". Because files are immutable, the same key can
  have versions in several files; a read must check and merge them; a delete is written as a
  marker; compaction merges files and discards shadowed data. `[verified: read in source]`
- B-tree: sorted, self-balancing, uniform height; node size matched to the page size so that a
  node holds many pointers; characterised by branching factor, occupancy and height. A write
  must first locate the page; pages keep reserved free space for later inserts; splits and
  merges can cascade. `[verified: read in source]`
- B-tree upkeep is partly absorbed by a buffer pool, which holds updates in memory before they
  reach disk. `[verified: read in source]`
- His summary of the trade: a store can be optimised for reads, for updates or for memory
  (space) overhead, and bounding two sets a floor on the third. He attributes this to database
  researchers; the transcript renders the name as "RAM conjecture" and the lab's name unclearly.
  `[verified: read in source]` for the idea; the conjecture's usual name (RUM) and its authors
  are `[unverified: memory]`.
- He names Comer's "Ubiquitous B-Trees" paper as a prominent source on B-tree variants.
  `[verified: read in source]`
  For checking: "LSM Trees is an immutable disk resident, write-optimized data structure."

### T2, Pachot, FOSDEM 2026 slides (slides read in part)

- Opening argument: writes can go to a log or a heap, but queries must find data by point or
  range, so data must be indexed with a sorted structure; with a lot of data the index does not
  fit in memory. `[verified: read in source]`
- The B-tree idea shown as blocks that are sorted inside and ordered among themselves by
  pointers, not by physical position. `[verified: read in source]`
- A claim on an early slide that write-heavy workloads are also read-intensive, because a write
  must check for a duplicate key, lock flags, visibility and foreign keys.
  `[verified: read in source]` (slide text only; the argument was not followed further)
- Comparison slide fragments: the B-tree is "maintained sorted on write", the LSM tree does
  "merge-sort on read (and compaction)"; LSM has high space use with immutable files, "2x during
  compaction". `[verified: read in source]`, with no conditions given on the slide.

### T3, Momjian, "PostgreSQL Internals Through Pictures" (slides read in part)

- The deck walks one query through the PostgreSQL server and lists the scan methods the
  optimizer chooses among (sequential scan, index scan, bitmap index scan), with a slide noting
  that an index can remove the need for a sort. `[verified: read in source]` (slide titles only)
- It is useful as a "see next" pick because it is pictures; those pictures were not seen here.

---

## 3. Real incidents

### I1. GitLab.com, 24 October 2020: a re-index changed statistics and the plan

- **What happened.** Database load spiked; error rates rose and responses slowed across
  GitLab.com. The review gives 69 minutes of degradation for most services (09:16 to 10:25 UTC)
  and 124 minutes for the container registry. `[verified: read in source]`
- **Mechanism.** An automatic re-indexing job, enabled that weekend, rebuilt an index on the
  routes table and swapped it in. In the issue's words this "lead to missing table statistics
  for an important index which made all queries related to that index very inefficient". The
  index named in the timeline is on a lower-cased path, that is, an index on an expression.
  `[verified: read in source]`
- **How it showed itself.** Alerts everywhere within a minute of the swap; the team first chased
  an unrelated traffic pattern and blocked requests before suspecting the re-index about 100
  minutes in. `[verified: read in source]`
- **Fix.** Disabling automatic re-indexing; a manual re-analyze of the table. The timeline notes
  that "a rerun of statistics on the route table changed the query plan".
  `[verified: read in source]`
- **What it teaches for this page.** The planner's choice rests on statistics, and a plan can
  turn bad with no change to the query or the data.

### I2. Neon, 16 May 2025: a plan change led to a broad scan

- **What happened.** In one cloud region, a scheduled job's query against the control plane's
  PostgreSQL database changed its execution plan. Database CPU saturated; another query's time
  rose "from a few hundred milliseconds to over 100 seconds"; idle virtual machines could not be
  suspended; the count of running machines rose above the planned capacity of 6,000 and address
  allocation failed. `[verified: read in source]`
- **Mechanism.** The table holds "tens of millions of rows" but few are active. With the right
  index the query takes milliseconds; with the wrong one it was "scanning millions of pages to
  return a couple thousand rows". `[verified: read in source]`
- **Fix.** `ANALYZE` on the table refreshed the statistics and restored the plan; the query was
  rewritten so the planner evaluates the selective part first. `[verified: read in source]`
- **Note.** Regions have separate databases, so each planner decided independently and the
  change did not happen everywhere at once. `[verified: read in source]`

### I3. A PlanetScale customer, July 2026: the planner stopped using an index

- **What happened.** With no deploy and no traffic change, database CPU went from 20% to 100%.
  One query pattern's latency went from milliseconds to about 10 seconds, the configured
  timeout. `[verified: read in source]`
- **Mechanism as the vendor describes it.** The planner estimates "the cost of an index scan vs
  sequential scan" from statistics; statistics drift as data grows; in rare cases a query that
  used an index starts doing full table scans. `[verified: read in source]`
- **Fix.** The query was blocked with the vendor's product, then the old and new plans compared;
  the post lists refreshing statistics with ANALYZE, adjusting indexes or rewriting the query as
  the longer-term options. `[verified: read in source]`
- **Caution.** A vendor's account of an unnamed customer, written to promote a feature. Useful
  as a third example of the same mechanism; weaker than I1 and I2.

### I4. Discord on Cassandra (reported 2023): falling behind on compaction

- **What happened.** Not one outage: a recurring operational problem. The team was "prone to
  falling behind on compactions"; reads then cost more, and latency cascaded while a node tried
  to compact. `[verified: read in source]`
- **Workaround.** Taking a node out of rotation to let it compact without traffic, bringing it
  back, and repeating until the backlog was empty. `[verified: read in source]`
- **What it teaches.** In a log-structured store, compaction is work owed for every write; when
  it falls behind, reads pay first.
- The decision page `which-database` already uses this post for a different point. Keep the
  mention short.

### I5. PostgreSQL and fsync failures, 2018

- **What the wiki says.** Around 2018 the project found that fsync error reporting on Linux and
  other systems did not behave as PostgreSQL assumed. From a commit in PostgreSQL 12, back-ported
  to versions 11, 10, 9.6, 9.5 and 9.4, PostgreSQL now panics on an fsync failure. Linux kernel
  4.13 improved fsync error handling. The page says similar changes were made in InnoDB and
  WiredTiger. `[verified: read in source]`
- **What was not read.** The mechanism (what the kernel did with a failed write-back and why a
  retry could falsely succeed) is in the mailing list thread and the per-system notes, which
  were not read. Stating that mechanism would be `[unverified: memory]`.
- **What it teaches.** "Flushed to disk" depends on a contract between database and operating
  system that was misunderstood for years by a careful project.

---

## 4. Numbers

| Number | Source | Date | Context |
|--------|--------|------|---------|
| 69 minutes degraded for most services; 124 minutes for the container registry | I1 | 24 October 2020 | GitLab.com; an Apdex drop "to around 50%" |
| Query time from "a few hundred milliseconds to over 100 seconds" | I2 | 16 May 2025 | A neighbouring query on the saturated database, not the scanned one |
| "tens of millions of rows"; "millions of pages" scanned to return "a couple thousand rows" | I2 | 16 May 2025 | Neon control plane table |
| Planned capacity 6,000 running machines, tested ceiling 10,000 | I2 | May 2025 | Neon, one region; context only |
| CPU from 20% to 100%; latency from milliseconds to about 10 seconds (the timeout) | I3 | July 2026 | One unnamed PlanetScale customer; vendor account |
| Talk length 49:02 | T1 | InfoQ page | |
| "2x during compaction" space | T2 | January 2026 | Slide fragment, no conditions. Re-check before any use; better not used |

No number in this file was seen only in a tool's digest.

---

## 5. Watch or read next

None of these was watched. Each recommendation rests on the text named.

**Friendlier**

- **Bruce Momjian, "PostgreSQL Internals Through Pictures"** (slides, 73 slides, free on the
  author's site). One query followed through the server in pictures. Slides read in part as
  text only; the pictures were not seen.
- **Franck Pachot, "LSM tree vs. B-Tree"** (FOSDEM 2026, slides free on the conference site).
  Builds both structures from a sorted list of names. Slides read in part; video not watched;
  the speaker works for a database vendor.

**Senior**

- **Alex Petrov, "Algorithms Behind Modern Storage Systems"** (QCon SF 2018, 49 minutes, video
  and transcript free on InfoQ). B-tree and LSM tree side by side and the three-way trade. The
  transcript was read in part; the video was not watched. This is the free route to the ground
  his paid book covers.
- **Neon's post-mortem series on the May 2025 outage** (blog posts, free). A plan change traced
  from one query to a regional outage. One post of the series read in part.
- **Mark Callaghan's Highload talk on amplification factors**: recommended by the RocksDB wiki
  and not accessed in any form here. List it only if someone confirms its title and address.

---

## 6. Open items for the fact checker

1. T1's level is `partial read`. If the page leans on Petrov for more than the immutable versus
   mutable framing and the three-way trade, read the whole transcript first.
2. The "RUM conjecture" name and its authors are from memory; the transcript says "RAM". Either
   find the paper or leave the name off the page.
3. I1: confirm the index was an expression index and that the statistics in question belonged to
   it. The issue text supports "missing table statistics for an important index"; the fuller
   explanation was in search-tool output that is not evidence.
4. I3 is a vendor post. If it is used, the page should say so.
5. I5: the page may say PostgreSQL changed to panic on fsync failure. It may not explain the
   kernel behaviour unless someone reads the thread or the LWN articles.
6. T2's slide fragments carry no conditions; do not turn them into numbers.
7. T4 and T5 were not accessed and support nothing.

---

## Could not source

- A first-party incident report in which a plainly **missing index** (never created) caused a
  table-scan outage: the one candidate found (Samsara) refused the request. The three incidents
  read are all the neighbouring case, an index that existed and was not used after a plan
  change.
- A first-party post-mortem of a **compaction stall or write stall** as a dated outage. Only
  Discord's account of a recurring problem (I4) and the RocksDB and LevelDB documentation of the
  mechanism (W27, W25) were found.
- A first-party incident where the **log** itself was the cause (for example a full log volume
  or a lost unflushed commit). None was searched out successfully.
- Any talk at `transcript read`. The one transcript found was read in part.
- CMU 15-445 lectures and notes (timeout); Callaghan's Highload talk (not opened); the FOSDEM
  event abstract (404).
- Free talks or posts by Kleppmann covering storage engines: one talk write-up was downloaded
  and not read, so it supports nothing.
