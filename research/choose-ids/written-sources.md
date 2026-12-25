# Research notes: "What makes a good identifier?" (written sources)

> **Orchestrator's ruling, 2026-12-25.** W20 is treated as `could not access` and supports no
> claim. Its host's robots file says no to AI training and yes to AI input; that is not clearly a
> permission for this use, the page does not need the source, and the owner has not ruled. Every
> finding below tagged W20 alone is not to be used on the page. The owner may rule otherwise.

Researcher pass over written sources for step 24 of the path (slug `choose-ids`), a decision
page: how a system should name its records. The options are a counter handed out by one database,
a random identifier (UUID version 4), a time-ordered identifier (UUID version 7, Snowflake-style
identifiers, ULID) and a key taken from the data itself (a natural key). Talks, slide decks and
first-party accounts of things going wrong are in the companion file `talks-and-incidents.md`; its
IDs (T-rows, I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, PDFs through
`pdftotext`) was read directly, not through a summarising tool. Seven web searches were used only
to find candidates; nothing is cited from a search digest. Where only part of a document was read
the level is `partial read` and the row says which part. Diagrams and charts did not survive text
extraction: nothing that lives only in a picture is cited. This matters for W21 and W22, whose
charts were not seen; only numbers printed as text or in text tables are used.

**Robots files.** The robots file of every host was read before reading anything from it.

- No rule against AI clients and no rule against the paths used: `www.rfc-editor.org`,
  `www.postgresql.org`, `dev.mysql.com`, `cloud.google.com` (served from `docs.cloud.google.com`
  after a redirect), `code.flickr.net`, `buildkite.engineering`, `www.credativ.de`,
  `ardentperf.com`, `www.crunchydata.com`, `brandur.org`, `cheatsheetseries.owasp.org`,
  `agiledata.org`, `seata.apache.org`, `www.buildkitestatus.com`.
- Files that state content signals and permit AI input: `planetscale.com`,
  `docs.cockroachlabs.com`, `docs.discord.com`, `dev.to` (all say yes to AI input; the first three
  also yes to training). `www.twilio.com` says yes to search and AI input and no to training, and
  disallows a resources folder that was not used. Reading a page to take notes is AI input, not
  training, so these were read. **For the orchestrator to confirm:** W20 rests on that reading of
  the `www.twilio.com` file; if the owner reads "no to training" as a refusal, W20 and the claims
  marked with it come out.
- `raw.githubusercontent.com` has no robots file (not-found). Three README files were read there
  from their authors' own public repositories (W12, W13, W14).
