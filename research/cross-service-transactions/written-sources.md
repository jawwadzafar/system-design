# Research notes: "How do you change two systems at once?" (written sources)

Researcher pass over written sources for step 34 of the path (slug `cross-service-transactions`),
a decision page: when one business action must change data owned by more than one service or
database, how to keep the changes consistent, and what each way costs. Talks, slides and
first-party accounts of things going wrong are in the companion file `talks-and-incidents.md`; its
IDs (T-rows, I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. One PDF (W1) is a scan with no
text layer; its twenty page images were read directly. Eight web searches were used only to find
candidates; nothing is cited from a search digest. Where only part of a document was read the
level is `partial read` and the row says which part. Diagrams and charts did not survive text
extraction: nothing that lives only in a picture is cited. This matters for W4 and W6, whose
latency charts were not seen; only what their prose states is used. Downloads went to a new
scratch folder made for this page.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and none against the paths used: `www.cs.princeton.edu`,
  `www.cidrdb.org`, `research.google`, `learn.microsoft.com`, `docs.aws.amazon.com`,
  `www.postgresql.org`, `dev.mysql.com`, `microservices.io`, `seata.apache.org`, `vitess.io`,
  `brandur.org`, `dbmsmusings.blogspot.com`, `docs.temporal.io`, `www.usenix.org`,
  `www.infoq.com`.
- `temporal.io`: its file sets content signals that say yes to search, AI input and AI training.
  Read.
- `martin.kleppmann.com`: a preamble that explains content signals and then sets no value and no
  rule for anyone. Under the project's rule that is not a refusal.
- `static.googleusercontent.com` (where `research.google` serves the Spanner PDF) and
  `dropbox.tech`: the robots address answers not-found, so there is no robots file.
- `www.cockroachlabs.com`: has a block for AI clients by name that begins by allowing the whole
  site and then disallows certain folders (among them `/pdf/`, `/slides/`, `/search/`, tag and
  category listings). Under the project's ruling that refuses those folders only. One blog post
  was read (W6); nothing under a disallowed folder was opened.
- `zapier.com`: names AI clients and disallows only its application folder for them; its content
  signals say yes to all three uses. The blog post (W20) was read.
- **Refused, not fetched:** `debezium.io` (content signal says no to AI training, and AI clients
  are disallowed by name for the whole site; under the project's rule no copy of its
  documentation in the authors' repository is read either). `medium.com` and
  `netflixtechblog.com` (AI clients disallowed by name for the whole site). `queue.acm.org`
  answered 403 to the robots request. See X1 to X4.

One thing to record about W17: the Temporal documentation page carries a paragraph addressed to
automated clients, inviting them to call a search endpoint and a feedback endpoint. It is text on
a web page and was treated as data. Neither endpoint was called.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say distributed transaction, global transaction, atomic commit, cross-shard
transaction. These notes use "two-phase commit" for the protocol, "coordinator" and
"participant" for its roles (sources also say transaction manager and resource manager, or leader
and worker), "saga" for a sequence of local transactions with compensations, "compensation" for
the undoing step, and "outbox" for a table of messages written in the same local transaction as
the business rows. Spelling is British; product names and SQL keep their own spelling.

**What earlier notes already hold, and is not repeated here.**

- `research/agreement/written-sources.md`, section 2.7 (items 49 to 54): the two-phase commit
  protocol in outline, why it blocks when the coordinator fails after everyone has prepared, how
  atomic commit differs from consensus, Paxos Commit, three-phase commit, and the message count
  (its N19). Those rest on Gray and Lamport (its W14) and Kleppmann's Cambridge notes (its W15),
  both `partial read` there. They are reused below as R1 and R2 and were not re-opened.
- `research/transactions/written-sources.md`: what a local transaction promises; isolation
  levels; Gray's 1981 remark that a committed transaction can only be changed by a compensating
  one (its S2).
- `research/idempotency/written-sources.md`: idempotency keys, Brandur Leach's "atomic phases"
  around a call to a foreign system (its S5), and why queues deliver more than once.
- `research/shared-or-separate-database/`: what an own database per service costs, including
  Shoup's talk (its T1), re-read here for its saga section only (T2 in the talks file).
- `research/denormalise/talks-and-incidents.md`: Kleppmann's dual-writes talk (its T2), re-read
  here in the same section (T3 in the talks file).

**What this page must not decide.** How isolation levels work inside one database (building
block), how consensus works (20 and 37), idempotency in depth and delivery guarantees (40 and
48), queue or log (39), service boundaries (45), distributed locks (35). They appear below only
where a source draws the boundary.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W21 (twenty-one), plus T1 to T3 and I1 to I3 in the talks file. The gate (three) is met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | Sagas (technical report CS-TR-070-87; the paper later appeared at SIGMOD 1987) | Hector Garcia-Molina, Kenneth Salem (Princeton University) | dated 7 January 1987 | https://www.cs.princeton.edu/techreports/1987/070.pdf (the authors' department) | 1 | `full text read` | All twenty scanned pages, read as page images: abstract, sections 1 to 10, references. This is the technical report, not the proceedings version; the two may differ in wording. Its one figure (a small text drawing of a parallel saga) was seen. |
| W2 | Life beyond Distributed Transactions: an Apostate's Opinion | Pat Helland (then at Amazon; the paper says the views are personal) | CIDR 2007 | https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf (the conference's own copy) | 1 | `partial read` | Abstract and opening of section 1; the opening of section 2; section 3 from "Messaging across entities" through "Messages versus Methods"; the first part of section 5 (retries and idempotence); all of section 6 (uncertainty, tentative operations, confirmation and cancellation); section 7. Not read: most of sections 1, 2 and 4, the rest of 5. The 2016 ACM Queue revision was not read (X4). |
| W3 | Spanner: Google's Globally-Distributed Database (OSDI '12) | James C. Corbett, Jeffrey Dean and others (Google) | October 2012 | https://research.google/pubs/spanner-googles-globally-distributed-database-2/ (PDF served from Google's static host) | 1 | `partial read` | The paragraph in section 2 on why general transactions were supported; the read-write transaction protocol in section 4.2.1; Table 4 and the paragraph that explains it; the set-up paragraph of 5.2. Not read: TrueTime, the rest of the design, F1 case study, related work. Figures not seen. |
| W4 | Distributed Transactions at Scale in Amazon DynamoDB (USENIX ATC '23) | Joseph Idziorek, Alex Keyes, Colin Lazier, Somu Perianayagam, Prithvi Ramanathan, James Christopher Sorenson III, Doug Terry, Akshat Vig (Amazon Web Services) | July 2023 | https://www.usenix.org/system/files/atc23-idziorek.pdf (USENIX open access) | 1 | `partial read` | Abstract; section 1 through the list of design choices; 3.3 (write protocol) opening; the recovery and fault tolerance section; 5.1 to 5.3 prose. Not read: section 2 (API), 3.4 onward in detail, section 4 (optimisations), 5.4 onward, related work beyond one paragraph. Figures 3 to 10 not seen; only the prose statements about them are used. |
| W5 | Cross shard transactions at 10 million requests per second | Daniel Tahara (Dropbox) | 9 November 2018 | https://dropbox.tech/infrastructure/cross-shard-transactions-at-10-million-requests-per-second | 1 | `full text read` | The whole post. Its diagrams were not seen. |
| W6 | Parallel Commits: An atomic commit protocol for globally distributed transactions | Nathan VanBenschoten (Cockroach Labs) | 7 November 2019 | https://www.cockroachlabs.com/blog/parallel-commits/ | 1 (vendor, for what its own database does) | `partial read` | The introduction, "The problem with two-phase commit", and the two experiment paragraphs with their figure captions. Not read: the related-work survey in detail, the protocol's design, the verification section. Charts not seen. |
| W7 | Vitess documentation, "Distributed Transactions in Vitess" | Vitess project | v24.0 (stable) docs as served | https://vitess.io/docs/reference/features/distributed-transaction/ (redirects to the v24.0 path) | 1 | `partial read` | Overview, transaction modes, when to use, isolation, configuration, MySQL prerequisites, and the start of monitoring. The rest (metrics, critical failure handling if any) not read. |
| W8 | PostgreSQL documentation: `PREPARE TRANSACTION`; "Two-Phase Transactions"; the `max_prepared_transactions` entry in "Resource Consumption" | PostgreSQL Global Development Group | "current" docs as served | https://www.postgresql.org/docs/current/sql-prepare-transaction.html ; https://www.postgresql.org/docs/current/two-phase.html ; https://www.postgresql.org/docs/current/runtime-config-resource.html | 1 | `full text read` of the first two pages; `partial read` of the third (that one entry) | As stated. The version number was not captured from the page text. |
| W9 | MySQL 8.4 Reference Manual, "XA Transactions" and "Restrictions on XA Transactions" | Oracle | 8.4 manual as served | https://dev.mysql.com/doc/refman/8.4/en/xa.html ; https://dev.mysql.com/doc/refman/8.4/en/xa-restrictions.html | 1 | `partial read` of the first (the overview down to the roles of resource manager and transaction manager); `full text read` of the second | As stated. |
| W10 | Online Event Processing: Achieving consistency where distributed transactions have failed (Communications of the ACM 62(5); also ACM Queue) | Martin Kleppmann, Alastair R. Beresford, Boerge Svingen | 2019 | https://martin.kleppmann.com/papers/olep-cacm.pdf (first author's own copy) | 1 | `partial read` | The introduction; "Heterogeneous distributed transactions are problematic"; "Building upon event logs" through the two-systems example; the aside on exactly-once; "Atomicity and enforcing constraints" through step 6 of the payment example. Not read: the rest. Figures not seen. The journal's and Queue's own pages were not tried (Queue refuses; see X4). |
| W11 | Azure Architecture Center, "Saga distributed transactions pattern" | Microsoft | page says last updated 2026-11-07 | https://learn.microsoft.com/en-us/azure/architecture/patterns/saga | 1 (vendor guidance) | `full text read` | The whole page body. Diagrams not seen. |
| W12 | Azure Architecture Center, "Compensating Transaction pattern" | Microsoft | page says last updated 2026-04-20 | https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction | 1 (vendor guidance) | `full text read` | The whole page body including the Azure example. Diagrams not seen (the page also carries a prose description of each). |
| W13 | AWS Prescriptive Guidance, cloud design patterns: "Transactional outbox pattern", "Saga orchestration pattern", "Saga choreography pattern" | Amazon Web Services | undated | https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html ; `.../saga-orchestration.html` ; `.../saga-choreography.html` | 1 (vendor guidance) | `partial read` | Outbox: intent, motivation, applicability, issues, and the implementation section through the change-data-capture option; sample code not read. Orchestration: "Issues and considerations" only. Choreography: "Applicability" and "Issues and considerations". |
| W14 | microservices.io pattern pages: "Transactional outbox" and "Saga" | Chris Richardson | undated | https://microservices.io/patterns/data/transactional-outbox.html ; https://microservices.io/patterns/data/saga.html | 2 | `partial read` | Outbox: context, problem, forces, solution, result context (to the start of the duplicate-message issue). Saga: "Resulting context" only. |
| W15 | Transactionally Staged Job Drains in Postgres | Brandur Leach (personal site; he worked at Stripe at the time, per the idempotency notes) | 20 September 2017 | https://brandur.org/job-drain | 2 | `full text read` | The whole article. Its diagrams not seen. |
| W16 | Apache Seata documentation, "Seata TCC Mode" | Apache Seata project | v2.6 docs | https://seata.apache.org/docs/user/mode/tcc/ | 1 | `partial read` | Overview, advantages, disadvantages, use cases, overall mechanism. "Basic usage" and its code not read. The developer guide it points to (on empty rollback and hanging) not opened. |
| W17 | Temporal documentation: "Temporal Workflow" and "Activity Definition"; Temporal blog, "Saga compensating actions design pattern" | Temporal Technologies; blog by Emily Fortuna | docs as served; blog 2 May 2023 | https://docs.temporal.io/workflows ; https://docs.temporal.io/activity-definition ; https://temporal.io/blog/compensating-actions-part-of-a-complete-breakfast-with-sagas | 1 (vendor, for what its own product does) | `partial read` | Workflow page: the introduction and "How Workflow replay works"; several bulleted lists were dropped by my text filter. Activity page: the "Idempotency" section only. Blog: the opening and the section on the ordering of compensations; the code and the rest not read. |
| W18 | AWS Step Functions Developer Guide, "Choosing workflow type in Step Functions" | Amazon Web Services | undated | https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html | 1 (vendor) | `partial read` | The two opening paragraphs on Standard and Express workflows and the rows of the comparison table on maximum duration and execution semantics. |
| W19 | It's Time to Move on from Two Phase Commit | Daniel Abadi (University of Maryland; personal blog) | 25 January 2019 | https://dbmsmusings.blogspot.com/2019/01/its-time-to-move-on-from-two-phase.html | 2 | `partial read` | From the top through "The problems with 2PC" and the first paragraphs of "It's time to move on". His proposed alternative (the second half) not read. |
| W20 | Lessons from using the outbox pattern at scale | Sugat Mahanti (Zapier) | 30 March 2026 | https://zapier.com/blog/lessons-from-using-outbox-pattern-at-scale | 1 (first-party) | `partial read` | From the top through "The downsides" and the first paragraph of "The path forward". The end of the post not read. |
| W21 | Saga Orchestration for Microservices Using the Outbox Pattern (InfoQ article) | Gunnar Morling | date not captured | https://www.infoq.com/articles/saga-orchestration-outbox/ | 2 | `partial read` | The "Key Takeaways" box and the first two paragraphs only. Used for one sentence (2.5). The article describes a tool whose own site refuses AI clients (X1); it is a separate article on a separate host, not a copy of that site's documentation. **Flagged for the owner** in case that reading is too generous. |
| R1 | Consensus on Transaction Commit | Jim Gray, Leslie Lamport | 2004 | as logged in `research/agreement/written-sources.md` (its W14) | 1 | reused: `partial read` by the `agreement` researcher | Not re-opened. Carries the protocol outline, the blocking argument and the message count. |
| R2 | Distributed Systems lecture notes, University of Cambridge | Martin Kleppmann | 2021 | as logged in `research/agreement/written-sources.md` (its W15) | 2 | reused: `partial read` by the `agreement` researcher | Not re-opened. |
| R3 | Implementing Stripe-like Idempotency Keys in Postgres | Brandur Leach | 2017 | as logged in `research/idempotency/written-sources.md` (its S5) | 2 | reused: `partial read` by the `idempotency` researcher | Not re-opened. Only as a pointer: its "atomic phases" are the same idea as steps of a saga around a foreign call. |
| X1 | Debezium documentation (outbox event router; change data capture connectors) | Debezium project | - | `debezium.io` | 1 | `could not access` | Robots file refuses AI clients by name for the whole site and signals no to AI training. Nothing fetched; the authors' repository copy was not read either, by rule. Supports no claim. |
| X2 | Netflix Conductor announcement and later posts | Netflix | - | `netflixtechblog.com` | 1 | `could not access` | Robots file disallows AI clients by name for the whole site. Nothing fetched. |
| X3 | "Avoiding Double Payments in a Distributed Payments System" | Airbnb Engineering | 2019 (from memory) | on `medium.com` | 1 | `could not access` | Robots file disallows AI clients by name for the whole site. Nothing fetched. Content is model memory and supports no claim. |
| X4 | Life beyond Distributed Transactions (ACM Queue revision, 2016); Online Event Processing (ACM Queue version) | Pat Helland; Kleppmann and others | 2016; 2019 | `queue.acm.org` | 1 | `could not access` | The host answered 403 to the robots request, as in earlier steps. The CIDR copy (W2) and the first author's copy (W10) were read instead. |
| X5 | "Conducting Better Business with Uber's Open Source Orchestration Tool, Cadence" | Uber Engineering | - | `www.uber.com/blog/...` | 1 | `could not access` | Robots file has no AI rule, but the one request for the article answered 406 with no body. Treated as a refusal; not retried. |
| X6 | Temporal case study on Coinbase | Temporal Technologies | - | a `temporal.io` case-study address returned by a search | 1 (vendor-hosted) | `could not access` | The address answered 404. Seen only as a search listing. Supports no claim. |
| B1 | Designing Data-Intensive Applications (chapter on distributed transactions, XA, and its argument for logs over two-phase commit) | Martin Kleppmann | 2017; 2nd ed. 2026 | https://dataintensive.net/ | 2 | `model memory` | Not opened. Paid. Supports no claim. |
| B2 | Microservices Patterns (chapter 4, sagas and countermeasures) | Chris Richardson | 2018 (from memory) | - | 2 | `model memory` | Not opened. Paid. W14 points to its section 4.3 for the countermeasures; W11 lists the same set. |
| B3 | Building Microservices, 2nd ed. (chapter on workflow and sagas); Software Architecture: The Hard Parts (saga chapter) | Sam Newman; Ford, Richards, Sadalage, Dehghani | 2021 | see `research/library-survey.md` | 2 | `model memory` | Not opened. Paid. Support no claim. |

---

## 2. Findings

### 2.1 Why one local transaction no longer covers it

1. **A transaction's promise stops at the database's edge.** GitLab's own engineering guideline
   shows a transaction block wrapped around rows that live on a different database connection and
   says those statements are simply not part of the transaction and are not rolled back with it
   (I2 in the talks file). Microsoft's guidance: within one service and one database the usual
   guarantees hold; they are not directly available across several independently managed stores
   (W11). `[verified: read in source]`
2. **The naive answer is to write to both systems in turn, a "dual write".** AWS defines it as
   an application writing to two different systems, for instance a database row and a
   notification to other services, and says a failure of either can leave them inconsistent
   (W13). `[verified: read in source]`
3. **Two different things go wrong with a dual write.** (a) *Partial failure*: one write lands
   and the other does not. AWS spells out both directions: the database commits and the event is
   never sent, so downstream never learns; or the event is sent and the database write fails or
   rolls back, so downstream acts on something that did not happen (W13). (b) *Order*: two
   concurrent requests can reach the two systems in opposite orders, so each system ends with a
   different final value and no error is raised (W10; T3 in the talks file).
   `[verified: read in source]`
4. **Neither order of the two writes is safe.** Sending the message inside the open transaction:
   a fast consumer runs before the commit and cannot find the row, and if the transaction rolls
   back the message describes nothing. Sending after the commit: the process can crash between
   the two, the row exists and the work is never done, and nothing signals it (W15; W14 states
   the same pair). `[verified: read in source]`
   **Quote for checking:** "you almost certainly won't notice when it happens" (W15).
5. **The inconsistency is permanent, not "eventual".** Kleppmann's point in the talk version:
   two stores left with different values by a race or a partial failure do not converge on their
   own; someone has to find and repair the mismatch (T3). `[verified: read in source]`
6. **A network call inside a database transaction has a second cost.** The transaction, and the
   locks it holds, stay open for as long as the remote call takes; GitLab's guideline lists
   queueing a background job, sending mail and HTTP calls among the things to keep out of a
   transaction block (I2). `[verified: read in source]`

### 2.2 Two-phase commit: where it is used and what it costs

The protocol outline and the blocking argument are in the `agreement` notes (items 49 to 54, on
R1 and R2). Added here: where it is used, and its measured cost.

7. **The cross-vendor form is XA.** MySQL's manual: its implementation follows the X/Open XA
   specification; a global transaction is made of branches, each a local transaction in one
   resource manager (a database server is one), coordinated by a transaction manager so that all
   commit or all roll back (W9). PostgreSQL offers the same building blocks as three commands
   and says it follows the XA model without some rarely used parts (W8).
   `[verified: read in source]`
8. **The database vendors themselves warn application writers off it.** PostgreSQL: the prepare
   command is meant for an external transaction manager, not for applications; a prepared
   transaction keeps its locks, stops vacuum reclaiming storage, and survives the session that
   made it, so one that is forgotten does damage; the feature is off by default (the limit on
   prepared transactions defaults to zero) and the docs advise leaving it off unless a
   transaction manager is in place (W8). `[verified: read in source]`
   **Quote for checking:** "Unless you're writing a transaction manager, you probably shouldn't
   be using PREPARE TRANSACTION" (W8).
9. **XA's own limits.** MySQL's manual lists restrictions: InnoDB only; not usable with
   replication filters; unsafe with statement-based replication; and a documented known issue
   where a break during a one-phase XA commit can leave the binary log and the storage engine
   out of step (W9). Kleppmann, Beresford and Svingen: transactions across products from
   different vendors can use only what every participant supports; XA blocks if the application
   process fails during prepare, and gives no deadlock detection across participants; many
   systems one wants to include (they name search indexes) do not support it at all (W10).
   `[verified: read in source]`
10. **The distinction that organises the whole topic** (W10): *homogeneous* distributed
    transactions, where every participant runs the same database software, have worked;
    *heterogeneous* ones, across different products, remain a problem. The first-party evidence
    read here fits that: every successful use below is inside one database system.
    `[verified: read in source]` for the distinction; the second sentence is `[derived]`.
11. **Inside distributed databases, two-phase commit is routine, made tolerable by replicating
    the coordinator's state.** Spanner runs it across Paxos groups: each participant logs its
    prepare through its group, the coordinator logs the commit through its group; the authors
    say running it over Paxos "mitigates the availability problems" (W3). CockroachDB describes
    its commit as a variation of two-phase commit with the transaction record replicated by
    consensus, so a crashed coordinator does not strand the participants (W6). DynamoDB uses a
    two-phase protocol with a coordinator that records each transaction in a durable ledger;
    recovery managers scan the ledger for stalled transactions and hand them to a new
    coordinator, and it is safe for two coordinators to finish the same transaction because
    storage nodes ignore duplicate writes (W4). `[verified: read in source]`
12. **Spanner's authors chose to offer it despite the cost.** They note that some had called
    general two-phase commit too expensive to support, and reply that it is better to let
    programmers deal with performance problems from overusing transactions when they appear
    than to make everyone code around their absence (W3). `[verified: read in source]`
13. **Retrofitting it onto a sharded MySQL fleet: Dropbox.** Its metadata store places related
    data on one shard so most transactions are local; the cases that could not be co-located (a
    share between two users on different shards) had forced application teams to build their own
    workarounds. Dropbox added cross-shard transactions with a modified two-phase commit: a
    durable transaction record written first and updated at the decision point, so a failed
    leader's transaction can simply be aborted by anyone who finds the record still pending, and
    a reader needs to consult at most one other node. The costs they name: extra writes per
    participant, a longer critical section and so more lock contention, and a check on every
    read for pending cross-shard state (W5). `[verified: read in source]`
14. **Dropbox's conditions for it working.** Only 5 to 10% of its transactions crossed shards;
    a strongly consistent cache absorbed upwards of 95% of reads, which hid most of the read
    penalty; and in many cases the new transactions replaced costlier application-level
    protocols. The post says plainly that without those conditions applications might not have
    tolerated the added latency and contention (W5). `[verified: read in source]`
    **Quote for checking:** "it is not a silver bullet for those looking to improve their
    consistency guarantees" (W5).
15. **What it took to trust it.** A randomised test harness with fault injection, run for what
    the post calls multiple years of CPU time, found several bugs including a dropped error and
    a flaw in the read-filtering protocol; a shadow mode ran the extra coordination in
    production before any real cross-shard commit (W5). `[verified: read in source]`
16. **Atomic is not the same as isolated.** Vitess documents that its two-phase mode makes a
    cross-shard commit all-or-nothing but does not isolate it: a query across shards can see
    some shards committed and others not yet. It also needs semi-synchronous replication, and
    advises designing the sharding scheme so cross-shard updates are rare. Its default mode is
    best-effort multi-shard commit with no atomicity (W7). `[verified: read in source]`
17. **The second cost, beyond blocking.** Abadi calls it "cloggage": between voting yes and
    learning the outcome a participant must hold off every conflicting transaction, and those
    hold off others; he sums the damage as latency, throughput, scalability and availability
    (W19). Helland, from experience, says projects that tried distributed transactions at scale
    foundered on performance cost and fragility (W2). `[verified: read in source]` as their
    stated views; neither gives measurements.

Measured costs are in section 3 (N1 to N5).

### 2.3 Sagas

18. **The original definition.** Garcia-Molina and Salem were solving a single-database
    problem: a long-lived transaction (hours or days) holds locks and delays everything that
    touches the same data. If the work can be written as a sequence of ordinary transactions
    T1..Tn that may interleave with others, each with a compensating transaction Ci, the system
    promises one of two outcomes: all of T1..Tn run, or some prefix T1..Tj runs followed by
    Cj..C1 (W1, abstract and section 1). `[verified: read in source]`
    **Quote for checking:** "either all the transactions in a saga are successfully completed
    or compensating transactions are run to amend a partial execution" (W1).
19. **The name and the scope.** The acknowledgements credit Bruce Lindsay with the name. The
    report discusses sagas in one database system; applying the idea across services came later
    (W1; T1 in the talks file quotes the proceedings version saying they can be implemented in a
    distributed database). `[verified: read in source]`
20. **Compensation is semantic, not a restore.** A compensating transaction undoes the step's
    effect from the business's point of view; it cannot put back the old value, because other
    transactions may have changed the data in between. Their example: cancelling a seat
    decrements the count of reservations; it does not write back the earlier count (W1, section
    1). Microsoft says the same and adds that business rules may apply, such as a cancelled
    flight not earning a full refund (W12). `[verified: read in source]`
21. **Sagas give up isolation, by design.** The paper states it as a difference from nested
    transactions: at the outer level full atomicity is not provided and sagas may see one
    another's partial results (W1, section 1). `[verified: read in source]`
    **Quote for checking:** "sagas may view the partial results of other sagas" (W1).
22. **Two ways to recover.** *Backward*: run the compensations in reverse. *Forward*: resume
    from a save point and finish the missing steps; with a save point at every step and no
    voluntary aborts, compensations are never needed, on the assumption that every step
    eventually succeeds if retried enough (W1, sections 4 and 5 and the footnote).
    `[verified: read in source]`
23. **What a compensation cannot undo.** The authors' example of the irreversible is firing a
    missile. For actions that are hard but not impossible to reverse they suggest a
    counter-action: a second letter explaining the first, a stop-payment for a printed cheque
    (W1, section 9). Microsoft's guidance adds the design rule: identify irreversible steps and
    place them after every check that could fail (W12); its saga page names that step the pivot,
    with compensable steps before it and retryable (idempotent) steps after it (W11).
    `[verified: read in source]`
24. **What if a compensation itself fails.** The paper: the system is stuck, able neither to
    abort nor to complete; the options are an alternative block of code or a person repairing
    and re-running the step, and meanwhile the saga holds no locks (W1, section 6). Microsoft:
    compensations can fail, so record progress, make each step an idempotent command so it can
    be repeated, and raise an alert for a person when retries run out (W12).
    `[verified: read in source]`
    **Quote for checking:** "it cannot abort the transaction nor can it complete it" (W1).
25. **A saga needs its own durable record.** In the paper a saga execution component logs every
    saga command before acting, and after a crash reads the log to find sagas with no end
    record. Built on top of an existing database, the same information goes into tables written
    inside each step's transaction, and a daemon scans them after a crash and periodically
    (W1, sections 4 and 7). This is the ancestor of both the orchestrator and the workflow
    engine. `[verified: read in source]`; the last sentence is `[derived]`.
26. **Design advice from the paper that still applies.** Keep data passed between steps in the
    database, not in the program's memory: money withdrawn in step one and deposited in step
    three should sit in a visible "in transit" place in between, or an audit running between
    the steps will find it missing (W1, section 9). `[verified: read in source]`
27. **Orchestration and choreography.** *Choreography*: each service's local transaction
    publishes an event that triggers the next; no extra component, but the flow is hard to
    follow as steps are added, services can come to depend on one another in a cycle, and
    timeouts and retries must be built into every participant. *Orchestration*: one component
    tells each participant what to do, holds the state and runs the compensations; clearer for
    longer flows, at the price of building and running that component, which is one more thing
    that can fail (W11, W13). AWS advises choreography for few participants (W13).
    `[verified: read in source]`
28. **The anomalies the missing isolation allows**, as Microsoft lists them: lost updates (one
    saga overwrites another's change), dirty reads (reading a change a saga has made but may
    yet compensate), and non-repeatable reads between steps (W11). AWS names stale data from
    concurrent sagas (W13). `[verified: read in source]`
29. **Countermeasures**, as listed by Microsoft and attributed by Richardson's page to his
    book: a semantic lock (a flag on the record saying a saga is in progress), commutative
    updates, reordering so that risky updates happen in retryable steps, re-reading a value
    before updating it, a version record, and choosing the mechanism by business risk, with a
    distributed transaction kept for the high-risk cases (W11; W14 for the attribution).
    `[verified: read in source]` The underlying book is at `model memory` (B2).
30. **A saga step has the dual-write problem inside it.** Each participant must update its
    database and send the next message as one unit; both pattern sources say so and point to
    the outbox (W13, W14). `[verified: read in source]`
31. **When a saga is the wrong tool** (W12): when retries alone would do because failures are
    transient; and when the system cannot tolerate temporary inconsistency or compensation
    cannot restore a valid state, in which case the guidance says to use an atomic transaction.
    `[verified: read in source]`
32. **Prefer going forward.** Microsoft's example retries first, then tries an alternative (a
    different hotel), then asks a person, and compensates only when progress is impossible
    (W12). `[verified: read in source]`

