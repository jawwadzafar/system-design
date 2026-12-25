# Research notes: "One database or one per service?" (talks, videos and incidents)

Researcher pass over conference talks and first-party accounts for step 23 of the path (slug
`shared-or-separate-database`). Written sources are in `written-sources.md` and are
cross-referenced here as W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For two talks the official
transcript published by the event's own site was read in part. No talk below is recorded as
watched, and none reached `transcript read`, which is kept for a whole transcript.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Two web searches were used only to find addresses; nothing is cited from a search digest.
Slides and pictures were not seen, so anything a speaker pointed at on a slide is known only
through the words around it. Both transcripts are machine-assisted and contain gaps; where a gap
swallowed a number, the number is not used.

**Robots files** were read first for every host. `www.infoq.com`: no rule against AI clients or
the paths used, and a requested crawl delay of three seconds, which was kept. `github.blog`
redirects to `blog.github.com`; both files set no rule. `about.gitlab.com`: see the judgement
call recorded at the top of `written-sources.md` (an AI-client block that disallows four folders,
none of them the blog). No host used here refused.

Tags: `[verified: read in source]` or `[verified: read in transcript]`, `[unverified: memory]`,
`[derived]`. Quotations are **for the fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Tier | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|------|--------------|-----------------|
| T1 | "Managing Data in Microservices" | Randy Shoup (then VP Engineering, Stitch Fix) | QCon San Francisco 2017; posted on InfoQ 22 February 2018 | https://www.infoq.com/presentations/microservices-managing-data/ | 52:47 (stated on the page) | 2, and first-party for what it says of Stitch Fix | `partial read` of the official transcript | Raw page text. Read in full: the definition of a microservice and the eBay remark, "Extracting Microservices", "Shared Data", the first two approaches under "Joins", and one answer in the questions about data scientists. Read only as keyword-matched lines: the sections on events, materialised views, and workflows and sagas (they belong to steps 22 and 34). The opening third on Stitch Fix and on organisation was not read. Slides not opened. |
| T2 | "Monolith Decomposition Patterns" | Sam Newman | QCon London 2020; transcript posted on InfoQ (5 May 2020 according to the notes for step 44; the date was not re-read this session) | https://www.infoq.com/presentations/microservices-principles-patterns/ | 49:44 (stated on the page) | 2 | `partial read` of the official transcript | Raw page text. Read in full: the passage on a modular monolith with separate data per module, and the closing section "Data" to the end of the talk. The middle of the talk (the decomposition patterns) was not read. The notes for step 44 read a different part of the same transcript. |

### First-party accounts and incidents

| ID | Title | Organisation | Date | URL | Tier | Access level | How it was read |
|----|-------|--------------|------|-----|------|--------------|-----------------|
| I1 | "February service disruptions post-incident analysis" | GitHub (Keith Ballinger) | 26 March 2020, updated 19 December 2021 | https://github.blog/news-insights/company-news/february-service-disruptions-post-incident-analysis/ (served from `blog.github.com`) | 1 | `partial read` | Raw page text. Read: the summary, background, the timeline of all four events, "What we learned", and "Next steps" through the data-partitioning list and the first of the further initiatives. The remaining initiatives and the closing summary were not read. The query graph was not seen. |
| I2 | "Decomposing the GitLab backend database", parts 1 to 3, as an account of a database that had become a source of incidents | GitLab | 4 August 2022 | see W15 | 1 | `partial read` | Logged as W15. Used here for what went wrong on migration day. |
| I3 | "Partitioning GitHub's relational databases to handle scale" | GitHub | 27 September 2021 | see W14 | 1 | `full text read` | Logged as W14. The follow-up to I1. |

### Fetched but not read

| Source | URL | Note |
|--------|-----|------|
| Randy Shoup's article version of T1 on InfoQ | https://www.infoq.com/articles/managing-data-microservices/ | The page was downloaded and answered normally, but its text was not read this session. It supports no claim. A fact checker could use it to confirm T1, including the number that the transcript garbles. |

### Candidates not pursued or not confirmed

None of these was opened; none supports a claim; none should be recommended on the page without
a check.

- A QCon news item of June 2017 summarising Shoup's talk at QCon New York. Seen only as a search
  result. A news summary would be `secondary summary` at best.
- Conference talk versions of the GitHub and GitLab database splits. `not confirmed (model
  memory)`.
- Kirsten Westeinde's talk version of the Shopify post (W16). `not confirmed (model memory)`.
- Werner Vogels's 2006 interview on how Amazon's services own their data: the host refused (X1
  in the written notes).

---

## 2. What each accessed source teaches

### T1. Shoup, "Managing Data in Microservices"

All `[verified: read in transcript]` unless marked.

- His working definition puts isolated persistence at the centre: a service must not share data
  with others "behind their back", because it cannot keep its rules true if others read and write
  its data directly.
- eBay built a carefully designed service layer in 2008 that failed to be adopted. The services
  were good; the databases underneath stayed open to every application, so nobody had to go
  through the services, and nobody did.
