---
title: "How do you change a schema without downtime?"
slug: schema-changes
type: decision
stage: decisions
learned:
  - "Sort a schema change by whether running code would break and whether the database must touch every row."
  - "Plan a breaking change as six steps, and say which of them can still be undone."
  - "Explain why a quick schema statement can stall a table, and prevent it with a lock timeout and retries."
summary: "Change a live schema in small steps that each suit the code already running: add the new shape, move the code across, remove the old shape last, and give every schema statement a short lock timeout with retries."
minutes: 11
status: published
fact_check: pass          # round 3, 2026-12-25, reviews/schema-changes/fact-check-3.md
comprehension: pass       # round 1, 2026-12-25, reviews/schema-changes/comprehension-1.md
last_reviewed: 2026-12-25
---

# How do you change a schema without downtime?

## The short answer

**In small steps, each safe for the code already running.**

If running code would break, as with a rename, a dropped column or a
changed meaning: add the new shape beside the old, move the code across
over several deploys, and remove the old shape last.

If running code would not notice, check what the database must do. A change
to the table's description alone is one statement. One that reads or
rewrites every row needs a form that works in the background.

Always give the statement a short limit on waiting for a lock, and retry.

## Before you read

- A transaction keeps locks until it ends, and a conflicting request waits.
  See [What does a transaction promise?](../blocks/transactions.md)
- Replicas replay the primary's changes and can fall behind. See
  [How do copies of data stay in step?](../blocks/replication.md)
- Filling a new column from existing rows is a backfill. See
  [Should you copy data to make reads fast?](denormalise.md)

## In plain words

The parcel tracker keeps each parcel's weight in `weight_kg`, in whole
kilograms. Pricing now needs grams, so you want a column `weight_g` and,
in the end, no `weight_kg`. A **schema change** is any such change to a
table's columns, indexes or rules. Each statement that carries out part of
one is a **schema statement**. Two things make it hard.

**The lock.** So that nobody sees a half-changed table, a schema
statement takes a table-wide lock, weak or strong. In PostgreSQL 19, by its
manual, `ALTER TABLE` takes the strongest table lock unless a weaker one is
noted for that form, and that lock blocks even plain reads. How long it is
held depends on the work: editing the table's stored description is quick
at any size, reading or rewriting every row slower the more rows there
are.

**The code.** A deploy that does not stop the service replaces servers a
few at a time, so for a while old and new code use the same table. The
table must suit both, and the old code again if you roll back. Pramod
Sadalage and Martin Fowler, authors on database design, say as much:
the database stays compatible with every live release.

![During a deploy, servers on the old code read the weight_kg column of the parcels table and servers on the new code read weight_g. Both versions run at once, so the table needs both columns until the old code is gone.](../assets/schema-changes/two-versions-one-table.svg)

*One table, two versions of the code.*

## When to choose what

### Sort the change with two questions

**1. Would the code running now break?** Sadalage and Fowler sort changes
this way. Old code does not notice a new column that may be empty. A
rename or a column made required is, in their word, destructive. Required
breaks only code that leaves the value empty (our reading), so GitLab's
developer guide adds the rule once deployed code always supplies it; then
question 2 applies. A rename is
quick and still unsafe: GitLab and Strong Migrations, a checking tool for
the Rails framework, warn that code still using the old name breaks.

**2. Must the database read or rewrite every row?** That depends on the
product and its version, so check the manual. MySQL's manual names a
method per change: **instant** edits the description only and **in
place** avoids a table copy, usually allowing reads and writes.

| Change | PostgreSQL 19 | MySQL 8.4 (InnoDB engine) |
|---|---|---|
| Add a column | No rewrite with no default or a constant one | Can be instant, with limits |
| Change a column's type | Usually rewrites the table and its indexes | Full copy, writes blocked |
| Add an ordinary index | Blocks writes unless `CONCURRENTLY` | In place, writes allowed |
| Require a value (`NOT NULL`) | Scans every row | In place, but rebuilds the table |

For the last MySQL cell, the manual's table says writes continue.

### If code would break: expand, migrate, contract

