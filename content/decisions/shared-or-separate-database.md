---
title: "One database or one per service?"
slug: shared-or-separate-database
type: decision
stage: decisions
learned:
  - "Say when one shared database is the right choice, and what ends that."
  - "Choose between shared tables, private tables on one server and a separate server."
  - "Name what a service loses when its data moves behind an interface, and plan for each loss."
summary: "Keep one database with shared tables while everything deploys together; once services deploy separately, give every table one owning service and make the others ask it; add a separate server only when load or failures must be kept apart."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/shared-or-separate-database/fact-check-2.md
comprehension: pass       # round 2, 2026-12-25, reviews/shared-or-separate-database/comprehension-2.md
last_reviewed: 2026-12-25
---

# One database or one per service?

## The short answer

**One database for one application. No shared tables between services.** A
**service** is a program that one team deploys on its own schedule.

While everything deploys together, keep one database and let any code join
any table. Once a second service needs that data, it asks the owner and does
not read the tables. Each table then has one owner: the only service that
reads or writes it.

Owning tables does not need a separate machine. Give a service or a table group its own server only when load or failures must be kept apart.

## Before you read

- A join combines matching rows from two tables. See
  [Relational, document or key-value?](which-database.md)
- A transaction makes several changes all-or-nothing. See
  [What does a transaction promise?](../blocks/transactions.md)
- One copy of a database, the **primary**, takes every write. The other
  copies, **replicas**, answer reads. See
  [How do copies of data stay in step?](../blocks/replication.md)

## In plain words

A parcel tracker keeps each parcel in a `parcels` table, read and written by
the tracking code. A second team now builds a billing service for invoices.
To price a delivery, billing needs each parcel's weight.

Here a **database** is a set of tables, and a **database server** is the
running system that holds them; a primary and its replicas count as one
server. Who uses which tables and how many servers hold them are separate
questions.

The quick way: billing connects to the tracker's database and reads `parcels`
itself. This is a **shared database**: more than one service reads or writes
the same tables. Billing can join `parcels` to its own `invoices` table, and
one transaction can cover both.

The other way: tracking stays the only code that touches `parcels`. Billing
asks the tracking service for a weight through its **interface**, the set of
requests the service has promised to answer. Billing keeps `invoices` in
tables of its own. This is a **database per service**. The name is
about who owns the tables, not about machines: in the picture, one
server holds both.

The difference is what the two teams have promised each other. The layout of
a database's tables and columns is its **schema**. With shared tables, the
whole schema is the promise, because billing may come to depend on any
column. With an interface, only the answers are promised, and everything
behind them can change.

![Two arrangements for a tracking service and a billing service. Shared database: both services read and write one database that holds the parcels table and the invoices table, so billing reads parcels directly. A database per service: only tracking uses the parcels table, only billing uses the invoices table, and billing asks the tracking service for a parcel's weight. Both services' private tables sit on one database server.](../assets/shared-or-separate-database/shared-or-owned-tables.svg)

*Sharing the tables, or asking the owner. Neither needs a second server.*

## When to choose what

### What sharing gives you

A new system starts with one database, a good place to start.

- What one part commits, every other part sees at once, with no extra
  layer to build. Martin Fowler, a software author, noted this in 2004.
- A rule that spans several tables is one ordinary transaction.
- A question that spans them is one join.
- There is one database to run.

Shopify, an online-shop platform, counted the single shared database among
the advantages of keeping its main application in one piece, in 2019.

### What sharing costs as teams multiply

Fowler's objection to shared databases is that the schema must suit every
program that uses it, so each change has to be negotiated. Most architects he respects, he says, shun them. Chris Richardson's catalogue of service patterns and the
guides of Microsoft and Amazon Web Services (AWS) agree: a change to a shared table needs agreement from every team using it. Richardson adds that work slows.

### Three arrangements

Richardson lists three levels of separation; the table merges two and adds sharing. "Choose it when" is ours. A **table group** is a set of tables used together.

| Arrangement | Choose it when | What you give up |
|---|---|---|
| **Shared tables** | Everything deploys together | Changing a table without checking every reader |
| **Private tables on a shared server** | Services deploy separately, and one server carries the load | Joins and transactions across services |
| **A separate server** | A service's or table group's load or failures must be kept apart | The same across servers, and one more server to run |

