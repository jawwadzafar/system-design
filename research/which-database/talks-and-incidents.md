# Research notes: "Relational, document or key-value: which database?" (talks and incidents)

Researcher pass over talks, videos and first-party incident accounts. Written sources are in
`written-sources.md`; IDs beginning with S refer to that file's log. Date of access for every URL:
2026-12-24.

**The honest limit.** No video or audio was watched or listened to. No official transcript of any
talk was found. The strongest level reached for a talk here is a partial read of the speaker's own
written version.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[unverified: digest]` (seen only in a
search tool's summary), `[derived]`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event, year | URL | Length | Access level | How it was read |
|----|-------|------------------|-------------|-----|--------|--------------|-----------------|
| T1 | Choose Boring Technology (spoken-word version) | Dan McKinley | The page says it was given most recently at the Wikimedia Foundation's developer conference; year not captured | https://boringtechnology.club/ | not stated on the page | partial read (speaker's own slide-by-slide written version) | Raw page text. Read the opening third, the cost-model passage, and the Redis versus shared-stack (Etsy activity feeds) passage. The closing third was only keyword-scanned. Slide images not seen. Tier 2. |
| T2 | How Discord Migrated Trillions of Messages from Cassandra to ScyllaDB | Bo Ingram (Discord) | Hosted on ScyllaDB's tech-talk pages. "ScyllaDB Summit 2023" comes only from a search digest of a news article, `[unverified: digest]` | https://www.scylladb.com/tech-talk/how-discord-migrated-trillions-of-messages-from-cassandra-to-scylladb/ | 29 minutes (stated on the page) | abstract only | Raw page text. The section headed "Video Transcript" holds only the abstract, not a transcript. Not watched. The speaker's written version of the same story is S4, which was read in full. |
| T3 | InfoQ news item on Discord's Cassandra to ScyllaDB move | InfoQ | 2023 (June) | https://www.infoq.com/news/2023/06/discord-cassandra-scylladb/ | n/a | secondary summary | Seen only as a search tool's digest; page not opened. Supports no claim. |
| I1 | How Discord Stores Billions of Messages (incident: "The Big Surprise") | Stanislav Vishnevskiy | Discord blog, 2017 | https://discord.com/blog/how-discord-stores-billions-of-messages | n/a | full text read | Raw text (S3). Tier 1. |
| I2 | How Discord Stores Trillions of Messages (chronic incidents) | Bo Ingram | Discord blog, 2023 | https://discord.com/blog/how-discord-stores-trillions-of-messages | n/a | full text read | Raw text (S4). Tier 1. |
| I3 | Bye bye Mongo, Hello Postgres (outages before and during migration) | McMahon, Chiorean, Coleman, Askoolum | Guardian engineering blog, 2018 | https://www.theguardian.com/info/2018/nov/30/bye-bye-mongo-hello-postgres | n/a | full text read | Raw text (S6). Tier 1. |
| I4 | Why Uber Engineering Switched from Postgres to MySQL (replica corruption) | Evan Klitzke | Uber blog, 2016 | https://www.uber.com/blog/postgres-to-mysql-migration/ | n/a | partial read | Raw text (S5). Only the last part of the corruption passage was read. Tier 1. |

**Failed and discarded candidates**

- A guessed InfoQ presentation URL for the Discord talk returned 404. No InfoQ or QCon presentation
  of it was found; the search turned up only the news item (T3).
- Rick Houlihan's AWS re:Invent talks on DynamoDB data modelling: recalled from memory as the usual
  recommendation for single-table design. Not searched for, not confirmed, no transcript known.
  Dropped. `[unverified: memory]`
- CMU Database Group lectures (Andy Pavlo): the library survey records these as not confirmed. Not
  fetched this session. Dropped as a source; see the note in section 5.
- Martin Kleppmann, "Turning the database inside-out" (Strange Loop 2014): the survey confirms an
  author's transcript exists. Not opened this session because it concerns derived data and logs
  more than the choice of database kind. Not cited.
- Sarah Mei's Diaspora post (a written piece, sometimes given as a talk): site unreachable.
- Evan Klitzke is believed to have given a talk version of I4. Not confirmed. `[unverified: memory]`

---

## 2. What each accessed source teaches

**T1, McKinley, "Choose Boring Technology" (speaker's written version, partial read)**

- The question he poses is the page's question at team level: should we add Redis when we already
  run MySQL and Memcached? His framing is that adding a semi-redundant technology claims the
  near-term ease outweighs the cost of running it indefinitely. `[verified: read in source]`
- He models choices as a graph of business problems joined to technical solutions, where each new
  technology has a maintenance cost and reusing one already paid for is cheaper. He states that the
  cost of operating a technology in perpetuity tends to outstrip the convenience gained.
  `[verified: read in source]`
- A shared platform has benefits beyond avoiding duplicate effort: Etsy's activity feeds, built on
  the existing MySQL and Memcached stack in 2010 by a small team, grew 20 times without anyone
  working on them, because capacity was being added for the whole site. Had Redis been deployed for
  that one feature, someone would have had to return to it. `[verified: read in source]`
- He notes the real difference that made the choice costly: Redis persists data and Memcached does
  not, so building on Memcached meant handling missing data. He accepted more development work in
  exchange for not operating a new kind of database. `[verified: read in source]`
- He admits his own earlier attempt at Etsy to build Scala services on MongoDB did not deliver what
  he hoped. `[verified: read in source]`
- This is one practitioner's argument from one company. It supports "count the operating cost", not
  any claim about a specific database's quality.

**T2, Ingram, Discord's migration talk (abstract only)**

- The abstract promises: reasons for leaving Cassandra, the migration strategy, a storage topology
  using a hybrid RAID1 design on Google Cloud for low latency, the role of Rust data services and
  migrator, and lessons learned. `[verified: read in source]` (abstract)
- Everything substantive about this story on the page should rest on the written post (S4), not on
  the talk.
- A search digest of a news article gives a "200 ms to 5 ms" latency figure for this talk. That
  figure does not appear in the written post, which gives p99 ranges instead. Do not use it.
  `[unverified: digest]`

---

## 3. Real incidents (first-party accounts only)

**3.1 Discord, about mid-2016: one channel's deletes stall a Cassandra cluster** (I1, full text
read)

- What happened: about six months after Cassandra became the primary message store, it became
  unresponsive, running 10-second stop-the-world garbage collections constantly. One channel took 20
  seconds to load. `[verified: read in source]`
- Mechanism: a public server had deleted millions of messages through the API, leaving one. In an
  eventually consistent store a delete is itself a write, a "tombstone", kept for a configurable
  time (10 days by default) so that it can reach replicas that were down. Loading the channel made
  Cassandra scan millions of tombstones to find one message, creating garbage faster than the JVM
  could collect it. `[verified: read in source]`
- Fix: tombstone lifetime lowered from 10 days to 2 (safe for them because repairs ran nightly), and
  query code changed to remember empty buckets and skip them. `[verified: read in source]`
- Why it matters here: a cost that follows from the data model's delete semantics, invisible in
  testing and unknown to a team new to the database. It is McKinley's "unknown unknown" in practice.
  `[derived]`
- The date is inferred: the switch was "just over a year" before January 2017 and the incident
  about six months after it. `[derived]`

**3.2 Discord, 2016: edit and delete race corrupts rows** (I1, full text read)

- What happened: during the dual-write period, errors showed messages with a null author, a
  required field. `[verified: read in source]`
- Mechanism: every Cassandra write is an upsert and conflicts resolve last-write-wins per column.
  An edit racing a delete recreated a row holding only the key and the edited text.
  `[verified: read in source]`
- Fix: treat a row missing the required column as corrupt and delete it on read. A full rewrite on
  edit was rejected because it could resurrect deleted messages. `[verified: read in source]`
- Why it matters: the practical meaning of "no transactions across operations". `[derived]`

**3.3 Discord, up to 2022: hot partitions and compaction debt** (I2, full text read)

- What happened: by early 2022 the message cluster had 177 nodes, frequent pages, unpredictable
  latency, and maintenance operations that had become too expensive to run.
  `[verified: read in source]`
- Mechanism: heavy concurrent reads of one channel-and-bucket partition overloaded the nodes holding
  it; because queries used quorum consistency, every query touching those nodes slowed.
  Compactions fell behind, making reads costlier still. Garbage-collection pauses caused latency
  spikes, some bad enough to need a manual reboot. `[verified: read in source]`
- Fix: request coalescing in a service in front of the database (one query per row however many
  users ask at once), consistent-hash routing by channel so coalescing works, then migration to
  ScyllaDB in May 2022. `[verified: read in source]`
- The authors themselves expected a new engine alone not to fix it, and say hot partitions can
  still occur in ScyllaDB. `[verified: read in source]`

**3.4 The Guardian, 2015 to 2018: outages around a self-managed MongoDB cluster** (I3, full text
read)

- What happened: after moving to a cloud provider, two significant outages due to database
  problems, each stopping publication for at least an hour. Neither the vendor's management tool nor
  its support could help much. `[verified: read in source]`
- Mechanism: the post gives only lessons, not full root causes: clock synchronisation had been
  blocked by network lock-down, and automatically creating indexes at application start-up was a
  bad idea. `[verified: read in source]` Linking those two lessons to the two outages one-to-one is
  my inference. `[derived]`
- Fix: migration to Postgres on a managed service, completed April 2018, keeping documents in a
  JSONB column. `[verified: read in source]`
- During the migration itself: the temporary dual-write proxy caused one outage of a couple of
  minutes when all three of its hosts restarted together, and two more of about two minutes each
  after the team decided not to keep fixing a component due to be removed.
  `[verified: read in source]`
- After the switch, deleting the old API revealed that integration tests had never been pointed at
  the new one; they then caught a few faulty Postgres queries. `[verified: read in source]`
- Why it matters: at ordinary scale the incidents came from operating the database and from the
  migration, not from the data model. `[derived]`

**3.5 Uber, Postgres 9.2: replica corruption after a primary promotion** (I4, partial read)

- What was read: the bug affected a few rows per database; the team feared wider index corruption
  because replication worked at the physical level; they confirmed the new primary was clean and
  rebuilt every replica from a fresh snapshot, a slow process limited by spare capacity. The bug
  affected only certain 9.2 releases and had long been fixed by 2016. `[verified: read in source]`
- What was not read: the start of the passage, which explains the trigger and the exact mechanism.
  The writer should not describe the mechanism from these notes.
- Uber's own framing is that this class of bug worried them because of how physical replication
  spreads it. That is a replication argument and largely belongs to the replication page.
  `[verified: read in source]`

---

## 4. Numbers

| Number | Context | Source | Status |
|--------|---------|--------|--------|
| 10-second stop-the-world collections; 20 seconds to load one channel; millions of tombstones; tombstone lifetime 10 days cut to 2 | Discord, Cassandra 2.x, about 2016 | I1 | `[verified: read in source]` |
| 16 columns in the message schema, 4 set on average, so 12 needless tombstones per write before the fix | Discord, 2016 | I1 | `[verified: read in source]` |
| 177 Cassandra nodes to 72 ScyllaDB nodes; p99 historical fetch 40 to 125 ms down to 15 ms; p99 insert 5 to 70 ms down to 5 ms | Discord production, 2022 to 2023; hardware and a coalescing layer changed at the same time | I2 | `[verified: read in source]` |
| Two outages of at least an hour each; three proxy outages of about two minutes; ten months; 2.4 million articles | The Guardian, 2015 to 2018 | I3 | `[verified: read in source]` |
| Activity feeds usage up 20 times with no dedicated work | Etsy, after 2010, anecdote | T1 | `[verified: read in source]` |
| Talk length 29 minutes | T2's page | T2 | `[verified: read in source]` |
| "200 ms to 5 ms" message latency | A news article's account of T2 | search digest only | `[unverified: digest]` Do not use without opening the source. |

---

## 5. Watch or read next

None of these was watched. Recommendations rest on the written material named.

**Beginner friendly**

1. **Dan McKinley, "Choose Boring Technology"**, slide-by-slide written version,
   https://boringtechnology.club/ (length not stated; a reading of perhaps 20 minutes, my estimate).
   Recommended on the strength of the text read: a clear, funny argument about the cost of adding a
   database. Not watched.
2. **Discord, "How Discord Stores Billions of Messages"** (written, about 15 minutes). The best
   short story of choosing a database from requirements and being surprised anyway. Read in full.

**Senior**

3. **Bo Ingram, "How Discord Migrated Trillions of Messages from Cassandra to ScyllaDB"**, 29
   minutes, https://www.scylladb.com/tech-talk/how-discord-migrated-trillions-of-messages-from-cassandra-to-scylladb/.
   Not watched; abstract only. Recommended because the speaker's written post on the same work was
   read in full and is good. Note it is hosted by the vendor of the database adopted.
4. **The Guardian, "Bye bye Mongo, Hello Postgres"** (written, about 20 minutes). A candid migration
   account including the outages the migration caused. Read in full.

A university database course lecture on data models would suit this page as a beginner pick, but
none was confirmed this session, so none is listed.

---

## 6. Open items for the fact checker

- Confirm the event and year of T2 (believed ScyllaDB Summit 2023) on an official page.
- Confirm the event and year of the T1 talk version; the essay is dated 30 March 2015 and the page
  mentions a July 2015 talk in the essay's update note.
- Re-read the full replica-corruption passage in I4 before the page describes its mechanism.
- Check the inferred date of incident 3.1 (about mid-2016) against any other first-party statement.
- The one-to-one pairing of the Guardian's two lessons with its two outages is inference.
- If an owner watches T1 or T2, record it as "watched by owner" with the date.
- No official talk transcript was found for this topic. If the page wants a `transcript read`
  source, Kleppmann's Strange Loop transcript is the known candidate, though it is off-centre.