- Stitch Fix never built a monolithic application but did build a monolithic database: everything
  that mattered, in the region of a hundred tables, used by many applications and services. (The
  count of applications is lost in the transcript and is not used.)
- He names three harms: the shared database couples teams that should be independent, it is a
  single point of failure, and it is a single performance bottleneck.
- The extraction recipe, repeated table by table: design a service with the people who will use
  it; repoint every application that touched the table to use the service; then move the table
  out of the shared database into one private to the service. He says the repointing is the
  hardest part and that the work is measured in engineer-years.
- What is lost and wanted back: easy sharing of data, joins, and transactions.
- For sharing, one principle: each piece of data has exactly one service that is its system of
  record, and every other copy anywhere is read-only and not authoritative.
  **Quote for checking:** "read-only, non-authoritative cache of that system of record"
- Two ways to use another service's data: ask it at the moment of need, which he calls perfectly
  legitimate; or listen for its change events and keep a local copy, for when the dependency or
  the call volume is unwelcome. A local copy can also remember history the owner does not keep.
- Two ways to replace a join: combine in the caller (get the customer from one service, the
  orders from another), which he says is used constantly; or maintain a precomputed joined copy.
  (The second is step 22 and was read only in outline.)
- On transactions he is flat that a distributed transaction across services is not what people do
  in practice; the alternative he introduces belongs to step 34. (Keyword lines only.)
- Asked whether the single database existed to serve the data scientists: no. They work from
  their own extract-and-load pipeline and are indifferent to how many source databases there are.
  The reporting need did not justify the shared database.

### T2. Newman, "Monolith Decomposition Patterns" (the data parts)

All `[verified: read in transcript]`.

- He describes a monolith variant in which each module stores and manages its own data apart from
  the others, as a hedge: the data tier is the hardest thing to pull apart later, so separate it
  first. He reports that one team using this shape was still happily on it about six years later
  and found the separation worthwhile without ever moving to services.
- When a newly extracted service needs data that still sits in the monolith's database, reading
  it directly is tolerable for a short period, while old and new implementations run side by side
  and must agree. It is not acceptable as the lasting design.
  **Quote for checking:** "thou shalt not share databases"
- The reason is information hiding: direct access exposes internal detail, so the owner can no
  longer tell what may be changed safely. An explicit interface makes the contract visible and
  leaves everything behind it free to change.
- If the data belongs to someone else, ask its owner through an interface, even when the owner is
  still the monolith. Adding such interfaces to a monolith starts to show the outline of the next
  services.
- If the data is the new service's own, it must be moved, and that is where the pain is. His
  example: a top-ten list that was one join of a sales ledger to a catalogue becomes a query for
  ten identifiers and then a second fetch of ten items from another service, with more round
  trips and more latency, and with no referential integrity between the two.
- He closes on the point that services should not be the default choice. (Step 44.)

---

## 3. Real incidents

### I1. GitHub, February 2020: four disruptions on one shared primary

`[verified: read in source]` throughout, except where marked.

- **What happened.** Four separate events in late February 2020 degraded the service for eight
  hours and fourteen minutes in total. All four centred on the original main MySQL cluster, which
  still held much of the core data although some table groups had already been moved out.
- **Mechanisms, one per event.**
  1. 19 February, 52 minutes: a costly query intended for the read replicas at low frequency was
     sent to the primary by mistake, pushed it past its spare capacity and overloaded the
     connection-pooling layer in front of it.
  2. 20 February, 47 minutes: a planned promotion of a new primary produced unexpectedly high
     load and the same pooling failure.
  3. 25 February, 2 hours 12 minutes: active connections crossed a threshold in the pooling
     layer; a file-descriptor limit had been silently set far lower than intended. Writes to the
     cluster stalled.
  4. 27 February, 4 hours 23 minutes: a change in application logic altered query patterns and
     rapidly raised load on the primary, slowing the cluster enough to affect every service that
     depended on it.
- **Why it belongs on this page.** Events 1 and 4 are the run-time coupling the guidance sources
  describe: one piece of code changed its queries and everything sharing the primary suffered.
  `[derived]`: the report does not use the word coupling.
- **Fix.** Deployments were frozen for three days. Days later the company moved one heavily used
  table group (the one consulted on every authentication) to its own cluster: first remove every
  join between that group and other tables, build the new cluster, copy and keep in step, move
  reads, move writes. The first two steps took months; the last three took four hours.
- **Result stated.** Load on the old primary fell by 20 per cent and its queries per second by 15
  per cent; the stated peak went from 109.9 thousand to 89.19 thousand queries a second across
  the day before and the day after.
- **Follow-up.** W14, eighteen months later, reports the wider programme and says that any
  incident on that cluster used to affect every feature stored there.
  **Quote for checking:** "Any sort of incident negatively affecting mysql1 would affect all
  features that stored their data on this cluster."

### I2. GitLab, 2021 to 2022: a single database as a standing source of incidents

`[verified: read in source]` (W15).

