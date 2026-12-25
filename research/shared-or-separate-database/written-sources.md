# Research notes: "One database or one per service?" (written sources)

Researcher pass over written sources for step 23 of the path (slug
`shared-or-separate-database`), a decision page: when several services or teams need the same
data, do they share one database and its schema, or does each own its data behind its own
interface, and what does each choice cost. Talks and first-party incident accounts are in the
companion file `talks-and-incidents.md`; its IDs (T-rows, I-rows) are used here for
cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, the PDF
through `pdftotext`) was read directly, not through a summarising tool. Two web searches were used
only to find addresses; nothing is cited from a search digest. Where only part of a document was
read the level is `partial read` and the row says which part. Diagrams and charts did not survive
text extraction: nothing that lives only in a picture is cited. This matters for W15 (GitLab's
before-and-after charts were not seen; only numbers stated in prose or in a text table are used)
and for I1 in the talks file (GitHub's query graph was not seen; its two peak values are stated in
the prose).

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `martinfowler.com`,
  `microservices.io`, `learn.microsoft.com`, `docs.aws.amazon.com`, `docs.gitlab.com`,
  `shopify.engineering`, `www.postgresql.org`, `dev.mysql.com`, `www.cidrdb.org`,
  `www.infoq.com` (asks for a crawl delay of three seconds; the two pages read there were fetched
  further apart than that).
- `github.blog` redirects to `blog.github.com`. Both robots files name every client and set no
  rule.
- `samnewman.io` has no robots file (not-found).
- **A judgement call the orchestrator should confirm: `about.gitlab.com`.** Its robots file has a
  block that names AI clients, and that block disallows four folders only (site search, an API
  path, an experiments path and one resources folder of partner papers). The blog path is not
  disallowed for anyone. I read this as "a path the file disallows is not opened" and not as a
  refusal of the whole site, so the four blog posts in W15 were read. If the owner reads the block
  as a general refusal, W15 drops to `could not access`, every claim tagged W15 goes, and the
  GitLab numbers must come out. W13 (the developer documentation on `docs.gitlab.com`, a different
  host with no AI rule) would still stand and carries the mechanics, but not the measurements.
- **Refused:** `queue.acm.org` answered 403 to the robots request. Nothing was fetched from it
  (X1).

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say shared database, integration database, monolithic database, database per
service, application database, private data store, data sovereignty, functional decomposition,
vertical partitioning. These notes use "shared database" when several services or teams read and
write the same tables, and "own database" when one service is the only reader and writer of its
tables. "Server" means one running database system (PostgreSQL calls it a cluster); "logical
database" and "schema" mean named divisions inside one server. Spelling is British; product names
and SQL keep their own spelling.