Inside one application we apply the first row: its **modules**, the
parts of its code, may join and change each other's tables. We require owned tables only between things that deploy separately.

Microsoft's guide accepts one physical server for several services. Its objection is to a shared schema or shared tables. Either way, two services would depend on one layout.

Signs that the third
row is due, as we read the accounts below: a primary nearly full although
replicas take the reads, or one group's queries slowing everything else.

### Make the line real

Richardson's advice is to give each service its own database user
and **grant** it access to its own tables only. A grant
is a permission that the database enforces. Without one, he warns, developers are tempted past the interface.

### Draw it before you need it

Sam Newman, in a 2020 talk on splitting large applications, describes
one application whose modules each keep their own data. He
calls it a hedge, since data is one of the hardest parts to split.
Shopify, staying one application, had its components (modules) own their data to decouple them, not everywhere.

The price, by our reasoning: modules that may not read each other's tables
cannot join across them. A first step is to record which group
each table belongs to, as GitHub, the code-hosting company, and GitLab,
which makes a code-hosting product, did.

### When one transaction must cover both

Keep those tables under one owner. GitHub did this where consistency was vital, moving data into tables of one group. Between two services, our reading: the
service whose rule the transaction protects takes both tables, and the other
asks it to make the change. Microsoft adds a
warning sign: if you keep needing to combine data from several services, the
line between them may be in the wrong place. Where lines belong is
a later step.

### The decision in one picture

