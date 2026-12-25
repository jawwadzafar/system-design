# Research notes: "What makes a good identifier?" (talks, videos and incidents)

Researcher pass over conference talks, slide decks and first-party accounts of things going
wrong, for step 24 of the path (slug `choose-ids`). Written sources are in the companion file
`written-sources.md`; its IDs (W-rows, X-rows) are used here for cross-reference. Date of access
for every URL: 2026-12-25.

**The honest limit.** Nothing here was watched or listened to. The strongest level a talk can
reach in these notes is `transcript read`, and no talk reached it: one talk's official transcript
was read in part, and two talks were read as slides only.

**How sources were read.** Each page or PDF was downloaded with one plain request from a
command-line client under its default client name and its text was read directly (HTML through
`w3m`, PDFs through `pdftotext`), not through a summarising tool. Web searches were used only to
find candidates. Search digests are not evidence, and two candidates known only from a digest are
listed as discarded.

**Robots files.** Read for every host before reading anything from it. No rule against AI
clients and no rule against the paths used: `www.infoq.com`, `datatracker.ietf.org` (it disallows
one folder of document PDFs, not the meeting materials path used), `www.postgresql.eu` (no robots
file; the request returns the site's not-found page), `www.buildkitestatus.com`,
`seata.apache.org`. `signalvnoise.com` has no robots file. Refusals are in the discarded table.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written file.

Gate contribution: I1, I2 and I3 are tier 1 first-party accounts at `full text read` or
`partial read`; T1 is a tier 2 talk at `partial read`. T2 and T3 are `slides read` and do not
count towards the gate. The gate is met by the written file alone.

---

## 1. Source access log

### Talks

| ID | Title | Speaker, event, year | URL | Length | Access | How it was read |
|---|---|---|---|---|---|---|
| T1 | "How to Build an Exchange: Sub Millisecond Response Times and 24/7 Uptimes in the Cloud" | Frank Yu (Coinbase), QCon San Francisco; the page is dated 23 April 2026 and the conference year was not seen in the text read | https://www.infoq.com/presentations/exchange-systems-cloud/ | 49:16 (stated on the page) | `partial read` | Raw text of the official transcript on the InfoQ page: only the passage under "Data Ingress and Egress" and the page's summary and biography. The rest of the transcript was not read |
| T2 | "UUID Version 6" (slides for the IETF dispatch session) | Brad Peabody, IETF 107; the year is not printed in the slides (2020, `[unverified: memory]`) | https://datatracker.ietf.org/meeting/107/materials/slides-107-dispatch-uuid-v6-slides-brad-peabody-00.pdf | not stated | `slides read` | Raw text of the whole deck |
| T3 | "Fun With UUIDs" | Chris Ellis, pgConf.de 2025 | https://www.postgresql.eu/events/pgconfde2025/sessions/session/6550/slides/705/Fun%20With%20UUIDs%20-%20pgConf.de%202025.pdf | not stated | `slides read` | Raw text of the deck, first two thirds closely; the later slides are code for a PostgreSQL extension and were skimmed. One slide's chart (insert timings) did not survive extraction |

### First-party accounts

| ID | Title | Author, year | URL | Tier | Access | How it was read |
|---|---|---|---|---|---|---|
| I1 | "Postmortem on the read-only outage of Basecamp on November 9th, 2018" | David Heinemeier Hansson, Basecamp, 12 November 2018 | https://signalvnoise.com/svn3/postmortem-on-the-read-only-outage-of-basecamp-on-november-9th-2018/ | 1 | `full text read` | Raw text, whole post |
| I2 | "Newly connected agents unable to run jobs" (incident report with postmortem) | Buildkite, 22 to 25 July 2023 | https://buildkitestatus.com/incidents/63zxhjsysszc | 1 | `full text read` | Raw text: the postmortem and the timeline of status updates |
| I3 | "Analysis of Seata's Distributed UUID Generator Based on Improved Snowflake Algorithm" | Apache Seata project blog, signed with a contributor's handle, 8 May 2021 | https://seata.apache.org/blog/seata-analysis-UUID-generator | 1 | `full text read` | Raw text, whole post. The pictures of bit layouts were not seen |
| I3b | "Q&A on the New Version of Snowflake Algorithm" | same blog and author, 21 June 2021 | https://seata.apache.org/blog/seata-snowflake-explain | 1 | `partial read` | From the start to the "steady state" conclusion. Diagrams not seen |

### Discarded or failed candidates

| Candidate | Why it is not used |
|---|---|
| Let's Encrypt, "2019.11.17 Autoincrement maxed out" (community forum) | `could not access`. The forum's robots file disallows one AI client by name for the whole site; the project's rule treats that as a refusal. Not fetched. Same as X4 in the written file |
| GitHub availability report for May 2020 | `could not access`. Two guessed addresses returned not-found. A search digest said it describes an identifier overflow; unconfirmed, not used |
| Twitter, "Announcing Snowflake" (2010 blog post) | `could not access`. 403. Same as X1 |
| pgEdge, "Goodbye Postgres Sequences, Hello Snowflake Sequences" (presentation page) | Not opened. Known only from a search digest; no claim rests on it |
| Other slide decks on UUIDs surfaced by search (several PHP and Django conference decks, a MySQL user group deck on InnoDB primary keys) | Not opened. Titles alone do not justify a recommendation |
| Third-party retellings of identifier overflows at various companies | Not first-party. Discarded |
| Educational channels | None was confirmed this session, so none is listed. A beginner video pick would have to be found and confirmed separately |

---

## 2. What each accessed source teaches

### T1. Frank Yu, QCon San Francisco (official transcript, one passage)

- In a low-latency trading system the speaker advises fixed-width binary messages and, for
  identifiers, 64-bit Snowflake-style values over UUIDs: globally unique and sortable by time in
  64 bits. `[verified: read in source]` (Half the width of a UUID: `[derived]`.)
- The argument is about message size and how fast a processor can step through fixed offsets, not
  about database indexes. It is one practitioner's preference for one kind of system.
  `[verified: read in source]`
- Use on the page: at most as an example that width matters where every byte of a message is
  counted. It supports no number.

### T2. Brad Peabody, IETF 107 (slides)

The deck that started the work which became the 2024 standard (W1). Slides only, so these are the
author's bullet points without the spoken argument.

- The stated goal was a UUID version that works well as a database key.
  `[verified: read in source]`
- Problems listed with the older versions: poor index locality for the non-time-ordered ones
  (random inserts may read and modify many pages, where appending to the end is much cheaper);
  version 1 is time-ordered but needs special logic to sort; version 1 leaks a network address;
  the text form is long. `[verified: read in source]`
- An observation worth carrying to the page: there is no way to guarantee uniqueness without
  some prior knowledge shared between systems, so an identifier is "only as unique as" its inputs,
  and what counts as unique enough depends on the application. `[verified: read in source]`
- The deck also notes that the parts of an identifier that exist for uniqueness matter when
  creating it and are an opaque block when reading it; a reader can use the version field and
  the timestamp, nothing else.
  `[verified: read in source]`
- The slides propose version 6; the final standard recommends version 7 over it (W1 section 5.7).
  The reasoning about index locality carried over. `[verified: read in source]` for both halves.

### T3. Chris Ellis, pgConf.de 2025 (slides)

- Costs listed for UUID keys in PostgreSQL: twice the size of a 64-bit integer; random
  allocation loses the correlation between key order and storage order and keeps more index
  buffers active. `[verified: read in source]`
- **The damage comes from randomness, not from the UUID type.** The deck compares three tables:
  a bigint key assigned in order, a bigint key assigned at random, and a UUID key. An index-only
  count over the ordered bigint index touched about 27 thousand buffers; over the random bigint
  index about 9.55 million; over the UUID index about 9.55 million. The random integer behaves
  like the random UUID. `[verified: read in source]`
- Index sizes in the same test: 214 MB ordered bigint, 281 MB random bigint, 384 MB UUID; after
  rebuilding the indexes, 214, 214 and 301 MB. So about a quarter of the random indexes' size was
  slack left by random insertion, and the rest of the UUID's excess is its width.
  `[verified: read in source]` for the sizes; the interpretation is `[derived]`.
- Reasons the deck gives for using UUIDs anyway: sequential identifiers should not be exposed;
  identifiers can be generated in the application, on any node, before the insert; sharding and
  migrations are simpler. `[verified: read in source]`
- The deck then encodes other things in the leading bits (a time block, a tenant number) to get
  locality per tenant. That is partitioning by key design and belongs to steps 15 and 30; noted
  only as a boundary.
- **Limit:** the slides read do not state the row count or hardware for these tests, so the
  figures show proportions only. See section 4.

---

## 3. Real incidents

### I1. Basecamp, November 2018: a 4-byte counter on the busiest table ran out

- **What happened.** Basecamp 3 was read-only for almost five hours, from 7:21 to 12:11 Central
  time. Users could read but not write. `[verified: read in source]`
- **Mechanism.** The events table, which records almost every action in the product, reached
  2,147,483,647. Once no new event row could be written, almost every other write was blocked
  with it. `[verified: read in source]`
- **Why it was avoidable.** The team was already widening the column in the days before, but
  misjudged how fast the remaining range was being used. The framework they use had changed its
  default key to 8 bytes in version 5.1, in 2017; tables created earlier kept the old width.
  `[verified: read in source]`
- **Fix.** Widen the key to 8 bytes, the same change the framework had already made its default.
  `[verified: read in source]`
- **Cost stated.** Uptime since launch fell from 99.998% to 99.978%; the post calls it the worst
  outage in about ten years. `[verified: read in source]`
- **Note for the fact checker.** The post says the outage was on "Thursday, November 9th"; the
  title says November 9th, 2018. Use the date, not the weekday.

### I2. Buildkite, July 2023: the key was wide enough, the column pointing at it was not

- **What happened.** From 10:06 UTC on 22 July 2023, agents that connected could not be given
  jobs. Agents connected before that moment kept working. `[verified: read in source]`
- **Mechanism.** The primary key for connected agents passed 2,147,483,647. That key was already
  an 8-byte column, so nothing failed there. A foreign key in another table, mapping jobs to
  agents, was still 4 bytes and could not hold the new values. `[verified: read in source]`
- **Response.** Monitoring alerted within 4 minutes. Widening the foreign key was started; as a
  faster stopgap the team changed the sequence to start at minus one and count downwards, using
  the unused negative half of the 4-byte range. That went live at 11:40 UTC; agents that had
  connected in the bad window were disconnected by 12:08 so they would reconnect with new
  numbers. `[verified: read in source]`
- **Why the stopgap was safe.** These numbers were internal only; the company uses separate
  UUIDs for anything public, so no outside system would see a negative identifier.
  `[verified: read in source]` This is a concrete benefit of not exposing the internal key.
- **Fixes.** Alert when any identifier passes 50% of its maximum; audit every primary and foreign
  key for width and remaining range; tests that block any new 4-byte identifier column.
  `[verified: read in source]`
- The report also says new tables were already using time-ordered UUID keys (the decision
  described in W19). `[verified: read in source]`
- Duration: about 94 minutes to the fix and about two hours to full recovery. `[derived]`

### I3. Apache Seata: Snowflake's clock dependence and duplicate machine numbers

A project's own account of problems with its Snowflake-style generator, not a dated outage.

- **Clock.** The older generator recorded the last timestamp and refused to issue identifiers
  while the clock was behind it. The authors' complaint is the consequence: the coordinator that
  needs those identifiers is unavailable until the clock catches up.
  `[verified: read in source]`
- **Burst limit.** Twelve sequence bits allow 4,096 identifiers in any one millisecond; a burst
  above that must wait for the next millisecond even if the average rate is far lower. The
  authors point out that "about four million a second" overstates the limit for this reason.
  `[verified: read in source]`
- **Duplicate machine numbers, seen in production.** When no machine number was configured the
  generator took the low 10 bits of the host's IPv4 address. Users, mostly deploying on
  Kubernetes, occasionally got two instances with the same number. The authors' example is two
  private addresses with the same last byte whose third bytes are 4 and 8: ten bits cover the last
  byte and only the low two bits of the third, which are equal for 4 and 8.
  `[verified: read in source]`
- **Their fix for machine numbers.** Take the low 10 bits of a network card's hardware address,
  or a random number from 0 to 1,023 if there is none. They say reports stopped, and concede this
  is not proof. `[verified: read in source]` A random 10-bit number still collides by chance
  between two instances about once in 1,024 pairings. `[derived]`
- **Their fix for the clock.** Read the system clock once at start-up, then advance the timestamp
  field only when the sequence overflows, so a clock step during running has no effect. The
  remaining risk they name is a large backward step across a restart.
  `[verified: read in source]`
- **What that costs (I3b).** They also moved the machine number ahead of the timestamp. The
  identifiers are then increasing per machine but not across machines, so they no longer sort by
  creation time overall. The authors argue the index still settles into at most 1,024 append
  points and stops splitting pages. `[verified: read in source]` So this design keeps index
  locality and gives up time ordering and the ability to read a creation time from the
  identifier. `[derived]`

---

## 4. Numbers

| Number | Source | Context |
|---|---|---|
| Read-only for almost five hours (7:21 to 12:11); ceiling 2,147,483,647; uptime 99.998% to 99.978% | I1 | Basecamp 3, November 2018, events table |
| Overflow at 10:06:20 UTC; alert within 4 minutes; stopgap live 11:40 UTC; clean-up done about 12:08 UTC; new alert threshold 50% | I2 | Buildkite, 22 July 2023 |
| 4,096 identifiers per millisecond per generator; machine numbers 0 to 1,023 | I3 | Seata's 12-bit sequence and 10-bit machine number |
| Index-only count: about 27 thousand buffers (ordered bigint) against about 9.55 million (random bigint and UUID) | T3 | PostgreSQL; **row count, version and hardware not stated in the slides read**. Proportion only |
| Index sizes 214, 281 and 384 MB; after rebuild 214, 214 and 301 MB | T3 | Same test, same limit |
| Talk length 49:16 | T1 | Stated on the InfoQ page |

No number in these notes was seen only through a search digest.

Derived: 301 over 214 is about 1.41, so on equal fill the UUID index is about 41% larger than the
bigint one, not twice, because each index entry also carries a row pointer and overhead besides
the key. 384 over 301 is about 1.28: random insertion added roughly 28% on top, close to the 27%
measured in W21. `[derived]`

---

## 5. Watch or read next

Nothing below was watched. Each recommendation rests on text read this session.

Beginner friendly:

1. **Basecamp's postmortem** (I1). A few minutes. Plain language, one cause, and an honest
   account of why it was missed. Read in full.
2. **Buildkite's incident report** (I2). A few minutes. Shows the less obvious version of the same
   failure and a resourceful stopgap. Read in full.

Deeper:

3. **Brad Peabody's IETF 107 slides** (T2). A short deck. The original case for a database-friendly
   UUID, by one of the standard's authors. Slides read; the session itself was not.
4. **Chris Ellis, "Fun With UUIDs", pgConf.de 2025** (T3). Slides. The three-table comparison
   separates the cost of randomness from the cost of width better than any written source found.
   Slides read; whether a recording exists was not checked.
5. **Seata's two posts** (I3, I3b). About fifteen minutes together. A worked example of changing a
   Snowflake design and paying for it in ordering. Read in full and in part respectively.

No video with a transcript on this topic was found. If the page wants a watch-next pick, the owner
would need to choose and watch one.

---

## 6. Open items for the fact checker

- I1: confirm the times, the ceiling and the two uptime figures.
- I2: confirm the times and that the foreign key, not the primary key, was the 4-byte column.
- I3: confirm the description of which address bits form the machine number; these notes avoid
  writing out the example addresses.
- T3: the buffer counts and index sizes are from slide text with no stated row count. If the page
  uses them, it must say so, or the fact checker should look for a recording or write-up that
  states the conditions.
- T1: only one passage of the transcript was read. If the page cites the talk, read the whole
  transcript first and confirm the conference year.
- T2: confirm the year of IETF 107 from the meeting's own page.

## Could not source

- A talk on identifier choice with a full official transcript.
- A first-party dated outage caused by a clock stepping backwards under a time-based identifier
  generator, or by duplicate machine numbers. I3 describes both as experienced problems but
  gives no dates or impact.
- The Let's Encrypt and GitHub overflow reports (refused and not found).
- Twitter's and Instagram's own accounts of their schemes beyond the Snowflake README (W12).