Danilo Sato, on Fowler's site in 2014, named the pattern parallel change,
or expand and contract. The six steps follow Strong Migrations' list; the
example is ours.

1. Add `weight_g`, empty.
2. Deploy code that writes both columns.
3. Backfill `weight_g` for old rows.
4. Deploy code that reads `weight_g`.
5. Deploy code that stops writing `weight_kg`.
6. Later, drop `weight_kg`.

Step 1 expands, 2 to 5 migrate, 6 contracts. Strong Migrations'
rules for step 3: batch it, throttle it (pause between batches), and keep
it outside the transaction that changed the schema, or the table stays
locked until the backfill ends. GitLab's reason for the first two: a long
run of updates strains the database.

By our reasoning, after any step up to 4 the previous code still works,
because `weight_kg` is still current. After step 5 it goes stale: step 4's
code still works, nothing older does unless you first copy `weight_g`
back. Step 6 destroys data.

### If every row is touched: work in the background

- **PostgreSQL 19.** Build an index with `CONCURRENTLY`. Add a rule, such
  as a check that a column is never empty, as `NOT VALID`, which checks
  new writes only, then `VALIDATE` it in a second statement that does not
  block ordinary reads and writes. Once a validated check proves no value
  is missing, `SET NOT NULL` skips its scan. For a new type we read of no such
  form, so copy in batches: steps 1 to 6 again.
- **MySQL 8.4.** When the database's own copy would block writes, as
  for a type change, a **shadow-table tool**, such as GitHub's gh-ost, makes an empty table with
  the new shape, copies rows in small chunks while applying new changes,
  then swaps the names (the **cut-over**).

### Otherwise: one statement

GitLab's rule on order: add new tables and columns before deploying the
code that uses them.

### Always: a short lock timeout, and retries

While a schema statement waits for its lock, other requests queue behind
it. A **lock timeout** makes it give up; retry after a
pause. PostgreSQL 19's setting is `lock_timeout`, off by default. Set it
on the session that runs schema statements; the manual advises against a
server-wide setting.

### The decision in one picture

![Two questions and one rule. First: would the code running now break, as with a rename, a drop or a changed meaning? If yes, use expand, migrate, contract: the six steps. If no: must the database read or rewrite every row? If no, one statement. If yes, do it in the background: build concurrently, validate separately, or copy rows in batches, which is the six steps again. Then, for every schema statement: a short lock timeout, and retries.](../assets/schema-changes/two-questions-one-rule.svg)

In words: a breaking change takes the six steps. Any other takes one
statement, or a background form if every row is touched; failing
that, the six steps again. Always a lock timeout and
retries.

## What it costs

- **Calendar time.** One statement becomes several deploys. Sadalage and
  Fowler say the period with both shapes takes months in some organisations,
  years in others.
- **Code that writes twice.** Stripe, a payments company, described in 2017
  moving hundreds of millions of records to a new table this way. It calls
  changing every write path arguably hardest: the logic ran to thousands of
  lines across services, changed a few hundred lines at a time at most.
- **Deploys that fail on purpose.** With a lock timeout, a schema statement
  sometimes gives up. GoCardless, another payments company: "It's better to abort a deploy than take your application
  down."
- **Tools cost time and disk.** Shlomi Noach, an author of gh-ost, wrote in
  2024 that such tools often take longer than the database's own
  statement and need about as much extra disk as the table. gh-ost's
  documentation rules out tables with triggers or foreign keys (rules
  that a row points at an existing row).

## Rough numbers

**Three sizes of cost.** MySQL's 8.4 manual prints example timings, for a
table and machine it does not describe. Changing a default took 0.07
seconds, adding an index 21.42 seconds, and changing a column's type
1 minute 35.54 seconds, copying 1,671,168 rows.

**Lock timeouts cited run from 50 milliseconds to 10 seconds.** Nikolay
Samokhvalov of Postgres.ai used 50 milliseconds in a 2021 article's
examples. GitLab's guide illustrates with 100 milliseconds, Jumana Bahrainwala's
talk advised 5 seconds in 2018, and Strong Migrations' example sets 10
seconds. None measures which is best. GitLab's helper makes up
to 50 tries, over at most 40 minutes.

