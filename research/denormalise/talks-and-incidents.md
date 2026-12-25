# Research notes: "Should you copy data to make reads fast?" (talks, videos and incidents)

Researcher pass over conference talks and first-party accounts for step 22 of the path (slug
`denormalise`). Written sources are in `written-sources.md` and are cross-referenced here as
W-rows. Date of access for every URL: 2026-12-25.

**The honest limit.** No video or audio was watched or listened to. For two talks the speaker's
own edited transcript was read in part; for two more only the event page was read. No talk below
is recorded as watched.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text was read directly, not through a summarising
tool. Three web searches were used only to find candidates; nothing is cited from a search
digest. Pictures and slide images inside the transcripts were not seen, so the two race-condition
diagrams in T2 are known only through the speaker's prose about them.

**Robots files** were read first for every host. `martin.kleppmann.com`: a preamble explaining
content signals, with no value set and no rule for anyone, which under the project's rule is not
a refusal. `www.infoq.com`, `www.usenix.org`, `docs.gitlab.com` and `gitlab.com`: no rule against
AI clients or the paths used. `raw.githubusercontent.com`: no robots file (not-found). One host
could not be reached at all (see the discarded table). No host used here refused.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`. Quotations are **for the
fact checker, not for the page**. Each is under 25 words.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Turning the database inside-out with Apache Samza" | Martin Kleppmann | Strange Loop 2014; written version published 4 March 2015 | https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html | not stated on the page | `partial read` of the speaker's own edited and expanded transcript | Raw page text. Read: the introduction, the sections on secondary indexes, caching and materialised views, the comparison of the four, "unbundling" the database with a log, the list of differences between a read-through cache and a log-fed materialised view, and the start of "Reason 1: Better data". Not read: the replication section, and everything after the start of the three reasons (most of the last third). The video was not watched. |
| T2 | "Using logs to build a solid data infrastructure (or: why dual writes are a bad idea)" | Martin Kleppmann | Craft Conference 2015; written version published 27 May 2015 | https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html | not stated on the page | `partial read` of the speaker's own edited transcript | Raw page text. Read: the introduction, "Same data in different form", the whole dual-writes section (both failure cases and the paragraph on transactions), the start of the log proposal, and the closing section "Stop doing dual writes" with "embrace the log". Not read: the four middle sections on logs inside storage engines, replication, consensus and Kafka. The video and slides were not opened. |
| T3 | "Timelines at Scale" | Raffi Krikorian (Twitter) | QCon San Francisco 2012; posted on InfoQ 3 April 2013 | https://www.infoq.com/presentations/Twitter-Timeline-Scalability/ | 38:00 (stated on the InfoQ page) | `abstract only` | Raw text of the InfoQ page: the one-sentence summary, the speaker's biography, the date and the length. The page text showed no transcript. Slides are offered for download and were not fetched. |
| T4 | Conference presentation of the Noria paper | Jon Gjengset | OSDI '18, October 2018 | https://www.usenix.org/conference/osdi18/presentation/gjengset | not stated | `abstract only` | The USENIX presentation page: authors, abstract, and the note that slides and recordings are posted. Neither was opened. The paper itself is W9 (`partial read`). |

### First-party accounts of the problem in practice

| ID | Title | Organisation | Date | URL | Access level | How it was read |
|----|-------|--------------|------|-----|--------------|-----------------|
| I1 | Architecture decision record 23, "Cassandra Mailbox Counters inconsistencies" | Apache James project (a mail server) | dated 2020-03-07; status "Accepted (lazy consensus) & implemented" | The record in the project's own public repository, master branch: `src/adr/0023-cassandra-mailbox-counters-inconsistencies.md` under github.com/apache/james-project (read through the raw file address) | `full text read` | The whole record, about 360 words. The linked pull requests, issue and mailing-list thread were not opened. The master branch may differ from the copy shipped with any one release. |
| I2 | "Database case study: Namespaces storage statistics" | GitLab (developer documentation) | undated page; the work it describes predates GitLab dropping MySQL | https://docs.gitlab.com/development/database/namespaces_storage_statistics/ | `full text read` | The whole page: introduction, proposal, problem, attempts A to E, conclusion. The linked issues and merge requests, where the measurements are said to be posted, were not opened. |
| I3 | "2020-06-11: Stale caches for issue and MR counts" | GitLab.com production incident tracker | 11 June 2020 | https://gitlab.com/gitlab-com/gl-infra/production/-/issues/2263 | `partial read`, **not used** | The page text showed a two-sentence summary and an incident-review template with no answers filled in. It concerns counts cached outside the database, which is another step's subject. Logged as a lead only. |
| I4 | Lobsters, as described in the Noria paper | Described by the paper's authors, not by the site's operators | 2018 | W9 in the written notes | `partial read` (of the paper) | Not a first-party account: third-party researchers describing an open-source site's schema and replaying its workload. Listed because it is the only measured before-and-after found. |

### Discarded or failed candidates

| Candidate | Why it is not used |
|-----------|--------------------|
| Instagram Engineering, "Instagration Pt. 2" (recalled as describing a denormalised like counter) | `could not access`: the host did not answer (connection timed out), for the robots file and the article alike. Not retried. What I recall of its numbers is `model memory` and supports nothing. |
| Pat Helland, "Immutability Changes Everything" and his conference keynote recalled as arguing against normalising immutable data | The ACM Queue article answered 403 (X2 in the written notes). No transcript of the keynote was located. `model memory`; supports nothing. The only trace used is Atwood's one-line paraphrase of Helland in W19, attributed to Atwood. |
| Rick Houlihan's re:Invent talks on DynamoDB design patterns | Not searched for or opened this session. No official transcript known. `model memory`; a lead only. |
| Talks on incremental view maintenance listed on the PostgreSQL wiki page (W21) | The list was not read; none opened. |
| Search hits from individual blogs, question-and-answer sites and vendor marketing pages on materialised view refresh and counter drift | Not first-party accounts of a named organisation's incident. Not opened. |
| An Apache James decision record on access-control-list inconsistencies (number 21, linked from I1) | Not opened. Same mechanism as I1 by the record's own description. |

---

## 2. What each accessed source teaches

### T1. Kleppmann, Strange Loop 2014 (speaker's transcript, partial)

1. **Indexes, caches and materialised views are the same kind of thing: derived data.** Each is a
   second structure computed from primary data by some transformation, to make reads faster. An
   index adds no new information; drop it and nothing is lost. `[verified: read in source]`
2. **What separates them is who keeps them up to date.** A database updates a secondary index
   itself, often inside the writing transaction, and can even build one while writes continue. An
   application-managed cache leaves invalidation, races and cold starts to application code. The
   talk's summary slide scores replication and indexing as working well, application caching as a
   mess, and materialised views as "so-so". `[verified: read in source]`
3. **A materialised view is a precomputed query result that the database is responsible for.**
   The query is run ahead of time and the result written to disk; reading it is like reading a
   table. Some databases maintain it continuously and some need a periodic refresh. `[verified:
   read in source]`
4. **Its cost in a traditional database.** Maintaining the view puts extra load on the same
   database, which is the load a cache was meant to remove. `[verified: read in source]`
   **Quote for checking:** "Maintaining the materialized view puts additional load on the
   database".
5. **The proposal: writes go to an ordered log; read-shaped views are built by consuming it.**
   A view built this way can be rebuilt from the log at any time, and a new view over old data is
   made by starting a new consumer from the beginning. `[verified: read in source]`
6. **Precomputed is different from filled on demand.** A cache is filled on a miss, so the first
   read is slow and an empty cache is dangerous; a materialised view is complete before anyone
   asks, so there is no miss. `[verified: read in source]`
7. **A one-sentence framing of the whole decision.** A normalised database with no redundancy is
   optimised for writing and a denormalised one for reading; the old debate assumes data is
   written and read in the same schema. `[verified: read in source]`
   **Quote for checking:** "A normalized database (with no redundancy) is optimized for writing,
   whereas a denormalized database is optimized for reading."
8. **Where it does not fit.** For exploratory, ad hoc analysis, keep raw events and scan them;
   materialised views suit request paths where the queries are known in advance. `[verified:
   read in source]`

Boundary: the talk spends much time on caches and on stream processors. The page should take
only the derived-data framing and the question of who maintains the copy.

### T2. Kleppmann, Craft Conference 2015 (speaker's transcript, partial)

9. **Denormalisation is one more form of duplicated data.** If a value is too expensive to
   recompute on each read you store it, and then must keep it current; counts, sums and averages
   kept alongside the records are the same thing. Duplication is not bad in itself; keeping the
   copies in step is the hard part. `[verified: read in source]`
10. **"Dual writes": the application updates each copy itself.** Popular because it is easy and
    seems to work at first. Two faults. `[verified: read in source]`
11. **Fault one, a race.** Two clients each write the same key to two stores. The first store
    applies them in one order and the second in the other. Every write succeeded, no error was
    raised, and the stores now disagree until something overwrites the key again. `[verified:
    read in source]`
12. **Fault two, a partial failure.** The example is an inbox with a stored unread count: the
    message is inserted, then the increment of the counter fails. The count is now wrong and
    stays wrong unless counters are periodically recomputed from the messages or the insert is
    undone. `[verified: read in source]`
13. **A transaction fixes fault two only when both writes are in one database that supports it.**
    Keep the messages in one database and the counter in another store and the two writes can no
    longer be tied together. `[verified: read in source]`
14. **This is permanent, not eventual.** The mismatch does not heal by itself; someone must look
    for mismatches and repair them, while the data keeps changing. `[verified: read in source]`
    **Quote for checking:** "What I'm talking about here is permanent inconsistency".
15. **The remedy proposed.** Write once, to an ordered log; each store consumes the log in the
    same order (no race) and remembers its position (after a failure it resumes, losing no
    update). `[verified: read in source]`

### T3. Krikorian, "Timelines at Scale" (abstract only)

16. The InfoQ summary says the talk explains the architecture Twitter used to handle thousands of
    events per second: tweets, social-graph changes and direct messages. `[verified: read in
    source]` That is all the page text gave. The well-known account of precomputing each user's
    home timeline at write time, and every figure usually quoted from this talk, is
    `[unverified: memory]` and supports no claim. Counting and fan-out at scale also belong to
    later steps.

### T4. Gjengset at OSDI '18 (abstract only)

17. Confirms the talk exists and that the paper (W9) is what it presents. Nothing rests on the
    talk.

---

## 3. Real cases

No outage report was found in which a named organisation wrote up an incident caused by a
denormalised copy. What was found are two first-party engineering records of the problem and one
measured third-party account.

### I1. Apache James: stored mailbox counts that drift from the messages

- **What the system does.** With Cassandra as its store, James keeps a table of counters per
  mailbox (message count and unseen count) beside the tables that hold the messages. One of the
  message tables is named as the source of truth. `[verified: read in source]`
- **What goes wrong.** The record states the general rule first: a projection "can go out of
  sync". A failure partway through the writes that maintain the counters leaves the counts
  disagreeing with the messages, and mail clients then show a wrong total or a wrong unseen
  count. `[verified: read in source]`
  **Quote for checking:** "As with any projection, it can go out of sync".
- **The mechanism** is T2's partial failure: several writes, no transaction across them.
  `[derived]` Cassandra offers no referential integrity between tables (W13). `[verified: read in
  source]`
- **The fix chosen.** An administrator-run task that lists mailboxes, lists their messages,
  checks them against the source of truth, recomputes the counts and resets a counter where it
  differs. `[verified: read in source]`
- **The fix's own limits, as recorded.** The task races with live traffic: increments and
  decrements that arrive while one mailbox is being recomputed are ignored, so the result can be
  wrong again at once; because the source of truth is untouched, running the task again
  eventually gives the right answer. The record also notes the counters cannot be reset
  atomically. `[verified: read in source]`
- **No numbers** are given: not how often counts drifted, nor how many mailboxes.

### I2. GitLab: a per-group storage total, and five ways considered to maintain it

- **What was wanted.** A stored total of storage used by each top-level group, summed from
  per-project statistics. `[verified: read in source]`
- **Why computing it on read was rejected.** The existing query took up to 1.2 seconds for groups
  with more than 15,000 projects and timed out under the team's analysis tool. `[verified: read
  in source]`
- **Why updating it in the writing transaction was rejected.** The existing per-project update,
  done in a callback each time a project is saved, was already among the database transactions
  taking the most total time in production; adding another query would lengthen it. `[verified:
  read in source]`
- **Options weighed.** (A) a PostgreSQL materialised view refreshed by command: one query, but
  the syntax differed from MySQL, then still supported, and the web framework had no native
  support. (B) the same aggregate as a single update statement: same drawbacks. (C) keep the
  totals in an in-memory store: fastest to build, rejected because the totals could not be
  afforded to be lost. (D) add a root identifier to every group row to make the sum cheap:
  rejected because filling the new column was estimated at about 153 hours of background
  migration. `[verified: read in source]`
- **What was built (E).** A small table records which top-level groups have pending changes. A
  background job recomputes a group's total in one query, in its own transaction; a lease of 1.5
  hours per group stops recomputation running more often; a nightly job sweeps up any rows left
  behind. `[verified: read in source]`
- **The cost accepted, in the page's words.** Totals can be up to 1.5 hours behind. The page says
  this was acceptable because storage limits were not yet enforced from the figure. `[verified:
  read in source]`
- **Why it matters for the page.** It is a worked decision that names the three levers together:
  read-time cost (1.2 s), write-time cost (a transaction already too long), and tolerated
  staleness (1.5 h), and shows the tolerance depended on what the number was used for.
  `[derived]`
- **Not verified.** The page says performance was measured in staging and production and posted
  in a linked issue; that issue was not opened, so no after-figure is known.

### I4. Lobsters, measured by the Noria authors (third-party)

- The site keeps each story's vote count and hotness as columns and updates them in application
  code inside a transaction (W9). Replaying its production page mix against MariaDB, the authors
  report about 1,000 pages per second with those hand-maintained columns and 20 pages per second
  without them (W9, 8.1; conditions in the written notes, N2). `[verified: read in source]`
- The same paper names the cost: the application must update the derived values on every vote,
  and a missed update is a bug class that disappears when the database maintains the value (W9).
  `[verified: read in source]`
- Caution: the measurement was made by authors of a competing system, on a RAM disk with
  durability relaxed, at the size of a small site.

---

## 4. Numbers

| # | Number | Context | Source | Read how |
|---|--------|---------|--------|----------|
| 1 | Up to 1.2 seconds to aggregate storage statistics for a group with over 15,000 projects | GitLab.com, PostgreSQL, before the change; date not on the page | I2 | raw page text |
| 2 | About 153 hours estimated for a background migration to fill one new column on the groups table | GitLab.com; an estimate, cited to a merge request not opened | I2 | raw page text |
| 3 | Stored totals up to 1.5 hours stale by design; a nightly sweep for stragglers | GitLab's chosen design | I2 | raw page text |
| 4 | 1,000 pages per second with hand-maintained counts against 20 without | Lobsters workload on MariaDB; full conditions at N2 in the written notes | W9 | raw PDF text |
| 5 | 38:00 | Length of T3 as stated on the InfoQ page | T3 | raw page text |

No number in this file was read only through a tool's digest. Nothing is taken from the three
search digests.

---

## 5. Watch or read next

None of these was watched. Recommendations rest on the written versions read.

Beginner friendly:

1. Kleppmann, "Using logs to build a solid data infrastructure" (T2). Read the written
   transcript; the dual-writes section alone is a ten-minute read. It shows with two small
   examples how a stored count goes wrong without any error. Video length not stated on the page.
2. GitLab, "Database case study: Namespaces storage statistics" (I2). A short page. A real team
   weighing five ways to maintain one derived total, with the numbers that decided it.

Senior:

3. Kleppmann, "Turning the database inside-out" (T1). A long read. The argument that indexes,
   caches and materialised views are one idea, and that the open question is who maintains them.
   Video length not stated on the page.
4. Gjengset and others, the Noria paper (W9), with the OSDI talk (T4) as the companion. The talk
   was confirmed only by its event page and was not watched; the recommendation is for the paper.
5. Krikorian, "Timelines at Scale" (T3), 38 minutes as InfoQ states. Listed on the strength of
   InfoQ's own summary only; its content could not be read, and the ledger must say so if it is
   offered as a watch option.

---

## 6. Open items for the fact checker

- T1 and T2 are partial reads. Re-open the named sections; the unread parts may qualify what is
  quoted (T1's later reasons, T2's middle sections).
- I1: confirm the record's date and status line, and that the phrase about concurrent increments
  being ignored is read correctly. The record is from the project's master branch.
- I2: the 1.2 seconds, 15,000 projects, 153 hours and 1.5 hours are all on the page. The linked
  issues, which may give measured results after the change, were not opened.
- I4: the 20 against 1,000 pages per second rests on prose in W9 section 8.1; the figure beside
  it was not seen.
- T3: nothing may be said about Twitter's timeline design or its numbers on the strength of this
  research.
- The page must not describe any of these as an outage. None is an incident report in the usual
  sense.

## Could not source

- A first-party incident report of an outage or user-visible fault caused by a denormalised copy
  drifting, with a timeline. I1 is a design record and I2 a design case study.
- A first-party account of a materialised view refresh causing blocking or an outage in
  production.
- Twitter's timeline precomputation and its figures (T3 was `abstract only`).
- Instagram's stored like counts (host unreachable).
- Helland's argument on normalisation and immutable data (refused, and no transcript).
- Any measured rate of drift: how often stored counts were found wrong in a real system.
