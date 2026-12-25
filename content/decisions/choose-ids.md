---
title: "What makes a good identifier?"
slug: choose-ids
type: decision
stage: decisions
learned:
  - "Choose between a counter, a random identifier and a time-ordered identifier for a given system."
  - "Work out how long a counter will last, and how likely random identifiers are to collide."
  - "Diagnose an identifier scheme that is failing: out of range, issued twice, or overloading one machine."
summary: "Give each record a made-up identifier that never changes: an 8-byte counter while one database hands out the numbers, a time-ordered identifier when records are made without asking it, and a random one when the database splits its key range across machines."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/choose-ids/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/choose-ids/comprehension-1.md
last_reviewed: 2026-12-25
---

# What makes a good identifier?

## The short answer

**Give every record a made-up identifier that carries no meaning and never
changes.** While one database hands out the numbers, let it count: an
8-byte counter is the default, however many application servers insert into
it. Keep the counter inside the system, and show outsiders a separate
random identifier.

When records must be made without asking that database, use a time-ordered
identifier: a timestamp, then random bits. Any machine can make one alone.

The verdict flips to a fully random identifier when your database splits
its key range across machines, because identifiers that only grow all land
on one.

## Before you read

- A B-tree index keeps keys sorted in pages, and a full page splits. See
  [How does a database store and find data?](../blocks/how-databases-work.md)
- Split by key range, keys that only grow go to one partition. See
  [How is data split across machines?](../blocks/partitioning.md)
- A time-of-day clock can be set backwards. See
  [Why can machines not agree on the time?](../blocks/time-and-order.md)

## In plain words

A parcel tracker keeps one row for each parcel, and every scan row says
which parcel it belongs to. So each parcel needs a value that is its alone
and never changes: its **identifier**. The column holding it is the table's
**primary key**. A column in another table that stores it, as the scans
table does, is a **foreign key**.

There are four ways to get one.

- **Take it from the data.** Use something the parcel already has, such as
  the sender's reference. This is a **natural key**.
- **Count.** The database hands out 1, 2, 3 and so on.
- **Roll dice.** Pick a number so large and random that no two machines
  pick the same one.
- **Clock first, then dice.** The current time, then random bits, so a
  later identifier sorts after an earlier one: a **time-ordered**
  identifier.

The last three are made up and mean nothing outside the system. Each is a
**surrogate key**.

The usual format for the random and time-ordered kinds is the **UUID
(universally unique identifier)**: 128 bits, 16 bytes, written as 36
characters. An internet standard, RFC 9562 of 2024, defines numbered
versions: version 4 is random, version 7 time-ordered.