### 2.4 Tentative operations: try, confirm, cancel

33. **The idea, in Helland's terms.** Without distributed transactions, one party asks another
    to accept uncertainty: a tentative operation that reserves something and can later be
    confirmed or cancelled. The uncertainty that a database would hold as a lock is held
    instead in business data, such as reserved inventory or an allocation against a credit
    line. He calls the pattern workflow, built from two-party agreements (W2, section 6).
    `[verified: read in source]`
    **Quote for checking:** "The uncertainty of the outcome is held in the business semantics
    rather than in the record lock" (W2).
34. **As a framework feature.** Apache Seata's TCC mode maps the three operations onto the two
    phases: try checks and reserves, confirm does the real work, cancel releases the
    reservation. The service writes all three itself. The docs give the benefit as independence
    from the database and control over how much is held and for how long, and the cost as being
    intrusive and comparatively complex to design. They name three implementation problems that
    a separate guide addresses: idempotence, a cancel arriving with no try ("empty rollback"),
    and a try arriving after its cancel ("hanging") (W16). `[verified: read in source]` for
    what the page says; the linked guide was not opened, so how those are solved is unverified.
35. **How it differs from a saga.** `[derived]` from W1, W2 and W16: a saga step commits real
    work and undoes it later if needed, so other readers can see the work in between; a try
    commits only a reservation, so what others see is "held", not "done". The price is a third
    operation per participant and a reservation that must expire or be cancelled.

