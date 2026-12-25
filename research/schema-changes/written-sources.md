# Research notes: "How do you change a schema without downtime?" (written sources)

Researcher pass over written sources for step 26 of the path (slug `schema-changes`), a decision
page: how to change the tables of a database that is in use, while old and new versions of the
code run side by side, without stopping the service or losing data. Talks, a podcast and
first-party incident reports are in the companion file `talks-and-incidents.md`; its IDs (T-rows,
I-rows) are used here for cross-reference. Date of access for every URL: 2026-12-25.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name, and its text (HTML through `w3m`, the PDF
through `pdftotext`, Markdown files as they are) was read directly, not through a summarising
tool. Four web searches were used only to find candidates; nothing is cited from a search digest.
Most rows are `partial read`, and each says which part: these are long reference pages and only
the named sections were read. Diagrams and charts did not survive text extraction, so nothing that
lives only in a picture is cited.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients and no rule against the paths used: `www.postgresql.org`,
  `dev.mysql.com`, `stripe.com`, `martinfowler.com`, `docs.gitlab.com`, `github.blog`,
  `docs.percona.com`, `engineering.fb.com`, `research.google`, `vitess.io`, `gocardless.com`,
  `postgres.ai` (its file welcomes AI clients in a comment), `posthog.com`.
- Content signals that say yes to training and to input, so no refusal: `planetscale.com`,
  `xata.io`.