![Four ways to name one parcel, each with a sample value. From the data: the sender's reference, which means something and can change. Counter: 48213, the next whole number from one database. Random: a 36-character UUID version 4 with no order. Time-ordered: a UUID version 7 whose first 12 hexadecimal digits are the time, so later identifiers sort after earlier ones.](../assets/choose-ids/four-ways-to-name-a-row.svg)

*The sample values are ours.*

## When to choose what

### First: made up, or taken from the data

Make it up. A natural key carries meaning, and meaning changes: a sender
reissues a reference. Scott Ambler, who writes on data modelling, gives
the cost: a changed natural key changes every table that refers to it,
while a surrogate key confines the change to one table. The
UUID standard warns that postal codes and licence numbers seem permanent,
yet some have to change.

### Then: who makes it

| Kind | What it is | Fits when |
|---|---|---|
| **Counter** | The database hands out the next whole number. 8 bytes | One database hands out every number, however many application servers insert into it. The default |
| **Time-ordered** | UUID version 7: a millisecond timestamp, then random bits. 16 bytes | Records must be made without asking one database, and are stored in an ordinary B-tree |
| **Random** | UUID version 4: 122 random bits. 16 bytes | The database splits its key range across machines |

**A counter is small and keeps the index tidy.** New rows arrive in key
order, so they land on the last few pages of the primary key's B-tree. But
a counter is unique only inside the database that counts. Flickr, a photo
site, wrote in 2010 that across its many MySQL databases, each table's own
counter could not guarantee uniqueness.

**Random identifiers need nobody's permission, and they scatter.** Any
machine can make one, before the row is inserted. But consecutive values
fall anywhere in the index, so inserts touch every part of it. More pages
must stay in memory, and pages end less full, as the databases step showed.
The UUID standard says the real-world gap between ordered and random
inserts "can be one order of magnitude or more".

**Time-ordered identifiers keep both properties.** Any machine can make
one, and because the timestamp leads, new rows still land together at the
end of the index. An older family, after Twitter's 2010 design called
Snowflake, fits in 8 bytes: a timestamp, a machine number that someone
must assign, and a sequence number that counts within each millisecond.

![Three identifiers drawn to scale as bars of bits. A random UUID version 4 is 128 bits: 122 random and 6 fixed. A time-ordered UUID version 7 is 128 bits: 48 bits of time first, then 74 that are random by default, and 6 fixed. A Snowflake identifier is half as long: 41 bits of time first, then a 10-bit machine number and a 12-bit sequence.](../assets/choose-ids/inside-each-identifier.svg)

*Field widths are from RFC 9562 and Twitter's Snowflake notes; the drawing
is ours.*

**The advice reverses when the key range is split across machines.**
Google's documentation for its Spanner database says not to lead a busy
table's key with a value that only grows, because every insert then lands
on one server. It recommends version 4 UUIDs, not version 1, which leads
with time. The manual of CockroachDB, a similar database, says random UUIDs
spread inserts across its machines. A counter only grows too, so by our
reasoning such a database is never the counter case, though the application
sees one database.

### Then: what outsiders see

A counter in a web address tells a new customer how many came before, and
invites guessing the neighbours. Buildkite, a build service, gives this as
a reason not to expose one, and for years gave anything public a second,
random identifier. That is a second layer only: OWASP, a web security project, says the permission check on every
access is still essential, and the UUID standard says holding a UUID must
never be what grants access.

Which kinds need it is our reasoning. A counter does. A random identifier,
which gives away no count, does not. A time-ordered one does only if creation times must stay private, a risk the
UUID standard rates as very small.

### The decision in one picture

![Two questions in order. Does the database split its key range across machines? If yes, use a random identifier, UUID version 4. If no, ask whether every new record can get its number from that one database; many application servers inserting into it still counts as yes. If yes, use an 8-byte counter from the database and keep it inside the system. If no, use a time-ordered identifier, UUID version 7, which any machine can make. Never show outsiders a counter: give them a separate random identifier.](../assets/choose-ids/which-identifier.svg)

In words: a split key range means random identifiers. Otherwise one
database handing out every number means a counter, however many application
servers insert into it, and records made without asking it get time-ordered
identifiers.

## What it costs

- **A counter ties you to one issuer.** Every insert asks one database for
  the next number. CockroachDB's manual says a true counter there needs
  coordination between machines, and can cause contention.
- **A counter has gaps.** In PostgreSQL and in MySQL, a number taken by a
  transaction that rolls back is not reused. Do not use the key where
  numbering must be unbroken.
- **A UUID is twice the width.** 16 bytes against 8. In MySQL's InnoDB
  storage engine every other index on the table stores the primary key
  too, so the extra is paid once per index. As text a UUID takes 36 bytes;
  the standard says to store the 16-byte binary form where you can.
- **Whether the width matters is disputed.** Flickr in 2010 rejected UUIDs
  as large and poorly indexed by MySQL: index size decides whether indexes
  fit in memory. Buildkite in 2023 called the extra marginal beside the
  rest of a row.
- **A time-ordered identifier tells its age**, to the millisecond.
  PostgreSQL ships a function that extracts it.
- **Version 7 is new.** Buildkite found that some customers' systems
  rejected UUIDs marked as version 7, and at first left its time-ordered
  values marked as version 4.
- **Two identifiers are two indexed columns**, plus code to translate.
  For new tables, Buildkite later chose one time-ordered UUID.

## Rough numbers

The arithmetic here is ours.

**How long a counter lasts.** A 4-byte counter stops at 2,147,483,647.
Suppose 1,000 inserts a second: 2,147,483,647 ÷ 1,000 = about 2.15 million
seconds, and 2.15 million ÷ 86,400 seconds in a day = about 25 days. An
8-byte counter stops near 9.2 × 10¹⁸. At a million inserts a second that is
9.2 × 10¹² seconds; ÷ 31.6 million seconds in a year = about 290,000 years.

**How likely two random identifiers are to match.** Version 4 has 122
random bits, so 2¹²², about 5.3 × 10³⁶, possible values. A standard
approximation puts the chance of any match among n values at n² ÷ (2 × the
number possible). For a billion identifiers: 10¹⁸ ÷ (1.06 × 10³⁷) = about
10⁻¹⁹. This assumes a good random source. Version 7 has 74 random bits;
"Going deeper" works its sum.

**What random order costs on insert.** In 2025 Josef Machytka of credativ
loaded 50 million rows into an empty PostgreSQL table in one statement: 20 minutes 40 seconds with random UUIDs, 1 minute
46 seconds with time-ordered ones, about 12 times. That was one run of a
bulk load, hardware not stated. In 2024 Jeremy Schneider, also on PostgreSQL, inserted a million rows into a 20-million-row table while
querying it, on one processor core with 2 GB of memory: 375 seconds against
290, about 1.3 times. Neither says what your system will see.

## How it fails

### The counter runs out

Basecamp, a project management product, reported that on 9 November 2018
its Basecamp 3 service could be read but not written for almost five
hours. The table that records almost every action had reached
2,147,483,647, the top of its 4-byte key. Once no row could be added there,
almost every other write was blocked. The team was already widening the
column, and had misjudged how fast the numbers were going.

In Buildkite's report of July 2023 the key was already 8 bytes. A foreign key in another table was still 4 bytes and could
not hold the new values, so newly connected agents, which run customers'
builds, could not be given jobs.

*Defence:* 8 bytes for every counter and for every column that stores one.
Buildkite added an alert when any identifier passes half its range, and a
test that fails on a new 4-byte identifier column.

### The clock steps backwards

A generator that builds identifiers from the time of day can issue one
twice if the clock repeats a moment. Twitter's Snowflake issues nothing
while its clock is behind the last time it used. Apache Seata, an
open-source project, wrote in 2021 that its generator did the same, and its
service was down until the clock caught up.

Version 7 uses the same kind of clock, and the UUID standard says its
generators need a plan for when it is moved back. By our
reasoning the risk is smaller: a duplicate also needs all 74 other bits equal. Order suffers first, as new identifiers sort before older ones.

*Defence:* remember the last timestamp used and never go below it. Decide
in advance whether to wait, fail, or reuse the last timestamp and advance
a counter. The UUID standard allows the last: a version 7 generator may
use some of the 74 bits as that counter.

### Two generators share a machine number

Then both can issue the same identifier in one millisecond. Seata's
account: left unset, the machine number came from the low 10 bits of the
host's IP address, and users occasionally got two instances with the same
number.

*Defence:* assign machine numbers from something truly unique,
and check at start-up. Or use version 7, which needs none.

## Going deeper

For readers with more experience.

**The harm comes from randomness, not from the UUID type.** Slides by
Chris Ellis for a 2025 PostgreSQL conference compare three tables: an
8-byte integer key assigned in order, the same assigned at random, and a
UUID key. A count through the ordered index touched about 27 thousand
buffers, PostgreSQL's in-memory pages. Each of the other two touched about
9.55 million. The slides state no row count or hardware, so take
the proportion only.

**Is version 7 as fast as a counter?** Not settled by what we read.
Buildkite calls insert performance comparable. Schneider's test timed both
at 290 seconds; he suspects more pressure on memory would separate them.

**Inside one millisecond.** Two version 7 values with different times
cannot be equal, so by our arithmetic a match needs the same millisecond.
The 74 random bits give 2⁷⁴, about 1.9 × 10²², values. For 1,000 made in
one millisecond: 1,000² ÷ (2 × 1.9 × 10²²) = 10⁶ ÷ (3.8 × 10²²) = about
2.6 × 10⁻¹⁷. Version 7 also lets a generator use some of those bits as a
counter, so its identifiers sort in creation order. A
counter that rises by one is guessable. The standard suggests a random
step, and version 4 wherever an identifier takes part in security.

**Trading order for locality.** Seata later moved the machine number ahead
of the timestamp. Each machine's identifiers still rise, and the author
argues the index settles into at most 1,024 places where rows are appended.
But identifiers no longer sort by creation time across machines.

## Check yourself

<details>
<summary>1. In one sentence each, which identifier is the default, and what moves you off it?</summary>

An 8-byte counter, kept internal, while one database hands out every
number. Records made without asking that database move you to a
time-ordered identifier; a database that splits its key range across
machines moves you to a random one.

</details>

<details>
<summary>2. Inspectors' tablets create inspection records with no connection, and upload them later to one PostgreSQL database. Which identifier, and why?</summary>

A time-ordered UUID (version 7) made on the tablet, stored as 16 bytes. A
tablet cannot ask the database for the next number. Uniqueness comes from
the random bits, and the leading timestamp keeps most inserts near the end
of the index.

</details>

<details>
<summary>3. An orders table keyed by time-ordered identifiers moves to a database that splits its key range across twelve machines. One machine runs at full load and eleven sit idle. What happened, and what do you do?</summary>

Every new identifier is larger than the last, so every insert lands in the
top key range, on one machine. Use random identifiers (UUID version 4) on
this database, so inserts spread across the ranges.

</details>

## Read or watch next

- **RFC 9562, sections 2.1 and 6** (about 14 pages). Why random keys hurt
  indexes, and what a time-based generator must handle. We read parts.
  [Read](https://www.rfc-editor.org/rfc/rfc9562.txt)
- **Basecamp's postmortem of November 2018** (about 5 minutes). One
  counter, one cause, and how it was missed.
  [Read](https://signalvnoise.com/svn3/postmortem-on-the-read-only-outage-of-basecamp-on-november-9th-2018/)
- **Buildkite, "Goodbye integers. Hello UUIDv7!"** (the page says 7
  minutes). One team's path through three of the options.
  [Read](https://buildkite.engineering/goodbye-integers-hello-uuids/)

Reading times are our estimates, except Buildkite's. We found no talk
with a transcript, so there is no watch pick.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page. One talk was read as slides only.

| Source | Access | Used for |
|---|---|---|
| Davis, Peabody and Leach, [RFC 9562, Universally Unique IDentifiers (UUIDs)](https://www.rfc-editor.org/rfc/rfc9562.txt), IETF, May 2024 | partial read: header and abstract; the motivation section; the sections on versions 4 and 7; the sections on timestamps, monotonicity and counters, sorting, opacity, unguessability and database considerations; the security section. Versions 1, 2, 3, 5, 6 and 8 and the appendices not read | 128 bits; versions 4 and 7 and their field widths; the warning about postal codes and licence numbers; "one order of magnitude or more"; storing the binary form; the creation time rated a very small risk; holding a UUID never being what grants access; a generator deciding what to do about a clock moved back, and reusing the last timestamp with a counter; a counter in place of some random bits inside one millisecond, the random step and version 4 for security |
| PostgreSQL documentation, [Numeric Types](https://www.postgresql.org/docs/current/datatype-numeric.html), page for version 19 | partial read: the types table, "Integer Types" and "Serial Types" | The 4-byte and 8-byte maximums; the advice to use 8 bytes when more than the 4-byte range is expected |
| PostgreSQL documentation, [Sequence Manipulation Functions](https://www.postgresql.org/docs/current/functions-sequence.html), page for version 19 | partial read: the caution on a taken value never being rolled back | Gaps in a PostgreSQL counter, and that it cannot give unbroken numbering |
| PostgreSQL documentation, [UUID Functions](https://www.postgresql.org/docs/current/functions-uuid.html), page for version 19 | full text read | The function that extracts the timestamp from a version 7 value |
| MySQL 8.4 Reference Manual, [AUTO_INCREMENT Handling in InnoDB](https://dev.mysql.com/doc/refman/8.4/en/innodb-auto-increment-handling.html) | partial read: the three lock modes and the usage implications | Gaps in a MySQL counter |
| MySQL 8.4 Reference Manual, [Clustered and Secondary Indexes](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) | full text read | Every other index storing the primary key |
| Twitter, [Snowflake README](https://raw.githubusercontent.com/twitter-archive/snowflake/snowflake-2010/README.mkd), 2010, at the tag `snowflake-2010` of the archived repository | full text read | The 41, 10 and 12-bit fields; the configured machine number; refusing to issue while the clock is behind |
| Google Cloud, [Spanner: Schema design best practices](https://cloud.google.com/spanner/docs/schema-design), updated December 2026 | partial read: the section on choosing a primary key to prevent hotspots, the UUID subsection, the part on bit-reversed values | Not leading a key with a value that only grows; recommending version 4 and not version 1 UUIDs |
| Cockroach Labs, [CockroachDB documentation: SERIAL](https://www.cockroachlabs.com/docs/stable/serial), version 26.4 | partial read: the introduction and the generated values for two modes | A true counter needing coordination between machines; random UUIDs spreading inserts |
| Flickr engineering blog, [Ticket Servers: Distributed Unique Primary Keys on the Cheap](https://code.flickr.net/2010/02/08/ticket-servers-distributed-unique-primary-keys-on-the-cheap/), 2010 | full text read | Per-table counters not unique across many databases; rejecting UUIDs as keys |
| Gordon Chan, Buildkite, [Goodbye integers. Hello UUIDv7!](https://buildkite.engineering/goodbye-integers-hello-uuids/), 2023 | full text read, at this address. The address `buildkite.com/resources/blog/goodbye-integers-hello-uuids/` only redirects here | Not exposing a counter; a UUID giving away no internal count; the integer key with a separate public UUID, and one for new tables; the width called marginal; version 7 rejected by customers' systems; insert performance called comparable |
| Josef Machytka, credativ, [A deeper look at old UUIDv4 vs new UUIDv7 in PostgreSQL 18](https://www.credativ.de/en/blog/postgresql-en/a-deeper-look-at-old-uuidv4-vs-new-uuidv7-in-postgresql-18/), 2025 | partial read: everything except the section of per-page histograms. Charts not seen | The 50-million-row load times and their conditions |
| Jeremy Schneider, [UUID Benchmark War](https://ardentperf.com/2024/02/03/uuid-benchmark-war/), 2024 | partial read: introduction, results table, set-up, run overview, start of the run details. Charts not seen | 375 and 290 seconds and their conditions; the author's doubt about the tie with an integer key |
| Paul Asjes, [Designing APIs for humans: Object IDs](https://dev.to/stripe/designing-apis-for-humans-object-ids-3o5a), 2022 | partial read: from the start to the beginning of "Preventing human error" | A counter revealing how many came before, and guessable neighbours |
| Brandur Leach, [Identity Crisis: Sequence v. UUID as Primary Key](https://brandur.org/nanoglyphs/026-ids), 2021 | partial read: the opening and the sections on version 4 and on the 8-byte counter. Charts not seen | Ordered inserts working on a few pages at the end of the index; random keys needing more pages in memory |
| OWASP, [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html) | partial read: introduction, examples, "Identifier complexity" | The access check staying essential |
| Scott W. Ambler, [Choosing a Primary Key: Natural or Surrogate?](https://agiledata.org/essays/keys.html), undated | partial read: sections 2 and 3 and tips 4 and 5 | Natural and surrogate keys; a changed natural key reaching every table that refers to it |
| David Heinemeier Hansson, Basecamp, [Postmortem on the read-only outage of Basecamp on November 9th, 2018](https://signalvnoise.com/svn3/postmortem-on-the-read-only-outage-of-basecamp-on-november-9th-2018/), 2018 | full text read | The Basecamp account, and widening the key to 8 bytes as the fix |
| Buildkite, [Newly connected agents unable to run jobs](https://buildkitestatus.com/incidents/63zxhjsysszc), incident report, July 2023 | full text read | The 4-byte foreign key; the alert at half the range; the test against new 4-byte columns |
| Apache Seata project blog, [Analysis of Seata's Distributed UUID Generator Based on Improved Snowflake Algorithm](https://seata.apache.org/blog/seata-analysis-UUID-generator), 2021 | full text read. Pictures not seen | Seata's own generator refusing to issue while its clock was behind, and the service being down meanwhile; the duplicate machine numbers when none was set |
| Apache Seata project blog, [Q&A on the New Version of Snowflake Algorithm](https://seata.apache.org/blog/seata-snowflake-explain), 2021 | full text read (fact checker, round 1; the first pass stopped at the conclusion on the steady state). Diagrams not seen | The machine number moved ahead of the timestamp, and what that keeps and gives up |
| Sony, [Sonyflake README](https://raw.githubusercontent.com/sony/sonyflake/master/README.md), branch `master` | full text read | A hook to check that a machine number is unique |
| Chris Ellis, [Fun With UUIDs](https://www.postgresql.eu/events/pgconfde2025/sessions/session/6550/slides/705/Fun%20With%20UUIDs%20-%20pgConf.de%202025.pdf), pgConf.de 2025 | slides read: the first two thirds closely, the rest skimmed. One chart not seen | The three-table comparison and its buffer counts |

**Our own reasoning, not taken from a source:**

- The verdict as a whole: a counter first, time-ordered second, random
  where the key range is split, and a separate public identifier. Each part
  has a source; the order, "the default" and the two questions are ours.
  So is the rule that what counts is whether one database hands out the
  numbers, not how many application servers insert into it.
- That a database which splits its key range is never the counter case.
  Spanner's page gives the rule about keys that only grow; applying it to
  a counter is ours.
- Which kinds need a separate public identifier.
- Sorting the options into four ways, and the names "count", "roll dice"
  and "clock first, then dice".
- The parcel tracker, every sample value, and all three pictures. The
  sample identifiers are ours, found in no source.
- "Time-ordered identifiers keep both properties", and that version 7
  needs no machine number.
- Reading the three-table slides as blaming randomness.
- All arithmetic in "Rough numbers", including the collision estimate and
  the ratios of the two tests, and the version 7 collision estimate in
  "Going deeper". That two version 7 values can match only inside one
  millisecond is our reading of the layout.
- That version 7 is less exposed than Snowflake to a clock moved back, and
  that a repeated moment costs it sort order first.
- Extending "8 bytes" to every column that stores a key. The 8-byte
  counter itself is the PostgreSQL manual's advice and Basecamp's fix, and
  Buildkite's report describes auditing foreign keys.
- Reading Seata's reordering as a trade of time order for locality.
- The second and third self-check scenarios.

**Left out.** We could not reach
Twitter's own announcement of Snowflake or Instagram's account of its
identifiers, so nothing here rests on them. Two reported counter overflows
at other organisations were refused or not found. We found no first-party
account of a chance UUID collision in production, of an outsider inferring
volumes from a counter, or of a dated outage from a clock stepping
backwards under an identifier generator. We found no measured comparison of
version 7 with an 8-byte counter under memory pressure. One team's
reported saving in log volume after changing keys came with other changes
in the same weeks, so we give no figure for it.

The research notes and review reports for this page are kept in the project
repository.