### 2.5 The outbox, and change data capture

36. **The pattern.** In the same local transaction that changes the business rows, insert a row
    describing the message into an outbox table. A separate relay reads committed rows and
    sends them to the broker, deleting or marking each only after the broker accepts it (W13,
    W14, W15). `[verified: read in source]`
37. **Why it works.** The transaction's atomicity covers both rows, so the message exists if and
    only if the change committed; isolation hides the row from the relay until commit; a relay
    that dies mid-send starts again from the rows still present (W15). `[verified: read in
    source]`
38. **What it does not give.** Delivery is at least once: the relay can send and crash before
    recording that it did, so consumers must tolerate duplicates (W13, W14, W15). Order needs
    care: AWS says events must go out in the order the database was updated; Richardson says
    order must hold across several instances updating the same entity (W13, W14).
    `[verified: read in source]`
39. **Reading the database's change stream instead of a table.** AWS describes the variant:
    some databases publish item-level changes, and a consumer of that stream sends the
    notifications, saving the extra table (its example is DynamoDB Streams) (W13). Morling's
    article states that the outbox fed by change data capture avoids unsafe dual writes (W21,
    key takeaways only). `[verified: read in source]` The best-known open-source tool for this
    could not be read (X1), so nothing here describes how log-based capture from a relational
    database is configured or what it costs to run.