- **What happened.** No single outage is described. The company states that its one PostgreSQL
  database had become a common source of incidents, that saturation of that database was a major
  cause of them, and that it was approaching what one large virtual machine could do.
- **Mechanism.** Reads had been spread over replicas, but every write went to one primary, and
  one feature area (continuous integration) produced about half of them.
- **Fix.** Move that area's tables to a second cluster, after a year of removing joins,
  transactions and foreign keys that crossed the line. The switch itself was done with a full,
  announced stop of the service.
- **What went wrong on the day** (the migration still finished inside its window): a maintenance
  process on the largest table held a lock that blocked the write-blocking triggers; a forgotten
  administrative session held a connection; scheduled jobs that existed only in production
  started database work; and browsers left open by users flooded the error-tracking server so
  that it could not be used to judge success.

### What was not found

No first-party incident report was found in which the stated cause was one team's schema change
breaking another team's service through a shared table. That failure is described by every
guidance source (W1, W7, W8, W12) as the main cost of sharing, but as general experience, with no
incident attached. The page should present it as the sources do, not as a documented outage.

---

## 4. Numbers

All read in the raw page text, none through a digest.

| # | Number | Source, date | Context |
|---|--------|--------------|---------|
| M1 | 8 hours 14 minutes of degraded service across four events: 52 minutes, 47 minutes, 2 hours 12 minutes, 4 hours 23 minutes | I1, March 2020 | GitHub, 19 to 27 February 2020. |
| M2 | Preparing one table group to move took months; the copy and switch took four hours | I1 | The first step was removing all joins to other tables. |
| M3 | After that move: load on the old primary down 20%, its queries per second down 15% | I1 | One table group moved out; measured across 2 and 3 March 2020. |
| M4 | Peak 109.9 thousand queries a second before, 89.19 thousand after | I1 | Stated in prose beside a graph that was not seen. Whether this is the primary alone is implied by the paragraph, not stated in the sentence. |
| M5 | Three-day freeze on production deployments | I1 | After the fourth event. |
| M6 | A system-level file limit of 1,048,576 caused a configured limit to be cut silently to 65,536 | I1 | The pooling layer; background detail, not needed on the page. |
| M7 | A shared database of the order of a hundred tables | T1, talk given at QCon San Francisco 2017 | Stitch Fix. Spoken, approximate. |
| M8 | Extraction effort "measured in engineer years" | T1 | Stitch Fix. No figure. |
| M9 | A module-per-data monolith still in use about six years on | T2, 2020 | One team, reported second-hand by the speaker. |
| M10 | Talk lengths 52:47 (T1) and 49:44 (T2) | The InfoQ pages | As stated on each page. |

Derived: the four durations in M1 are 52, 47, 132 and 263 minutes, which sum to 494 minutes, or 8
hours 14 minutes, matching the total. `[derived]` From M4, 89.19 is about 81% of 109.9, a fall of
about 19% in the peak, against the 15% the report gives for queries per second; the report does
not say whether the 15% is an average. `[derived]` The fact checker should quote one or the
other, not merge them.

---

## 5. Watch or read next

None of the talks was watched by the researcher. Recommendations rest on the transcripts read.

**Beginner friendly**

- **Randy Shoup, "Managing Data in Microservices" (T1), 52:47.** Not watched; transcript read in
  part. The middle twenty minutes walk through a shared database being taken apart one table at a
  time and then answer "what about joins?" in plain terms.
- **GitHub, "February service disruptions post-incident analysis" (I1).** The page states seven
  minutes. A short, concrete picture of one shared primary hurting everything, and of what the
  first move away looked like.

**Senior**

- **Sam Newman, "Monolith Decomposition Patterns" (T2), 49:44.** Not watched; transcript read in
  part. The last six minutes are the compressed case against direct database access and an honest
  example of what a lost join costs. The rest serves step 44.
- **GitLab, "Decomposing the GitLab backend database", part 3 (I2, W15).** A written account, not
  a talk. Worth it for the list of things that surprised a well-rehearsed team.

---

## 6. Open items for the fact checker

1. **The `about.gitlab.com` robots reading.** See the top of `written-sources.md`. If the owner
   rules it a refusal, I2 and every W15 number go.
2. **T1's garbled count.** The transcript loses the number of applications using the shared
   database. Shoup's own article on InfoQ (listed above, not read) may state it. Do not put a
   count on the page from the transcript.
3. **T1's "times 100 different tables"** is speech. Treat "about a hundred tables" as
   approximate, or leave the number out.
4. **The eBay 2008 remark** in T1 is one speaker's recollection from a former employer. It is a
   useful illustration, not a documented case; label it as his account.
5. **M3 against M4** in I1: two different measures. Keep them apart.
6. **T2's posting date** was not re-read this session; it is carried over from the notes for
   step 44.
7. **Classification of I1 as coupling** is mine. The report describes load and a pooling fault;
   it never says the lesson was "do not share a database". What it does say is that partitioning
   was the immediate change made.
8. **Nothing here supports a claim about Amazon.** The one mention ("as Amazon found") is a
   passing phrase in T1.