- No robots file (the address answers not-found): `raw.githubusercontent.com`,
  `static.googleusercontent.com` (Google's own file host, where the F1 paper sits),
  `www.citusdata.com`.
- **Refused, not fetched:** `medium.com` and Medium-hosted blogs (the file disallows the whole
  site for a list of named AI clients); `www.braintreepayments.com` (the robots request itself
  returned a 403 block page); `www.vldb.org` (403 on the robots request); `buildkite.com`
  (content signal says no to AI training, treated as a refusal under the project's ruling; no
  page from it was wanted badly enough to flag). See the X-rows.
- One fetched page (W28) opens with a note addressed to AI agents. It was treated as page text
  and not acted on.

Tags used in the findings:

- `[verified: read in source]`: I read the passage in the cited source during this session.
- `[unverified: memory]`: from model memory, not checked. Supports nothing on the page.
- `[derived]`: my own arithmetic or logic from verified inputs.

Lines beginning **Quote for checking** are short extracts (each under 25 words) so the fact
checker can find the passage. They are **for checking, not for the page**.

Vocabulary. Sources say schema change, migration, DDL, online DDL, online schema change,
expand and contract, parallel change, dual write, backfill, cut-over. These notes use "schema
statement" for a statement that changes a table's definition, "rewrite" for rebuilding every row
of a table, and "backfill" for filling a new column or table from existing rows. Spelling is
British; product names and SQL keep their own spelling.

**Versions.** The PostgreSQL pages read are the "current" documentation, which on the day of
access describes version 19. The MySQL pages are the 8.4 reference manual. Behaviour differs in
older versions; where a source describes an older version the finding says so.

**What this page must not repeat or decide.** Safe deploys of code in general (57), sharding
(30), replication mechanics (14), choosing a database (21) and copies of data for reads (22)
belong to other pages. They appear here only at the boundary: replication lag as a cost of a
schema statement, and running old and new code together as the reason for the step-by-step
sequence.

Gate check: tier 1 or 2 sources opened this session at `full text read` or `partial read`: W1 to
W29 (twenty-nine), plus T1, T2 (`transcript read`) and I1 to I4 in the talks file. The gate of
three is met.

---

## 1. Source access log

| ID | Title | Author / publisher | Year | URL | Tier | Access | What was actually read |
|---|---|---|---|---|---|---|---|
| W1 | PostgreSQL documentation, `ALTER TABLE` | PostgreSQL Global Development Group | version 19 (current) | https://www.postgresql.org/docs/current/sql-altertable.html | 1 | `partial read` | Opening of Description (lock rule); the entries for `ADD COLUMN`, `SET/DROP NOT NULL`, `ADD table_constraint`, `VALIDATE CONSTRAINT`; the whole Notes section up to the `USING` paragraph. Other entries not read |
| W2 | PostgreSQL documentation, "Explicit Locking" (section 13.3) | same | version 19 | https://www.postgresql.org/docs/current/explicit-locking.html | 1 | `partial read` | Table-level lock modes list with what each conflicts with, and the tip on `SELECT`. Row locks, deadlocks and advisory locks only skimmed |
| W3 | PostgreSQL documentation, `CREATE INDEX` | same | version 19 | https://www.postgresql.org/docs/current/sql-createindex.html | 1 | `partial read` | "Building Indexes Concurrently" in the Notes |
| W4 | PostgreSQL documentation, "Client Connection Defaults" | same | version 19 | https://www.postgresql.org/docs/current/runtime-config-client.html | 1 | `partial read` | Entries for `statement_timeout`, `transaction_timeout`, `lock_timeout`, `idle_in_transaction_session_timeout` |
| W5 | PostgreSQL 11 release notes | same | 2018 (release date 18 October 2018 on the page) | https://www.postgresql.org/docs/release/11.0/ | 1 | `partial read` | The two lines on adding a column with a non-null default without a rewrite |
| W6 | MySQL 8.4 Reference Manual, "Online DDL Operations" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html | 1 | `partial read` | The summary tables for index operations and column operations; the usage notes for adding a column, dropping a column, changing a data type, extending `VARCHAR`. Other tables (keys, partitions, tablespaces) not read |
| W7 | MySQL 8.4 Reference Manual, "Online DDL Performance and Concurrency" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-performance.html | 1 | `full text read` | Whole section |
| W8 | MySQL 8.4 Reference Manual, "Online DDL Limitations" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-limitations.html | 1 | `full text read` | Whole section |
| W9 | MySQL 8.4 Reference Manual, "Online DDL Space Requirements" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-space-requirements.html | 1 | `partial read` | The paragraph on temporary log files only |
| W10 | MySQL 8.4 Reference Manual, "Metadata Locking" | Oracle | 8.4 manual | https://dev.mysql.com/doc/refman/8.4/en/metadata-locking.html | 1 | `partial read` | Introduction and "Metadata Lock Acquisition" |
| W11 | "Online migrations at scale" | Jacqueline Xu, Stripe | 2 February 2017 | https://stripe.com/blog/online-migrations | 1 | `full text read` | Whole article. Its figures were not seen |
| W12 | "Parallel Change" | Danilo Sato, on martinfowler.com | 13 May 2014 | https://martinfowler.com/bliki/ParallelChange.html | 2 | `partial read` | From the start through the list of example applications (refactoring, database refactoring, deployments). The closing paragraphs were not read |
| W13 | "Evolutionary Database Design" | Pramod Sadalage and Martin Fowler | May 2016 rewrite of a January 2003 article | https://martinfowler.com/articles/evodb.html | 2 | `partial read` | The passage on destructive changes, the "Transition phase" section and "Multiple versions". The rest not read |
| W14 | GitLab development docs, "Avoiding downtime in migrations" | GitLab | living page | https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/ | 1 | `partial read` | Introduction; opening of dropping columns; renaming columns; changing column constraints; changing column types (opening); changing the schema for large tables; adding and dropping indexes and tables; opening of integer-to-bigint; data migrations |
| W15 | GitLab development docs, "Migration style guide" | GitLab | living page | https://docs.gitlab.com/development/migration_style_guide/ | 1 | `partial read` | The three kinds of migration; the timing table; the statement timeout note; the whole "Retry mechanism when acquiring database locks" section |
| W16 | GitLab development docs, "Batched background migrations" | GitLab | living page | https://docs.gitlab.com/development/database/batched_background_migrations/ | 1 | `partial read` | When to use; execution mechanism (first paragraph); throttling; the time estimate formula; cleaning up |
| W17 | "gh-ost: GitHub's online schema migration tool for MySQL" | Shlomi Noach, GitHub | 1 August 2016 | https://github.blog/news-insights/company-news/gh-ost-github-s-online-migration-tool-for-mysql/ | 1 | `full text read` | Whole article. Its figures were not seen |
| W18 | gh-ost documentation: `cut-over.md`, `requirements-and-limitations.md` | GitHub (the project's own repository, branch `master`) | living files | https://raw.githubusercontent.com/github/gh-ost/master/doc/cut-over.md and `.../requirements-and-limitations.md` | 1 | `full text read` | Both files in full. Three other files were downloaded and not read, and are not cited |
| W19 | `pt-online-schema-change` documentation | Percona | living page | https://docs.percona.com/percona-toolkit/pt-online-schema-change.html | 1 | `partial read` | Risks, Description (with the safety checks), and the options `--chunk-time`, `--max-lag`, `--max-load`, `--critical-load` |
| W20 | "Online, Asynchronous Schema Change in F1" | Ian Rae, Eric Rollins, Jeff Shute, Sukhdeep Sodhi, Radek Vingralek | VLDB 2013 | https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/41376.pdf (Google's own copy; landing page https://research.google/pubs/online-asynchronous-schema-change-in-f1/) | 1 | `partial read` | Abstract; section 1; the definitions of the intermediate states in section 3.1; sections 4.1 to 4.3 and the start of 4.4. The proofs and the evaluation were not read. The two-column layout extracted with some interleaving |
| W21 | "The State of Online Schema Migrations in MySQL" | Shlomi Noach, PlanetScale | 23 July 2024 | https://planetscale.com/blog/state-of-online-schema-migrations-in-mysql | 1 | `partial read` | From the start through the first half of "Solutions external to MySQL". The partitioning note and the final conclusions were not read |
| W22 | "Behind the scenes: How schema reverts work" | Holly Guevara and Shlomi Noach, PlanetScale | 24 March 2022 | https://planetscale.com/blog/behind-the-scenes-how-schema-reverts-work | 1 | `partial read` | Introduction, "How do online schema change tools work?", the design points of VReplication, and the first steps of the example. The cut-over and revert details were not read |
| W23 | Vitess documentation, "Managed, Online Schema Changes" | Vitess project | living page | https://vitess.io/docs/user-guides/schema-changes/managed-online-schema-changes/ | 1 | `partial read` | Overview, supported statements, migration states, configuration defaults |
| W24 | Strong Migrations, README | Andrew Kane (open-source library) | living file, branch `master` | https://raw.githubusercontent.com/ankane/strong_migrations/master/README.md | 2 | `partial read` | "How It Works"; the checks for removing a column, changing a type, renaming a column or table, backfilling, setting `NOT NULL`; the timeout and lock-retry sections |
| W25 | "PostgreSQL rocks, except when it blocks: Understanding locks" | Marco Slot, Citus Data | 15 February 2018 | https://www.citusdata.com/blog/2018/02/15/when-postgresql-blocks/ | 1 | `partial read` | From the start through the table-lock section and the paragraph on lock queues, and the row-lock section. The remainder was not read |
| W26 | "Zero-downtime Postgres schema migrations need this: lock_timeout and retries" | Nikolay Samokhvalov, Postgres.ai | 23 September 2021 | https://postgres.ai/blog/20210923-zero-downtime-postgres-schema-migrations-lock-timeout-and-retries | 2 | `partial read` | Only passages found by searching the text for the timeout, retry, subtransaction and backoff terms. Not read from top to bottom |
| W27 | "Schema changes and the power of expand-contract with pgroll" | Andrew Farries, Xata | 13 November 2024 (updated 7 May 2025) | https://xata.io/blog/pgroll-expand-contract | 2 | `full text read` | Whole post (a short recap of a conference talk, by the speaker). Vendor writing about its own tool |
| W28 | "Safe Django Migrations" (engineering handbook) | PostHog | living page | https://posthog.com/handbook/engineering/safe-django-migrations.md | 1 | `partial read` | The rule of thumb at the top; the opening of "Altering Hot Tables"; "Dropping Tables" (problem and why); "Dropping Columns" (first half). Section headings of the rest seen only |
| W29 | "OnlineSchemaChange rebuilt in Python" | Facebook Engineering | 5 May 2017 | https://engineering.fb.com/2017/05/05/production-engineering/onlineschemachange-rebuilt-in-python/ | 1 | `full text read` | Whole post. Thin: it announces a rewrite and says little about mechanism |
| X1 | "Safe Operations For High Volume PostgreSQL" and its later version "PostgreSQL at Scale: Database Schema Changes Without Downtime" | Braintree / PayPal | 2014; later version from memory | on `www.braintreepayments.com` and on a Medium-hosted blog | 1 | `could not access` | The first host answered the robots request with a 403 block page; the later version is hosted on Medium, whose robots file refuses named AI clients. Neither was fetched. Cited by I1 and T2 as the standard reference. Supports no claim |
| X2 | "Removing dead columns in Rails" | Gusto Engineering | not confirmed | on `engineering.gusto.com` | 1 | `could not access` | The host serves Medium's robots file, which refuses named AI clients. Not fetched. Seen only as a search result |
| X3 | F1 paper, publisher's copy | VLDB Endowment | 2013 | on `www.vldb.org` | 1 | `could not access` | 403 on the robots request. Not needed: Google's own copy was read (W20) |
| X4 | An article at a guessed PlanetScale address on how online schema change tools work | PlanetScale | n/a | n/a | n/a | `could not access` | The address was a guess and returned not-found. Discarded; W22 covers the content |
| X5 | Facebook's original 2010 note on its online schema change tool | Facebook | 2010 | linked from W18 | 1 | `could not access` | Not attempted: it sits on the social network's own pages behind a login. Known only as W18 describes it |
| M1 | *Refactoring Databases* | Scott Ambler, Pramod Sadalage | 2006 | paid book | 2 | `model memory` | Nothing opened. Named by W13 as the catalogue of database refactorings. Supports no claim |
| M2 | *Designing Data-Intensive Applications*, chapter on encoding and evolution | Martin Kleppmann | 2017 | paid book | 2 | `model memory` | Nothing opened. A lead for backward and forward compatibility. Supports no claim |

---

## 2. Findings

### 2.1 What the problem is, and why it exists

- A schema statement must stop other sessions seeing a half-changed table, so the database takes
  a lock on the whole table while it runs. In PostgreSQL the default for `ALTER TABLE` is the
  strongest table lock, `ACCESS EXCLUSIVE`, unless the documentation notes a weaker one for that
  form (W1). That lock conflicts with every other mode, and it is the only one that blocks a
  plain `SELECT` (W2). `[verified: read in source]`
- So the cost of a schema statement is how long it holds that lock, and that depends on whether
  it only edits the table's description or must touch every row. Three cases appear in the
  PostgreSQL documentation (W1): a change to the description only (fast at any size); a scan of
  every row to check a rule (no rewrite, but the lock is held for the scan); and a rewrite of
  the whole table and its indexes, which "may take a significant amount of time for a large
  table" and can temporarily need up to twice the disk space. `[verified: read in source]`
- That is why the same statement is instant on a small table and an outage on a large one: the
  lock is the same, the time under it grows with the rows. `[derived]` from W1 and W2.
- **The queue.** A schema statement that cannot get its lock waits, and while it waits, later
  requests that conflict with the lock it wants wait behind it, including plain reads that would
  have run happily alongside the transaction it is waiting for. One long-running query plus one
  waiting schema statement can therefore stall every request to a table, even though the schema
  statement itself would take milliseconds.
  - MySQL's manual says this directly and demonstrates it with three sessions (W7).
    **Quote for checking:** "a pending exclusive metadata lock requested by an online DDL
    operation blocks subsequent transactions on the table". `[verified: read in source]`
  - For PostgreSQL the pages of the manual that were read (W1, W2) give the conflict rules but
    do not spell out the queueing. It is stated by a Citus engineer (W25), by GitLab's guide
    with a worked SQL example (W15), by PostHog's handbook (W28) and by GoCardless's incident
    account (I1 in the talks file). `[verified: read in source]`
- The second half of the problem is not about locks. During any deploy that does not stop the
  service, old and new versions of the code talk to the same database at once, so the schema
  must work for both. Sadalage and Fowler say the database has to stay backward compatible with
  every application release that is live (W13). The F1 paper makes the same point from the other
  side: servers move to a new schema at different times, and a naive change corrupts data when
  one server writes with the new schema and another deletes with the old (W20, section 1,
  example of an index entry left behind). `[verified: read in source]`

### 2.2 Which changes are safe in one step

PostgreSQL (version 19 documentation; W1, W3, W5):

- Adding a column with no default, or with a default that is a constant, does not rewrite the
  table: the default is stored in the table's description and returned for existing rows (W1
  Notes). This arrived in version 11 (W5). Before that, a default meant a rewrite; older advice
  to "add the column, then the default, then backfill" dates from then (I1, T1).
  `[verified: read in source]`
- Adding a column whose default is volatile (the documentation's example is the clock), a stored
  generated column, an identity column, or a column of a constrained domain type rewrites the
  table and its indexes (W1 Notes). `[verified: read in source]`
- Changing a column's type normally rewrites the table and indexes. The exception is a change
  between types that are stored identically, where no rewrite is needed (the documentation's
  example: `text` to `varchar` or back) (W1 Notes). `[verified: read in source]`
- Dropping a column is quick: the column is hidden, not removed, and the space comes back only
  as rows are later rewritten (W1 Notes). Quick is not the same as safe: see 2.6.
  `[verified: read in source]`
- Adding a `CHECK` or `NOT NULL` rule scans the table but does not rewrite it. The scan can be
  split off: add the constraint as `NOT VALID` (enforced for new writes at once, no scan), then
  run `VALIDATE CONSTRAINT`, which takes only `SHARE UPDATE EXCLUSIVE` and so does not block
  ordinary reads and writes. `SET NOT NULL` skips its scan when a valid check constraint already
  proves there are no nulls (W1). `[verified: read in source]`
- Adding a foreign key takes `SHARE ROW EXCLUSIVE` on both tables, the one declaring it and the
  one it points to (W1). That mode conflicts with the lock ordinary writes take (W2), so writes
  to both tables wait, and the busy parent table is affected by a change to a quiet child.
  Older accounts say `ACCESS EXCLUSIVE` on both (I1, T1): see section 4.
  `[verified: read in source]`
- A plain `CREATE INDEX` lets reads continue but blocks inserts, updates and deletes until it
  finishes; the documentation says very large tables can take "many hours". `CREATE INDEX
  CONCURRENTLY` does not block writes, at the price of two scans of the table, waiting for
  existing transactions to end, more total work, and the chance of leaving an `INVALID` index
  behind on failure that still costs write overhead until it is dropped. It cannot run inside a
  transaction block (W3). `[verified: read in source]`

MySQL 8.4 with InnoDB (W6, W7, W8, W21):

- Each operation is classified by algorithm: `INSTANT` (description only), `INPLACE` (work
  done inside the engine, usually with reads and writes allowed) or `COPY` (a full copy with
  writes blocked). The manual's tables say, per operation, whether it is instant, in place,
  rebuilds the table and allows concurrent writes (W6). `[verified: read in source]`
- From the column table (W6): adding or dropping a column can be instant (the default
  algorithm in 8.4), with limits (not on compressed tables, tables with a full-text index, and
  others); setting or dropping a default is instant; extending a `VARCHAR` is in place only
  while the number of length bytes stays the same (0 to 255 bytes, or 256 and up, not across
  the boundary); making a column `NOT NULL` is in place but rebuilds the table; **changing a
  column's data type is supported only by `COPY`**, and allows no concurrent writes.
  `[verified: read in source]`
- From the index table (W6): adding a secondary index is in place, does not rebuild the table
  and allows concurrent writes; dropping or renaming one changes the description only.
  `[verified: read in source]`
- Each instant add or drop creates a new "row version"; a table allows 64 of them (255 from
  release 9.1.0) before instant changes are refused until the table is rebuilt (W6).
  `[verified: read in source]`
- Even an "online" operation needs an exclusive metadata lock briefly, always at the end when
  the new definition is committed, so it waits for open transactions on the table and can time
  out behind a long or idle one (W7, W8). `[verified: read in source]`
- The manual's own test for "is this cheap?": run it on a small copy of the table and look at
  the rows-affected figure; non-zero means the data is being copied (W7).
  `[verified: read in source]`
- Noach's 2024 survey (W21) reads the same manual more harshly. In-place changes are
  non-blocking only on the server where they run; they use as much processor and disk as they
  can, cannot be paused, are costly to abort, and are replayed serially on replicas, which lag
  for about as long as the change took. He concludes in-place is not a good choice for
  non-blocking changes, and that instant is the best choice where it applies but covers a
  minority of changes (not type changes, not indexes, not keys). The manual's limitations page
  confirms the points on no pausing or throttling, costly rollback and replica lag (W8).
  `[verified: read in source]`

A rule both databases share: reads and writes are generally compatible with each other; it is
schema statements that conflict with both (W2, W7, T1). `[verified: read in source]`

### 2.3 Expand, migrate, contract

- The pattern has a name and three phases: expand (add the new shape beside the old), migrate
  (move every user of the old shape across), contract (remove the old). Sato calls it parallel
  change, "also known as expand and contract", and notes that it lets code be released in any of
  the three phases, which is what continuous delivery needs (W12). He names database
  refactoring as a main use: the migrate phase is the period in which the database supports old
  and new access together (W12, W13). `[verified: read in source]`
- Sadalage and Fowler call that period the transition phase and say it can last months or, in
  some organisations, years when many applications share a database. They class changes by
  whether old code can ignore them: a new nullable column is invisible to old code; making a
  column non-nullable, splitting a table or renaming are "destructive" and need the phase (W13).
  `[verified: read in source]`
- The concrete sequence, as three independent sources give it:
  - Strong Migrations, for a type change or a rename: create the new column, write to both,
    backfill old to new, move reads, stop writing the old, drop the old. Six steps (W24).
  - Stripe, moving subscriptions out of the customer record into their own table: (1) write to
    both stores and backfill, (2) move all reads to the new table, (3) move all writes to the
    new table only, (4) remove the old data. Four phases (W11).
  - GitLab, for a format change: add a column in the new format, copy existing data, deploy the
    code, then copy what remains in a migration that runs after the deploy (W14).
  `[verified: read in source]`
- Why every step must work with the previous version of the code: at each deploy boundary both
  versions run, and a rollback puts the old version back on the new schema. The F1 paper proves
  a strong form of this. It replaces each unsafe schema change with a chain of small ones
  through intermediate states, and the chain is safe "so long as all servers are no more than
  one schema version behind". Its intermediate states are the database-engine version of the
  same steps: a new element is first *delete-only* (servers remove its entries but never add or
  read them), then *write-only* (servers maintain it on every write but do not read it), then a
  backfill fills in the old rows, and only then is it *public* and readable. Dropping runs the
  states in reverse (W20). The mapping to application practice is: write before you read; read
  only after the backfill; stop reading before you stop writing; stop writing before you drop.
  `[verified: read in source]` for the paper; the last sentence is `[derived]`.
- Who does the double writing is a real choice.
  - In application code (Stripe, W11; Strong Migrations, W24). Stripe ramped the share of
    objects written twice while watching database metrics, and treated changing every write
    path as the hardest part: the logic spanned thousands of lines across services, so they
    changed it in pieces of no more than a few hundred lines.
  - In the database with triggers (GitLab's rename and type-change helpers, W14; the trigger
    that keeps integer and bigint key columns in step, W14; pgroll, W27). The pgroll author
    argues this keeps migration logic out of application code and lets old and new application
    versions each see their own view of the schema (W27).
  `[verified: read in source]`
- Switching reads is the step to verify, not assume. Stripe ran both read paths in production
  and compared results, alerting on any mismatch, before moving reads; the comparison was
  written so that an error in the experimental path did not affect the request (W11).
  `[verified: read in source]`
- Contract is the only step that destroys anything. Stripe made the old field raise an error if
  any code still touched it before deleting data (W11). GitLab spreads a column removal over
  three releases (ignore the column in code, drop it, remove the ignore rule) because dropping
  "can't be rolled back easily" (W14). PostHog's handbook goes further: its strong
  recommendation is not to drop the column at all, only to remove it from the code's model,
  because an unused column costs almost nothing (W28). `[verified: read in source]`
- Ordering relative to the deploy matters for single steps too. GitLab: add a `NOT NULL` rule
  only after the code that always supplies the value is deployed; remove one before the code
  that writes nulls is deployed. New tables and columns go in before the new code; clean-ups
  such as dropping an unused column go in after it (W14, W15). `[verified: read in source]`
- Renames are the classic trap. A rename is a description-only change, fast under the lock, and
  still breaks the service, because running code uses the old name (W14, W24, T1 for GoCardless's
  rule in I1). The safe form is a new column or table plus the full sequence, or a view under
  the old name during the transition (W13's rename-table example). `[verified: read in source]`

### 2.4 Backfills and their load

- A backfill is ordinary writes, a great many of them, and its dangers are ordinary too: long
  transactions, lock time, replica lag, and load on a database that is also serving users.
  Strong Migrations states three requirements: batch it, throttle it, and run it outside the
  transaction that changed the schema; doing the backfill in the same transaction as the
  `ALTER` keeps the table locked for the whole backfill (W24). `[verified: read in source]`
- GitLab does small-table copies inside a normal migration but says that does not work for
  large tables: the migration blocks the deploy and puts pressure on the database by updating
  many rows in a row. Large tables go through a separate framework of batched background jobs
  that spreads the work over time (W14, W16). `[verified: read in source]`
- That framework is a good picture of what "throttled" means in practice (W16): batch size is
  adjusted from the performance of recent jobs; the migration pauses for a fixed period when
  health signals trip (write-ahead log backing up, autovacuum active on the table, the
  database's latency score below target); the docs say plainly that the mechanism exists
  because "there have been incidents due to the heavy load from these migrations".
  `[verified: read in source]`
- Finding the rows can cost more than writing them. Stripe says the most expensive part of
  backfilling on the live database was finding every object that needed migrating, and moved
  that work to an offline copy of the data, then ran the same offline job again afterwards to
  check nothing was missed (W11). `[verified: read in source]`
- A backfill must be safe to interrupt and repeat. The F1 paper lists this as a requirement of
  its own backfill process: it cannot be atomic, so it must be resumable and idempotent, must
  tolerate concurrent user writes, and skips rows a user transaction has already brought up to
  date (W20, section 4.4). `[verified: read in source]`
- The schema cannot be cleaned up until the backfill is known to be finished: GitLab requires a
  later release to check completion before, for example, dropping the old column (W16).
  `[verified: read in source]`

### 2.5 Online schema change tools (copy the table in the background)

- When the database cannot make a change without a long lock or a blocking copy, a tool can do
  the copy itself, slowly, beside live traffic. All such tools share one outline (W17, W19,
  W21, W22): create an empty shadow table shaped like the original; apply the schema change to
  the empty table, which is cheap; copy the existing rows across in small chunks; meanwhile
  capture every change made to the original and apply it to the shadow; when the two are in
  step, swap the names (the cut-over). `[verified: read in source]`
- They differ in how they capture ongoing changes.
  - Triggers on the original table (Percona's tool, W19; Facebook's, W17, W29). The trigger
    work runs inside each user transaction. GitHub's criticisms from running this at scale: it
    adds work and lock contention to every write, the triggers cannot be paused even when the
    row copy is, and creating or removing them needs a metadata lock, which it had seen stall a
    busy table for many seconds up to a minute (W17).
  - Reading the database's replication log (gh-ost, W17; Vitess, W22). The tool acts like a
    replica, so change capture is asynchronous and off the write path, and the tool can stop
    all its own writes when it throttles. gh-ost needs row-based logging on at least one server
    (W17, W18). `[verified: read in source]`
- What the tools give that a native statement does not: they pause or slow down on load or on
  replica lag, they can be aborted cheaply, and they keep lag low by working in small batches
  (W19 defaults in section 3; W17; W21). What they cost: they take longer than the native
  statement, need about as much extra disk as the table, push the whole table through the
  replication log, and most have limits around foreign keys (W21; gh-ost does not support
  foreign keys or triggers on the table at all, W18; Percona's tool needs a special method when
  foreign keys point at the table, W19). `[verified: read in source]`
- The cut-over is the one moment that needs a lock on the live table. gh-ost uses an atomic
  rename guarded so that it either completes, with waiting connections briefly blocked and then
  continuing on the new table, or fails and leaves the original in place to try again. The
  older Facebook approach renamed in two steps, leaving a brief moment with no table (W18).
  gh-ost can also postpone the cut-over until a person says go, while it keeps the shadow table
  in step (W17). `[verified: read in source]`
- A tool changes the table; it does not make the application compatible. A column dropped by a
  perfect online tool still breaks code that reads it (W21 on the two risks of dropping a
  column). `[verified: read in source]`
- PostgreSQL boundary. The sources read here reach for native features first on PostgreSQL
  (concurrent index builds, `NOT VALID` then validate, metadata-only column adds) and use the
  expand-and-contract sequence for the rest (W14, W24, W28). pgroll packages that sequence with
  views and triggers (W27). No source on a shadow-table tool for PostgreSQL was read.
  `[verified: read in source]` for the first two sentences.

### 2.6 Lock and statement timeouts

- PostgreSQL has separate limits (W4): `lock_timeout` aborts a statement that waits too long to
  *acquire* a lock; `statement_timeout` aborts one that *runs* too long, lock wait included;
  `idle_in_transaction_session_timeout` ends sessions that sit idle inside a transaction and so
  hold locks. All default to off. The documentation advises against setting the first two
  globally in the server's configuration file, because that affects every session.
  `[verified: read in source]`
- A short `lock_timeout` on the session that runs schema statements turns the queue problem of
  2.1 into a failed migration instead of an outage: the statement gives up, the queue behind it
  drains, and the migration is retried. GoCardless's lesson: "It's better to abort a deploy than
  take your application down" (I1). `[verified: read in source]`
- Timeout plus retry is the working pattern. GitLab's helper tries up to 50 times with a short
  lock timeout and a sleep between tries, over about 40 minutes at worst, and on the last try
  runs without a lock timeout; its SQL illustration uses 100 milliseconds (W15). Strong
  Migrations sets a 10-second lock timeout and a 1-hour statement timeout for migrations in its
  example and can retry on lock timeout (W24). Samokhvalov's article uses 50 milliseconds in its
  examples and recommends growing, randomised pauses between tries; it also warns that
  retrying with savepoints inside one transaction has its own performance risks (W26).
  `[verified: read in source]`
- The cause of a failed lock attempt is usually someone else's long transaction, so the other
  half of the defence is keeping transactions short and finding long ones (I1; W8 for MySQL,
  where a long or idle transaction can make an online change time out).
  `[verified: read in source]`
- Percona's tool applies the same idea in MySQL: it sets its own lock wait limits low so that
  it, not user traffic, loses any contest for a lock (W19). `[verified: read in source]`
- While a lock is held, do everything needed and nothing slow. GitLab: once you have the lock,
  do the related changes in that transaction instead of queueing for the lock again, but do not
  run long statements inside it (W15). T1 says the same from experience: schema change, index
  change and data change each in their own transaction.

### 2.7 Rollback, and what cannot be undone

- Expand steps are reversible: an added column or table can be dropped again, and nothing is
  lost. Even so, an add can break running queries: Noach's example is a new column whose name
  makes an existing join ambiguous (W21). `[verified: read in source]`
- Contract steps are not reversible. Dropping a column destroys the data and also its
  definition (type, length, nullability), so the "undo" statement has to be reconstructed from
  version control and the data from a backup (W21). PostHog's handbook describes the failure
  from the deploy side: once the column or table is gone, a rollback to the previous code
  version fails too, because that code expects it (W28). `[verified: read in source]`
- A change that is instant makes this worse, not better: Noach's argument is that when dropping
  is instant, nothing stands between a mistake and the loss (W21). Vitess answers with delay:
  dropped tables are renamed and kept for a period (24 hours by default) before being destroyed
  (W23). `[verified: read in source]`
- A schema change may not be undoable under load even when it is undoable in principle. Undoing
  an `ALTER` is another `ALTER`, which needs the same exclusive lock on a table that is now
  struggling (I4 in the talks file). `[verified: read in source]`
- A long native change cannot be cancelled cheaply either: MySQL's manual says rollback of a
  failed online operation "can be expensive" (W8); Noach says killing one triggers a large
  clean-up (W21). `[verified: read in source]`
- Because the shadow-table tools keep the old table after cut-over, some can reverse a change
  and keep the writes made since. PlanetScale describes this as keeping the change-tracking
  running after cut-over, in the opposite direction (W22, first half read only).
  `[verified: read in source]`
- This is the reason for the long tail in every sequence above: keep writing the old shape
  until reads have been on the new shape long enough that going back is no longer wanted; only
  then stop, and only later drop (W11, W14, W24, T1). `[derived]` from those sources.

### 2.8 Failure cases (written sources; incidents are in the talks file)

- A fast statement queues behind a slow query and stalls the table (2.1; I1).
- A statement believed to be in place turns out to copy the table (I2). MySQL's manual marks
  several operations with an asterisk for exceptions (W6); Pulumi's remedy was to require every
  migration to name the algorithm and lock level, so the statement fails instead of quietly
  falling back (I2). The manual confirms a named lock level that cannot be met is an error
  (W7). `[verified: read in source]`
- A column is dropped or renamed while code that uses it is still running: old servers during a
  rolling deploy, or a rolled-back release (W14, W24, W28). With an object-relational mapper
  the code may name every column in every query even when no code path uses it, and may cache
  the column list at start-up, so "nothing reads it" is not enough (W14 and W24 for Rails; W28
  for Django). `[verified: read in source]`
- A backfill overloads the database (W16).
- A change is correct on the primary and stalls the replicas (W8, W21; I3).
- A concurrent index build fails and leaves an invalid index that is ignored for reads but
  still maintained on writes, and, if unique, still enforced (W3). `[verified: read in source]`
- An online change runs so long that the log of concurrent writes outgrows its limit and the
  operation fails near the end (W9). `[verified: read in source]`
- A migration tested on a small or idle copy says nothing about lock waits under production
  traffic (I1 re-ran the migration on a backup in a few hundred milliseconds; I2; T1).

---

## 3. Numbers

Every number below has a source, a date and its conditions. None is a general benchmark.

| Number | Conditions | Source |
|---|---|---|
| "hundreds of millions" of objects migrated; migration done in four phases with no maintenance window | Stripe's subscriptions migration, published February 2017. No duration is given | W11 |
| 1 second per object would mean "over three years" for one hundred million objects | Stripe's illustration of why the work must run in parallel, not a measurement | W11 |
| No more than "a few hundred lines" of code changed at one time | Stripe's rule during that migration | W11 |
| Tables from empty to "many hundreds of GB" migrated by gh-ost; "thousands" of migrations on replicas before the first on a primary; schema changes "multiple times per day" | GitHub, MySQL, August 2016 | W17 |
| Trigger removal stalls of "many seconds to a minute" on a busy table | GitHub's experience with trigger-based tools before gh-ost, 2016 | W17 |
| Row versions per table before instant changes are refused: 64 (255 from release 9.1.0) | MySQL 8.4 manual | W6 |
| Changing a default: 0.07 s; adding an index: 21.42 s, 0 rows affected; changing a column type: 1 min 35.54 s, 1,671,168 rows affected | Example output in the MySQL manual, on an unspecified machine and table. Shows the three classes of cost, not typical times | W7 |
| "3 hours" on the primary then about 3 hours of replica lag | Noach's illustrative example of an in-place change, 2024. Not a measurement | W21 |
| Copy chunks sized to take 0.5 s each; pause when replica lag exceeds 1 s; pause above 25 running threads, abort above 50; own lock wait limits of 1 s (row locks) and 60 s (metadata) | Defaults of Percona's tool, documentation as of December 2026 | W19 |
| Lock retry: up to 50 attempts over at most about 40 minutes; example lock timeout 100 ms | GitLab's migration helper, documentation as of December 2026 | W15 |
| Statement timeout 15 s on the production database; a regular migration at most 3 minutes, a post-deploy migration at most 10, concurrent index builds 20, one deploy's migrations under 1 hour, any single background query under 1 s with cold caches | GitLab's guidelines for its own hosted service, same date | W15 |
| Batched migrations: 2 in parallel by default, 4 on the hosted service; batch size tuned from the last 20 jobs; pause of 10 minutes when a health signal trips | GitLab, same date | W16 |
| Example backfill: batches of 10,000 rows with a 0.01 s pause | Strong Migrations README example, not a recommendation for every table | W24 |
| Example settings: lock timeout 10 s, statement timeout 1 hour for migrations | Strong Migrations README | W24 |
| Example lock timeout 50 ms | Samokhvalov, 2021 | W26 |
| Schema applied twice a week; a schema lease of "multiple minutes"; a change with no backfill typically takes 10 to 20 minutes; hundreds of servers | Google F1 as described in 2013. A distributed SQL layer, not PostgreSQL or MySQL | W20 |
| Dropped tables kept 24 hours by default before being purged | Vitess configuration default | W23 |
| Table and index rebuilds "temporarily require as much as double the disk space" | PostgreSQL documentation | W1 |

Seen but not usable: W16 has a line about a 4.7 billion row migration estimated at about seven
months, cut to about two by splitting it into four. I saw the two lines without their
surrounding section. Re-check before citing.

Derived arithmetic (mine, labelled as such on the page if used):

- 100,000,000 objects at 1 second each is 100,000,000 seconds; a year is 31,536,000 seconds;
  that is about 3.2 years, matching Stripe's "over three years". `[derived]`
- GitLab's estimate formula is interval × rows ÷ batch size (W16). As an illustration with
  assumed inputs (a job every 2 minutes, which appears in a GitLab example, and an assumed
  10,000 rows per job): 100 million rows is 10,000 jobs, 20,000 minutes, about 14 days. The
  batch size is my assumption, not GitLab's figure. `[derived]`
- 50 lock attempts spread over 40 minutes is one attempt about every 48 seconds on average,
  each waiting only a fraction of a second: the table is blocked for a tiny share of that time.
  The even spacing is my simplification; GitLab varies the timings. `[derived]`

---

## 4. Disagreements and open questions

1. **Which lock does adding a foreign key take in PostgreSQL?** GoCardless (I1) and the 2018
   talk (T1) say `ACCESS EXCLUSIVE` on both tables, which blocks reads. The version 19 manual
   (W1) says `SHARE ROW EXCLUSIVE` on both, which blocks writes but not plain reads; PostHog's
   current handbook agrees (W28). The likely explanation is a change between versions; I
   recall it as version 9.5 `[unverified: memory]`. The page should state the current
   behaviour from W1 and present I1 as what happened on the version GoCardless ran. The
   original publication date of I1 is also not on the page (it shows "last edited June 2024");
   its footnotes discuss version 9.4.
2. **Is MySQL's in-place algorithm "online"?** The manual presents it as online and lists
   caveats (W7, W8). Noach, who wrote two of the tools, says it should not be used for
   non-blocking changes because of replicas and the lack of throttling (W21). Both are right
   about the facts; they weigh them differently. A page for readers with replicas should give
   Noach's reading.
3. **Where should double writes live?** Application code (W11, W24) or database triggers (W14,
   W27). GitHub's criticism of triggers (W17) is about a tool's triggers on very busy MySQL
   tables and may not transfer to a short-lived PostgreSQL trigger. No source read compares
   the two directly.
4. **Drop the old column, or leave it?** GitLab drops it over three releases (W14); PostHog
   recommends never dropping (W28). A cost judgement, not a factual dispute.
5. **The PostgreSQL lock queue is not in the manual pages read.** It is well attested (W15,
   W25, W28, I1, T1, T2), but the fact checker should look for a first-party statement in the
   manual or accept W25 and W15 as the support.
6. **The MySQL column table is easy to misread.** Its row for dropping a column says both
   "instant: yes" and "rebuilds table: yes"; the second applies when the in-place algorithm is
   used. I did not read the full note for that row to confirm the wording. Re-check before
   making a table for the page.
7. **PostgreSQL version 19.** The manual read is for a release dated 19 November 2026 on the
   page. I noticed mentions of things I do not know from older versions (`NOT VALID` for
   not-null constraints, a `REPACK` command with a concurrent option, `transaction_timeout`).
   Any statement about "PostgreSQL" on the page should say which version, and the writer should
   not assume older versions behave the same. I did not check when each feature arrived, other
   than the version 11 default change (W5).
8. **Not verified at all:** the Braintree guide (X1), which two sources call the standard
   reference; the Gusto post (X2); anything from the two paid books (M1, M2).
9. **Not found:** a first-party incident report, with numbers, of a column dropped while old
   code still read it. The failure is described as a known hazard by four guides (W14, W24,
   W28, W21) but none tells it as a dated incident. Also not found: a measured account of a
   backfill overloading a database (W16 only says such incidents happened), and any written
   source on shadow-table tools for PostgreSQL.

---

## 5. Further reading picks

1. **Stripe, "Online migrations at scale"** (W11). About a 10-minute read. The clearest real
   account of the four phases, with the verification step most guides skip.
2. **GoCardless, "Zero-downtime Postgres migrations - the hard parts"** (I1 in the talks file).
   About 5 minutes. One incident, one mechanism, explained with three transactions.
3. **GitLab, "Avoiding downtime in migrations"** (W14). Long reference page; read the sections
   on dropping and renaming columns, about 10 minutes. Shows how one team turned the pattern
   into rules tied to releases.
4. **Shlomi Noach, "The State of Online Schema Migrations in MySQL"** (W21). About 10 minutes.
   An opinionated map of instant, in-place and shadow-table changes by the author of two of the
   tools, including the best short treatment of why a drop cannot be undone.
5. **Danilo Sato, "Parallel Change"** (W12). About 5 minutes. The pattern itself, with a code
   example small enough to hold in the head.
6. **Rae and others, "Online, Asynchronous Schema Change in F1"** (W20). A 12-page paper, for
   senior readers. Sections 1 and 3.1 are enough to see why intermediate states are needed.