40. **A staging table is not a queue.** Leach separates the two: workers that lock and take
    jobs directly from a database table scale poorly on a loaded PostgreSQL, where long-running
    transactions slow the search for a lockable job; the staging table is drained in batches
    into a store built for competing workers (W15). `[verified: read in source]` Queue against
    log belongs to step 39.
41. **Frameworks now encode the after-commit rule.** Rails documents a setting that defers
    enqueueing a job until the surrounding transaction commits, and warns that relying on the
    job queue sharing the application's database is fragile because the guarantee disappears
    silently if the queue is moved (I3 in the talks file). `[verified: read in source]` Note
    the limit: deferring until after commit removes the "ran too early" and "rolled back"
    failures but not the crash between commit and enqueue that W15 describes. `[derived]`
42. **A first-party account with a number.** Zapier put a local on-disk outbox in front of
    Kafka so its event intake kept accepting events through broker slowness and outages. It
    states that this was not the textbook pattern: the atomic step was the local write, not a
    business row plus a message. It needed sharding into 50 database files per instance and
    per-file locks to stop write contention, handled about fifteen thousand events a second at
    peak, and is now being replaced; the downsides named are slow recovery after a backlog,
    deployment constraints from the attached disk, and that disk as a point of failure (W20).
    `[verified: read in source]`
