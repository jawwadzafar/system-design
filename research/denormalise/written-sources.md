# Research notes: "Should you copy data to make reads fast?" (written sources)

Researcher pass over written sources for step 22 of the path (slug `denormalise`), a decision
page: keep one copy of each fact (normalised), or store copies and precomputed results shaped for
reads (denormalised columns, summary tables, materialised views, embedded documents). Talks and
first-party accounts of things going wrong are in the companion file `talks-and-incidents.md`;
its IDs (T-rows, I-rows) are used here for cross-reference. Date of access for every URL:
2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, the PDF
through `pdftotext`) was read directly, not through a summarising tool. Three web searches were
used only to find candidates; nothing is cited from a search digest. Where only part of a document
was read the level is `partial read` and the row says which part. Diagrams and charts did not
survive text extraction: nothing that lives only in a picture is cited. This matters for the Noria
paper (W9), whose throughput and latency curves were not seen; only numbers stated in its prose
are used.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `www.postgresql.org`,
  `wiki.postgresql.org`, `www.mongodb.com`, `docs.aws.amazon.com`, `cassandra.apache.org`,
  `guides.rubyonrails.org`, `www.usenix.org`, `blog.codinghorror.com`, `cloud.google.com` (the
  page is served from `docs.cloud.google.com` after a redirect), `learn.microsoft.com`,
  `docs.oracle.com`, `dev.mysql.com`, `docs.gitlab.com`.
- `martin.kleppmann.com`: the file is a preamble that explains content signals and then sets no
  value and no rule for anyone. Under the project's rule that is not a refusal. Used in the talks
  file.
- `raw.githubusercontent.com` has no robots file (not-found). One file was read there: a decision
  record in the Apache James project's own public repository (talks file, I1).
- **Refused:** `use-the-index-luke.com` disallows several AI clients by name. Not fetched (X1).
  `queue.acm.org` answered 403 to both the robots request and the article request. Not retried
  (X2).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say denormalised, duplicated, redundant, derived, precomputed, materialised.
These notes use "copy" for a duplicated fact and "derived value" for something computed from
other rows (a count, a sum, a joined result). Spelling in these notes is British; product names
and SQL keep their own spelling (`MATERIALIZED`).

