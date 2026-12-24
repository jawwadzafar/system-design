# Research notes: "Relational, document or key-value: which database?" (written sources)

Researcher pass over written sources only (papers, first-party engineering posts, official docs,
practitioner essays). Talks and incidents are in `talks-and-incidents.md`. Date of access for every
URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded and its text (converted with `w3m` or
`pdftotext`) was read directly, not through a summarising tool. Where only some sections were read,
the level is `partial read` and the row names the sections. Images, charts and code screenshots
were not seen. Nothing below is claimed as read unless it was.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

Tier is from `docs/sources.md`: 1 is primary (papers, first-party posts, official docs), 2 is a
respected practitioner.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL | Tier | Access level | What was actually read |
|----|-------|-----------|------|-----|------|--------------|------------------------|
| S1 | Dynamo: Amazon's Highly Available Key-value Store (SOSP '07) | DeCandia, Hastorun, Jampani, Kakulapati, Lakshman, Pilchin, Sivasubramanian, Vosshall, Vogels | 2007 | https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html | 1 | partial read | Abstract, section 1 (Introduction), section 2 up to and including 2.1 (assumptions and requirements) and the first paragraphs of 2.2 (SLAs). Sections 3 to 7 not read. |
| S2 | Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service (USENIX ATC '22) | Elhemali, Gallagher, Gordon, Idziorek, Krog, Lazier, Mo, Mritunjai, Perianayagam, Rath, Sivasubramanian, Sorenson, Sosothikul, Terry, Vig | 2022 | https://www.usenix.org/system/files/atc22-elhemali.pdf | 1 | partial read | Abstract, start of section 1, all of section 2 (History). Sections 3 onward not read. |
| S3 | How Discord Stores Billions of Messages | Stanislav Vishnevskiy (Discord) | 2017 (13 Jan) | https://discord.com/blog/how-discord-stores-billions-of-messages | 1 | full text read | Whole post. The schema listings, the race-condition diagram and the latency graphs are images and were not seen. |
| S4 | How Discord Stores Trillions of Messages | Bo Ingram (Discord) | 2023 (6 Mar) | https://discord.com/blog/how-discord-stores-trillions-of-messages | 1 | full text read | Whole post. The CQL listing and graphs are images and were not seen. |
| S5 | Why Uber Engineering Switched from Postgres to MySQL | Evan Klitzke (Uber) | 2016 (26 Jul) | https://www.uber.com/blog/postgres-to-mysql-migration/ | 1 | partial read | Introduction, the list heading of limitations, the "Write Amplification" passage, the end of the replica-corruption passage, the end of the upgrade passage, the opening of "The Architecture of MySQL" and the Conclusion. The on-disk format walkthrough, MVCC-on-replicas section and most of the MySQL section were not read. First fetch returned HTTP 406; a retry with browser-like headers succeeded. |
| S6 | Bye bye Mongo, Hello Postgres | Philip McMahon, Maria-Livia Chiorean, Susie Coleman, Akash Askoolum (The Guardian) | 2018 (30 Nov) | https://www.theguardian.com/info/2018/nov/30/bye-bye-mongo-hello-postgres | 1 | full text read | Whole post (all three parts). |
| S7 | What Goes Around Comes Around | Michael Stonebraker, Joseph M. Hellerstein | 2005 (year confirmed by S8's introduction) | https://people.cs.umass.edu/~yanlei/courses/CS691LL-f06/papers/SH05.pdf (a university course copy) | 1 | partial read | Abstract, the text of Lessons 1 to 18 (found by keyword), the opening of section 10.1 "Schema Last", and section XI "Full Circle". The era-by-era discussion was not read. |
| S8 | What Goes Around Comes Around... And Around... (SIGMOD Record 53(2)) | Michael Stonebraker, Andrew Pavlo | 2024 (June) | Official: https://db.cs.cmu.edu/papers/2024/whatgoesaround-sigmodrec2024.pdf (timed out twice). Read from a university course mirror: a course page on khoury.northeastern.edu (address not recorded: its path trips this repository's home-path rule; search the title there) Journal page: https://sigmodrecord.org/2024/06/30/what-goes-around-comes-around-and-around/ | 1 | partial read | Abstract, start of introduction, sections 2.2 (key/value), 2.3 (document), the discussion of 2.4 (column-family), 2.5 (text search) through its discussion, the graph discussion in 2.8, and the first part of "Parting Comments". Sections 2.1, 2.6, 2.7, 3 and the end of the paper were not read. The fact checker should confirm the mirror matches the official copy. |
| S9 | "One Size Fits All": An Idea Whose Time Has Come and Gone | Michael Stonebraker (the extracted header showed only his name; co-author Uğur Çetintemel and venue ICDE 2005 are model memory) | 2005 (memory) | https://cs.brown.edu/~ugur/fits_all.pdf | 1 | abstract only | Abstract and the first two paragraphs of the introduction. |
| S10 | Polyglot Persistence (bliki) | Martin Fowler | 2011 (16 Nov) | https://martinfowler.com/bliki/PolyglotPersistence.html | 2 | full text read | Whole post. The diagram is an image and was not seen. |
| S11 | Choose Boring Technology | Dan McKinley | 2015 (30 Mar) | https://mcfunley.com/choose-boring-technology | 2 | full text read | Whole essay and footnotes. |
| S12 | PostgreSQL documentation, Appendix K "PostgreSQL Limits" | PostgreSQL Global Development Group | "current" docs on access date (version number not noted) | https://www.postgresql.org/docs/current/limits.html | 1 | full text read | The whole limits table and the notes under it. |
| S13 | PostgreSQL documentation, 8.14 "JSON Types" | PostgreSQL Global Development Group | "current" docs | https://www.postgresql.org/docs/current/datatype-json.html | 1 | partial read | Introduction (json versus jsonb) and 8.14.2 "Designing JSON Documents". Containment, indexing and jsonpath sections not read. |
| S14 | MongoDB Manual, "Data Modeling" | MongoDB | current docs | https://www.mongodb.com/docs/manual/data-modeling/ | 1 | partial read | The overview, use cases, "Document Relationships" and the relational-versus-document comparison table. Linked sub-pages not read. |
| S15 | MongoDB Manual, "Transactions" | MongoDB | current docs | https://www.mongodb.com/docs/manual/core/transactions/ | 1 | partial read | The introduction and "Transactions and Atomicity" including the "Important" note. The rest not read. |
| S16 | MongoDB Manual, "MongoDB Limits and Thresholds" | MongoDB | current docs | https://www.mongodb.com/docs/manual/reference/limits/ | 1 | partial read | Only the "BSON Document Size" and "Nested Depth" entries (keyword-matched). |
| S17 | DynamoDB Developer Guide, "NoSQL design for DynamoDB" | AWS | current docs | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html | 1 | full text read | Whole page. |
| S18 | DynamoDB Developer Guide, "Constraints in Amazon DynamoDB" | AWS | current docs | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html | 1 | partial read | "Item size" and "DynamoDB transactions" entries (keyword-matched). |
| S19 | Jepsen: MongoDB 4.2.6 | Kyle Kingsbury | 2020 (15 May) | https://jepsen.io/analyses/mongodb-4.2.6 | 1 | partial read | Abstract, section 1 (updates), section 2 up to the start of 2.1, section 5 (Discussion) and 5.1 (Recommendations). Test design and results sections not read. |
| B1 | Designing Data-Intensive Applications (1st ed. 2017; 2nd ed. 2026 with Chris Riccomini) | Martin Kleppmann | 2017 / 2026 | https://dataintensive.net/ | 2 | model memory | Not opened. Supports no claim. |
| B2 | NoSQL Distilled | Pramod Sadalage, Martin Fowler | 2012 (memory) | not fetched | 2 | model memory | Not opened. Supports no claim. |
| B3 | Database Internals | Alex Petrov | 2019 (memory) | https://www.databass.dev/ | 2 | model memory | Not opened. Supports no claim. |

**Failed or discarded fetches**

- Sarah Mei, "Why You Should Never Use MongoDB" (2013), sarahmei.com: `could not access` (HTTP 500
  on one attempt, no connection on the next). What it says is therefore model memory only; see
  section 4.
- `db.cs.cmu.edu` copy of S8: timed out twice (once after 120 seconds). Read from a course mirror.
- Uber "Schemaless" part one (uber.com/blog): HTTP 406 on the first attempt and not retried. Not
  cited.
- DynamoDB "Service quotas" page was fetched, but the item-size and transaction limits are on the
  Constraints page (S18), so it is not cited.
- Two guessed URLs for S8 on sigmodrecord.org and cs.cmu.edu returned 404.

Gate: tier 1 or 2 sources at `full text read` or `partial read`: 18 (S1 to S8, S10 to S19). Met.

---

## 2. Findings

### 2.1 What the choice is, and why it exists

- The relational model was the single mainstream choice for decades. Stonebraker's 2005 summary of
  commercial databases is one architecture (row-stored tables, B-tree indexes, a cost-based
  optimiser, ACID transactions) used for almost everything, which he argued would fracture into
  specialised engines. (S9, abstract and intro only) `[verified: read in source]`
- The modern non-relational wave came from large web companies in the 2000s who found relational
  systems hard to scale out and built narrow systems for specific jobs. Amazon's own account: many
  of its services "only need primary-key access" (S1), for which a relational database would be
  inefficient and would limit scale and availability; the extra query and management functionality
  needed expensive hardware and skilled staff; and the replication available at the time tended to
  favour consistency over availability. (S1) `[verified: read in source]`
- Amazon's later retelling adds operational causes: giving applications direct access to
  traditional enterprise database instances led to bottlenecks in connection management,
  interference between workloads, and trouble with tasks such as schema upgrades. (S2)
  `[verified: read in source]`
- So the choice has always had three separate axes that sources tend to blur: the **data model**
  (tables, documents, key to blob), the **query surface** (ad hoc joins versus a few planned access
  paths), and the **operational and scaling architecture** (single node versus built-in
  partitioning). `[derived]` from S1, S8, S17.
- Stonebraker and Pavlo's 2024 survey argues the first two axes have largely converged: SQL added a
  JSON type in the 2016 standard, almost every NoSQL system added a SQL-like interface by the end
  of the 2010s, and many added ACID transactions. They predict the two kinds of system will "soon
  be effectively identical" in what they offer. (S8) `[verified: read in source]`

### 2.2 The options and what each is good and bad at

**Relational (tables, joins, transactions)**

- Strength, as AWS's own DynamoDB guide puts it: data can be queried flexibly; you can build a
  normalised model without knowing the access patterns in advance and extend it later when new
  questions arise. Weakness in the same source: queries are relatively expensive and do not scale
  well in high-traffic situations. (S17) `[verified: read in source]` (Vendor documentation arguing
  for its own product; treat the "do not scale well" half as a position.)
- The 2005 history's durable lessons favour it: data independence is highly desirable; set-at-a-time
  query languages give better physical data independence whatever the model; logical data
  independence is easier with a simple model; and query optimisers beat all but the best
  hand-written record-at-a-time code. (S7, Lessons 1, 7, 8, 10) `[verified: read in source]`
- A relational database can imitate the others without changes: it emulates a key-value store
  easily, can hold JSON documents, and can represent a graph as node and edge tables. The reverse
  re-engineering (growing a key-value store into a richer model) is "not trivial". (S8)
  `[verified: read in source]`
- PostgreSQL's own docs say JSON columns and relational columns can co-exist in one application,
  recommend `jsonb` for most uses, and still advise giving documents a somewhat fixed structure.
  They warn that an update locks the whole row, so large documents updated by many transactions
  cause lock contention. (S13) `[verified: read in source]`
- Bad at (per first-party accounts): Uber reported inefficient writes with many secondary indexes
  (an update touching one indexed field had to update all indexes on the table, twelve in their
  example), replication that shipped those physical changes, and major-version upgrades that took
  many hours. Note this is a criticism of one engine's storage design (Postgres 9.2 era), and Uber's
  answer was another relational engine, MySQL, not a different data model. (S5)
  `[verified: read in source]`

**Document**

- What it offers, per MongoDB: documents in one collection need not share fields or types; fields
  can be added without a schema migration; data can be modelled the way application code uses it;
  optional schema validation. Core principle stated: data accessed together should be stored
  together. (S14) `[verified: read in source]`
- Relationships are modelled by embedding or by referencing. MongoDB does not enforce foreign keys;
  with references, the application must keep related data consistent. (S14)
  `[verified: read in source]`
- A single-document write is atomic; embedding reduces the need for multi-document transactions.
  Multi-document ("distributed") transactions exist, but the manual says they usually cost more than
  single-document writes and should not replace good schema design. (S15)
  `[verified: read in source]`
- The critics' case (S8): the document model repeats the object and XML databases of the 1980s and
  1990s. Three old objections to denormalising by nesting still apply: if the relationship is not
  one-to-many, data is duplicated; a pre-join is not necessarily faster than a join; and there is no
  data independence. (S8) `[verified: read in source]`
- "Schema last" was judged "probably a niche market" in 2005 (S7, Lesson 16). The 2024 paper
  concedes the out-of-box experience matters and that relational systems should improve it. (S7, S8)
  `[verified: read in source]`
- Good for iterating quickly: Discord chose MongoDB to build its first version in under two months
  in 2015, deliberately, with a planned path off it. (S3) `[verified: read in source]`
- The Guardian shows both directions. Fowler in 2011 cited the Guardian's move to MongoDB as a
  productivity gain over its previous relational database (S10). In 2018 the Guardian moved the
  same CMS from MongoDB to Postgres, storing documents in a JSONB column so the data model barely
  changed. The stated reasons were operational (self-managing the cluster, two outages, licence and
  support cost, need for encryption at rest), not the document model. (S6)
  `[verified: read in source]`

**Key-value**

- The simplest model: a key maps to a value the database does not interpret; most offer only
  get, set and delete on one value. (S8) `[verified: read in source]`
- Dynamo's requirements show the fit: read and write one item by key, no operation spans items, no
  relational schema, objects usually under 1 MB, and weaker consistency accepted in exchange for
  availability. Dynamo gave no isolation guarantees and only single-key updates. (S1)
  `[verified: read in source]`
- Named uses at Amazon: best-seller lists, shopping carts, customer preferences, session
  management, sales rank, product catalogue. (S1) `[verified: read in source]`
- The trade stated by S8: higher and more predictable performance than a relational system in
  exchange for less functionality. The danger: once a record needs several fields, the application
  must parse them, there are no secondary indexes, and joins or multi-gets are written in
  application code. Their conclusion is that a relational system may be the better choice even for
  simple applications because it leaves a path forward as complexity grows. (S8)
  `[verified: read in source]`
- Key-value stores tend to grow into record stores: S8 names DynamoDB and Aerospike. DynamoDB's own
  paper describes it as combining Dynamo's scalability with SimpleDB's "table-based data model that
  is richer than a pure key-value store". (S8, S2) `[verified: read in source]`
- Design method is the inverse of relational: do not design the schema until you know the questions
  it must answer; shape the data to match the queries; keep related data together; use sort order;
  spread traffic across partition keys. Outside the planned access paths, queries can be expensive
  and slow. (S17) `[verified: read in source]`

**Specialised kinds, usually added later**

- **Wide-column / column-family** (Bigtable, Cassandra, HBase): S8 says these copied Bigtable's
  limits, including no joins and no secondary indexes, and that its comments on documents apply.
  (S8) `[verified: read in source]` Discord describes Cassandra as a "KKV store": a partition key
  picks the node, a clustering key sorts rows inside the partition, so related data sits together
  on disk and a channel's messages can be range-scanned. (S3) `[verified: read in source]`
- **Text search** (Elasticsearch, Solr, both on Lucene): good at storing and indexing text, little
  or no transaction support, so recovery from corruption can mean rebuilding the index. S8 says the
  major relational systems have full-text search "generally on par" with them but with clunky,
  non-standard SQL integration. Running both means extra plumbing to copy data and route queries.
  (S8) `[verified: read in source]` The Guardian treats its Elasticsearch cluster as rebuildable
  from the primary database, which is that advice in practice. (S6) `[verified: read in source]`
- **Graph**: a graph can always be simulated with node and edge tables, plain SQL is awkward for
  traversals, SQL:2023 added property graph queries, and the authors cite studies where relational
  simulation outperformed graph systems. Native graph storage helps for long edge chains. (S8)
  `[verified: read in source]`
- **Time-series**: no source read this session covers time-series databases. `[unverified: memory]`
  Only S17 touches it, naming high-volume time-series data as an exception to its one-table rule.
  `[verified: read in source]`

### 2.3 What drives the choice

- **Access patterns known or unknown.** If you do not yet know your queries, the relational model
  lets you defer the question; DynamoDB-style design requires knowing them first. (S17)
  `[verified: read in source]` Discord's selection started by writing down read and write patterns
  (random reads, about 50/50 read/write) and a requirements list before picking Cassandra. (S3)
  `[verified: read in source]`
- **Consistency and transactions.** Dynamo explicitly gave up isolation and multi-item updates (S1).
  Discord found the practical cost: concurrent edit and delete of one message left a row with only
  some columns, because every Cassandra write is an upsert resolved last-write-wins per column.
  (S3) `[verified: read in source]`
- **Defaults matter more than features.** Jepsen's 2020 analysis of MongoDB 4.2.6 found that the
  default write concern could lose acknowledged writes and the default read concern could see
  uncommitted data, that transactions ignored safer settings made at database or collection level,
  and that even the strongest settings showed anomalies that violate snapshot isolation. MongoDB
  identified a retry-mechanism bug and scheduled a patch for 4.2.8. This describes one version in
  2020, not the product today. (S19) `[verified: read in source]`
- **Schema flexibility.** Offered by documents (S14) and also by a JSON column inside a relational
  database (S13, S6). `[verified: read in source]`
- **Scale and availability.** The strongest first-party reason to leave a general-purpose database:
  Discord's MongoDB data and index stopped fitting in RAM at about 100 million messages and latency
  became unpredictable (S3); Amazon needed writes to succeed during failures (S1).
  `[verified: read in source]`
- **Who operates it.** A recurring finding is that operations, not the data model, decide outcomes.
  Amazon engineers preferred managed services over running Dynamo themselves even when Dynamo fitted
  their needs better (S2). The Guardian left MongoDB mainly to stop managing a database and lost "at
  least two months of engineering time a year" to that work (S6). Discord, with four backend
  engineers, valued a system it did not have to worry about (S3). `[verified: read in source]`
- **Small scale changes the answer.** The Guardian judged Postgres ample for a write-heavy tool with
  a few hundred concurrent users and about 2.3 million items. (S6) `[verified: read in source]`

### 2.4 The default, and the case for and against it

- **For "start relational".** S8: the relational model with SQL remains dominant and has absorbed
  the good ideas of its rivals; a relational system gives a path forward as an application grows.
  S11: MySQL and Postgres are "boring" in the good sense, meaning their capabilities and, more
  importantly, their failure modes are well understood. S6: Postgres's maturity meant most questions
  already had published answers. S13: flexible JSON can live inside it. `[verified: read in source]`
- **Against a blanket default.** Fowler (2011): for a new strategic application you should no
  longer assume persistence is relational, and should ask first how the data will be manipulated.
  His example: a team that only looked up page elements by ID, with no transactions and no shared
  database, was better served by a key-value store. But he also guessed that most projects,
  "probably a majority", are better off staying relational. (S10) `[verified: read in source]`
- **Against, from scale.** Amazon (S1) and Discord (S3) describe workloads where the relational or
  general-purpose option was the wrong fit. Both are large, single-shape workloads accessed by key.
  `[verified: read in source]`
- **A fair synthesis.** The sources that argue against the default argue from a known, narrow
  access pattern at high volume, or from a need to stay writable through failures. The sources that
  argue for it argue from unknown future queries and operating cost. `[derived]`

### 2.5 The cost of running more than one database

- Fowler, the advocate, states the cost himself: each storage technology is a new interface to
  learn, storage is usually the performance bottleneck so you must understand each one well, and
  clustered stores raise new consistency and availability questions. (S10)
  `[verified: read in source]`
- McKinley's model: a company has roughly three "innovation tokens"; choosing an unfamiliar
  database spends one. Each added technology must be monitored, tested and understood, and the
  long-term cost of keeping a system reliable far exceeds the inconvenience met while building.
  Before adding one, ask how you would solve the problem with what you already run, and write down
  what makes that prohibitively hard. If the new thing overlaps an old one, commit to migrating.
  (S11) `[verified: read in source]`
- His worked case: Etsy built activity feeds on its existing MySQL and Memcached instead of adding
  Redis; it was harder to build, then scaled 20 times over several years with no dedicated work
  because it sat on the shared platform. He is not absolutist: Etsy added Solr for faceted
  full-text search. (S11) `[verified: read in source]`
- S8 on text search: running a search engine beside a relational database needs plumbing to copy
  data across and application changes to route queries. (S8) `[verified: read in source]`
- Amazon's experience that self-run Dynamo's operational complexity "became a barrier to adoption"
  is the same cost seen from inside one company. (S2) `[verified: read in source]`

### 2.6 Published migrations and why they happened

| Who, when | From, to | Stated reason | Kind of change | Source |
|-----------|----------|---------------|----------------|--------|
| Amazon, by 2007 | relational databases to Dynamo for some services | key-only access, availability during failures, scale-out, operating cost | relational to key-value | S1 `[verified: read in source]` |
| Amazon, 2012 | Dynamo and SimpleDB to DynamoDB | Dynamo too hard to operate per team; SimpleDB tables capped at 10 GB with unpredictable latency because every attribute was indexed | key-value to managed key-value with a richer table model | S2 `[verified: read in source]` |
| Discord, late 2015 to 2016 | MongoDB to Cassandra (messages) | data and index no longer fitted in RAM at about 100 million messages; unpredictable latency; wanted linear scaling and automatic failover | document to wide-column | S3 `[verified: read in source]` |
| Discord, May 2022 | Cassandra to ScyllaDB (messages) | hot partitions, compaction backlog, garbage-collection pauses, heavy on-call load | same data model, different engine | S4 `[verified: read in source]` |
| Uber, by 2016 | Postgres to MySQL with the Schemaless layer | write amplification with many indexes, physical replication, replica corruption bug in 9.2, slow major upgrades | same data model, different engine | S5 `[verified: read in source]` |
| The Guardian, 2017 to Apr 2018 | MongoDB to Postgres on a managed service (JSONB) | burden and cost of self-managing the cluster, two outages, encryption at rest; DynamoDB was considered first | document to relational, keeping the documents | S6 `[verified: read in source]` |

Patterns worth putting on the page:

- Two of the six are not changes of database *kind* at all (Discord 2022, Uber). They are changes
  of engine for operational and storage-engine reasons. `[derived]`
- Migrations were done by dual-writing or proxying to both stores, copying history, comparing
  results, then switching. The Guardian's took about ten months for 2.4 million items; Discord's
  first move phased MongoDB out within a week of switching primaries. (S6, S3, S4)
  `[verified: read in source]`
- Early plans for migration helped: Discord says it planned "everything for easy migration" from
  the start (S3); the Guardian's old API had MongoDB details up to the controller level, so they
  wrote a second API instead of adapting the first (S6). `[verified: read in source]`
- A specialised store does not end the story. Discord expected Cassandra to be low maintenance in
  2017 and by 2022 described the same cluster as high-toil. (S3, S4) `[verified: read in source]`

### 2.7 Failure modes found in sources

- **Queries outside the planned access path.** Slow and expensive in key-value and wide-column
  designs. (S17) `[verified: read in source]`
- **Unbounded partitions.** Discord saw warnings at 100 MB partitions although Cassandra advertised
  2 GB; it added a time bucket (about 10 days) to the partition key. (S3)
  `[verified: read in source]`
- **Hot partitions.** One busy channel raised latency across the whole cluster because reads and
  writes used quorum consistency. (S4) `[verified: read in source]`
- **Deletes are not free in log-structured, eventually consistent stores.** Tombstones: see the
  incident in `talks-and-incidents.md`. Writing nulls also created tombstones; Discord's schema had
  16 columns with 4 set on average. (S3) `[verified: read in source]`
- **No cross-item invariants.** Missing foreign keys in MongoDB (S14); the edit/delete race in
  Cassandra (S3). `[verified: read in source]`
- **Working set outgrows memory.** Discord on MongoDB. (S3) `[verified: read in source]`
- **Weak defaults.** S19. `[verified: read in source]`
- **Large documents under concurrent update.** Row-level lock on the whole row in Postgres JSON.
  (S13) `[verified: read in source]`
- **Too many secondary indexes on a write-heavy relational table.** S5.
  `[verified: read in source]`
- **Operational burden of a self-managed cluster.** S2, S4, S6. `[verified: read in source]`
- **Data duplication when nesting a many-to-many relationship.** S8 `[verified: read in source]`.
  The well-known Diaspora account of this could not be opened; see section 4.

### 2.8 Defences

- Write down access patterns and requirements before choosing. (S3, S17)
  `[verified: read in source]`
- Prefer what you already operate; require a written reason to add a store. (S11)
  `[verified: read in source]`
- Use a JSON column for the flexible part before adopting a document database. (S13, S6)
  `[verified: read in source]`
- Keep the database behind an interface so it can be replaced; dual-write and compare when moving.
  (S3, S4, S6) `[verified: read in source]`
- Treat search indexes as derived data that can be rebuilt from the primary store. (S6, S8)
  `[verified: read in source]`
- Check and set consistency options explicitly instead of trusting defaults. (S19)
  `[verified: read in source]`
- Favour a managed service if nobody on the team wants to run a database. (S2, S6)
  `[verified: read in source]`

---

## 3. Numbers

### 3.1 Sourced numbers

All are one organisation's figures or a product's documented limits. None is a comparative
benchmark. No source read this session contains a fair cross-database benchmark, and none is
offered here.

| # | Number | Conditions and caveats | Source |
|---|--------|------------------------|--------|
| N1 | Dynamo targeted objects "usually less than 1 MB"; an example SLA of a response within 300 ms for 99.9% of requests at 500 requests per second; initial design scale up to hundreds of storage hosts per instance | Amazon internal system, 2007. The SLA is given as an example, not a measurement. | S1 |
| N2 | Shopping cart service: tens of millions of requests and over 3 million checkouts in a single day | Amazon, holiday season before the 2007 paper. | S1 |
| N3 | DynamoDB peaked at 89.2 million requests per second during the 66-hour Prime Day event in 2021 | Amazon's own traffic on a multi-tenant managed service; aggregate across all tables, not one table or one node. | S2 |
| N4 | SimpleDB tables were limited to 10 GB | Historical limit that motivated DynamoDB. | S2 |
| N5 | Discord messages: 40 million a day (July 2016), 100 million a day (Dec 2016), over 120 million a day (Jan 2017) | Discord's announcements as restated in the post. The months are inferred from "In July ... in December" in a post dated January 2017. | S3 |
| N6 | MongoDB stopped coping at about 100 million stored messages (Nov 2015): data and index no longer fitted in RAM | A single replica set, one compound index; hardware not stated. Not a general MongoDB limit. | S3 |
| N7 | Cassandra at Discord in testing: writes sub-millisecond, reads under 5 ms | One week of testing, 2016; hardware and percentile not stated. | S3 |
| N8 | Discord's alert threshold: API response p95 above 80 ms | A requirement, not a database measurement. | S3 |
| N9 | 12 Cassandra nodes, replication factor 3, nearly 1 TB compressed per node (Jan 2017) | Discord. | S3 |
| N10 | Partition warnings at 100 MB although 2 GB was advertised; buckets of about 10 days; tombstone lifetime cut from 10 days (default) to 2 days | Cassandra 2.x era at Discord. | S3 |
| N11 | 177 Cassandra nodes with trillions of messages at the start of 2022; 72 ScyllaDB nodes after; 9 TB disk per ScyllaDB node versus 4 TB average per Cassandra node | Discord. Disk space, not data stored. | S4 |
| N12 | p99 fetching historical messages: 40 to 125 ms on Cassandra, 15 ms on ScyllaDB. p99 insert: 5 to 70 ms on Cassandra, 5 ms on ScyllaDB | Discord production, 2022 to 2023. The move also added request coalescing and new storage hardware, so this is not an engine-only comparison. | S4 |
| N13 | Migration rate up to 3.2 million messages per second; estimate cut from three months to nine days | Discord's custom migrator, 2022. | S4 |
| N14 | Uber's example: an update to one indexed field on a table with a dozen indexes had to be propagated to all 12 | Postgres 9.2, 2016 post. Later Postgres versions changed some of this behaviour. `[unverified: memory]` for the last sentence. | S5 |
| N15 | The Guardian: about 2.3 million content items; a few hundred concurrent users; two outages of at least an hour each; at least two months of engineering time a year on database management; migration took ten months and moved 2.4 million articles | The Guardian's CMS, 2015 to 2018. | S6 |
| N16 | PostgreSQL limits: table (relation) size 32 TB with the default 8 KB block; field size 1 GB; 1,600 columns per table; database size unlimited | Documented hard limits on the access date, not practical operating limits. | S12 |
| N17 | MongoDB: maximum BSON document size 16 mebibytes; at most 100 levels of nesting | Documented limits on the access date. | S16 |
| N18 | DynamoDB: maximum item size 400 KB (binary units); a transaction can contain at most 100 unique items and 4 MB of data | Documented limits on the access date. | S18 |
| N19 | Roughly 80% of users of MongoDB's hosted service used the default write concern and 99.6% the default read concern | MongoDB's own user research as reported by Jepsen, 2020. | S19 |
| N20 | Etsy activity feeds grew 20 times with no dedicated work | One feature at Etsy, early 2010s, anecdote. | S11 |

### 3.2 Derived arithmetic

- 120 million messages a day is about 1,400 a second on average (120,000,000 / 86,400 = 1,389).
  Peak would be higher. `[derived]` from N5.
- 177 nodes to 72 is 59% fewer nodes. Raw disk went from about 708 TB (177 x 4) to 648 TB (72 x 9),
  so the saving is in machines and toil more than in disk. `[derived]` from N11.
- 3.2 million a second for nine days is at most about 2.5 trillion rows (3.2e6 x 86,400 x 9), which
  is consistent with "trillions". `[derived]` from N13.
- Per-item ceilings span four orders of magnitude: 400 KB (DynamoDB), under 1 MB (Dynamo's target),
  16 MiB (MongoDB), 1 GB (a Postgres field). A design that embeds an unbounded list in one item
  hits the first two quickly. `[derived]` from N1, N16, N17, N18.
- The Guardian's whole data set (2.3 million items) is about 2% of the message count at which
  Discord's MongoDB struggled. Scale stories from one do not transfer to the other. `[derived]`

---

## 4. Disagreements and open questions

**Disagreements between sources**

1. **Is "relational by default" right?** S8 and S11 say yes in effect. S10 (2011) says do not
   assume it, then guesses most projects should still stay relational. S1 and S17 say relational
   does not scale for high-traffic key access. These are closer than they look: the dissenters
   argue from known key-based access at very large scale.
2. **Is schema flexibility a real advantage?** S14 presents it as central. S7 calls schema-last a
   niche. S8 says SQL's JSON type removes the difference. S13 offers JSON in Postgres but still
   recommends a fixed structure.
3. **Is embedding faster than joining?** S14 and S17 say keeping related data together improves
   performance. S8 says pre-joins are not necessarily faster and cost data independence. No source
   read gives a measurement.
4. **Do relational databases scale?** S1 (2007) and S17 say poorly. S8 says the inability of OLTP
   relational systems to scale in the 2000s is what created NoSQL, and that the major advances
   since have been in relational systems. The 2007 claim is dated; the page should date it.
5. **Polyglot persistence.** S10 expected it to spread because benefits outweigh costs. S11 calls
   the reasoning naive about operations. S8 lists it as one of three ways to handle text, with its
   plumbing cost.
6. **Are Postgres's storage problems reasons to avoid relational?** S5 is often quoted that way. Its
   own conclusion is a move to another relational engine. I did not read any Postgres community
   response; one is believed to exist. `[unverified: memory]`
7. **"Full ACID" claims.** MongoDB's documentation and marketing versus S19's findings for 4.2.6.
8. **Low maintenance.** S3 (2017) chose Cassandra for it; S4 (2023) reports the opposite at 15 times
   the node count.

**Could not verify this session**

- Sarah Mei's Diaspora account (social data with many-to-many relationships fitting a document
  store badly, leading to duplicated data and a move back to a relational database). Site
  unreachable. Model memory only; must not be cited as read.
- Anything from DDIA (B1). Believed to cover the relational versus document comparison, the
  object-relational mismatch, many-to-one and many-to-many relationships, and schema-on-read versus
  schema-on-write. `[unverified: memory]` Supports no claim.
- NoSQL Distilled (B2), believed to be where "polyglot persistence" and aggregate-oriented
  modelling are developed at book length. `[unverified: memory]`
- Time-series databases: no source.
- Any honest comparative benchmark between database kinds. None found; vendor benchmarks were not
  sought. The page should say plainly that such numbers depend on workload, schema and hardware.
- The Uber post's detailed claims about MVCC on replicas, the buffer pool and connection handling
  (sections not read).
- Whether the weaknesses in S19 and S5 still hold in current versions. Both describe specific old
  versions (MongoDB 4.2.6 in 2020, Postgres 9.2 in 2016).
- S9's co-author and venue; the Postgres documentation version behind S12 and S13.
- Whether the course-mirror PDF of S8 is identical to the published SIGMOD Record version.
- Sections of S1 (4 to 7) and S2 (3 onward) were not read, so nothing about their mechanisms is
  claimed here. Mechanisms belong to the sharding and replication pages anyway.

**Open questions for the writer and fact checker**

- The page's examples of leaving the default are all very large companies. The Guardian (small data,
  moved *to* relational) is the one account at ordinary scale and deserves weight.
- Where do "NewSQL" and distributed SQL sit? S8 mentions Spanner replacing Bigtable-based designs
  inside Google; I read only that sentence. Probably one line on the page, with scaling left to the
  sharding page.
- Redis is used as a database, cache and queue; this page should point to the cache page for the
  cache role.

---

## 5. Further reading picks

1. **Stonebraker and Pavlo, "What Goes Around Comes Around... And Around..."** (S8, 2024, length not
   counted; a long read). The strongest current argument for the relational default,
   with a section on each rival model. Opinionated; read it as one side. Free.
   https://db.cs.cmu.edu/papers/2024/whatgoesaround-sigmodrec2024.pdf
2. **DeCandia et al., "Dynamo"** (S1, 2007; sections 1 and 2 take 15 minutes). The clearest
   statement of when a relational database is the wrong tool, from the people who left it. Free.
   https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html
3. **Discord, "How Discord Stores Billions of Messages"** then **"...Trillions of Messages"** (S3,
   S4; 15 minutes each). A document store outgrown, a wide-column store chosen with a written
   requirements list, and what it cost six years later. Free.
   https://discord.com/blog/how-discord-stores-billions-of-messages
4. **The Guardian, "Bye bye Mongo, Hello Postgres"** (S6, 20 minutes). A migration at ordinary
   scale, driven by operations, keeping documents inside a relational database. Free.
   https://www.theguardian.com/info/2018/nov/30/bye-bye-mongo-hello-postgres
5. **Dan McKinley, "Choose Boring Technology"** (S11, 10 minutes). The case for counting the cost
   of every extra datastore. Free. https://mcfunley.com/choose-boring-technology
6. **AWS, "NoSQL design for DynamoDB"** (S17, 5 minutes). The shortest honest description of how
   key-value design inverts relational design. Free.
   https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html

Paid, not opened, offered as a pointer only: Kleppmann (and Riccomini in the 2nd edition),
*Designing Data-Intensive Applications*, the data models chapter.