**What this page must not repeat or decide.** Whether to split into services at all (44), where
boundaries go (45), transactions across services and sagas (34), copying data for reads (22), read
replicas (28), sharding (30), multi-tenancy (60) and schema changes without downtime (26) belong
to other pages. They appear here only where a source draws the boundary: every source that
recommends an own database names sagas and copied read models as the price, and those are pointed
at, not explained.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W19 (nineteen rows), plus T1, T2 and I1 in the talks file. The gate of three is met.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| W1 | "Integration Database" (bliki entry) | Martin Fowler | 25 May 2004, updated 1 July 2015 | https://martinfowler.com/bliki/IntegrationDatabase.html | 2 | `full text read` | The whole entry (four paragraphs). |
| W2 | "Application Database" (bliki entry) | Martin Fowler | 3 August 2004 | https://martinfowler.com/bliki/ApplicationDatabase.html | 2 | `full text read` | The whole entry. |
| W3 | "Reporting Database" (bliki entry) | Martin Fowler | 2 April 2004, general update 2 April 2014, views paragraph revised 27 March 2018 | https://martinfowler.com/bliki/ReportingDatabase.html | 2 | `full text read` | The whole entry, its footnote and revision list. The picture was not seen. |
| W4 | "Microservices: a definition of this new architectural term" | James Lewis, Martin Fowler | 25 March 2014 | https://martinfowler.com/articles/microservices.html | 2 | `partial read` | The opening (definition and the monolith comparison) and the section "Decentralized Data Management" in full. The other eight characteristics and the sidebars were not read. |
| W5 | "How to break a Monolith into Microservices: what to decouple and when" | Zhamak Dehghani | 24 April 2018 | https://martinfowler.com/articles/break-monolith-into-microservices.html | 2 | `partial read` | The summary, the section "Decouple Vertically and Release the Data Early" and the section "Migrate in Atomic Evolutionary Steps". The other six sections were not read. Figures not seen. |
| W6 | Pattern: "Database per service" | Chris Richardson (microservices.io) | undated; page footer says copyright 2026 | https://microservices.io/patterns/data/database-per-service.html | 2 | `full text read` | Context, problem, forces, solution, example, resulting context, related patterns. The diagrams were not seen. The linked blog post about the example application was not opened. |
| W7 | Pattern: "Shared database" | Chris Richardson (microservices.io) | undated | https://microservices.io/patterns/data/shared-database.html | 2 | `full text read` | The whole pattern, including the SQL sketch and the lists of benefits and drawbacks. |
| W8 | Azure Architecture Center, "Data considerations for microservices" | Microsoft | page says last updated 2025-11-21 | https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations | 1 | `partial read` | From the top through "Challenges" and "Approaches to managing data", and the first part of the drone-delivery example. The rest of the example was not read. |
| W9 | .NET Microservices guide, "Data sovereignty per microservice" | Microsoft | page says last updated 2022-04-13 | https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/data-sovereignty-per-microservice | 1 | `partial read` | From the top to the start of the section on bounded contexts. Figure not seen. |
| W10 | .NET Microservices guide, "Challenges and solutions for distributed data management" | Microsoft | page says last updated 2023-03-29 | https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/distributed-data-management | 1 | `partial read` | Challenge 1 and challenge 2 (queries across services) only. Challenges 3 and 4 (consistency, communication) were not read; they belong to other steps. |
| W11 | AWS Prescriptive Guidance, "Database-per-service pattern" | Amazon Web Services | undated | https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/database-per-service.html | 1 | `full text read` | The whole page body. Illustration not seen. |
| W12 | AWS Prescriptive Guidance, "Shared-database-per-service pattern" | Amazon Web Services | undated | https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/shared-database.html | 1 | `full text read` | The whole page body. Illustration not seen. |
| W13 | GitLab developer documentation, "Multiple Databases" | GitLab | "latest" docs as served 2026-12-25 | https://docs.gitlab.com/development/database/multiple_databases/ | 1 | `partial read` | The opening, "GitLab Schema" and its impact, the whole section on removing joins between databases (all the suggested fixes), removing cross-database transactions, foreign keys that cross databases, and locking writes. Code samples were skimmed, not studied. The set-up, testing-helper and migration sections were not read. The page describes the current release, which is later than the 2022 project in W15. |
| W14 | "Partitioning GitHub's relational databases to handle scale" | Thomas Maurer (GitHub) | 27 September 2021, updated 2 March 2022 | https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/ (served from `blog.github.com` after a redirect) | 1 | `full text read` | The whole post. The one diagram was not seen. |
| W15 | GitLab blog: "We are splitting our database into Main and CI"; and "Decomposing the GitLab backend database", parts 1, 2 and 3 | GitLab (the series credits the team; an author search result names Dylan Griffith, not confirmed on the page text I read) | announcement 2 June 2022 (date from a search listing, not seen in the page text); series 4 August 2022 | https://about.gitlab.com/blog/splitting-database-into-main-and-ci/ ; https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part1/ ; `...-part2/` ; `...-part3/` | 1 | `partial read` | All four posts were read as extracted text with short lines filtered out, so some list items and headings were dropped. Part 1: background, the choice of what to split, the text table of size, reads and writes by table group, the tooling list. Part 2: the two migration plans, rehearsals, results list. Part 3: surprises, replication lag, the closing assessment. Charts not seen. See the robots note above. |
| W16 | "Deconstructing the Monolith: Designing Software that Maximizes Developer Productivity" | Kirsten Westeinde (Shopify) | 21 February 2019 | https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity | 1 | `partial read` | The paragraphs on the advantages of a monolith (one shared database), the objection to microservices, and the sections "Modular Monoliths" and "Isolating Dependencies". The rest was not read (it was read for step 44; see that page's notes). |
| W17 | PostgreSQL documentation: "Schemas" (5.11), "Managing Databases: Overview" (22.1), "Privileges" (5.9) | PostgreSQL Global Development Group | "current" docs as served 2026-12-25 | https://www.postgresql.org/docs/current/ddl-schemas.html ; https://www.postgresql.org/docs/current/manage-ag-overview.html ; https://www.postgresql.org/docs/current/ddl-priv.html | 1 | `partial read` | Schemas: the introduction and 5.11.1 to 5.11.5, and the first paragraph of 5.11.6. Overview: the whole page. Privileges: the opening paragraphs and the entries for `SELECT`, `UPDATE` and `DELETE`. |
| W18 | MySQL 8.4 Reference Manual, 11.2.2 "Identifier Qualifiers" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/identifier-qualifiers.html | 1 | `partial read` | The prose of the section. Examples were skimmed. |
| W19 | "Data on the Outside versus Data on the Inside" (CIDR 2005) | Pat Helland | 2005 | https://www.cidrdb.org/cidr2005/papers/P12.pdf (the conference's own open proceedings) | 1 | `partial read` | Abstract, 1.1 to 1.5, 2.2, the first half of 4.5 ("Shared Collections"), and 6.4 to 6.5. Not read: section 3, most of 4, section 5, the rest of 6, the conclusion. Two-column extraction interleaved some lines; the passages used were re-read in reading order. |
| W20 | *Monolith to Microservices* (book) | Sam Newman | O'Reilly; year not stated on the page read | https://samnewman.io/books/monolith-to-microservices/ | 2 | `abstract only` | The author's page: blurb, topic list, the start of the table of contents. The book is paid and was not read. It supports no claim. The same author's talk is T2 in the talks file. |

### Not accessed

| ID | Source | Result |
|----|--------|--------|
| X1 | "A Conversation with Werner Vogels" (ACM Queue, 2006), the usual citation for Amazon's rule that services own their data | `could not access`. The host answered 403 to the robots request. Not fetched, not retried. Anything about Amazon's practice here is `[unverified: memory]`; the only verified trace is a passing remark in T1. |
| X2 | *Designing Data-Intensive Applications* (Kleppmann; 2nd ed. with Riccomini), the part on data flowing through shared databases versus services | `model memory`. Paid book, not opened. Supports no claim. |
| X3 | *Building Microservices*, 2nd ed. (Newman) | `model memory`. Paid book, not opened. Supports no claim. |
| X4 | Stripe's post on online data migrations (the four-phase approach) | Not opened. Known only because W5 names it. Belongs mostly to step 26. |
| X5 | The blog post linked from W6 about the example application's per-service logical databases | Not opened. |

---

## 2. Findings

### 2.1 What the choice is, and why it comes up

- The two ends have had names for twenty years. A database that stores data for several
  applications, and so integrates them, is one end; a database "controlled and accessed by a
  single application" is the other. (W1, W2) `[verified: read in source]`
- The question arises as soon as more than one service or team needs the same facts. The pattern
  pages list the forces that pull in opposite directions: services want to be developed, deployed
  and scaled on their own; some business rules span data owned by more than one service; some
  queries need to join data owned by more than one service; and different services may suit
  different kinds of database. (W6, W7) `[verified: read in source]`
- A monolith ordinarily has one database for all its code, and that is counted among its
  advantages: any data needed is one query away. (W16; W4 says the same of monolithic applications
  generally) `[verified: read in source]`
- The split is as much about who may change the data as about where it lives. Helland's framing:
  a service wraps both changes to and reads of its data in its own logic, so that only trusted code
  alters it and the service decides what leaves. (W19, 1.3) `[verified: read in source]`
- The same paper observes that SQL pulls the other way by design: being able to join anything with
  anything is the opposite of encapsulation, which is fine inside one service and a problem across
  several. (W19, 6.4 to 6.5) `[verified: read in source]`
  **Quote for checking:** "SQL is essentially about anti-encapsulation."

### 2.2 What a shared database gives

- Changes one application commits are visible to all the others at commit, with no extra
  integration layer to build. (W1) `[verified: read in source]`
- Ordinary local transactions cover rules that span the shared tables. The pattern page's example:
  checking a customer's credit limit and inserting an order in one transaction, which stays
  correct when two orders for one customer arrive together. (W7) `[verified: read in source]`
- Queries that combine the data are plain joins. (W9, W10, T1, T2) `[verified: read in source]`
- There is one database to operate. (W7, W12) `[verified: read in source]`
- AWS's guidance lists when it is the reasonable choice: little appetite for reworking existing
  code or redesigning the data layer, consistency enforced with ACID transactions, wanting to run
  only one database, and existing services too entangled for the alternative. (W12)
  `[verified: read in source]`

### 2.3 What a shared database costs

- **Coupling when things change.** The schema must suit every client, so it becomes more general
  or more complicated, and changes have to be negotiated among those who use it. Fowler's summary
  judgement is that this coupling raises the risk of change enough that such databases are best
  avoided. (W1) `[verified: read in source]`
  **Quote for checking:** "most software architects that I respect take the view that integration
  databases should be avoided"
- A developer changing tables another service uses must coordinate with that service's developers,
  which slows both. (W7, W8, W9, W12) `[verified: read in source]`
- Schema changes must stay backward compatible with every reader: a column or table can go only
  when no current or previous version of any service refers to it. (W12)
  `[verified: read in source]` (How to do that safely is step 26.)
- **Coupling at run time.** Services on one database can interfere with each other; the stock
  example is one service's long transaction holding a lock that blocks another service. (W7, W12)
  `[verified: read in source]`
- AWS adds a specific warning against tables that several services write to. (W12)
  `[verified: read in source]`
- One schema serving many subsystems tends towards very wide tables holding columns most users do
  not need. (W9) `[verified: read in source]`
- **One store may not fit every workload.** (W7, W8) `[verified: read in source]`
- **The owner cannot tell what is safe to change.** Once another party reads tables directly,
  nothing separates what is shared from what is internal. (T2) `[verified: read in transcript]`
- **Scale and blast radius.** At GitHub, one main cluster held most core data; the company kept
  moving it to bigger machines, and any incident on that cluster hit every feature stored there.
  (W14) `[verified: read in source]` GitLab says its single PostgreSQL database became a
  "common source of incidents" and was near the limit of one virtual machine. (W15, part 1)
  `[verified: read in source]`
- A service layer built over databases that everyone can still reach directly goes unused. (T1,
  an account of eBay in 2008) `[verified: read in transcript]`

### 2.4 What an own database gives

- A service's schema can change without touching anyone else, because its use is enclosed by one
  application; the schema can also be shaped to that application alone and is usually simpler.
  (W2, W6, W8, W11) `[verified: read in source]`
- Each service can use the kind of store that suits it. (W4, W6, W8, W9, W11)
  `[verified: read in source]`
- Load and failure are separated: one database is no longer a single point of failure for all.
  (W11) `[verified: read in source]` GitLab expected, and then reported, less saturation, the
  ability to tune the two databases separately, and more connection headroom. (W15)
  `[verified: read in source]`
- Different compliance or security needs per service can be met per database. (W11)
  `[verified: read in source]`
- The owner can enforce its own rules, since no one writes behind its back. (T1, W19)
  `[verified: read in source]`

### 2.5 What an own database costs

- **No joins across services.** A query that was one join becomes either several calls combined in
  application code, or a copy of the data kept somewhere that can be queried. (W6, W10, W11, T1,
  T2) `[verified: read in source]`
- Combining in application code adds round trips and latency. (T2) `[verified: read in
  transcript]` It can also load an unbounded list of identifiers into memory if the first query is
  not limited, which GitLab's guidance warns about in detail. (W13) `[verified: read in source]`
- GitHub reports the opposite surprise in some cases: an application-side join sometimes performed
  better and more predictably than the database's plan for the original join. (W14)
  `[verified: read in source]` Both observations are conditional; neither source gives a general
  rule.
- **No transaction across services.** A unit of work spanning two databases cannot be rolled back
  as one. (W4, W6, W9, W13, W19) `[verified: read in source]` GitLab's documentation is concrete:
  if the second update fails, the first is not undone, and removing the transaction block trades
  consistency for getting past the check. (W13) `[verified: read in source]` (The remedies are
  step 34.)
- **No foreign keys across databases.** Referential integrity and cascading deletes must be
  replaced by something the application runs. GitLab built an asynchronous clean-up it calls loose
  foreign keys, and says plainly it does not try to reproduce the guarantee, only to avoid
  orphaned rows. (W13) `[verified: read in source]`
- **Data from another service is always slightly old.** Whatever arrives in a message was unlocked
  when it was sent and may since have changed. (W19, 2.2) `[verified: read in source]`
- **The same fact appears in several places**, and keeping those copies in step becomes a design
  task. Microsoft's guidance: name one service as the source of truth for each entity; other
  services may hold copies that lag. (W8) `[verified: read in source]` (Step 22.)
- **Reporting across services** has no single place to query. The suggested answers are a separate
  reporting or analytics database fed from the services, by events or by export. (W3, W10, W19
  1.3) `[verified: read in source]`
- **More databases to run.** (W6, W11) `[verified: read in source]` GitLab softened this by making
  the second cluster nearly identical to the first so that backup tooling and dashboards carried
  over. (W15) `[verified: read in source]`
- **A warning sign.** If a design keeps needing to combine data from several services, or two
  services chat constantly, the boundary is probably in the wrong place and the services might be
  merged. (W8, W10) `[verified: read in source]` (Boundaries are step 45.)

### 2.6 Halfway forms

- **Separate server is not required.** The pattern page lists three levels for a relational
  system: private tables per service, a schema per service, a server per service. The first two
  cost least; a schema per service makes ownership clearer; a busy service may need its own
  server. (W6) `[verified: read in source]`
- Microsoft says the same in one line: sharing a server is safe; the trouble starts when services
  share a schema or read and write the same tables. (W8) `[verified: read in source]`
  **Quote for checking:** "Services can safely share the same physical database server."
- **Enforce the line or it erodes.** Give each service its own database user and use grants so it
  can reach only its own data; without a barrier developers will reach past the interface. (W6)
  `[verified: read in source]`
- **What the database offers for this.** In PostgreSQL a server holds several databases, each
  holding schemas. A connection reaches one database only; schemas within it are not rigidly
  separated, and a user can reach any schema for which privileges are granted. The manual's own
  advice: unrelated projects go in separate databases; related ones that should use each other's
  objects go in one database, in separate schemas. (W17) `[verified: read in source]`
- So in PostgreSQL, schema-per-service on one database keeps joins and transactions technically
  possible (blocked only by privileges), while database-per-service on one server removes them
  unless a foreign data wrapper is set up. (W17) `[derived]` from the two statements above.
- In MySQL a "database" is the namespace, and one statement can name tables in two databases on
  the same server by qualifying them. (W18) `[verified: read in source]` So a logical database per
  service on one MySQL server still permits cross-service joins unless grants forbid them.
  `[derived]`
- **A shared server still shares resources.** Separate schemas or logical databases remove the
  change coupling, not the load coupling: GitHub's and GitLab's problems were one primary taking
  all writes, connections and maintenance work, and both were solved only by moving tables to
  separate clusters. (W14, W15) `[derived]` from those accounts; no source states it as a rule.
- **One writer, many readers.** Privileges are per object and per action, so read access can be
  granted without write access. (W17) `[verified: read in source]` Helland's "shared collection"
  is the service-level version: one service owns the authoritative copy, enforces the rules,
  accepts change requests and publishes versions for others to read. (W19, 4.5)
  `[verified: read in source]` Microsoft's page marks a second service reading the first one's
  store directly as the wrong approach. (W8, known from the caption text only)
  `[verified: read in source]`
- **Views as a published surface.** A view can sit over the operational tables so readers do not
  depend on their shape; it is less flexible than a separately built copy, and to take reporting
  load off the main system the views have to be replicated elsewhere. (W3)
  `[verified: read in source]`
- **A reporting database** is a separate copy shaped for reports, which lets the team reshape the
  operational schema without breaking reports and keeps report queries off the operational load.
  Its cost is keeping it fresh. (W3) `[verified: read in source]`
- **Separate data inside one application.** A monolith whose modules each own their tables. (T2,
  W16) `[verified: read in source]` Shopify's componentisation required each component to take
  "exclusive ownership of its associated data", and its tooling treats database associations
  across components as violations. (W16) `[verified: read in source]`
- **Virtual separation first.** GitHub grouped tables into "schema domains" in a configuration
  file and GitLab gave every table a `gitlab_schema`, both while still on one database. GitLab
  says it chose an application-level label over real PostgreSQL schemas because of migration
  complexity. (W13, W14) `[verified: read in source]`

### 2.7 How teams split a shared database over time

The three first-party accounts (GitHub W14, GitLab W13 and W15, Stitch Fix T1) follow the same
order. `[derived]` as a synthesis; each step below is verified in the source named.

1. **Decide the groups.** Pick tables that are used together and loosely tied to the rest. GitLab
   measured size, reads and writes per group and chose the group that carried about half the
   writes, since writes were the limit. (W15) `[verified: read in source]`
2. **Draw the line in code before moving anything.** Record which group each table belongs to.
   (W13, W14) `[verified: read in source]`
3. **Detect crossings automatically.** Both companies wrote checks that flag a query joining
   tables from two groups, and a transaction touching two groups. GitHub's query check runs in
   development and test; its transaction check runs in production on a sample. GitLab's raise
   errors in tests, plus sampled production metrics. (W13, W14, W15) `[verified: read in source]`
4. **Freeze the problem, then shrink it.** Existing crossings go on an allowlist with a tracking
   link; new ones fail the build. GitLab says that without this, new crossings would have appeared
   faster than old ones were fixed. (W13, W15) `[verified: read in source]`
5. **Remove each crossing.** The catalogue of fixes: delete unused code; issue two queries where
   one join was; drop a redundant join by filtering on a key already present; copy a small,
   rarely changing column into the table that needs it; keep a small extra table; and, where one
   transaction truly must cover the data, keep those tables together in one group. (W13, W14)
   `[verified: read in source]`
6. **Move the data.** Replicate to the new cluster, stop writes briefly, wait for the copy to
   catch up, switch. GitHub did it with a pause of tens of milliseconds; GitLab chose two hours of
   planned downtime because rollback was simpler and no business need forbade it. (W14, W15)
   `[verified: read in source]`
7. **Lock the old copy.** After the split GitLab adds triggers that block writes to the tables
   that no longer belong on each side, to prevent two diverging copies. (W13)
   `[verified: read in source]`

The service-extraction variant (T1; W5 agrees) has a different step 5: build a service in front of
the table, repoint every reader and writer at the service, and only then move the table into that
service's private database. Dehghani names shared readers and writers of central data as the main
obstacle, and warns against the half-finished state in which façades and services are extracted
but the data never is. (W5) `[verified: read in source]`

Direct access by a new service to the old database is acceptable for a short time while the two
implementations run side by side, and not as a lasting arrangement. (T2)
`[verified: read in transcript]`

### 2.8 Failure modes found in the sources

- **Extracting services but leaving the data shared.** Teams can then move only as fast as the
  shared store allows. (W5) `[verified: read in source]`
- **A new path added and the old one never retired**, leaving two ways to do the same thing.
  (W5) `[verified: read in source]`
- **Associations redefined to silence a check.** GitLab records that overriding an existing model
  association to mark a cross-database join as allowed had unintended effects and could lose
  data. (W13) `[verified: read in source]` The linked issue was not opened.
- **Unbounded identifier lists** when a join is replaced by two queries. (W13)
  `[verified: read in source]`
- **Partial writes** when a transaction block is removed to satisfy a cross-database check. (W13)
  `[verified: read in source]`
- **Cascading deletes that silently span two databases**, leaving some changes applied and others
  rolled back. (W13) `[verified: read in source]`
- **Replication chains during the split.** GitLab's interim replicas sat three hops from the
  primary and lagged about three times as much, which may have pushed more reads back to the
  primary. It did not measure the effect. (W15, part 3) `[verified: read in source]`
- **Forgotten clients at cut-over.** Scheduled jobs, long-lived administrative sessions and a
  running maintenance process each delayed GitLab's migration. (W15, part 3)
  `[verified: read in source]`
- **A noisy query on the shared primary takes everyone down.** See I1 in the talks file.

---

## 3. Numbers

Every number below was read in prose or in a text table, not in a chart.

| # | Number | Source, date | Conditions |
|---|--------|--------------|------------|
| N1 | 950,000 queries per second on average in 2019: 900,000 on replicas, 50,000 on the primary | W14, September 2021 | GitHub's original main MySQL cluster. Averages; the period averaged over is not stated. |
| N2 | 1,200,000 queries per second on average in 2021: 1,125,000 on replicas, 75,000 on primaries, for the same tables now spread over several clusters | W14 | As above. The number of clusters is not stated. |
| N3 | Average load per host halved between 2019 and 2021 | W14 | "Load" is not defined in the post. Stated as a result of partitioning; traffic grew over the same period. |
| N4 | 130 of the busiest tables moved in one cut-over | W14 | Those behind repositories, issues and pull requests. |
| N5 | The cut-over steps take "a few tens of milliseconds"; a "handful" of user-facing errors | W14 | Run at the quietest time of day; writes fail while the primary is read-only. |
| N6 | CI tables carried about 40 to 50 per cent of write traffic | W15 part 1, August 2022 | GitLab.com, measured in 2021 before the split. |
| N7 | By table group: CI 35.69% of size, 17.87% of reads, 48.98% of writes (1,909.2 writes per second, about 1.71 million reads per second); merge requests 20.40% of writes; webhook logs 22.39% of size but 2.82% of writes; everything else 80.82% of reads | W15 part 1, text table | One sampling of GitLab.com's database; date and window not stated. |
| N8 | The single primary was a virtual machine with 96 virtual CPUs | W15 part 1 | Stated as near the practical ceiling for scaling up. |
| N9 | The project took about a year once the approach was chosen; more than 600 merge requests | W15 (part 1 and announcement) | |
| N10 | Planned downtime up to 120 minutes; the migration finished in 93 minutes; seven rehearsals on staging first | W15 (announcement and part 2) | Full stop of the service, 2 July 2022. |
| N11 | Vacuum saturation on the main database: up to 100% with an average near 80% before; about 15% on both databases after | W15 part 2 | GitLab's own saturation measure; the chart was not seen. |
| N12 | Average query duration for the background-job connection pool fell by at least a factor of 5 | W15 part 2 | Only after connection limits were raised using the new headroom; before, those connections were throttled. |
| N13 | About 9.2 TiB of 22 TiB can be freed on the main database and about 12.5 TiB of 22 TiB on the CI database by removing the other side's tables | W15 part 2 | Each side started as a full copy. |
| N14 | Capacity expected to rise "roughly 2x" | W15 announcement, June 2022 | A projection made before the split, not a measurement. |
| N15 | Production query analysis sampled at 1 in 10,000 queries | W15 part 1 | Because parsing each query is costly. |
| N16 | About 6,000 Ruby classes were sorted into components by hand | W16, February 2019 | Shopify's main application. Code, not tables. |
| N17 | Interim CI replicas had roughly three times the replication delay of the main replicas | W15 part 3 | During the phased roll-out; effect on primary load not measured. |

Numbers for the February 2020 incident at GitHub are in the talks file (I1).

### Derived arithmetic

- N1 and N2: total queries rose by 250,000 a second, about 26%; primary queries rose from 50,000
  to 75,000, 50%. Writes-side share moved from about 5.3% to about 6.3% of all queries.
  `[derived]`
- N1: replicas answered about 95% of queries (900,000 of 950,000), so read replicas had already
  taken what they could; the primary was what could not be spread. `[derived]` The second half of
  that sentence is my reading, consistent with W15's statement that writes cannot be scaled by
  replicas.
- N7: the four write figures sum to 3,898.2 a second and the four read figures to about 9.59
  million a second, roughly 2,460 reads per write. 1,909.2 of 3,898.2 is 48.98%, matching the
  table. `[derived]`
- N7: the four sizes sum to about 13,239 GB (about 12 TiB). N13 says 22 TiB per database at
  migration time. The gap is not explained in what I read; it may be growth, indexes, or a
  different measure. `[derived]`, and an open question below.
- N13: 9.2 plus 12.5 is 21.7 of 22 TiB, so almost every table belonged to exactly one side.
  `[derived]`
- N10: 93 of a planned 120 minutes is about 78% of the window. `[derived]`

---

## 4. Disagreements and open questions

1. **Is a shared database ever right?** Fowler (W1), Microsoft (W8), Newman (T2) and Richardson
   (W6 calls it an anti-pattern in its link text) say avoid it between services. AWS (W12) lists
   it as a legitimate pattern with conditions. Shopify (W16) and Newman's own modular-monolith
   remarks (T2) treat one database for one deployable application as normal and good. The
   positions reconcile if the unit is "who deploys and changes independently", but no single
   source states that reconciliation; it is `[derived]`.
2. **Does sharing a server count as sharing?** W6 and W8 say no, provided tables are private. The
   GitHub and GitLab accounts show the load coupling that remains. Neither W6 nor W8 discusses
   that limit beyond W6's remark that a busy service may need its own server.
3. **Application-side joins: slower or faster?** T2 says much slower in latency; W14 says
   sometimes faster and steadier; W13 says dangerous when unbounded. None gives a measurement.
4. **Developer cost after the split.** GitLab reports "little-to-no impact on productivity" some
   months later (W15 part 3). This is the company's own judgement with no measure given, and it
   concerns a split inside one application, not separate services.
5. **GitLab's numbers do not all line up** (the size gap in the derived arithmetic). The
   fact checker should not combine N7 and N13.
6. **GitHub's "load halved"** has no definition of load and overlaps with other work (more
   replicas, connection pooling, later sharding). Treat it as the company's summary, not as an
   effect of partitioning alone.