**What this page must not repeat or decide.** Caches outside the database (steps 16 and 27), read
replicas (28), which type of database (21), search indexes (63), counting at scale (64) and
sharding (30) belong to other pages. They appear here only where a source draws the boundary: a
materialised view is contrasted with an application cache in T1, and a counter is used as the
simplest example of a derived value.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W19 (nineteen), plus T1, T2, I1 and I2 in the talks file.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | PostgreSQL documentation, "Materialized Views" (in the chapter on the rule system) | PostgreSQL Global Development Group | "current" docs; the page title said version 19 when fetched | https://www.postgresql.org/docs/current/rules-materializedviews.html | 1 | `full text read` | The whole page, including both worked examples and their `EXPLAIN ANALYZE` output as text. |
| W2 | PostgreSQL documentation, `REFRESH MATERIALIZED VIEW` | PostgreSQL Global Development Group | "current" (19) | https://www.postgresql.org/docs/current/sql-refreshmaterializedview.html | 1 | `full text read` | Description, parameters, notes and examples. |
| W3 | PostgreSQL documentation, "Trigger Functions" (PL/pgSQL), the summary-table example | PostgreSQL Global Development Group | "current" (19) | https://www.postgresql.org/docs/current/plpgsql-trigger.html | 1 | `partial read` | Only the paragraph that introduces Example 41.6 and the start of the example (the tables and the shape of the trigger function). The other examples on the page were not read. |
| W4 | PostgreSQL documentation, "Controlling the Planner with Explicit JOIN Clauses", and the entries for `geqo_threshold`, `from_collapse_limit` and `join_collapse_limit` in "Query Planning" | PostgreSQL Global Development Group | "current" (19) | https://www.postgresql.org/docs/current/explicit-joins.html ; https://www.postgresql.org/docs/current/runtime-config-query.html | 1 | `full text read` of the first page; `partial read` of the second (those three entries only) | As stated. |
| W5 | MongoDB manual, "Embedded Data Models" | MongoDB, Inc. | page as served 2026-12-25, undated | https://www.mongodb.com/docs/manual/data-modeling/embedding/ | 1 | `partial read` | From the top through "Collections with a Large Number of Small Documents". The query examples after that were not read. |
| W6 | MongoDB manual, "Handle Duplicate Data" | MongoDB, Inc. | undated | https://www.mongodb.com/docs/manual/data-modeling/handle-duplicate-data/ | 1 | `partial read` | The opening, "About this Task", the list of factors to weigh, and the closing sentence of the worked example. The example's steps and sample documents were skipped. |
| W7 | MongoDB manual, "Data Consistency" | MongoDB, Inc. | undated | https://www.mongodb.com/docs/manual/data-modeling/data-consistency/ | 1 | `full text read` | The whole page, including the table of three methods. |
| W8 | MongoDB manual, "Avoid Unbounded Arrays" | MongoDB, Inc. | undated | https://www.mongodb.com/docs/manual/data-modeling/design-antipatterns/unbounded-arrays/ | 1 | `partial read` | The opening and the start of "Subset Pattern". |
| W9 | Noria: dynamic, partially-stateful data-flow for high-performance web applications (OSDI '18) | Jon Gjengset, Malte Schwarzkopf, Jonathan Behrens, Lara Timbó Araújo, Martin Ek, Eddie Kohler, M. Frans Kaashoek, Robert Morris | October 2018 | https://www.usenix.org/system/files/osdi18-gjengset.pdf (USENIX open access) | 1 | `partial read` | Abstract, section 1, section 2 (background), the paragraph on transactions in the design section, the experimental set-up paragraph, 8.1 in full, the set-up and first results paragraphs of 8.2, and the memory paragraphs of 8.4. Not read: the design and implementation sections (3 to 7), 8.3, 8.5 onward, related work. Figures not seen. |
| W10 | Amazon DynamoDB Developer Guide, "First steps for modeling relational data in DynamoDB" | Amazon Web Services | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-relational-modeling.html | 1 | `full text read` | The whole page body. The schema diagram was not seen. |
| W11 | Amazon DynamoDB Developer Guide, "NoSQL design for DynamoDB" | Amazon Web Services | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html | 1 | `full text read` | The whole page body. |
| W12 | Amazon DynamoDB Developer Guide, "Using Global Secondary Indexes" | Amazon Web Services | undated | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/GSI.html | 1 | `partial read` | Only the section "Data synchronization between tables and Global Secondary Indexes" (its first four paragraphs). |
| W13 | Apache Cassandra documentation: "RDBMS Design" (data modelling), "Introduction" to data modelling, and "Materialized Views" (CQL) | Apache Cassandra project | "latest" docs, undated | https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/data-modeling_rdbms.html ; .../developing/data-modeling/intro.html ; .../developing/cql/mvs.html | 1 | `partial read` | RDBMS Design: the sections "No joins", "No referential integrity" and "Denormalization". Introduction: the opening, "Query-driven modeling", and the short section on using materialised views. Materialized Views: the description under `CREATE MATERIALIZED VIEW` and "MV Limitations". |
| W14 | Ruby on Rails Guides, "Active Record Associations", section 8.3 "Counter Cache" | Rails project | guide as served 2026-12-25 | https://guides.rubyonrails.org/association_basics.html | 1 | `partial read` | Section 8.3 only: the opening, and the paragraphs on large tables, backfilling and stale counters. |
| W15 | Google BigQuery documentation, "Use nested and repeated fields" | Google Cloud | undated | https://cloud.google.com/bigquery/docs/best-practices-performance-nested | 1 | `partial read` | From the top through the first example. The rest of the page (syntax examples) was not read. |
| W16 | SQL Server documentation, "Create indexed views" | Microsoft | undated; applies to current SQL Server and Azure SQL | https://learn.microsoft.com/en-us/sql/relational-databases/views/create-indexed-views | 1 | `partial read` | The introduction, the steps list, the two passages on the cost to writes, and the start of the deterministic-view requirement. The option tables and the example were not read. |
| W17 | Oracle Database Data Warehousing Guide (19c), "Basic Materialized Views" | Oracle | 19c | https://docs.oracle.com/en/database/oracle/oracle-database/19/dwhsg/basic-materialized-views.html | 1 | `partial read` | The subsection "About Refresh Modes for Materialized Views" (its table and the paragraphs after it), the next subsection "About Types of Materialized View Refresh" (its table), and one paragraph on stale-tolerated query rewrite. Most of this long chapter was not read. |
| W18 | MySQL 8.4 Reference Manual, "Optimizing Data Size" | Oracle | 8.4 | https://dev.mysql.com/doc/refman/8.4/en/data-size.html | 1 | `partial read` | Only the two bullets under "Normalization". |
| W19 | "Maybe Normalizing Isn't Normal" | Jeff Atwood (co-founder of Stack Overflow), Coding Horror | 14 July 2008 | https://blog.codinghorror.com/maybe-normalizing-isnt-normal/ | 2 | `full text read` | The whole post. Its two schema pictures were not seen. Comments not read. |
| W20 | "Description of the database normalization basics" | Microsoft (an Access support article, now under "previous versions") | undated | https://learn.microsoft.com/en-us/troubleshoot/microsoft-365-apps/access/database-normalization-description (redirects to a "previous-versions" address) | 1 | `partial read` | From "Description of normalization" through third normal form and the first sentence on other forms. The worked example tables were not read. **Caution:** the page calls fourth normal form "also called Boyce-Codd Normal Form", which is wrong; nothing about named normal forms should rest on it. |
| W21 | PostgreSQL wiki, "Incremental View Maintenance" | PostgreSQL community (wiki) | last edited 12 June 2023 | https://wiki.postgresql.org/wiki/Incremental_View_Maintenance | 1 (community wiki of the project; treat as weaker than the manual) | `partial read` | "Overview", the first paragraph of "Basic Theory", and "When to maintain materialized views" (immediate and deferred). Implementation details not read. |
| X1 | SQL Performance Explained / Use The Index, Luke, chapter on joins | Markus Winand | free web book | https://use-the-index-luke.com/sql/join | 2 | `could not access` | The site's robots file disallows AI clients by name. Not requested. Supports no claim. |
| X2 | "Immutability Changes Everything" (ACM Queue) | Pat Helland | 2015/2016 | https://queue.acm.org/detail.cfm?id=2884038 | 1 | `could not access` | 403 on the robots file and on the article. Not retried; no other copy sought. Supports no claim. |
| X3 | "A Relational Model of Data for Large Shared Data Banks" (CACM 13(6)) | E. F. Codd | 1970 | not fetched | 1 | `model memory` | No copy published by the author or his employer was located, and course-hosted copies are not used. Supports no claim. |
| X4 | Designing Data-Intensive Applications (chapters on data models and on derived data); The Data Warehouse Toolkit | Martin Kleppmann; Ralph Kimball and Margy Ross | 2017; 2013 | paid books | 2 | `model memory` | Nothing opened. Support no claim. |
| X5 | PostgreSQL wiki, "Slow Counting" | PostgreSQL community | undated | https://wiki.postgresql.org/wiki/Slow_Counting | 1 | `full text read`, **not used** | Read, then set aside: its subject (why a full `count(*)` scans the table) belongs to step 64. Logged so the fact checker knows it was seen. |

Addresses tried and not found: a guessed address for GitLab's project statistics developer page
(404; the namespace statistics case study was read instead, see the talks file).

---

## 2. Findings

### 2.1 What normalisation is and what it buys

1. **One fact, one place.** Normalising means organising tables so that redundancy and
   "inconsistent dependency" are removed; a change such as a customer's address is then made in
   one table and nowhere else (W20). If the same data lives in several places it "must be changed
   in exactly the same way in all locations" (W20). `[verified: read in source]`
   **Quote for checking:** "must be changed in exactly the same way in all locations" (W20).
2. **The stated purpose is integrity, not speed.** The DynamoDB guide, written by a vendor arguing
   for the opposite approach, still states the relational aim fairly: reduce duplication through
   normalisation to support referential integrity and reduce data anomalies (W10).
   `[verified: read in source]` Atwood: with every entity stored once there is almost no risk of
   inconsistencies (W19). `[verified: read in source]`
3. **Third normal form is the usual practical target.** MySQL's manual: normally keep data
   non-redundant ("third normal form"), replacing repeated long values with identifiers and
   joining on them (W18). Microsoft's article says third normal form is considered the highest
   level needed for most applications (W20). `[verified: read in source]`
4. **Normalisation defers the question of how the data will be read.** In a relational database
   you can build a normalised model without knowing the access patterns and extend it when new
   questions arise; in DynamoDB you should not start designing until you know the questions
   (W11). `[verified: read in source]` This is the strongest single argument for staying
   normalised early: the queries are not yet known. `[derived]`
5. **Even the standard advice allows exceptions.** W20: perfect compliance is not always
   practical; many small tables may degrade performance; apply third normal form to data that
   changes often, and if you break a rule make sure the application anticipates the redundancy.
   W18: where speed matters more than disk space and the cost of keeping several copies, relax
   the rules, duplicate information or create summary tables. `[verified: read in source]`
6. The classic names for what goes wrong with duplicated facts (update, insertion and deletion
   anomalies) come from Codd's work and the textbooks. `[unverified: memory]` (X3). W20 shows an
   insertion problem without naming it: if university details live only in a candidates table,
   a university with no current candidate cannot be listed. `[verified: read in source]`

### 2.2 What joins cost, and when

7. **A join is work done at read time, every time.** DynamoDB guide: each join adds to the
   run-time cost of a query because the data from each table must be staged and assembled; table
   size and whether the joined columns are indexed also matter (W10). `[verified: read in
   source]` Note the source's interest: it is the vendor of a database with no joins.
8. **Planning cost grows with the number of tables.** PostgreSQL's manual: the number of possible
   join orders grows exponentially with the number of tables; beyond about ten tables exhaustive
   search is no longer practical, and "even for six or seven tables planning might take an
   annoyingly long time" (W4). Past a threshold the planner switches to a genetic search that is
   faster but may not find the best plan; the threshold (`geqo_threshold`) defaults to 12 and the
   two collapse limits default to eight (W4). `[verified: read in source]`
9. **At small sizes it does not matter.** Atwood, about the Stack Overflow tagging schema in
   2008: normalised or denormalised makes no real difference "until you have millions and
   millions of rows"; a modest machine gives near-identical performance either way, provided the
   queries are reasonably tuned (W19). His advice: measure, and "err heavily on the side of sane,
   simple design" (W19). `[verified: read in source]` This is one practitioner's judgement with
   no measurement behind it in the post.
10. **Web workloads are read-heavy, which is why paying at write time can win.** Noria paper:
    across a month of traffic from a HotCRP site and the production Lobsters site, 88% to 97% of
    queries were reads, and reads took 88% of total query execution time in HotCRP (W9, section
    2). `[verified: read in source]`
11. **In a distributed analytical engine the cost of a join is moving data.** BigQuery: joins need
    data coordination across workers (shuffling); nesting child rows inside the parent keeps the
    data local so work runs in parallel. But star schemas are already well suited to analytics
    and denormalising them further may not help (W15). `[verified: read in source]` Boundary
    note: this is analytics, not a request path; mention only as contrast.
12. **Some databases have no joins at all.** Cassandra: joins are not supported; if you need
    something like one you do it in the client or, preferably, keep a second denormalised table
    that holds the joined result (W13). DynamoDB is built to answer a query with a single request
    to an item (W10). `[verified: read in source]` Choosing such a database is step 21's
    decision; here it only explains why their guides teach duplication as normal.

### 2.3 The forms denormalisation takes

13. **A copied or computed column.** Lobsters, a news site, stores each vote as a row and also
    keeps the per-story vote count and a "hotness" score as columns on the stories table, so page
    loads do not recompute them (W9, sections 1 and 2). Rails packages the same idea as a
    "counter cache": a count column on the parent row so the count is read without a `COUNT(*)`
    query (W14). `[verified: read in source]`
14. **A summary table kept by triggers.** PostgreSQL's manual gives a trigger that maintains a
    summary table of a large fact table; the summary can stand in for the original in some
    queries, "often with vastly reduced run times" (W3). `[verified: read in source]`
15. **A materialised view.** The database stores the result of a query like a table; reads return
    the stored rows directly; the defining query is kept so the result can be regenerated (W1).
    The manual's own caveat: faster to read, but "the data is not always current" (W1).
    `[verified: read in source]`
16. **An indexed view.** SQL Server stores a view once it has a unique clustered index, and the
    optimiser may use it even for queries that do not name the view (W16). `[verified: read in
    source]`
17. **An embedded document.** MongoDB: related data stored inside one document, read in a single
    operation and updated in a single atomic write (W5). The guide itself calls embedded models
    denormalised (W5). Duplicating fields between collections is a separate, further step (W6).
    `[verified: read in source]`
18. **One table per query.** Cassandra: tables are designed around queries; since each query is
    backed by a table, the same data is duplicated across several tables (W13). `[verified: read
    in source]`
19. **A copy made on purpose because the fact must not change.** Cassandra's guide gives the
    invoice: it should hold its own copy of customer and price details as they were on the
    invoice date, because the customer and product tables will change later (W13). `[verified:
    read in source]` This is not a performance trade at all: the invoice's price is a different
    fact from the product's current price. `[derived]` Useful for the page as the case where
    copying is simply correct.

### 2.4 How copies are kept in step

20. **In the same transaction.** Lobsters uses multi-statement transactions only to keep vote
    counts and hotness scores from suffering write-write conflicts; the paper says the
    transaction is needed only because those values are precomputed (W9). Oracle can refresh a
    view as part of the writing statement or as part of commit (`ON STATEMENT`, `ON COMMIT`)
    (W17). MongoDB lists transactions as the method when the application must always return
    up-to-date data (W7). `[verified: read in source]`
21. **By trigger.** PostgreSQL's summary-table example (W3). The PostgreSQL wiki describes a
    proposed "immediate" incremental maintenance that updates the view in after-triggers in the
    writing transaction (W21). `[verified: read in source]`
22. **By refresh.** PostgreSQL's `REFRESH MATERIALIZED VIEW` "completely replaces the contents"
    by re-running the query (W2); the manual's example schedules it nightly (W1). The wiki says
    plainly that incremental maintenance is not implemented in PostgreSQL itself (W21, page last
    edited June 2023; the manual pages W1 and W2, read at version 19, describe only full
    replacement). `[verified: read in source]` Oracle distinguishes complete refresh
    (recompute) from fast refresh (apply logged changes) and on-demand from on-commit (W17).
    `[verified: read in source]`
23. **Asynchronously, by the database.** DynamoDB updates global secondary indexes
    asynchronously; changes normally arrive within a fraction of a second, but applications must
    handle index queries that return out-of-date results (W12). Cassandra's materialised views
    are maintained by the server when the base table changes (W13). `[verified: read in source]`
24. **Asynchronously, by the application or a change stream.** MongoDB's third method is a
    database trigger that updates the second collection after the first; a user who queries
    straight after an update may see the old value (W7). The log-based version of this idea, and
    the application doing both writes itself, are covered from T1 and T2 in the talks file; the
    job-queue version is GitLab's case study (I2). `[verified: read in source]`
25. **By one atomic write to one document.** Embedding avoids the problem for data that is always
    read and written together (W5, W7). `[verified: read in source]`

### 2.5 What each choice costs

26. **Every write does more work.** SQL Server: inserts, updates and deletes on a table with many
    or complex indexed views must update those views too, and write performance "can degrade
    significantly" (W16). Oracle: with on-statement or on-commit refresh the statement or commit
    takes longer, so the modes "may not be suitable if many users are concurrently changing the
    tables" (W17). MongoDB: frequently updating duplicated data "can cause heavy workloads and
    performance issues" (W6). `[verified: read in source]`
27. **Write contention on the hot derived row.** In the Noria comparison, most votes were for
    popular stories, which created write contention in the databases that kept the count in a
    column or an incrementally maintained view (W9, 8.2). `[verified: read in source]` A counter
    on a parent row turns many independent inserts into updates of one row. `[derived]`
28. **Staleness, by design, for anything not updated in the writing transaction.** W1, W7, W12 as
    above. MongoDB frames the choice as tolerance for stale data: stock availability wants to be
    current; analytics can be minutes or hours behind (W7). `[verified: read in source]`
29. **Application complexity and bugs.** Noria paper: precomputation "complicates both
    application reads and writes", because each vote is reflected in several places and
    application logic must update the computed columns every time (W9, section 1). Moving the
    aggregates out of the application "avoids bugs due to missed updates to pre-computed values"
    (W9, 8.1). Atwood: the integrity the database used to enforce becomes "your job now" (W19).
    `[verified: read in source]`
30. **Storage.** MongoDB and BigQuery both say the extra storage is usually worth it (W6, W15);
    DynamoDB's guide says the constrained resources are more often CPU time and network latency
    than disk (W10). `[verified: read in source]` All three are vendors whose products favour
    duplication. For a system that materialises every query, Noria measured the state: see
    Numbers. `[verified: read in source]`
31. **Lost flexibility.** A DynamoDB table answers a limited set of queries efficiently and
    others slowly and expensively (W11). MongoDB: rolling small documents up into a large one
    does not help if you often need only a subset (W5). `[verified: read in source]`
32. **Restrictions on what can be maintained automatically.** SQL Server indexed views must be
    deterministic and schema-bound (W16). Oracle on-commit refresh needs the view to be fast
    refreshable (W17). PostgreSQL's concurrent refresh needs a unique index covering all rows
    (W2). `[verified: read in source]`

### 2.6 How copies drift (failure modes)

33. **A refresh that blocks readers.** PostgreSQL: without `CONCURRENTLY`, a refresh "could block
    other connections which are trying to read from the materialized view"; with it, readers are
    not locked out, but only one refresh at a time may run on a view, and the concurrent form
    suits cases where few rows change (W2). `[verified: read in source]` The lock level is not
    named on the pages read; do not state it on the page without checking the locking chapter.
34. **An automatic refresh that silently stops.** Oracle: if a view fails to refresh at statement
    or commit time, it is no longer refreshed automatically until someone runs the refresh
    procedure by hand after fixing the error (W17). `[verified: read in source]`
35. **A counter that was never right or went stale.** Rails: adding a counter column to a large
    existing table needs a separate backfill, and until it is done methods that rely on the
    counter "may return incorrect results"; orphaned child rows still count; the documented fix
    is to recompute with `reset_counters` (W14). `[verified: read in source]`
36. **A document that grows without limit.** MongoDB: an array that keeps growing can push a
    document past the 16 MiB limit and strain the application; the guide's fix is to embed only
    a bounded subset (for example the three reviews shown) and keep the rest in their own
    collection (W8, W5). `[verified: read in source]`
37. **A database-maintained view that is not trusted yet.** Cassandra's own introduction says
    materialised views are "experimental as of the 4.0 release", and the reference page advises
    against one kind of deletion on base columns until a tracked defect is fixed, because it can
    hide missed updates (W13). `[verified: read in source]`
38. **No referential integrity to lean on.** Cassandra does not enforce references between
    tables or cascade deletes (W13). MongoDB: the application must keep references consistent
    and at least not fail on a dangling one (W7). `[verified: read in source]`
39. Two writes by the application that are not atomic, and two writers racing, are the general
    mechanism of drift. That is T2 in the talks file, with I1 as a real case.

### 2.7 Defences

40. **Keep a source of truth and make every copy rebuildable from it.** W1 (the view stores its
    query), W14 (`reset_counters`), and I1 and T1 in the talks file. `[verified: read in
    source]`
41. **Denormalise only for known, measured queries.** W19 (measure every query; denormalise in
    part, where it pays), W11 (identify the query patterns first), W13 ("along the lines of known
    queries"). `[verified: read in source]`
42. **Prefer a mechanism the database maintains over application code.** The contrast between
    W9's "natural queries" result and its hand-maintained baseline, and T1's argument, both point
    this way; W16 and W17 show the restrictions that come with it. `[derived]`
43. **Decide the tolerated staleness out loud.** W7's table is a ready-made frame: transactions
    (always current, possible contention), embedding (current, bounded by document size),
    triggers (slightly stale). `[verified: read in source]`
44. **Copy what changes rarely.** MongoDB: handling infrequent updates costs less than joining on
    every read; reviews are rarely updated so duplicating them is cheap (W6). Microsoft: apply
    full normalisation to the data that changes often (W20). `[verified: read in source]`

---

## 3. Numbers

Only numbers read in the source text. Each with its conditions.

| # | Number | Conditions | Source |
|---|--------|------------|--------|
| N1 | 88% to 97% of queries are reads; reads take 88% of query execution time in HotCRP | One month of traffic from one HotCRP site and the production Lobsters site; published 2018 | W9, section 2 |
| N2 | MariaDB serving Lobsters with the developers' hand-maintained counts: about 1,000 pages per second before saturating 16 cores. Without the precomputation: "just 20 pages/sec" | Benchmark that replays Lobsters' production page mix as database operations (no Rails); data seeded at the real site's size (9.2k users, 40k stories, 120k comments); MariaDB 10.1.34 on a 16-vCPU cloud instance, with a thread pool, no flush to disk after transactions and storage on a RAM disk; median page view runs 11 queries. A research benchmark by the authors of a competing system | W9, 8.1 |
| N3 | Noria on the same hand-optimised queries: 2.3 times the MariaDB load. Noria with the aggregates moved into its own maintained views: 5,000 pages per second | Same benchmark as N2 | W9, 8.1 |
| N4 | Keeping full state for all of Lobsters' queries: 789 MB, against 137 MB of base tables. With partial state at ten times the data: a 2.6 GB working set, about three times the base tables | Same paper; synthetic story and comment text of a few bytes, which the authors say understates base size | W9, 8.4 |
| N5 | 85% of Lobsters page views run the query that fetches stories with their vote counts | Production Lobsters, as reported by the paper | W9, 8.2 |
| N6 | Join order search: impractical beyond "ten or so" tables; slow planning possible at six or seven; genetic search from 12 `FROM` items by default; collapse limits default to eight | PostgreSQL manual, version 19 as fetched | W4 |
| N7 | A lookup against a file read through a foreign-data wrapper: 188.273 ms. The same lookup against an indexed materialised view of it: 0.117 ms | The manual's own example: a local dictionary file of 479,829 words. The manual warns the gap would usually be larger against a truly remote system. This compares an unindexed scan with an index on the copy, so it shows what a copy lets you index, not what joins cost | W1 |
| N8 | Document size limit: 16 mebibytes | MongoDB manual as served | W5, W8 |
| N9 | Global secondary index propagation: "within a fraction of a second, under normal conditions"; longer in unlikely failure scenarios | DynamoDB guide; no figure for the failure case | W12 |
| N10 | Cassandra's general guideline: keep a partition below 100,000 values and below 100 MB on disk | Data-modelling introduction, "latest" docs; the page says requirements vary by application. Partition sizing belongs to step 30; listed only because it bounds how much can be copied into one partition | W13 |

Derived arithmetic:

- N2: 1,000 / 20 = 50. On that benchmark, hand-maintained counts let the same database serve
  fifty times the page load. `[derived]`
- N3: 5,000 / 1,000 = 5, the paper's own "5×". `[derived]`
- N4: 789 / 137 is about 5.8, yet the paper's prose says "8× the base table size". The two do not
  agree as extracted. Use the megabyte figures or neither, and re-check. `[derived]`
- N7: 188.273 / 0.117 is about 1,600. Not a fair join comparison; see the condition. `[derived]`

---

## 4. Disagreements and open questions

- **How much joins hurt.** DynamoDB's guide says relational performance "is not constant at
  scale" because of joins (W10); Atwood says it makes no difference until millions of rows (W19);
  PostgreSQL's manual locates the trouble in planning many-table joins, not in joins as such
  (W4). No source read gives a measured cost per join on an indexed key. X1, the best free
  treatment, could not be accessed.
- **Is denormalising a database-type choice or a schema choice?** Cassandra's guide says that
  needing to denormalise a relational database makes one question whether a relational database
  was the right choice (W13). Atwood and the MySQL and Microsoft pages treat it as a local,
  partial adjustment inside a relational schema (W19, W18, W20). The page should keep these
  apart: step 21 owns the first.
- **Are drift problems overstated?** Atwood: duplication and synchronisation problems are "often
  overstated" and can be worked around with scheduled jobs (W19). The Noria authors, Kleppmann
  (T2) and the Apache James record (I1) treat drift as a normal, expected failure that needs a
  recompute path.
- **Materialised views: maintained how?** PostgreSQL recomputes on command (W2). Oracle and SQL
  Server maintain incrementally under restrictions (W16, W17). Cassandra maintains automatically
  but labels the feature experimental (W13). The page should not say "the database keeps it up
  to date" without naming which database.
- **Not verified:** the lock a PostgreSQL refresh takes; whether newer PostgreSQL releases add
  incremental maintenance (the manual pages read describe only full replacement); the textbook
  anomaly names; any per-join latency figure; Twitter's timeline numbers (talks file, T3).
- **Vendor interest.** W5 to W8, W10 to W13 and W15 are written by vendors of databases that
  favour duplication. Their statements of mechanism and limits are reliable; their general
  claims that the trade is worth it are advocacy.

---

## 5. Further reading picks

1. Gjengset and others, the Noria paper (W9), sections 1, 2 and 8.1: about four pages. The only
   source here that measures the same application with and without hand-maintained derived
   columns.
2. Atwood, "Maybe Normalizing Isn't Normal" (W19): a five-minute read, as the page states. The
   plainest practitioner statement of "measure first, denormalise in part".
3. PostgreSQL manual, "Materialized Views" (W1) with `REFRESH MATERIALIZED VIEW` (W2): two short
   pages. What a materialised view is and exactly what refresh does and blocks.
4. MongoDB manual, "Data Consistency" (W7): one short page. A three-row table of ways to keep
   duplicated data in step and what each costs.
5. Kleppmann, "Using logs to build a solid data infrastructure" (T2 in the talks file): a long
   read. Why two separate writes drift and what a change log fixes.
6. Apache Cassandra, "RDBMS Design" (W13), the three sections named in the log: short. The
   invoice example of a copy that is correct, not just fast.
