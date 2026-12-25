# Research notes: "How do you change two systems at once?" (talks, videos and incidents)

Researcher pass over conference talks and first-party accounts for step 34 of the path (slug
`cross-service-transactions`). Written sources are in `written-sources.md` and are
cross-referenced here as W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For one talk the slide text
was read; for two the official or the speaker's own transcript was read in part; for one only
the event page was read. No talk below is recorded as watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Web searches were used only to find candidates; where a candidate is known only from a
search listing the row says so and it supports no claim. Pictures and slide images were not
seen.

**Robots files** were read first for every host.

- No rule against AI clients and none against the paths used: `speakerdeck.com`,
  `www.infoq.com`, `docs.gitlab.com`, `guides.rubyonrails.org`.
- `martin.kleppmann.com`: a preamble explaining content signals, with no value set and no rule
  for anyone; not a refusal under the project's rule.
- `github.blog` (served from `blog.github.com` after a redirect): both files name every client
  and set no rule.
- **Refused, not fetched:** `www.twilio.com` (its content signals say no to AI training while
  saying yes to AI input; under the project's ruling that is a refusal). `medium.com` and
  `netflixtechblog.com` (AI clients disallowed by name for the whole site). The DoorDash
  engineering hosts were refused in an earlier step and were not retried.
- `www.uber.com`: no AI rule in the robots file, but the one article request answered 406 with
  no body. Treated as a refusal; not retried.
- `gotopia.tech`: the robots request did not connect. Nothing fetched from it.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Tier | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|------|--------------|-----------------|
| T1 | "Applying the Saga Pattern" | Caitie McCaffrey | GOTO Chicago 2015 (event per `research/library-survey.md`; the slide page is dated 12 May 2015 and the last slide mentions the GOTO app) | https://speakerdeck.com/caitiem20/applying-the-saga-pattern | not stated on the page | 2 | `slides read` | Raw page text: the abstract and the text of all 90 slides as the host's own slide transcript gives it. Fourteen slides are pictures with no text and were not seen. The video was not watched and its address was not confirmed. |
| T2 | "Managing Data in Microservices" | Randy Shoup (then at Stitch Fix) | QCon San Francisco 2017; posted on InfoQ 22 February 2018 (date from the `shared-or-separate-database` notes) | https://www.infoq.com/presentations/microservices-managing-data/ | 52:47 (from the same notes; stated on the page) | 2 | `partial read` of the official transcript | Raw page text. Read this session: the section "Microservice Techniques: Workflows and Sagas" in full, and the first question and answer after the talk. The rest was read in part by the earlier researcher (that step's T1) and not re-read. The transcript is machine-made in places and garbles some words. |
| T3 | "Using logs to build a solid data infrastructure (or: why dual writes are a bad idea)" | Martin Kleppmann | Craft Conference 2015; written version published 27 May 2015 | https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html | not stated | 2 | `partial read` of the speaker's own edited transcript | Raw page text. Read this session: the whole "Dual writes" section (the race, the failed second write, the paragraph on transactions and two-phase commit) and the closing section from "Stop doing dual writes!" through the first part of "embrace the log". The middle sections were not read. Same source as T2 of the `denormalise` notes. |
| T4 | "Data Consistency in Microservice Using Sagas" | Chris Richardson | QCon San Francisco 2017; posted on InfoQ 31 January 2018 | https://www.infoq.com/presentations/saga-microservices/ | 49:23 (stated on the page) | 2 | `abstract only` | Raw text of the InfoQ page: the summary, biography, date and length. The page text showed no transcript. Slides are offered for download and were not fetched. Supports no claim. |

### First-party accounts of the problem in practice

| ID | Title | Organisation | Date | URL | Tier | Access level | How it was read |
|----|-------|--------------|------|-----|------|--------------|-----------------|
| I1 | "Revenge of the double billing" | GitHub (signed "Tekkub") | 30 September 2009; page says updated 4 January 2019 | https://github.blog/news-insights/revenge-of-the-double-billing/ | 1 | `full text read` | The whole post, about 150 words. It refers to an earlier announcement of the same event, which was not found or read. |
| I2 | "Transaction guidelines" (developer documentation) | GitLab | undated, as served | https://docs.gitlab.com/development/database/transaction_guidelines/ | 1 | `full text read` | The whole page. An engineering standard, not an incident report. |
| I3 | Rails Guides, "Active Job Basics", section "Transactional Integrity on Jobs" | Rails project | guide as served | https://guides.rubyonrails.org/active_job_basics.html | 1 | `partial read` | That section and its three subsections only. Framework documentation, not an incident report. |

First-party accounts of teams using an approach, with their numbers, are in the written file:
Dropbox on two-phase commit (W5), Google on Spanner (W3), Amazon on DynamoDB transactions (W4),
Zapier on an outbox (W20).

### Discarded or failed candidates

| Candidate | Where | What happened |
|-----------|-------|---------------|
| "Billing Incident Post-Mortem: Breakdown, Analysis and Root Cause" (Twilio, July 2013) | `www.twilio.com` | `could not access`. The robots file's content signals say no to AI training; not fetched. A search listing describes it as a billing system that kept charging cards while unable to record the resulting balances. That description is a search digest and **supports no claim**. It is the best-known first-party case for this page; the owner could read it and add notes. |
| Uber's posts on its Cadence workflow engine | `www.uber.com/blog/` | `could not access`: 406 with no body. Not retried. |
| Netflix's posts on its Conductor orchestrator | `netflixtechblog.com` | `could not access`: robots file refuses AI clients for the whole site. |
| Airbnb, "Avoiding Double Payments in a Distributed Payments System" | on `medium.com` | `could not access`: robots file refuses AI clients for the whole site. |
| DoorDash engineering posts on workflow orchestration | DoorDash engineering hosts | `could not access`: refused in an earlier step (see `research/queues-and-logs/`). Not retried. |
| The recording of T1 | GOTO's own site | `could not access`: the robots request did not connect; nothing fetched. The video address is unconfirmed. |
| Caitie McCaffrey, "Distributed Sagas: A Protocol for Coordinating Microservices" | listed on the same slide host beside T1 | Seen only as a title in a list of the speaker's other decks. Not opened. Not recommended on the strength of a title. |
| A vendor-hosted case study on Coinbase's use of a workflow engine | `temporal.io` | The address from a search listing answered 404. |
| A payment provider's status-page notice of duplicate in-store charges; several anonymous blog "postmortems" of duplicate charges | various | Seen only in a search digest. The blog posts are not first-party accounts of a named organisation and their figures cannot be checked. Not used. |

---

## 2. What each accessed source teaches

### T1. McCaffrey, "Applying the Saga Pattern" (slides)

- She frames the saga as a failure-management pattern that gives up atomicity to keep
  availability, and takes the definition and the guarantee (all steps, or a prefix followed by
  its compensations in reverse) from the 1987 paper (slides 19 to 27).
  `[verified: read in source]`
- **From one database to services.** The paper's transactions become requests to services, each
  with a compensating request; the saga log must be durable and distributed; a coordinator
  process reads and writes the log and issues the requests and, when needed, the compensating
  requests (slides 51 to 57). `[verified: read in source]` The slides between 58 and 70 that
  walk through this are pictures and were not seen.
- **The rules she derives for the distributed case** (slides 71 to 78):
  compensating requests must be idempotent, because the coordinator re-sends them until they
  succeed; if the coordinator fails when a step was started but no end was logged, it cannot
  know whether the step happened, so it aborts and compensates; hence ordinary steps are sent
  at most once and compensations at least once. `[verified: read in source]`
  **Quote for checking:** "Compensating Requests Must Be Idempotent" (slide 72).
- A consequence worth stating on the page: a compensation may arrive for a step that never took
  effect, so it must be safe to run against nothing. `[derived]` from slides 74 to 76; the
  vendor sources say the same directly (W16, W17).
- **Forward recovery in practice.** Her production example is the statistics service for the
  game Halo 4: after a game, each player's statistics are stored by a separate request; on
  failure the saga is retried forward, not undone, which requires the forward requests to be
  idempotent too (slides 80 to 87). `[verified: read in source]` No numbers are on the slides.
- Her slide on two-phase commit says it does not scale, giving a message count that grows with
  the square of the participants, a coordinator that is a single point of failure, and reduced
  throughput (slide 11). `[verified: read in source]` as what the slide says. The message count
  conflicts with Gray and Lamport's linear count (written file, disagreement 2).

### T2. Shoup, "Managing Data in Microservices" (official transcript, partial)

- Splitting data across services removes the cross-entity transaction; his replacement is to
  model the action as a state machine of single-service steps joined by events, with
  compensating operations applied in reverse order when a step fails.
  `[verified: read in source]`
- His argument that this is normal, not second-rate: payments between banks, expense approvals
  and deployment pipelines are all multi-step workflows with visible intermediate states, and
  none is an atomic transaction. `[verified: read in source]`
- Asked what happens when someone reads a half-finished workflow, he answers that atomicity and
  isolation are both gone, intermediate states are visible, and the design should represent
  them openly, for instance as a pending state. `[verified: read in source]`
  **Quote for checking:** "You do not get the A or the I" (answer to the first question).
- He says no cloud service implements a distributed transaction and calls two-phase commit a
  scalability killer. `[verified: read in source]` as his statement; it is contradicted by
  sources read for the written file (disagreement 1 there). Do not repeat it as fact.

### T3. Kleppmann, "Using logs to build a solid data infrastructure" (speaker's transcript, partial)

- Defines dual writes as application code updating each store in turn, and gives two failure
  modes: two clients' writes reaching two stores in opposite orders, leaving them permanently
  different with no error raised; and the second write failing after the first succeeded.
  `[verified: read in source]`
- On the usual answer: a transaction fixes this when both writes are in one database that
  supports it; when the second write goes to a different system the ability to tie them
  together is lost; two-phase commit exists but many stores do not support it and he doubts it
  is a good idea. `[verified: read in source]`
- The damage is permanent until someone looks for and repairs mismatches, and is likely to be
  found late. `[verified: read in source]`
  **Quote for checking:** "that difference won't simply resolve itself" (closing section).
- His remedy is a single ordered log that every store consumes; a store that was down resumes
  from its recorded position. `[verified: read in source]` Queue against log is step 39's
  subject; here it matters only as the alternative to writing twice.

### T4. Richardson, "Data Consistency in Microservice Using Sagas" (abstract only)

- The InfoQ summary says the talk explains how sagas work, how they differ from traditional
  transactions, and presents a saga framework for Java. Nothing else was read. Supports no
  claim; listed as a watch option because the speaker's pattern pages (W14) were read and are
  consistent with the summary.

---

## 3. Real incidents and first-party accounts

Stated plainly: **no first-party incident report with a full mechanism and numbers could be
read for this page.** The three items below are real and first-party but small.

### I1. GitHub, 2009: a billing batch ran twice, and the undo missed some customers

- **What happened.** A monthly billing batch was processed twice. The company ran a second
  batch to void the duplicate charges and believed that had fixed it. Two days later a customer
  reported still being charged twice. `[verified: read in source]`
- **Mechanism, as far as the post gives it.** The post does not say why the batch ran twice.
  It does say why the undo was incomplete: the void batch did not cover customers whose card
  had been declined in an earlier batch and was being retried. Those were refunded by hand.
  `[verified: read in source]`
- **Fix.** Manual refunds for the missed customers and a request that customers check their
  statements. No engineering change is described. `[verified: read in source]`
- **Why it belongs on this page.** It is a compensation that was written for the common path
  and missed a state the forward action could be in. It also shows the forward action (a card
  charge) being one that cannot be rolled back, only countered by a void or refund.
  `[derived]` reading; the post itself draws no lesson. No numbers are given ("a small handful
  of users").
- **Limits.** A 150-word notice from 2009. It is not evidence about cross-service design; use
  it, if at all, as one sentence on compensations missing cases.

### I2. GitLab: an engineering rule against side effects inside a transaction

- **What it is.** A page of GitLab's developer documentation, written while the company was
  splitting its main database (see `research/shared-or-separate-database/`).
  `[verified: read in source]`
- **What it says.** A transaction block should contain only database statements. It lists
  what to keep out: queueing a background job, sending email, HTTP calls, statements on a
  different database connection, file operations. Its example wraps an email send and a
  "sent" flag in one transaction and points out that a slow mail service keeps the transaction
  open. `[verified: read in source]`
- **The cross-database case.** A transaction opened on one database's connection that touches
  records living on the other database does not cover them: those statements are not rolled
  back if the block fails. The page says they behave like third-party calls.
  `[verified: read in source]`
  **Quote for checking:** "The two statements in the transaction block are not part of the
  transaction" (last section).
- **Why it belongs.** It is a first-party statement, from a team in the middle of splitting a
  database, that code which looks transactional silently stops being so once the data is on
  two servers. No incident is described and no numbers are given.

### I3. Rails: the framework's own account of jobs and transactions

- A job queue kept in the application's own database can take part in the application's
  transaction: the job is enqueued only if the transaction commits. The guide warns that Rails
  nonetheless puts its default queue in a separate database, so that applications do not come
  to depend on this by accident and lose it silently when the queue moves.
  `[verified: read in source]`
- With a queue outside the database, a job enqueued inside a transaction may run before its
  data is visible, or be enqueued although the transaction rolls back. The recommended setting
  defers enqueueing until the transaction commits. `[verified: read in source]`
- **What it does not cover.** A crash after the commit and before the enqueue. The guide does
  not discuss it; Leach's article does (W15). `[derived]` from reading both.

---

## 4. Numbers

| ID | Number | Source, date | Context |
|----|--------|--------------|---------|
| M1 | 90 slides; 14 with no text | T1, slide page dated May 2015 | Counted from the host's slide transcript. Not a claim for the page. |
| M2 | 49:23 | T4, InfoQ page | Length of the recording as the page states it. |
| M3 | 52:47 | T2, via the earlier notes | Length as the InfoQ page states it; not re-read this session. |

No talk or incident source read for this file gives a measured number about cost, scale or
failure rate. The numbers for this page are all in the written file (N1 to N11). No number
here was seen only in a tool's digest.

---

## 5. Watch or read next

None of these was watched. Each recommendation rests on text that was read, as stated.

**Beginner friendly**

- **Randy Shoup, "Managing Data in Microservices" (T2), 52:47, video with transcript on
  InfoQ.** The saga section is about five minutes and explains the idea with payments and
  expense approvals. Recommended on the transcript, read in part. Treat his remark that nobody
  runs distributed transactions as dated.
- **Martin Kleppmann, "Using logs to build a solid data infrastructure" (T3), written version
  of a 2015 talk.** The dual-writes section is the clearest statement of this page's starting
  problem. Recommended on the speaker's transcript, read in part.

**Senior**

- **Caitie McCaffrey, "Applying the Saga Pattern" (T1), GOTO Chicago 2015, 90 slides.** Takes
  the 1987 paper to services and derives the messaging rules for steps and compensations.
  Recommended on the slide text; the recording's address was not confirmed, so link the
  slides.
- **Chris Richardson, "Data Consistency in Microservice Using Sagas" (T4), QCon San Francisco
  2017, 49:23.** Listed on the strength of the InfoQ summary and of his pattern pages (W14),
  which were read. `abstract only`: nothing in the talk itself was read.

---

## 6. Open items for the fact checker

1. **T1's event.** The slide page gives the date and the last slide names the GOTO app; the
   event name "GOTO Chicago 2015" comes from the library survey, which took it from a search
   listing. Confirm before printing the event name.
2. **T2's date and length** were taken from the `shared-or-separate-database` notes, not
   re-read from the page this session.
3. **I1** is very short. Check that the page does not make it say more than it does: it gives
   no cause for the double run and no count of customers.
4. **Slide 51 of T1** quotes the proceedings version of the saga paper on distributed
   databases. The technical report read for the written file (W1) was not searched for that
   sentence. If the page uses it, find it in a copy of the proceedings version or attribute it
   to the slide.
5. **The Twilio post-mortem** is not read. Nothing on the page may rest on it unless the owner
   reads it and records that.
6. The claim that a compensation must tolerate a step that never ran is `[derived]` here from
   T1 and stated directly in W16 and W17; cite those two.

## Could not source

- A first-party incident report where a dual write or a half-finished multi-service action
  lost or corrupted data, with mechanism, duration and numbers. The known candidates are on
  hosts that refuse (Twilio, Airbnb on Medium).
- A talk transcript by a team that ran sagas or a workflow engine in production, with numbers.
  Uber, Netflix and DoorDash material is on refusing hosts.
- Any official transcript of a saga talk. T1 has slides only; T4 has a summary only.