43. **The log-first alternative.** Kleppmann and co-authors go further than an outbox: write
    the event to a log first and let the database, the search index and anything else apply it
    in log order, so there is one atomic append instead of several writes; a consumer that
    writes to an outside store still processes at least once and relies on idempotence (W10).
    `[verified: read in source]` The cost they accept is that the stores lag the log; whether
    that is tolerable belongs to step 38 (read-your-writes) and step 39.

### 2.6 Workflow engines

44. **What the vendors say an engine does.** Temporal: a workflow is ordinary code; every step
    it takes is recorded in an event history; after a crash the code is run again from the
    start and fed the recorded results, so finished steps are not repeated; it says workflows
    can run for years (W17). AWS Step Functions: Standard workflows run up to one year with
    exactly-once execution of each step unless a retry is configured; Express workflows run up
    to five minutes with at-least-once execution, and are recommended for idempotent actions
    (W18). `[verified: read in source]` These are vendor descriptions, not measurements.
45. **The engine does not remove the need for idempotent steps.** Temporal's own docs: an
    activity that finished but whose worker crashed before reporting is run again; they give a
    duplicate card charge as the consequence and recommend every activity be idempotent (W17).
    `[verified: read in source]`
    **Quote for checking:** "Because Activities may be retried, these functions may be executed
    more than once" (W17).