![Three questions. First: does a second service, deployed on its own, need this data? If no, keep one database with shared tables. If yes: must one transaction cover both services' data? If yes, one service owns both tables. If no, each service gets private tables and its own database user, and others ask the owner. Then, whatever the answer so far: must load or failures in one service or table group be kept from the rest? If no, stay on one server. If yes, move that service or table group to its own database server.](../assets/shared-or-separate-database/three-questions.svg)

In words: shared tables until a second service deploys on its own; then
one owner for each table; at any point, a separate server only for load or
failure.

## What it costs

These are the costs of giving each service its own data.

- **No join across services.** What was one query becomes several calls
  combined in your code, or a copy of the data kept where it can be queried.
  Copies were the previous step.
- **No transaction across services.** Work that spans two servers cannot
  be undone as one. GitLab's developer documentation is blunt: if the second
  update fails, the first stays. The remedies are a later step.
- **No checked links.** A **foreign key** is a rule that a row must point at
  an existing row in another table. It cannot span two servers. GitLab
  built a background clean-up instead, and says it only avoids orphaned
  rows, rows whose target is gone. It does not restore the guarantee.
- **Other services' data is always slightly old.** Pat Helland's 2005
  paper on data inside and outside a service makes the point: whatever a
  service sends you may have changed since.
- **Reports have no single place to query.** Fowler describes a reporting database copied from the operational one, which must then be kept fresh.
- **More servers to run**, once you add them.

## Rough numbers

**The write side fills first.** GitHub reports
that in 2019 its main MySQL cluster, a primary and its replicas, averaged
950,000 queries a second: 900,000 on replicas and 50,000 on the primary. That is 900,000 ÷ 950,000 =
about 95% already on replicas. What stayed on the primary included every write. Replicas
take reads, not writes, so one way to unload a primary's writes is to move a
table group to a second server: the third arrangement.

GitLab's one PostgreSQL primary was a virtual machine with 96 virtual
processors, near the practical ceiling by its 2022 account. In one sample,
the tables for continuous integration (CI, its automated build and test
runs) took 48.98% of writes with 17.87% of reads. Moving that group to a
second server would take about half the primary's writes.

**Untangling the code takes far longer than moving the data.** GitLab's
split took about a
year once the approach was chosen, and more than 600 merge requests (code
changes). GitHub says preparing one group of tables
to move took months, and the copy and switch took four hours.

**What nobody measured.** We found no measured comparison of team
speed with shared and with separate databases. The case for separating
rests on experience, not on a number.

## How it fails

### One query slows every feature

One shared server fails this way, whoever owns the tables. In
GitHub's account of four disruptions in February 2020, all four centred
on its original main MySQL cluster. In one, a costly query meant for the
replicas went to the primary by mistake and overloaded it. In another, new application code sent a different mix of queries and load on the primary jumped. By GitHub's account, every service relying on the cluster then suffered. Those two lasted 52 and 263 minutes; the other two, with other triggers, 47 and 132.

Days later GitHub moved one heavily used group of tables to a server of
its own, and reports that load on the old primary fell by 20%.

*Defence:* know which tables carry the load, and move a group out before
the primary is full.

### Another team's change breaks your service

Tracking splits `weight` into two columns, and billing's query fails at
tracking's next deploy. Every guidance source we read describes this as the
main cost of sharing. We found no published incident report naming it
as the cause, so treat it as common experience, not a documented outage.

*Defence:* one owner for each table, enforced with grants.

### The services split, the data does not

Zhamak Dehghani, in a 2018 article on breaking up a large application,
warns of teams that extract services but leave the data shared. Their pace is then set by the shared store.

*Defence:* close direct access when the interface opens.

### A join replaced carelessly

GitLab's documentation warns that replacing a join with two queries, the
first fetching identifiers for the second, can
pull every matching identifier into memory if the first query has no limit. It also warns that removing a
transaction because it spans two databases can leave half-finished writes.

*Defence:* split only joins with a bounded first query. For one transaction, keep tables together.

## Going deeper

For readers with more experience.

**How a shared database is taken apart.** GitHub and GitLab followed the
same order; the synthesis is ours. Record in code which group each table
belongs to, while still on one database. Add automatic checks that flag any
query or transaction crossing two groups. GitLab put existing crossings on
a list and failed the build for new ones, expecting new crossings to appear faster than old ones were fixed. Remove each crossing. Only
then move the data. GitHub's switch paused writes for "a few tens of
milliseconds". GitLab chose planned downtime because rollback was simpler.

**A shared server still shares load.** Private tables remove the need to
negotiate changes. They do not stop one service's queries from filling a
primary that all share. That is our inference from the GitHub and GitLab
accounts, which were both eased by moving tables to separate servers.

**The database decides how firm the line is.** Here "database" is each
product's own term. By PostgreSQL's manual, a
connection reaches one database, and inside it a user can reach any named
group of tables (PostgreSQL also calls this a "schema") it has been granted.
So a separate PostgreSQL database rules out a plain join across services,
while a named group relies on grants. In MySQL, one statement can name
tables in two databases on the same server, so there only grants stop it.

**Are joins in code slower?** Newman says they add round trips and delay.
GitHub reports that some performed better than the original join. Neither
gives a measurement.

**Is sharing ever right between services?** Fowler, Microsoft, Newman and
Richardson say avoid it. AWS lists it as a pattern for cases where
reworking existing code is not wanted. Newman accepts direct reads only for
a short period during a migration.

## Check yourself

<details>
<summary>1. In two sentences, when do you share a database, and when not?</summary>

Share one database and its tables while everything deploys together. Once a
second service deploys on its own, it asks the owner for data; a separate
server comes only when load or failures must be kept apart.

</details>

<details>
<summary>2. Four engineers run one application. One proposes a database server for each of its five modules, "to be ready for services". What do you say?</summary>

Not yet. Nothing deploys separately, so one database with shared tables is
right, and five servers would cost joins and transactions today. To
prepare, record which module each table belongs to.

</details>

<details>
<summary>3. A notifications service reads the parcels table directly. After a tracking deploy it starts failing, though its own code did not change. What happened, and what is the lasting fix?</summary>

Tracking changed a column that notifications depended on. The whole schema
had become a promise without anyone agreeing to it. Have notifications ask
the tracking service for what it needs, then remove its grant on the table.

</details>

## Read or watch next

- **Martin Fowler, "Integration Database" and "Application Database"** (a
  few minutes for both). The two ends, stated plainly in 2004.
  [First](https://martinfowler.com/bliki/IntegrationDatabase.html),
  [second](https://martinfowler.com/bliki/ApplicationDatabase.html)
- **Chris Richardson, "Database per service" and "Shared database"** (about
  10 minutes for both). Each option's benefits and drawbacks, side by side.
  [First](https://microservices.io/patterns/data/database-per-service.html),
  [second](https://microservices.io/patterns/data/shared-database.html)
- **GitHub, "Partitioning GitHub's relational databases to handle scale"**
  (10 minutes by the page). Drawing the line in code first, with numbers.
  [Read](https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/)
- **Randy Shoup, "Managing Data in Microservices"** (52:47 by the page). We read
  part of the transcript and did not watch it. One shared database taken
  apart, table by table.
  [Watch](https://www.infoq.com/presentations/microservices-managing-data/)

Reading times not stated by a page are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources were
not seen.

| Source | Access | Used for |
|---|---|---|
| Martin Fowler, [Integration Database](https://martinfowler.com/bliki/IntegrationDatabase.html), 2004, updated 2015 | full text read | Changes visible to all at commit with no extra layer; a schema that must suit every client; negotiated changes; the view he reports, that they are avoided |
| Martin Fowler, [Application Database](https://martinfowler.com/bliki/ApplicationDatabase.html), 2004 | full text read | The other end of the choice: a database used by one application. Recommended reading |
| Martin Fowler, [Reporting Database](https://martinfowler.com/bliki/ReportingDatabase.html), 2004, updated 2014 and 2018 | full text read; picture not seen | A separate reporting database and the cost of keeping it fresh |
| Zhamak Dehghani, [How to break a Monolith into Microservices](https://martinfowler.com/articles/break-monolith-into-microservices.html), 2018 | partial read: the summary and the sections on releasing the data early and on migrating in steps | Services extracted while the data stays shared; pace set by the shared store |
| Chris Richardson, [Database per service](https://microservices.io/patterns/data/database-per-service.html), undated | full text read; diagrams not seen | The three levels of separation; a database user and grants per service; developers reaching past the interface; no joins across services; more databases to run |
| Chris Richardson, [Shared database](https://microservices.io/patterns/data/shared-database.html), undated | full text read | Local transactions and one database to run; coordinating changes; that work slows |
| Microsoft, [Data considerations for microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/data-considerations), Azure Architecture Center, page dated 2025 | partial read: from the top through the approaches to managing data, and the start of the worked example | Coordinating changes to shared tables; services can share a physical server; avoiding shared data stores |
| Microsoft, [Challenges and solutions for distributed data management](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/distributed-data-management), page dated 2023 | partial read: the first two challenges | Queries across services as calls or a kept copy; the warning sign of constant combining |
| Microsoft, [Data sovereignty per microservice](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/architect-microservice-container-applications/data-sovereignty-per-microservice), page dated 2022 | partial read: from the top to the section on bounded contexts | Coordinating changes; no transaction across services |
| AWS Prescriptive Guidance, [Shared-database-per-service pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/shared-database.html), undated | full text read; illustration not seen | Coordinating changes; one database to run; the conditions under which AWS lists sharing as a pattern |
| AWS Prescriptive Guidance, [Database-per-service pattern](https://docs.aws.amazon.com/prescriptive-guidance/latest/modernization-data-persistence/database-per-service.html), undated | full text read; illustration not seen | No joins across services; more databases to run |
| GitLab developer documentation, [Multiple Databases](https://docs.gitlab.com/development/database/multiple_databases/), as served December 2026 | partial read: the opening, the table grouping, and the sections on removing joins, transactions and foreign keys that cross databases. The page describes the current release, later than the 2022 split | The first update staying when the second fails; the foreign-key clean-up and its limit; unbounded identifier lists; half-finished writes; grouping tables in code, checks and the list of existing crossings |
| GitLab, blog series "Decomposing the GitLab backend database", parts [1](https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part1/), [2](https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part2/) and [3](https://about.gitlab.com/blog/path-to-decomposing-gitlab-database-part3/), and the [announcement](https://about.gitlab.com/blog/splitting-database-into-main-and-ci/), 2022 | partial read: extracted text with short lines dropped, so some list items were missed; charts not seen. That site's robots file has a block naming AI clients which disallows four folders only (site search, an API path, a path named `exp` and a resources folder of partner papers); the blog is not among them, and the project's rule in `docs/sources.md` reads that as permission for other paths | The 96-processor primary near its ceiling; the share of writes and reads from CI tables; about a year and more than 600 code changes; choosing downtime for simpler rollback; new crossings outpacing fixes |
| Thomas Maurer, GitHub, [Partitioning GitHub's relational databases to handle scale](https://github.blog/engineering/infrastructure/partitioning-githubs-relational-databases-scale/), 2021 | full text read; diagram not seen | The 2019 query averages; grouping tables in code and checking for crossings; the pause of a few tens of milliseconds; joins in code that performed better; keeping tables together for a transaction |
| GitHub, [February service disruptions post-incident analysis](https://github.blog/news-insights/company-news/february-service-disruptions-post-incident-analysis/), 2020 | partial read: summary, background, the timeline of all four events, what was learned, and the next steps through the data-partitioning list; graph not seen | The four events, two causes, all durations; the table group moved out; months to prepare and four hours to switch; load down 20% |
| Kirsten Westeinde, Shopify, [Deconstructing the Monolith](https://shopify.engineering/deconstructing-monolith-designing-software-maximizes-developer-productivity), 2019 | partial read: the advantages of one application, the objection to services, and the sections on modules and on isolating dependencies | One shared database as an advantage; components owning their data exclusively |
| Pat Helland, [Data on the Outside versus Data on the Inside](https://www.cidrdb.org/cidr2005/papers/P12.pdf), CIDR 2005 | partial read: abstract, parts of sections 1, 2, 4 and 6 | Data from another service may have changed since it was sent |
| PostgreSQL documentation, [Schemas](https://www.postgresql.org/docs/current/ddl-schemas.html) and [Managing Databases: Overview](https://www.postgresql.org/docs/current/manage-ag-overview.html) | partial read: the introduction and first subsections on schemas; the whole overview page | A connection reaches one database; schemas reached by privilege |
| MySQL 8.4 Reference Manual, [Identifier Qualifiers](https://dev.mysql.com/doc/refman/8.4/en/identifier-qualifiers.html) | partial read: the prose of the section | One statement naming tables in two databases |
| Randy Shoup, [Managing Data in Microservices](https://www.infoq.com/presentations/microservices-managing-data/), QCon San Francisco 2017 | partial read of the official transcript: the definition, extracting services, shared data, the first approaches to joins. Not watched | Recommended under "Read or watch next" only; no statement on the page rests on it |
| Sam Newman, [Monolith Decomposition Patterns](https://www.infoq.com/presentations/microservices-principles-patterns/), QCon London 2020 | partial read of the official transcript: the passage on modules with separate data, and the closing section on data. Not watched | An interface as the visible contract; modules with their own data as a hedge; round trips and delay from joins in code; direct reads only for a short period |

**Our own reasoning, not taken from a source:**

- The verdict, and its test: whether things deploy together or separately.
  The sources disagree about sharing; no single source states this way of
  reconciling them. With it, the rule that inside one application tables
  are shared and owning them is optional, and that modules which may not
  read each other's tables cannot join across them.
- The "choose it when" column of the table, the three questions in the
  picture, and "a good place to start". The signs that a separate server
  is due, read from the GitHub and GitLab accounts. Which service takes
  both tables when one transaction must cover them. The remark that a
  shared schema and shared tables both leave two services depending on one
  layout.
- The parcel tracker, its tracking, billing and notifications services, and
  the `weight` example. The plain definitions of service, database, database
  server, interface, schema, module, table group, grant, foreign key and
  orphaned rows.
- The wording "the whole schema is the promise". The idea behind it, that
  an interface makes the contract visible and leaves the rest free to
  change, is Newman's.
- The arithmetic in "Rough numbers", the reading that every write stayed on the primary, that moving tables
  is one way to take writes off it, and that moving the CI tables would take about half
  the writes. "Untangling the code takes far longer than moving the data" is our
  summary of the two accounts.
- Reading GitHub's February 2020 events as a cost of sharing one server.
  GitHub's report describes load and a fault in a connection layer; it does
  not draw that lesson in those words.
- Every "Defence" line except the grants, bounded queries and keeping tables together, from Richardson, GitLab and GitHub.
- In "Going deeper": that the two companies followed the same order, that a
  shared server still shares load, and what the two manuals imply for
  joins across services.

**Left out because we could not verify it:** Amazon's often-cited rule that
teams reach each other's data only through services (the usual source
refused our request), anything from the paid books on this subject, any
account of a company moving back to a shared database, and any incident
whose stated cause was one team's schema change breaking another's service.
GitHub's "load per host halved" is left out because the post does not
define load. The research notes and review reports for this page are kept
in the project repository.