**A backfill takes days.** GitLab estimates one as interval × rows ÷ batch
size. Suppose 100 million rows, in batches of 10,000, one every 2 minutes.
100,000,000 ÷ 10,000 = 10,000 batches. 10,000 × 2 = 20,000 minutes. 20,000
÷ 1,440 minutes in a day = about 14 days.

**How many rows are too many for one statement?** We found no trustworthy
threshold. Time it on a copy of the real table.

## How it fails

### A quick statement waits, and everything waits behind it

Suppose a long report reads `parcels`. A schema statement's lock
conflicts with the report's, so it waits. Every later request
whose lock conflicts with the one the statement wants waits behind it,
including reads the report alone would have allowed. MySQL's 8.4 manual
states this queueing. PostgreSQL's manual notes it in passing;
GitLab and Marco Slot explain it.

![Three requests for the parcels table, in order. A long report is running and holds a lock. A schema statement waits because its lock conflicts with the report's. Every later request waits behind the schema statement, even reads the report would allow. With a lock timeout the schema statement gives up and the requests behind it run.](../assets/schema-changes/lock-queue.svg)

GoCardless re-created foreign keys on new, empty tables. That needed a
lock on the busy tables they pointed to, a long read was in the way, and
the API stopped answering for about 15 seconds. On a backup the change took a few hundred milliseconds. Its account is undated, with
footnotes on PostgreSQL 9.4.
GoCardless says the statement took the strongest lock. The PostgreSQL 19
manual gives a weaker one, which blocks writes to both tables but not
plain reads: the fact for version 19. Our reading: at that level a long read would not block it; a long write would, and writes queue.

*Defence:* a lock timeout with retries, and short transactions.

### A change expected to be quick copies the table

Pulumi, a software company, reports that on 6 October 2023 a reviewed
change to foreign keys did not meet the conditions for running in place,
so the database copied the table under a long lock. Blocked writes used
every connection in the pool, and 74.7% of requests failed for 24
minutes.

*Defence:* Pulumi now requires each change to name its method and lock
level. By our reading, the statement then fails instead of copying.
MySQL 8.4's manual makes an unmet lock level an error; Pulumi names no
product.

### Old code still uses what you removed

We found no dated incident; the example is ours. Drop `weight_kg` while a
server still runs code that selects it, and its queries fail. PostHog's
handbook adds that rolling back then fails too: the previous code expects
the column.

*Defence:* GitLab spreads the drop over three releases: tell the code to
ignore the column, drop it, then remove the ignore rule. Ignore first
because Rails, by GitLab and Strong Migrations, caches a table's columns; GitLab: from start-up, used or not.

### The undo needs the same lock

Autumn, a billing start-up, reports that on 15 March 2026 about 10% of
API requests failed for about 75 minutes. Changing a key column's
collation, its sorting rule, table by table on PostgreSQL slowed the main query after two tables, "due to missing indexes".
Reverting meant another `ALTER TABLE`; with queries always active,
attempts deadlocked until the team closed every application connection.

*Defence:* Autumn pledges the six steps: new column, double writes,
batched backfill.

## Going deeper

**Why one version apart is enough.** Google's 2013 paper on F1, its
distributed SQL database, replaces each unsafe schema change with a chain
of small ones. A new index is first delete-only, then write-only, then
backfilled, and only then readable. The paper shows the chain is safe "so
long as all servers are no more than one schema version behind". Our
mapping to application code: write before you read, read only after the
backfill, stop reading before you stop writing, stop writing before you
drop.

**Who writes twice.** Stripe and Strong Migrations put the double write in
application code. GitLab's helpers and pgroll, Xata's PostgreSQL tool,
use triggers, code the database runs on each write. We read
no direct comparison.

**Drop the old column, or leave it?** GitLab drops it. PostHog's handbook
recommends removing it from the code only, since a column nobody reads is
nearly free. Noach warns that when a drop is instant, nothing stands
between a mistake and the loss.

**Is MySQL's in-place method online?** The 8.4 manual presents it as
online and lists limits: it cannot be paused or throttled, rolling it back
can be costly, and replicas lag. Noach weighs them more heavily: replicas
lag about as long as the change took. With replicas, we would follow him.

**The cut-over is still a risk.** GitHub reports that on 27 November 2021
a schema change on a large table reached its final rename, and a large
share of its read replicas deadlocked internally and crashed. Core
services were degraded for 2 hours 50 minutes.

## Check yourself

<details>
<summary>1. In three sentences, how do you change a schema on a live service?</summary>

If running code would break, add the new shape, move the code across over
several deploys, and remove the old shape last. If it would not, use one
statement when only the description changes and a background form when
every row is read or rewritten; failing that, the same steps. Give every
schema statement a short lock timeout, and retry.

</details>

<details>
<summary>2. On PostgreSQL 19, courier_id in a 300-million-row table must become required. All running code sets it and no row lacks it. A colleague will run SET NOT NULL tonight. Your advice?</summary>

No code would break, but the statement scans every row under its lock.
Work in the background: add a not-null check as `NOT VALID`, `VALIDATE`
it, then run `SET NOT NULL`, which skips the scan. Lock timeout and
retries on each.

</details>

<details>
<summary>3. Two days after dropping weight_kg, a bug forces a rollback to last week's code. Every parcel page fails. What went wrong?</summary>

Last week's code still uses `weight_kg`, which is gone, and a drop cannot
be undone. Step 6 came too soon: wait longer before dropping.

</details>

## Read or watch next

- **Stripe, "Online migrations at scale"** (about 10 minutes). The steps
  at a real company, with the checks most guides skip.
  [Read](https://stripe.com/blog/online-migrations)
- **GoCardless, "Zero-downtime Postgres migrations - the hard parts"**
  (about 5 minutes). The lock queue in one incident.
  [Read](https://gocardless.com/blog/zero-downtime-postgres-migrations-the-hard-parts/)
- **Shlomi Noach, "The State of Online Schema Migrations in MySQL"** (about
  10 minutes; we read the first part). Instant, in-place and shadow-table
  changes compared.
  [Read](https://planetscale.com/blog/state-of-online-schema-migrations-in-mysql)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. Pictures and charts in the sources
were not seen. Teams often call a scripted schema change a "migration", as
several titles below do.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL documentation, [ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html), version 19 as served December 2026 | partial read: the opening lock rule, the entries for adding a column, not-null, table constraints and validation, and most of the Notes | The default lock; description-only, scan and rewrite; column defaults; type changes; `NOT VALID` then `VALIDATE`; `SET NOT NULL` skipping its scan; the lock for adding a foreign key |
| PostgreSQL documentation, [Explicit Locking](https://www.postgresql.org/docs/current/explicit-locking.html), version 19 | partial read: the table-level lock modes and their conflicts | The strongest lock blocking plain reads; the weaker foreign-key lock blocking writes, not reads |
| PostgreSQL documentation, [CREATE INDEX](https://www.postgresql.org/docs/current/sql-createindex.html), version 19 | partial read: the notes on building indexes concurrently | A plain build blocking writes; a concurrent build not blocking them |
| PostgreSQL documentation, [Client Connection Defaults](https://www.postgresql.org/docs/current/runtime-config-client.html), version 19 | partial read: the entries for the four timeouts | `lock_timeout`, its default, and the advice against setting it in the server's configuration file |
| PostgreSQL documentation, [System Information Functions](https://www.postgresql.org/docs/current/functions-info.html), version 19 | partial read by the fact checker in round 1: the `pg_blocking_pids` entry only | A waiting lock request blocking later ones |
| MySQL 8.4 Reference Manual, [Online DDL Operations](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-operations.html) | partial read: the summary tables for index and column operations and four usage notes | The MySQL column of the table; which changes run in place |
| MySQL 8.4 Reference Manual, [Online DDL Performance and Concurrency](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-performance.html) | full text read | What "instant" means; the three example timings; a waiting schema statement blocking later transactions; a lock level that cannot be met being an error |
| MySQL 8.4 Reference Manual, [ALTER TABLE Statement](https://dev.mysql.com/doc/refman/8.4/en/alter-table.html) | partial read: the three definitions under the ALGORITHM clause only (read by the fact checker, round 2) | What "in place" means |
| MySQL 8.4 Reference Manual, [Online DDL Limitations](https://dev.mysql.com/doc/refman/8.4/en/innodb-online-ddl-limitations.html) | full text read | No pausing or throttling, costly rollback, replica lag |
| Jacqueline Xu, Stripe, [Online migrations at scale](https://stripe.com/blog/online-migrations), 2017 | full text read; figures not seen | Hundreds of millions of records; write paths as arguably the hardest part; a few hundred lines at a time |
| Danilo Sato, [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html), 2014 | partial read: from the start through the list of uses | The pattern's two names and three phases |
| Pramod Sadalage and Martin Fowler, [Evolutionary Database Design](https://martinfowler.com/articles/evodb.html), 2016 rewrite of a 2003 article | partial read: destructive changes, the transition phase, multiple versions | Compatibility with every live release; which changes old code does not notice; months or years |
| GitLab development docs, [Avoiding downtime in migrations](https://docs.gitlab.com/development/database/avoiding_downtime_in_migrations/), as served December 2026 | partial read: dropping, renaming, constraints, type changes (opening), large tables, data migrations | Renames; a required rule added once deployed code supplies the value; a column removed over three releases, and why Rails must ignore it first; the strain of a long run of updates; triggers for double writes |
| GitLab development docs, [Migration style guide](https://docs.gitlab.com/development/migration_style_guide/), as served December 2026 | partial read: the kinds of migration, the timing table, the lock retry section | Adding tables and columns before the code; 50 tries over about 40 minutes; the 100 millisecond example; the PostgreSQL lock queue |
| GitLab development docs, [Batched background migrations](https://docs.gitlab.com/development/database/batched_background_migrations/), as served December 2026 | partial read: when to use, throttling, the time estimate | The estimate formula for a backfill's duration; why batches are throttled |
| Shlomi Noach, GitHub, [gh-ost: GitHub's online schema migration tool for MySQL](https://github.blog/news-insights/company-news/gh-ost-github-s-online-migration-tool-for-mysql/), 2016 | full text read; figures not seen | How a shadow-table tool works |
| gh-ost documentation, [requirements and limitations](https://github.com/github/gh-ost/blob/master/doc/requirements-and-limitations.md) | full text read | No foreign keys or triggers on the table |
| Shlomi Noach, PlanetScale, [The State of Online Schema Migrations in MySQL](https://planetscale.com/blog/state-of-online-schema-migrations-in-mysql), 2024 | partial read: from the start through the first half of the section on external tools | The costs of shadow-table tools; his reading of in-place changes; the instant drop |
| Andrew Kane, [Strong Migrations README](https://github.com/ankane/strong_migrations), as served December 2026 | partial read: how it works, the checks for types, renames, removals and backfills, the timeout sections | The six steps, given there for a type change or a rename; renames; the three backfill rules, the pause between batches and the lock kept through a backfill in the schema's transaction; Rails and a removed column; the 10 second example |
| Marco Slot, Citus Data, [PostgreSQL rocks, except when it blocks](https://www.citusdata.com/blog/2018/02/15/when-postgresql-blocks/), 2018 | partial read: through the table-lock section and the paragraph on lock queues | The PostgreSQL lock queue |
| Nikolay Samokhvalov, Postgres.ai, [lock_timeout and retries](https://postgres.ai/blog/20210923-zero-downtime-postgres-schema-migrations-lock-timeout-and-retries), 2021 | partial read: only passages found by searching for the timeout and retry terms | The 50 millisecond example |
| Andrew Farries, Xata, [Schema changes and the power of expand-contract with pgroll](https://xata.io/blog/pgroll-expand-contract), 2024 | full text read. A vendor writing about its own tool | Triggers for double writes in pgroll |
| PostHog handbook, [Safe Django Migrations](https://posthog.com/handbook/engineering/safe-django-migrations.md), as served December 2026 | partial read: the rule of thumb, altering busy tables, dropping tables, the first half of dropping columns | A rollback failing after a drop; leaving the column |
| Rae, Rollins, Shute, Sodhi and Vingralek, Google, [Online, Asynchronous Schema Change in F1](https://research.google/pubs/online-asynchronous-schema-change-in-f1/), VLDB 2013. Copy read: [the PDF on Google's own file host](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/41376.pdf); the linked page carries the abstract | partial read: abstract, section 1, the intermediate states, the first parts of section 4. Proofs and evaluation not read | The chain of intermediate states and the one-version condition |
| Jumana Bahrainwala, [How to scale relational database migrations](https://www.deconstructconf.com/2018/jumana-bahrainwala-how-to-scale-relational-database-migrations), Deconstruct 2018 | transcript read: the conference's transcript, whole. Slides not seen, not watched | The 5 second timeout; the six-step route for a type change |
| Chris Sinjakli, GoCardless, [Zero-downtime Postgres migrations - the hard parts](https://gocardless.com/blog/zero-downtime-postgres-migrations-the-hard-parts/), original date not on the page, which shows a last edit in June 2024 | full text read | The 15 second incident, its mechanism and its lock level as GoCardless gives it; the quotation; a lock timeout and short transactions as the defence |
| Casey Huang, Pulumi, [Details of the Pulumi Outage on October 6, 2023](https://www.pulumi.com/blog/post-mortem-2023-10-06/), 2023 | full text read; graph not seen | The 24 minute incident and the rule adopted after it |
| Scott Sanders, GitHub, [Availability Report: November 2021](https://github.blog/news-insights/company-news/github-availability-report-november-2021/), 2021 | full text read | Replicas crashing at the final rename; 2 hours 50 minutes |
| Ayush, Autumn, [Post mortem: database outage](https://useautumn.com/blog/post-mortem-database-outage-caused-by-collation-migration-locking-conflict), 2026 | full text read. A short post written the same day | The collation incident, the failed revert and the rule adopted after it. The 75 minutes is our subtraction from its timeline, about 15:00 to 16:15 UTC |

**Our own reasoning, not taken from a source:**

- The two sorting questions, their order, the rule that a lock timeout
  applies to every schema statement, and the decision picture. Sadalage and
  Fowler supply the idea behind the first question.
- That a column made required breaks only code that leaves the value
  empty, and is a question 2 change once deployed code supplies it. That
  the two branches meet at the six steps where we read of no background
  form.
- The opening explanation that a table lock exists so that nobody sees a
  half-changed table.
- That the time under the lock grows with the rows, which we infer from the
  PostgreSQL manual's three kinds of work.
- The terms "schema statement", "shape" and "work in the background".
- The parcel tracker example, the `weight_kg` and `weight_g` columns, the
  long report in the lock queue, and all three self-check scenarios.
- Which phase each of the six steps belongs to, after which steps the
  previous code still works, that the old column goes stale after step 5,
  and what can still be undone then.
- Reading GoCardless's incident against the PostgreSQL 19 manual: that at the weaker level a long write, not a read, starts the queue.
- That Pulumi's rule makes a statement fail instead of copying. Pulumi's
  post does not say so; the MySQL 8.4 manual says it of a lock level that
  cannot be met.
- Timing a statement on a copy of the real table.
- The range of lock timeouts read across four sources, and the backfill
  arithmetic. The batch size of 10,000
  and the 2-minute interval are our assumed inputs.
- The account of a dropped column breaking old code, apart from the point
  credited to PostHog. That a new type on PostgreSQL 19 goes through the
  six steps; Bahrainwala's talk and Strong Migrations give that route for
  a type change.
- Reading Autumn's new rule as the six steps, and GitHub's 2021 report as
  showing that the cut-over is still a risk.
- The mapping from F1's states to application code, and the choice to
  follow Noach when there are replicas.

**Left out because we could not verify it:** the guide from Braintree that
two of our sources point readers to, a post from Gusto on
removing columns, and two books on the subject (hosts refused our request,
or the books were not opened). Any dated incident of a column dropped while
old code still read it, and any measured account of a backfill overloading
a database: we found neither. Which database Pulumi runs, which PostgreSQL
version GoCardless ran, and when the foreign-key lock level changed.
A GitLab estimate for a table of several billion rows, seen without its
context. Shadow-table tools for PostgreSQL, on which we read no source.
The research notes and review reports for this page are kept in the
project repository.