46. **Register the compensation before the step, and make it tolerate a step that never ran.**
    Temporal's blog: if the step fails ambiguously after taking effect and its compensation was
    to be registered only on success, nothing undoes it; so add the compensation first and
    write it to check whether there is anything to undo (W17). The same requirement appears in
    Seata's "empty rollback" (W16). `[verified: read in source]`
47. **No first-party adoption account could be read.** Uber's, Netflix's and Airbnb's posts
    are on hosts that refused (X2, X3, X5). The page should present engines from the vendor
    documentation only and say so. `[verified]` as a statement about access.

### 2.7 Avoiding the problem

48. **Keep what must change together in one place.** Helland's model: an entity is the unit
    that can always be updated atomically; nothing is updated atomically across entities, so
    design entities around what must be consistent, and connect them with messages (W2).
    Dropbox co-locates related data on one shard for the same reason, and Vitess advises
    designing the sharding scheme to keep cross-shard updates rare (W5, W7). The saga paper
    says a database laid out as loosely coupled components makes long transactions fall apart
    naturally into steps (W1, section 9). `[verified: read in source]`
49. **The other way out is a database that does the distributed transaction for you** (W3, W4,
    W6): one logical database, many machines, two-phase commit hidden inside. That is "one
    database" from the application's point of view and its cost is in N1 to N3.
    `[derived]` framing; the facts are verified in 2.2.