- `signalvnoise.com` has no robots file (the request returns the site's not-found page). Used in
  the talks file.
- **Refused or failed:** see rows X1 to X6 in the log. In short: `blog.x.com` answered 403 to the
  article request; `medium.com` disallows several AI clients by name and the Instagram engineering
  host did not answer; `www.cybertec-postgresql.com` disallows AI clients by name;
  `community.letsencrypt.org` disallows one AI client by name for the whole site, which the
  project's rule treats as a refusal; one article has been removed by its host's new owner; one
  address returned not-found.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say ID, key, primary key, surrogate key, GUID, UUID. These notes use
"identifier" for the value and "key" where a source is talking about the column a database indexes
on. "Counter" means a database sequence or auto-increment column. "Time-ordered" means the leading
bits are a timestamp, so later identifiers sort after earlier ones. Spelling is British; product
names and SQL keep their own spelling.

**What this page must not repeat or decide.** Clocks and ordering in general (step 19),
idempotency keys (33), partitioning and shard keys (15, 30) and ordering guarantees (36) belong to
other pages. They appear here only where a source draws the boundary: time-ordered identifiers
depend on a clock that can step backwards (section 2.6), and the same ordered key that helps one
B-tree overloads one node of a range-partitioned store (section 2.5).

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W28 (twenty-eight), plus I1, I2, I3 and T1 in the talks file. The gate (three) is met.

---

## 1. Source access log

| ID | Title | Author, year | URL | Tier | Access | What was actually read |
|---|---|---|---|---|---|---|
| W1 | RFC 9562, *Universally Unique IDentifiers (UUIDs)* | Davis, Peabody, Leach; IETF, May 2024 | https://www.rfc-editor.org/rfc/rfc9562.txt | 1 | `partial read` | Header and abstract; section 2.1 (motivation); 5.4 (version 4); 5.7 (version 7); 6.1 to 6.4 (timestamps, monotonicity and counters, generator state, distributed generation); 6.7 to 6.13 (collision resistance, uniqueness, unguessability, sorting, opacity, database considerations); 8 (security). Not read: versions 1, 2, 3, 5, 6, 8, the appendices |
| W2 | PostgreSQL documentation, "Numeric Types" | PostgreSQL Global Development Group; page for version 19 | https://www.postgresql.org/docs/current/datatype-numeric.html | 1 | `partial read` | The types table, "Integer Types" and "Serial Types" |
| W3 | PostgreSQL documentation, "UUID Type" | same | https://www.postgresql.org/docs/current/datatype-uuid.html | 1 | `full text read` | Whole page |
| W4 | PostgreSQL documentation, "UUID Functions" | same | https://www.postgresql.org/docs/current/functions-uuid.html | 1 | `full text read` | Whole page |
| W5 | PostgreSQL documentation, "Sequence Manipulation Functions" | same | https://www.postgresql.org/docs/current/functions-sequence.html | 1 | `partial read` | The caution on `nextval` never being rolled back, and on crashes |
| W6 | PostgreSQL documentation, `CREATE SEQUENCE` | same | https://www.postgresql.org/docs/current/sql-createsequence.html | 1 | `partial read` | The `CYCLE` and `CACHE` parameters and the Notes |
| W7 | MySQL 8.4 Reference Manual, "AUTO_INCREMENT Handling in InnoDB" | Oracle | https://dev.mysql.com/doc/refman/8.4/en/innodb-auto-increment-handling.html | 1 | `partial read` | The three lock modes and "usage implications" (lost values, value past the type's maximum) |
| W8 | MySQL 8.4 Reference Manual, "Clustered and Secondary Indexes" | Oracle | https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html | 1 | `full text read` | Whole section |
| W9 | MySQL 8.4 Reference Manual, "The Physical Structure of an InnoDB Index" | Oracle | https://dev.mysql.com/doc/refman/8.4/en/innodb-physical-structure.html | 1 | `partial read` | The paragraph on page fill for ordered and random inserts |
| W10 | MySQL 8.4 Reference Manual, "Integer Types" | Oracle | https://dev.mysql.com/doc/refman/8.4/en/integer-types.html | 1 | `partial read` | The storage and range table |
| W11 | MySQL 8.4 Reference Manual, "Replication Source Options and Variables" | Oracle | https://dev.mysql.com/doc/refman/8.4/en/replication-options-source.html | 1 | `partial read` | The `auto_increment_increment` entry |
| W12 | Snowflake README | Twitter, 2010 | https://raw.githubusercontent.com/twitter-archive/snowflake/snowflake-2010/README.mkd | 1 | `full text read` | Whole file, at the tag `snowflake-2010` of the archived repository |
| W13 | ULID specification | ulid project (README of `ulid/spec`, branch `master`) | https://raw.githubusercontent.com/ulid/spec/master/README.md | 1 | `partial read` | Introduction and the Specification section (components, sorting, encoding, monotonicity, binary layout). Not read: list of implementations |
| W14 | Sonyflake README | Sony (branch `master`) | https://raw.githubusercontent.com/sony/sonyflake/master/README.md | 1 | `full text read` | Whole file |
| W15 | Discord developer documentation, API Reference, "Snowflakes" | Discord | https://docs.discord.com/developers/reference | 1 | `partial read` | The Snowflakes section and "ID Serialization" |
| W16 | Spanner documentation, "Schema design best practices" | Google Cloud; page last updated 2026-12-17 | https://cloud.google.com/spanner/docs/schema-design | 1 | `partial read` | "Choose a primary key to prevent hotspots", the UUID subsection, "Bit-reverse sequential values" |
| W17 | CockroachDB documentation, `SERIAL` | Cockroach Labs; version 26.4 | https://www.cockroachlabs.com/docs/stable/serial | 1 | `partial read` | Introduction; generated values for the `rowid` and `sql_sequence` modes |
| W18 | "Ticket Servers: Distributed Unique Primary Keys on the Cheap" | Flickr engineering blog, 8 February 2010 (the page credits Kay Kremerskothen as poster) | https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/ | 1 | `full text read` | Whole article |
| W19 | "Goodbye integers. Hello UUIDv7!" | Gordon Chan, Buildkite, 25 September 2023 | https://buildkite.com/resources/blog/goodbye-integers-hello-uuids/ (redirects to `buildkite.engineering`) | 1 | `full text read` | Whole article |
| W20 | "A brief history of the UUID" | Rick Branson, Segment (now on Twilio's site), 7 June 2017 | https://segment.com/blog/a-brief-history-of-the-uuid/ (redirects to `www.twilio.com`) | 1 | `partial read` | Opening; "When Worlds Collide"; "Flakey Friends"; "The Best of Both Worlds" up to the timestamp paragraph. The page's machine-written summary box was ignored |
| W21 | "A deeper look at old UUIDv4 vs new UUIDv7 in PostgreSQL 18" | Josef Machytka, credativ, 5 December 2025 | https://www.credativ.de/en/blog/postgresql-en/a-deeper-look-at-old-uuidv4-vs-new-uuidv7-in-postgresql-18/ | 2 | `partial read` | Everything except the per-page histogram section. Text was read from the copy the site shows on its UUID tag page; the article address was opened to confirm title, author and date |
| W22 | "UUID Benchmark War" | Jeremy Schneider, 3 February 2024 | https://ardentperf.com/2024/02/03/uuid-benchmark-war/ | 2 | `partial read` | Introduction, results table, setup, run overview, start of run details. Charts not seen |
| W23 | "The Problem with Using a UUID Primary Key in MySQL" | Brian Morrison II, PlanetScale, 19 March 2024 | https://planetscale.com/blog/the-problem-with-using-a-uuid-primary-key-in-mysql | 2 | `full text read` | Whole article (diagrams not seen) |
| W24 | "Designing APIs for humans: Object IDs" | Paul Asjes (writing about Stripe's identifiers), 30 August 2022 | https://dev.to/stripe/designing-apis-for-humans-object-ids-3o5a (redirects to another account's address on the same site) | 2 | `partial read` | From the start to the beginning of "Preventing human error" |
| W25 | "Identity Crisis: Sequence v. UUID as Primary Key" | Brandur Leach, 29 June 2021 | https://brandur.org/nanoglyphs/026-ids | 2 | `partial read` | Opening, the version 4 and `bigserial` sections. Its two charts (taken from X5) were not seen |
| W26 | "Insecure Direct Object Reference Prevention Cheat Sheet" | OWASP | https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html | 1 | `partial read` | Introduction, examples, "Identifier complexity" |
| W27 | "Choosing a Primary Key: Natural or Surrogate?" | Scott W. Ambler, Agile Data (site copyright 2002 to 2026; the essay carries no date) | https://agiledata.org/essays/keys.html | 2 | `partial read` | Sections 2 and 3 and tips 4 and 5 |
| W28 | "The Integer at the End of the Universe: Integer Overflow in Postgres" | Jesse Soyland, Crunchy Data, 3 March 2023 | https://www.crunchydata.com/blog/the-integer-at-the-end-of-the-universe-integer-overflow-in-postgres | 2 | `partial read` | Opening section and the monitoring query. The repair procedures were not read |
| X1 | "Announcing Snowflake" | Twitter engineering blog, 2010 | https://blog.x.com/engineering/en_us/a/2010/announcing-snowflake | 1 | `could not access` | The site answered 403. Not retried. W12, the README in the same team's repository, is used instead |
| X2 | "Sharding & IDs at Instagram" | Instagram engineering, 2012 | on `instagram-engineering.com` | 1 | `could not access` | The host did not answer, and the platform that serves it (`medium.com`) disallows AI clients by name. Not fetched. Nothing about its design is cited; W19 and W1 only name it |
| X3 | Article on UUID, serial and identity columns as keys | Cybertec, 2021 (as described by W25) | on `www.cybertec-postgresql.com` | 2 | `could not access` | Robots file disallows AI clients by name. Not fetched |
| X4 | "2019.11.17 Autoincrement maxed out" | Let's Encrypt community forum | on `community.letsencrypt.org` | 1 | `could not access` | Robots file disallows one AI client by name for the whole site. Not fetched. The incident is therefore not used |
| X5 | "Sequential UUID Generators" | Tomas Vondra, 2ndQuadrant, 2018 (date as given by W22) | https://www.2ndquadrant.com/en/blog/sequential-uuid-generators/ | 2 | `could not access` | The address now redirects to the home page of the company that bought the publisher. No archive copy was sought. Its benchmark is known here only through W19, W22 and W25 mentioning it, which is `secondary summary` and supports no number |
| X6 | GitHub availability report, May 2020 | GitHub | two guessed addresses on `github.blog` | 1 | `could not access` | Both returned not-found. A search digest attributed an identifier overflow to this report; unconfirmed, not used |
| X7 | *Designing Data-Intensive Applications* | Kleppmann, 2017 | paid book | 2 | `model memory` | Not opened. Supports no claim |

---

## 2. Findings

### 2.1 What an identifier is for, and the four families

- A database table needs one value per row that is unique and never null; in MySQL's InnoDB that
  primary key is also the order in which the rows themselves are stored (W8).
  `[verified: read in source]`
- The four families the page compares, with the source that defines each:
  1. **Counter from one database.** PostgreSQL's `serial` types are shorthand for an integer
     column whose default takes the next value of a sequence (W2). MySQL's equivalent is an
     `AUTO_INCREMENT` column (W7, W8). `[verified: read in source]`
  2. **Random.** UUID version 4: 128 bits of which 122 are random; six bits are fixed to mark the
     version and variant (W1 section 5.4). `[verified: read in source]`
  3. **Time-ordered.** UUID version 7 (W1 section 5.7), Snowflake (W12), ULID (W13) and their
     relatives: a timestamp in the leading bits, then something to separate identifiers made in
     the same instant (random bits, or a machine number plus a counter).
     `[verified: read in source]`
  4. **Natural key.** One or more attributes that already exist in the business and are unique
     there, as opposed to a surrogate key, which is a new column with no business meaning (W27).
     `[verified: read in source]`
- Why the question got harder: the UUID standard's own motivation says database counters stop
  working well once an application is spread over several machines, because coordinating the next
  number across a network becomes a burden; identifiers that need no coordination are the
  alternative (W1 section 2.1). `[verified: read in source]`
- The standard's authors surveyed sixteen existing time-ordered schemes (ULID, Snowflake,
  Sonyflake, KSUID, MongoDB's ObjectID and others) before defining version 7 (W1 section 2.1).
  That is evidence that many teams hit the same problem independently.
  `[verified: read in source]`

### 2.2 A counter from one database

- **What it gives.** Small values (4 or 8 bytes, W2), handed out in order, so new rows land
  together at one end of the index. A reader can say "order 56" aloud (W24). W25 lists human
  friendliness and low write-ahead-log volume as the main advantages.
  `[verified: read in source]`
- **Ranges.** PostgreSQL `serial` is a 4-byte integer, 1 to 2,147,483,647; `bigserial` is 8 bytes,
  1 to 9,223,372,036,854,775,807. The documentation says to use `bigserial` if more than 2^31
  identifiers are expected over the table's life (W2). MySQL's signed `INT` and `BIGINT` have the
  same maxima; unsigned doubles them (W10). `[verified: read in source]`
- **Gaps are normal.** A value taken from a PostgreSQL sequence is used up even if the inserting
  transaction rolls back, so the column has holes; sequences "cannot be used to obtain gapless"
  numbering (W2, W5, W6). MySQL says the same: values generated by a rolled-back transaction are
  lost and not reused (W7). **Quote for checking** (W5): "PostgreSQL sequence objects cannot be
  used to obtain “gapless” sequences". `[verified: read in source]`
- **Order is not strictly insertion order either.** With a sequence cache larger than one, each
  session pre-allocates a block, so values are distinct but can be handed out of order across
  sessions (W6). In MySQL's default "interleaved" lock mode, values are unique and increasing but
  concurrent statements interleave and bulk inserts can leave gaps (W7).
  `[verified: read in source]`
- **What breaks with more than one writer.** A sequence is unique only inside one database; the
  PostgreSQL manual says UUIDs give a better uniqueness guarantee for distributed systems for
  exactly that reason (W3). Flickr, with many MySQL shards in master-master pairs, could not use
  per-table auto-increment because it cannot guarantee uniqueness across physical and logical
  databases (W18). `[verified: read in source]`
- **Workaround 1: step and offset.** MySQL has two variables for circular replication: each
  server takes every Nth number starting from its own offset. MySQL's Group Replication sets the
  step to 7 by default and the offset to the server's number (W11). `[verified: read in source]`
- **Workaround 2: a central ticket server.** Flickr ran dedicated MySQL servers whose only job
  was handing out numbers: one row per sequence, replaced on each request to bump the
  auto-increment. To avoid a single point of failure it ran two, one issuing odd numbers and one
  even, using the step-and-offset variables, with requests alternated between them. In production
  from January 2006; the site was taking over 60 photo uploads a second when the article was
  written (W18). The two servers drift apart by a few hundred thousand numbers, which the authors
  say hurts no one (W18): identifiers from this scheme are unique but only roughly ordered.
  `[verified: read in source]`
- Flickr rejected GUIDs because they are big and index badly in MySQL, and index size decides
  whether indexes fit in memory (W18). `[verified: read in source]`
- **Workaround 3: block allocation ("high-low").** The application fetches a high value from a
  shared source and assigns the low digits itself, returning to the source only when the block is
  used up (W27). PostgreSQL's sequence cache is the same idea inside the database (W6).
  `[verified: read in source]`
- **In a distributed SQL database a counter is a coordination point.** CockroachDB's manual says
  a real SQL sequence needs coordination between nodes on every use, which causes contention, and
  recommends its timestamp-plus-node function or random UUIDs instead (W17).
  `[verified: read in source]`

### 2.3 Random identifiers (UUID version 4)

- **What it gives.** Any machine can make one without asking anyone (W1 section 2.1, W25). It
  can be made in the application before the row is inserted. It reveals nothing about how many
  records exist (W19, W24, W25). `[verified: read in source]`
- **Index locality.** Consecutive random values are far apart in the index, so inserts land at
  random places. The standard calls the effect on B-trees potentially "dramatic" (W1 section 2.1)
  and says the real-world difference between ordered and random inserts "can be one order of
  magnitude or more" (W1 section 6.11). `[verified: read in source]`
- **Why locality matters, mechanically.** With a counter, the index works on a handful of pages
  at its right-hand end; with random keys every part of the index is touched, so more pages must
  be in memory and more are missed (W25, W19). When recent rows are the ones read most, random
  keys scatter them across the index and the cache hit ratio falls (W19).
  `[verified: read in source]`
- **Page fill.** InnoDB leaves one sixteenth of each page free; pages filled by ordered inserts
  end about 15/16 full, pages filled in random order end between 1/2 and 15/16 full (W9). So a
  randomly keyed clustered index is bigger for the same rows. `[verified: read in source]`
- **More log.** W25 states that scattered page writes mean more write-ahead log to write and
  ship to replicas; Buildkite saw its log rate halve after moving off random keys, though other
  changes were made in the same six weeks (W19; numbers in section 3).
  `[verified: read in source]`
- **Size.** A UUID is 128 bits. Stored as text it takes 288 bits (36 characters), so the
  standard says databases should store the 128-bit binary value where they can (W1 section 6.13).
  In MySQL every secondary index entry carries the primary key, so a long key enlarges every
  index on the table (W8). PlanetScale gives the comparison as a 32-bit integer against 128 bits
  in binary or 288 as a 36-character string (W23). `[verified: read in source]`
- **Buildkite's judgement on size:** twice 64 bits, but marginal next to the rest of the row
  (W19). Flickr's judgement in 2010 was the opposite (W18). The difference is how many indexes
  and how tight memory is. `[verified: read in source]` for both statements; the reconciliation
  is `[derived]`.
- **Random does not mean secret.** See section 2.7.

### 2.4 Time-ordered identifiers

**UUID version 7 (the standard).**

- Layout: a 48-bit count of milliseconds since the Unix epoch, then the version and variant
  bits, then 74 bits that are random by default (W1 section 5.7). The 48-bit timestamp lasts
  until about the year 10889 (W1 section 6.1). `[verified: read in source]`
- Part of the 74 bits may instead hold a sub-millisecond fraction of the clock (up to 12 bits) or
  a counter, so that identifiers made within one millisecond on one generator still sort in
  creation order (W1 sections 5.7 and 6.2). `[verified: read in source]`
- They sort correctly as raw bytes and as text, with no parsing (W1 section 6.11).
  `[verified: read in source]`
- The standard recommends version 7 over the older time-based versions 1 and 6 where possible
  (W1 section 5.7), and advises against putting a network card address in an identifier at all
  (W1 section 8). `[verified: read in source]`
- **Database support.** PostgreSQL has a built-in `uuidv7()` function; its timestamp is
  milliseconds plus a sub-millisecond part plus random bits. A companion function extracts the
  timestamp from a version 1 or 7 value (W4). W21 says this arrived in PostgreSQL 18 (W21). The
  documentation page read is the one for version 19. `[verified: read in source]`
- **Compatibility cost seen in practice.** Buildkite first put a timestamp in the leading 48 bits
  but left the version marked as 4, because setting it to 7 broke some customers' systems that
  validated UUIDs and did not yet know version 7 (W19). `[verified: read in source]`

**Snowflake-style: time, machine, sequence in 64 bits.**

- Twitter's requirements: at least 10,000 identifiers a second per process, about 2 ms response,
  no coordination between generating machines, roughly time-ordered, sortable without loading the
  record, and under 64 bits because 128-bit schemes were ruled out (W12).
  `[verified: read in source]`
- Layout: 41 bits of milliseconds from a custom epoch (about 69 years), 10 bits of configured
  machine number (up to 1,024 machines), 12 bits of sequence (4,096 per millisecond per machine,
  with protection against rolling over within a millisecond) (W12).
  `[verified: read in source]`
- The ordering promise is deliberately loose: identifiers are "k-sorted", with a promised bound
  of one second and a target of tens of milliseconds (W12). `[verified: read in source]`
- Variants trade the fields differently. Sonyflake: 39 bits of time in 10 ms units (174 years),
  8 bits of sequence, 16 bits of machine number, so at most 256 identifiers per 10 ms per
  instance (W14). Discord: 42 bits of milliseconds since the start of 2015, 5 bits of worker,
  5 bits of process, 12 bits of increment (W15). CockroachDB's `unique_rowid()`: 48 bits of time
  at 10-microsecond granularity from a 2015 epoch (89 years) and 15 bits of node instance (W17).
  `[verified: read in source]`
- **Someone must hand out machine numbers.** The Snowflake README says the machine number is
  configured (W12); W20 describes the original design as needing dedicated generator servers and a
  coordination service to assign host numbers. Sonyflake defaults to the lower 16 bits of the
  machine's private network address and offers a hook to check uniqueness (W14).
  `[verified: read in source]`
- **A side benefit: paging by time.** Discord's API pages with before and after identifiers, and
  a client can build an identifier for any moment by shifting a timestamp into place (W15).
  `[verified: read in source]`
- **A 64-bit number can be too big for a client.** Discord always returns identifiers as strings
  in its HTTP API because 64-bit integers overflow in some languages (W15).
  `[verified: read in source]`

**ULID.**

- 128 bits: 48-bit millisecond timestamp and 80 random bits, written as 26 characters of
  Crockford's base 32, which sort as text in time order. Sort order within one millisecond is not
  guaranteed unless the optional monotonic mode is used, which increments the random part and
  fails on overflow (W13). `[verified: read in source]`
- Its stated motivation is the same as version 7's: random UUIDs fragment data structures, and
  the usual text form is wasteful (W13). `[verified: read in source]`

**KSUID (Segment).** 160 bits: a 32-bit timestamp at one-second resolution and 128 random bits.
It grew out of a need to group messages by time when archiving them. Its uniqueness does not
depend on host information or the clock, only on the size of the random part (W20).
`[verified: read in source]`

### 2.5 Natural keys against surrogate keys, and the choice in general

- A natural key already exists and needs no new column. Its weakness is that it carries business
  meaning, and business meaning changes; when it does, every table that refers to it changes too.
  A surrogate key confines such a change to one table (W27). `[verified: read in source]`
- The UUID standard makes the same point from experience: postal codes, licence numbers and
  similar values look unique and fixed until an edge case forces a change, and it advises against
  building keys from such "names" (W1 section 6.13). `[verified: read in source]`
- Ambler's exceptions: he uses natural keys for small lookup tables whose values are stable; and
  whichever is chosen, searches on the natural attributes must still be supported (W27).
  `[verified: read in source]`
- A surrogate shown to users becomes a natural key in effect: once people search by it or read it
  out, it has acquired business meaning (W27). This is a caution about exposing any internal
  identifier. `[verified: read in source]`
- MySQL's manual gives the practical default: if there is no logical unique non-null column, add
  an auto-increment column (W8). `[verified: read in source]`
- **Two identifiers per record is a real option.** Buildkite ran for years with a sequential
  integer primary key for joins and indexing and a separate UUID for anything customer-facing
  (W19, I2). Its cost: a second indexed column and logic to translate; they later dropped it for
  one time-ordered UUID (W19). `[verified: read in source]`
- **A prefix that names the type.** Stripe's identifiers begin with a short tag for the object
  type, so a person or a program can tell what kind of thing an identifier refers to, and an API
  can accept several types in one field and know which table to read (W24).
  `[verified: read in source]`
- **The advice reverses on a range-partitioned distributed database.** Spanner's manual says not
  to lead a busy table's key with a value that only goes up, because every insert then lands on
  one split and one server; it recommends version 4 UUIDs or a bit-reversed sequence, and
  specifically not time-leading UUIDs (W16). CockroachDB recommends random UUIDs for the same
  reason: they spread inserts across nodes (W17). `[verified: read in source]`
  The general rule this implies: ordered keys are good for one B-tree and bad for a store that
  splits the key range across machines. `[derived]`. The detail belongs to steps 15 and 30.

### 2.6 Failure modes

- **The counter runs out.** A 4-byte column holds 2,147,483,647 values. In PostgreSQL the
  sequence then raises an error on every `nextval` unless it was created to cycle (W6); storing an
  out-of-range integer is an error (W2). W28 shows the error text and a query that reports how
  much of each sequence and column is used. MySQL documents the behaviour past the type's maximum
  as undefined (W7). Two first-party outages from this are I1 and I2 in the talks file.
  `[verified: read in source]`
- **The column that refers to the key is narrower than the key.** Widening the primary key is not
  enough if a foreign key that stores it is still 4 bytes (I2). `[verified: read in source]`
- **The clock steps backwards.** A generator that builds identifiers from the clock can repeat one
  if the clock repeats. The standard says implementations must decide how to handle a clock moved
  back by hand or by time synchronisation, should check that each identifier is greater than the
  last, and may reuse the previous timestamp and bump the counter (W1 sections 6.1 and 6.2).
  Snowflake refuses to issue identifiers until the clock passes the last time it used, and
  recommends running time synchronisation in a mode that never steps backwards (W12). Refusing
  means the generator, and whatever needs identifiers, is unavailable for that interval (I3).
  `[verified: read in source]`
- **Too many requests in one tick.** When the per-millisecond sequence is used up the generator
  must wait for the next tick or error; the standard forbids knowingly returning a duplicate
  (W1 section 6.1; W12; I3). `[verified: read in source]`
- **Two generators with the same machine number.** Then both produce the same identifiers for the
  same millisecond and sequence. A first-party account of this happening, from deriving the number
  from the low bits of a network address, is I3. `[verified: read in source]`
- **A weak random source.** Collision odds assume good randomness. The standard says to use a
  cryptographically secure generator and to reseed after a process fork (W1 section 6.9). Segment
  reports a real case where a bug in how a cryptographic library handled forking gave a
  pure-PHP UUID library a high collision rate, and argues that implementation bugs and
  misconfiguration are far likelier than chance collisions (W20). `[verified: read in source]`
- **The timestamp field runs out.** Each layout has an end date: about 69 years for Snowflake
  (W12), 174 for Sonyflake, after which it returns an error (W14), 89 for CockroachDB's function
  (W17), the year 10889 for version 7 and ULID (W1, W13). `[verified: read in source]`
- **The natural key changes.** Covered in 2.5 (W27, W1 section 6.13).

### 2.7 What an exposed identifier leaks

- **Counts and growth.** A sequential identifier tells a new customer how many came before, and
  watching it over time shows the rate (W24, W25, W19). `[verified: read in source]`
- **Neighbours.** If mine is 42, 41 probably exists. Where an endpoint fails to check
  permission, an attacker can walk the numbers; this is the "insecure direct object reference"
  weakness (W26, W24). `[verified: read in source]`
- **Unguessable identifiers are a second layer, not the fix.** OWASP: complex identifiers can
  make guessing impractical, but the access check is still essential, because an attacker may
  obtain a valid address some other way (W26). The UUID standard goes further: do not assume UUIDs
  are hard to guess, and never use one as a capability whose possession alone grants access
  (W1 section 8). `[verified: read in source]`
  **Quote for checking** (W1 section 8): "Implementations SHOULD NOT assume that UUIDs are hard to
  guess."
- **Creation time.** A time-ordered identifier carries its creation time to the millisecond, and
  a run of them shows the request rate. PostgreSQL ships a function that reads it out (W4); W21
  demonstrates this and calls it a possible leak that most applications will not mind. The
  standard calls it a very small attack surface and says to use version 4 where an identifier
  takes part in a security function (W1 section 8). `[verified: read in source]`
- **A counter inside the identifier is guessable.** Where a generator increments by one within a
  millisecond, the next identifier is easy to predict; the standard says implementations that care
  about unguessability should increment by a random amount instead (W1 section 6.2). ULID's
  monotonic mode increments by one (W13). `[verified: read in source]`
- **Machine identity.** Version 1 UUIDs embed a network card address, which the standard now
  advises against on privacy grounds (W1 sections 2.1 and 8). Segment notes that one
  Snowflake-like scheme can expose host information the same way (W20). A Snowflake identifier
  exposes its machine number and sequence to anyone who knows the layout (W15 publishes how to
  extract each field). `[verified: read in source]` for the sources; the last sentence's
  generalisation is `[derived]`.

### 2.8 Defences

- Default integer keys to 8 bytes; the PostgreSQL manual, W25 and I1 all point the same way, and
  Rails made it the default in version 5.1 (I1). `[verified: read in source]`
- Alert when any identifier column or sequence passes a fraction of its range (Buildkite chose
  50%), audit foreign keys as well as primary keys, and add a test that fails when a new 4-byte
  identifier column is introduced (I2). W28 supplies a query for PostgreSQL.
  `[verified: read in source]`
- For time-based generators: remember the last timestamp used, never go below it, and decide in
  advance whether to wait, error or reuse the previous timestamp with a bumped counter (W1
  section 6.2, W12). `[verified: read in source]`
- Assign machine numbers from something that is actually unique, and check it at start-up (W14's
  hook; I3's lesson). `[verified: read in source]`
- Generate identifiers in the database when one database is the only writer: the standard notes
  that gives the best monotonicity (W1 section 6.13). `[verified: read in source]`
- Store UUIDs as 16 bytes, not text (W1 section 6.13, W23). `[verified: read in source]`
- Treat an identifier as opaque in clients: the standard advises against parsing it unless
  necessary (W1 section 6.12). `[verified: read in source]`
- Check permission on every object access whatever the identifier looks like (W26).
  `[verified: read in source]`

---

## 3. Numbers

Sourced numbers, with conditions.

| Number | Source | Conditions |
|---|---|---|
| 4-byte counter maximum 2,147,483,647; 8-byte maximum 9,223,372,036,854,775,807 | W2, W10 | Signed types; PostgreSQL has no unsigned integers (I2) |
| UUID: 128 bits; 122 random in version 4; 48-bit millisecond timestamp plus 74 other bits in version 7 | W1 sections 5.4, 5.7 | The standard, May 2024 |
| UUID as text: 288 bits against 128 binary | W1 section 6.13 | 36 characters of 8 bits |
| Ordered against random index inserts: "one order of magnitude or more" | W1 section 6.11 | The standard's general statement; no workload given |
| InnoDB pages about 15/16 full after ordered inserts; 1/2 to 15/16 full after random | W9 | MySQL 8.4 manual; clustered index |
| Snowflake: 41 + 10 + 12 bits; 69 years; 1,024 machines; 4,096 per ms per machine; required at least 10,000 a second per process and 2 ms response; ordering bound 1 s | W12 | Twitter's 2010 design notes; requirements, not measurements |
| Sonyflake: 39 + 8 + 16 bits; 10 ms unit; 174 years; 256 per 10 ms per instance; 65,536 machines | W14 | Defaults of the current library |
| Discord: 42 + 5 + 5 + 12 bits; epoch first second of 2015 | W15 | API reference as read |
| CockroachDB `unique_rowid()`: 48 bits at 10 µs, 15 bits instance, 89 years from 2015 | W17 | Manual for version 26.4 |
| ULID: 48 + 80 bits, 26 characters | W13 | Specification |
| KSUID: 32 + 128 bits, one-second resolution, 27 characters in base 62 | W20 | Segment, 2017 |
| Flickr: over 60 photos a second; ticket servers in production since January 2006; odd and even sides a few hundred thousand apart | W18 | February 2010 article |
| MySQL Group Replication default step between auto-increment values: 7 | W11 | MySQL 8.4 |
| Buildkite: about 50% less write-ahead log, and a similar fall in write IO, after moving to time-ordered UUIDs | W19 | PostgreSQL primary, 2022. The article says this came "along with several other changes over a 6 week period", so the share due to key order is not isolated |
| Insert 50 million rows, UUID primary key, into an empty table: 20 min 40 s random against 1 min 46 s time-ordered. A second 50 million on top: 46 min 17 s against 1 min 40 s | W21 | PostgreSQL 18, one statement generating keys with the built-in functions, one run, table of a UUID key plus a bigint; hardware and settings not stated. A bulk load, so it shows the worst case |
| Same test at 1 million rows: primary key index 40.0 MB random against 31.6 MB time-ordered (about 27% larger); average leaf fill 71% against 90%; leaf fragmentation about 50% against 0 | W21 | Same conditions; measured with `pgstatindex` |
| Insert 1 million rows into a 20-million-row table while querying it: text UUID 410 s and 4.31 GB at finish; native random UUID 375 s, 2.65 GB; version 7 290 s, 2.47 GB; bigint 290 s, 1.97 GB | W22 | PostgreSQL development branch of January 2024 with a version 7 patch; one core, 2 GB memory, 1 GB shared buffers; 10 clients; repeated three times on each of two servers. The author says the test could not separate version 7 from bigint on speed and suspects it would with more cache pressure |
| Collision: about 1 in 50 billion for 2^46 version 4 UUIDs | W20 | Segment's figure. **It does not match the arithmetic below; see section 4** |

Derived arithmetic. All `[derived]`; the fact checker should recompute.

- **Time to exhaust a 4-byte counter.** 2,147,483,647 values at 1,000 inserts a second last about
  24.9 days; at 100 a second about 249 days; at 10 a second about 6.8 years. Rolled-back inserts
  also consume values (W2, W7), so real tables run out sooner than their row count suggests.
- **Time to exhaust an 8-byte counter.** At one million inserts a second, about 292,000 years.
- **Timestamp lifetimes.** 2^41 ms is 69.7 years; 2^39 units of 10 ms is 174.2 years; 2^48 units
  of 10 µs is 89.2 years; 2^42 ms is 139.4 years (Discord, so until about 2154); 2^48 ms is about
  8,919 years, which from 1970 gives 10889. These agree with the sources' stated figures.
- **Snowflake ceiling.** 4,096 per millisecond is 4,096,000 a second per machine at most, and
  only if demand is even across milliseconds. Sonyflake's default is 25,600 a second per instance.
- **Collision odds for version 4** (birthday approximation, probability about n squared over
  twice 2^122): one billion identifiers, about 1 in 10^19; one trillion, about 1 in 10^13;
  2^46 (about 70 trillion), about 4.7 in 10 billion, that is roughly 1 in 2 billion; 103 trillion,
  about 1 in a billion.
- **Collision odds within one millisecond for version 7** when all 74 bits are random: a million
  identifiers generated in the same millisecond collide with probability about 2.6 in 10^11. The
  risk is per millisecond, because identifiers with different timestamps cannot be equal.
- **Key storage.** For one billion rows, the key column alone is 4 GB at 4 bytes, 8 GB at 8 bytes,
  16 GB at 16 bytes and 36 GB as 36-character text, before index overhead. In InnoDB each
  secondary index repeats the primary key (W8), so a table with three secondary indexes stores
  the key four times: moving from 8 to 16 bytes adds about 32 GB per billion rows.
- **W21's ratios.** 20 min 40 s over 1 min 46 s is about 11.7 times; 46 min 17 s over 1 min 40 s is
  about 27.7 times.
- **Basecamp's outage** (I1): 7:21 to 12:11 is 4 hours 50 minutes.

---

## 4. Disagreements and open questions

1. **Ordered or random?** W1, W19, W21, W23 and W25 say ordered keys are better for B-tree
   indexes. W16 and W17 say a leading value that only increases is harmful on their databases and
   recommend random keys. Both are right for their storage: one B-tree against a key range split
   across servers. The page should state the condition, not pick a winner. Note that W17's own
   default function is time-ordered, so even that vendor's position is mixed.
2. **Does the size of a UUID matter?** Flickr (W18, 2010) says yes, index size decides whether
   indexes fit in memory. Buildkite (W19, 2023) says the extra is marginal against the rest of a
   row. W22 measured 2.47 GB against 1.97 GB for version 7 against bigint on a three-column table
   where two of the columns were identifiers, which is close to a worst case for the size penalty.
3. **Is version 7 as fast as a counter?** W19 says insert performance is comparable. W22 measured
   equal speed but its author does not trust that result to generalise. W21 compares version 7
   only with version 4, not with bigint. No source read here settles it.
4. **Segment's collision figure.** W20 says 2^46 version 4 UUIDs give about a 1 in 50 billion
   chance of a collision. The birthday approximation gives about 1 in 2 billion, and that
   agrees with the widely quoted "103 trillion for one in a billion" (seen here only as W21
   quoting an encyclopaedia, so `secondary summary`). The page should use derived arithmetic, shown
   as such, not W20's figure.
5. **How much of Buildkite's 50% is key order?** Unknown; the article itself says other changes
   were made in the same period.
6. **W21 and W22 disagree on the size of the insert penalty** (roughly 12 to 28 times against
   about 1.3 times). The conditions differ completely: a single bulk statement into a table with
   nothing else going on against concurrent single-row transactions with reads on a small machine.
   Neither states the range a production system should expect.
7. **Is a random UUID a security measure?** W19 and W24 present unguessability as a benefit. W1
   section 8 says not to rely on it, and W26 says it never replaces the access check. These are
   compatible if the page says "second layer".
8. **Authorship of W18.** The page credits the person who posted it to the current blog; the
   article was written in 2010 and may have had a different author. `[unverified: memory]`. Cite
   it as Flickr's engineering blog.

Could not verify or source:

- The original Snowflake announcement (X1) and Instagram's identifier scheme (X2). Nothing about
  Instagram's design may be stated from these notes.
- Vondra's sequential UUID benchmark (X5), which several sources lean on for throughput and log
  volume. No number from it is available.
- A measured comparison of version 7 against a bigint counter under memory pressure.
- A first-party account of a competitor or outsider inferring volumes from sequential
  identifiers. The leak is asserted by W19, W24 and W25 as a risk, not documented as an event.
- A first-party account of a chance UUID collision in production. W20's forking bug is reported
  second-hand without naming the incident.
- Which PostgreSQL release introduced `uuidv7()`: W21 says 18; the official page read was the one
  for version 19 and does not say when the function was added.
- The Let's Encrypt and GitHub identifier overflows (X4, X6).

---

## 5. Further reading picks

1. **RFC 9562, sections 2.1 and 6** (W1). Free. About ten pages of plain prose. The motivation
   section is the shortest authoritative statement of why random keys hurt indexes, and section 6
   is a checklist of everything a time-based generator must handle.
2. **Flickr, "Ticket Servers"** (W18). Free, about five minutes. A complete working design for
   central counters across shards, with its single point of failure addressed, in one page.
3. **Twitter's Snowflake README** (W12). Free, two minutes. Requirements first, then a layout that
   follows from them; a model of how to write down such a decision.
4. **Buildkite, "Goodbye integers. Hello UUIDv7!"** (W19). Free, the page says a 7 minute read. One
   team's path through three of the four options, with the reasons for each move.
5. **Spanner, "Schema design best practices"** (W16), the primary key section. Free, about ten
   minutes. The counter-case: why the ordered key that suits one database overloads another.
6. **Machytka, "A deeper look at old UUIDv4 vs new UUIDv7 in PostgreSQL 18"** (W21). Free, about
   fifteen minutes. Shows the index pages themselves, for readers who want to see the mechanism.

---

## 6. For the fact checker

- Re-read W1 sections 5.7, 6.2, 6.11, 6.13 and 8; most of the page's claims about version 7 and
  about security rest on them.
- Recompute every item in the derived list, especially the collision odds and the disagreement
  with W20.
- W19's 50% figure must keep its caveat wherever it appears.
- W21's timings must keep "bulk load, one run, hardware not stated".
- W22's table: confirm the four rows and that the author flags the bigint result as unreliable.
- W16 and W17 are living documentation; confirm the wording still recommends version 4.
- Confirm the reading of the `www.twilio.com` robots file (see the robots note above).
- W2 to W6 were read at the address for the current release, which was version 19 on the day.