7. **CAP remarks in W6 and W11** (that distributed transactions are best avoided "because of the
   CAP theorem"; that data stores "must meet two of" three properties) are loose statements of
   that theorem. They should not be repeated on the page. Step 34 and the consistency pages own
   that ground.
8. **Not verified, from memory only:** Amazon's early-2000s mandate that teams expose data only
   through service interfaces; what the two paid books say; any account of a company moving back
   from per-service databases to a shared one because of the data split specifically. None of
   these may appear on the page as fact.
9. **Not found:** a measured comparison of developer speed with shared versus separate databases;
   a published incident whose stated root cause was one team's schema change breaking another
   team's service through a shared table (the coupling is asserted by every guidance source and
   by I1's load case, but no first-party incident of the schema-change kind was found).
10. **Dates.** W6 and W7 carry no publication date. The announcement date in W15 comes from a
    search listing, not from the page text read.

---

## 5. Further reading picks

1. **Fowler, "Integration Database" and "Application Database" (W1, W2).** Two entries of about
   two hundred words each. The clearest short statement of the two ends, from before the
   microservices vocabulary existed.
2. **Richardson, "Database per service" and "Shared database" (W6, W7).** About ten minutes for
   both. The same forces listed on both pages, then each option's benefits and drawbacks; also the
   three levels of separation on one server.
3. **Maurer, "Partitioning GitHub's relational databases to handle scale" (W14).** GitHub's page
   states ten minutes. The best single account of drawing the line in code first, with numbers.
4. **GitLab, "Decomposing the GitLab backend database", parts 1 to 3 (W15).** Roughly eight
   thousand words in all. How the group to split was chosen from data, why downtime was accepted,
   and what went wrong on the day.
5. **GitLab developer documentation, "Multiple Databases" (W13).** Long and code-heavy; for
   readers who are about to do it. A working catalogue of how to remove each kind of cross-database
   join, transaction and foreign key.
6. **Helland, "Data on the Outside versus Data on the Inside" (W19).** A dozen pages, senior. Why
   data a service sends out is a different kind of thing from the data it keeps.