50. **The link to step 23.** An own database per service is what creates this page's problem;
    AWS's and Microsoft's guidance both introduce sagas as the price of that choice (W11, W13),
    as the `shared-or-separate-database` notes already record. `[verified: read in source]`

### 2.8 Idempotent steps as the common base

51. Every approach above ends at the same requirement. Two-phase commit recovery re-sends
    decisions and DynamoDB relies on storage nodes ignoring duplicates (W4). Saga steps and
    compensations are retried (W11, W12, W13). Outbox relays deliver at least once (W13, W14,
    W15). Workflow activities are retried (W17). Helland: applications at scale end up making
    all message handling idempotent, usually after first being bitten (W2, section 3 and its
    footnote). `[verified: read in source]` How to make a step idempotent is step 40's subject.

---

## 3. Numbers

Only numbers read in the source text this session, with conditions.

| ID | Number | Source, date | Conditions |
|----|--------|--------------|------------|
| N1 | Two-phase commit latency in Spanner by number of participants, mean and 99th percentile in milliseconds: 1 participant 17.0 and 75.0; 2 participants 24.5 and 87.6; 50 participants 42.7 and 93.7; 100 participants 71.4 and 131.2; 200 participants 150.5 and 320.3 | W3, Table 4, October 2012 | Experiments across 3 zones with 25 spanservers each; means over 10 runs (the table also gives standard deviations, which are large for the 99th percentile). The authors' reading: reasonable up to 50 participants, rising noticeably at 100. Other rows (5, 10, 25) exist and were read. |
| N2 | A transactional write in DynamoDB takes about 4 times the latency of a plain write; a transactional read slightly under 2 times a plain consistent read | W4, section 5.3, July 2023 | Single-operation transactions against single-item operations; 100 thousand requests a second for each API; 900-byte items; uniform keys; at both the 50th and 99th percentile per the prose. Absolute latencies are only in charts that were not seen. |
| N3 | Scaling the transaction load from 100 thousand to 1 million operations a second leaves median latency essentially unchanged, with a slight rise at the 99th percentile | W4, section 5.1 | Three operations per transaction; 900-byte items; the rise is attributed to garbage collection on coordinators. Prose only. |
| N4 | At Dropbox, 5 to 10% of transactions involve more than one shard; a cache absorbs upwards of 95% of reads; staging commits as raw mutations cut write amplification by up to 95% against a naive full-copy design; the system served more than 10 million requests a second over thousands of MySQL nodes | W5, November 2018 | The author's figures for Dropbox's metadata store. No latency figures for the cross-shard path are given. |
| N5 | In CockroachDB before version 19.2, a transaction spanning ranges took twice the latency of one consensus write; as round-trip time between nodes grew, client latency grew at twice that rate, and at the same rate with the new protocol | W6, November 2019 | Vendor's own experiments: TPC-C New Order on three machines with artificially varied round-trip time; and inserts into a table replicated across three regions. Stated in prose; the charts were not seen. |
| N6 | Two-phase commit with N participants: 3N − 1 messages and four message delays in the normal case | R1 (Gray and Lamport, 3.2), via the `agreement` notes' N19 | Reused, not re-read this session. |
| N7 | Zapier's local outbox: about fifteen thousand events a second at peak; 50 SQLite files per instance | W20, March 2026 | The author's figures for one intake service. Not a business-row outbox. |
| N8 | PostgreSQL: the limit on prepared transactions defaults to zero (feature off); a prepared transaction's identifier must be under 200 bytes | W8 | "Current" documentation as served. |
| N9 | Vitess: the suggested age before a prepared transaction counts as abandoned is 5 to 10 minutes (the example sets 300 seconds) | W7 | v24.0 documentation. |
| N10 | Step Functions: Standard workflows up to one year, exactly-once; Express up to five minutes, at-least-once | W18 | Vendor documentation as served. Limits change; re-check before publishing. |
| N11 | Deadlock frequency grows with the fourth power of transaction size | W1, section 1, citing a 1981 IBM research report by Gray and others | A cited result from an analytical model, not re-derived or checked at its source. Use only as "the saga paper cites". |

Derived arithmetic, labelled as such:

- From N1: going from one participant to two adds 7.5 ms to the mean (about 44%); 50
  participants cost about 2.5 times the one-participant mean; 200 cost about 8.9 times.
  `[derived]` Note that one "participant" here is itself a replicated group, so the
  one-participant figure already includes replication.
- From N6: two participants need 5 messages, five need 14. `[derived]`
- From N4: if 5 to 10% of transactions cross shards, 90 to 95% pay none of the commit protocol's
  extra writes, though per W5 every read still pays the check for pending cross-shard state
  unless a cache answers it. `[derived]` from W5's own statements.

---

## 4. Disagreements and open questions

1. **Is two-phase commit unusable or routine?** Helland (W2, 2007) and Shoup (T2, 2017) say
   nobody does it at scale; Shoup says no cloud service offers a distributed transaction.
   Spanner (W3, 2012), Dropbox (W5, 2018), CockroachDB (W6) and DynamoDB (W4, 2023) do it in
   production. The reconciliation the sources themselves support is W10's split: it works
   inside one system built for it, with the coordinator's state replicated, and remains a
   problem across different products and across services with separate owners. Shoup's remark
   was already out of date when made, given W3. The page should not repeat "nobody uses
   two-phase commit".
2. **How many messages.** McCaffrey's slide says two-phase commit needs a number of messages
   that grows with the square of the participants (T1); Gray and Lamport count 3N − 1, linear
   (R1). The slide gives no derivation. Prefer R1.
3. **How expensive.** Abadi (W19) and Helland (W2) describe the cost as severe without
   numbers. The numbers read here are moderate in their own settings: about 4 times a plain
   write in DynamoDB (N2), a few tens of milliseconds for a handful of participants in Spanner
   (N1). Both are homogeneous systems under low contention; neither measures the lock-holding
   cost under contention that Abadi stresses. No measurement of XA across two different
   products was found.
4. **Does a workflow engine make steps exactly-once?** Step Functions says Standard workflows
   run each step exactly once (W18); Temporal says activities may run more than once and must
   be idempotent (W17). These are claims about different products and different layers (the
   engine's bookkeeping against the effect in the outside system). The safe statement for the
   page: an engine cannot make a call to another system exactly-once on its own.
5. **Orchestrator as single point of failure.** Both cloud vendors list it as a drawback (W11,
   W13); the engine vendors' answer is a durable history (W17). No source read here measures
   orchestrator availability.
6. **What the saga paper is evidence for.** It is about long-lived transactions in one database
   in 1987. It defines the guarantee and the vocabulary. It says nothing about services,
   messaging or partial network failure; those come from T1 and the pattern sources.
7. **The countermeasure list** (2.3, item 29) comes from one lineage: Richardson's book, which
   Microsoft's page follows closely. It is one author's catalogue, not independent
   confirmation. The book is unread (B2).
8. **Not verified, from memory only:** that the countermeasure names originate in a 1998 paper
   on semantic transaction models; that the try-confirm-cancel name was popularised by Pardon
   and Pautasso; how the XA specification handles heuristic outcomes; that Kafka can now take
   part in two-phase commit as a participant. `[unverified: memory]` None may appear on the
   page without a source.

### Could not source

- **A first-party incident report in which a dual write or a half-finished multi-service action
  lost or corrupted data, with mechanism and numbers.** The best-known one (Twilio's 2013
  billing incident) is on a host whose content signals say no to AI training, so it was not
  read (talks file, X-rows). What was found is smaller: I1 to I3 in the talks file.
- **A first-party account of running sagas or a workflow engine in production, with numbers.**
  Every candidate found was on a refusing host (X2, X3, X5) or vendor-hosted and unreachable
  (X6).
- **Log-based change data capture from a relational database**, from its own documentation
  (X1).
- **A measured cost of XA across two different products.**
- **Anything on how often compensations fail in practice.**

---

## 5. Further reading picks

1. **Garcia-Molina and Salem, "Sagas" (W1).** 18 pages plus references, plain prose, no maths.
   The source of the word and of forward against backward recovery; section 9 on designing
   steps is the part most worth a practitioner's time.
2. **Pat Helland, "Life beyond Distributed Transactions" (W2).** 10 pages. Why large systems
   give up cross-entity transactions and what replaces them; section 6 is the clearest account
   of tentative operations.
3. **Daniel Tahara, "Cross shard transactions at 10 million requests per second" (W5).** About
   3,000 words. The rare first-party account of adding two-phase commit to a live system, with
   its conditions and limits stated honestly.
4. **Microsoft, "Compensating Transaction pattern" (W12).** About 2,500 words. The most
   practical page read on what compensation can and cannot do, and when to ask a person.
5. **Brandur Leach, "Transactionally Staged Job Drains in Postgres" (W15).** About 1,200 words
   with code. The outbox explained from the bug it fixes.
6. **Kleppmann, Beresford and Svingen, "Online Event Processing" (W10).** About 5,000 words.
   The case for a log instead of distributed transactions, and the homogeneous against
   heterogeneous distinction. Senior.
