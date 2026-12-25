# Research notes: "How do you change a schema without downtime?" (talks and incidents)

Researcher pass over conference talks, a podcast and first-party incident reports for step 26 of
the path (slug `schema-changes`). Written sources are in the companion file
`written-sources.md`; its IDs (W-rows, X-rows) are used here for cross-reference. Date of access
for every URL: 2026-12-25.

**The honest limit.** Nothing here was watched or listened to. A talk is at best `transcript
read`. Where only slides or an abstract were read, the row says so.

**How sources were read.** Each page was downloaded with one plain request from a command-line
client under its default client name and its text read directly (HTML through `w3m`), not
through a summarising tool. Web searches were used only to find candidates; two of the search
digests named incidents, and each was then read on the organisation's own page before anything
was noted. Charts and pictures did not survive text extraction and nothing in them is cited.

**Robots files.** The robots file of every host was read before fetching from it.

- No rule against AI clients or the paths used: `github.blog`, `gocardless.com`,
  `useautumn.com` (one unrelated folder disallowed for everyone), `postgres.fm`,
  `speakerdeck.com` (search and sign-in paths disallowed for everyone; the deck page is not
  among them).
- Content signal says yes to training and input: `www.pulumi.com`, `xata.io`.
- No robots file (the address answers not-found): `www.deconstructconf.com`,
  `archive.fosdem.org`.
- **Refused, not fetched:** Medium-hosted engineering blogs (named AI clients disallowed for
  the whole site); `buildkite.com` (content signal says no to AI training). No talk or incident
  below depends on them.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written file.
Lines beginning **Quote for checking** are short extracts (under 25 words) for the fact checker,
not for the page.

Gate contribution: T1 and T2 at `transcript read`; I1 to I4 at `full text read`.

---

## 1. Source access log

| ID | Title | Speaker / author | Event or publisher | Year | URL | Length | Tier | Access | How it was read |
|---|---|---|---|---|---|---|---|---|---|
| T1 | "How to scale relational database migrations" | Jumana Bahrainwala | Deconstruct (Seattle) | 2018 | https://www.deconstructconf.com/2018/jumana-bahrainwala-how-to-scale-relational-database-migrations | Not stated on the page | 2 | `transcript read` | The conference's own transcript, whole, as raw text. The slides were not seen, so the lock-wait example was followed from the words alone |
| T2 | "Zero-downtime migrations" (podcast episode) | Nikolay Samokhvalov and Michael Christofides | Postgres FM | 2 June 2023 | https://postgres.fm/episodes/zero-downtime-migrations (transcript at `/transcript` under the same address) | 28 minutes (stated on the page) | 2 | `transcript read` | The show's own transcript, whole, as raw text. It is machine-made and garbles many product names; anything unclear was left out |
| T3 | "GitHub's online schema migrations for MySQL" (slides) | Tom Krouper and Shlomi Noach | Deck posted 5 October 2016; the event is not named on the page | 2016 | https://speakerdeck.com/shlominoach/githubs-online-schema-migrations-for-mysql | 41 slides | 1 | `slides read` | The text of slides 1 to 34, from the deck page's own text version. Slides that are only pictures came through as stray words. The lag chart on slide 25 was not seen |
| T4 | "Introducing gh-ost: GitHub's triggerless, painless schema migrations for MySQL" | Shlomi Noach and Daniël van Eeden | FOSDEM 2017, MySQL and Friends devroom | 2017 | https://archive.fosdem.org/2017/schedule/event/ghost/ | 20-minute slot (12:35 to 12:55 on the schedule page) | 1 | `abstract only` | Schedule page with abstract. A video file is linked; not watched |
| T5 | Talk on expand and contract with pgroll at PostgreSQL Conference Europe | Andrew Farries | PGConf EU | 2024 | Recap at https://xata.io/blog/pgroll-expand-contract (W27) | Not stated | 2 | `secondary summary` | Only the speaker's own short written recap was read (in full). The talk page and video were not opened. The title of the talk is not given in the recap |
| I1 | "Zero-downtime Postgres migrations - the hard parts" | Chris Sinjakli, GoCardless | GoCardless blog | Page shows "last edited June 2024"; the original date is not on the page (I recall 2015, `[unverified: memory]`; its footnotes discuss PostgreSQL 9.4) | https://gocardless.com/blog/zero-downtime-postgres-migrations-the-hard-parts/ | about 5 minutes' reading | 1 | `full text read` | Whole article with footnotes, raw text |
| I2 | "Details of the Pulumi Outage on October 6, 2023" | Casey Huang, Pulumi | Pulumi blog | 18 October 2023 | https://www.pulumi.com/blog/post-mortem-2023-10-06/ | "4 min read" (stated) | 1 | `full text read` | Whole post, raw text. Its graph of database sessions was not seen |
| I3 | "GitHub Availability Report: November 2021" | Scott Sanders, GitHub | GitHub blog | 1 December 2021 | https://github.blog/news-insights/company-news/github-availability-report-november-2021/ | "2 minutes" (stated) | 1 | `full text read` | Whole report, raw text |
| I4 | "Post mortem: database outage" | Ayush, Autumn (a billing start-up) | Autumn blog | 15 March 2026 | https://useautumn.com/blog/post-mortem-database-outage-caused-by-collation-migration-locking-conflict | "2 min read" (stated) | 1 | `full text read` | Whole post, raw text. Short, written the same day, from a small company; first-party but thin |

Discarded candidates (found by search, not used):

- A Red Hat DevNation talk on zero-downtime schema updates and a talk by Michiel Rook given at
  several conferences: titles and pages exist in search results, but neither page was opened,
  so neither is recommended or cited.
- Third-party retellings of the GitHub incident (a newsletter and a video): not first-party.
  I3 was read instead.
- Several community blog posts that narrate an "ALTER TABLE took down production" story
  without naming an organisation: not verifiable, not used.
- A podcast link to the Braintree guide: see X1 in the written file (`could not access`).

---

## 2. What each accessed source teaches

### T1. Bahrainwala, Deconstruct 2018 (PostgreSQL, a fast-growing company)

- The talk opens with the symptom a newcomer meets: a rename runs as a migration, and a plain
  read of the same table hangs until the migration's transaction commits. Reads and writes get
  along with each other; it is schema statements that conflict with both.
  `[verified: read in source]`
- Her first rule is to split every migration into three kinds of change, each in its own
  transaction: the schema change (should be quick, so keep it alone), the index change (may
  take long; PostgreSQL can build concurrently), and the data change (long by nature). Tying a
  backfill to a schema statement makes the strong lock last as long as the backfill.
  `[verified: read in source]`
- For a type change she gives the same sequence as the written sources: add a new column of the
  new type, write to both, backfill, and later stop writing the old. Her words for it: painful
  and long, but it does not lock the table. `[verified: read in source]`
- Compatibility as the rollback plan. Migrations do fail part-way and get aborted; code that
  reads and writes both columns for a while is what makes aborting safe. Do not drop the old
  column until well after you are sure. `[verified: read in source]`
- A dedicated database user for migrations with a lock timeout of five seconds, so a migration
  that cannot proceed aborts and the reads that queued behind it are released. She describes
  the queue in plain terms: the `ALTER` waits for the reads in front of it, and every read
  that arrives after it waits for the `ALTER`. `[verified: read in source]` Note: she describes
  the timeout loosely, as if the whole transaction must finish in five seconds; the
  documentation (W4) says it limits the wait for a lock.
- Load-test the migration itself, under traffic, not only the application. Her example is a
  three-way wait found that way: a web request holds a transaction open while it waits for a
  background worker; a migration queues for the table behind that transaction; the worker's
  own read queues behind the migration; so the request never finishes. No deadlock is
  detected, because the request is waiting on the worker in application code, not on a lock.
  They had hit this in production before the load test explained it.
  `[verified: read in source]`
- Open problems she names without a solution: foreign keys lock both tables; a foreign key
  added without validation can fail when validated; maintenance work can lock tables. Moving
  reads to replicas leaves the primary more room to run migrations.
  `[verified: read in source]` Her statement that a foreign key takes the strongest lock on
  both tables matches I1 and differs from the current manual (see the written file, section 4).
- Dated advice: adding a column, then its default, then backfilling, as three steps. Since
  PostgreSQL 11 a constant default no longer rewrites the table (W1, W5).

### T2. Postgres FM, "Zero-downtime migrations" (PostgreSQL)

- Samokhvalov sorts the trouble into three classes: a statement that rewrites the whole table
  under the strongest lock; a statement that only scans the table but still holds that lock for
  the scan; and a statement that needs the lock for a millisecond and cannot get it. He calls
  the third the nasty one, because it goes unnoticed until traffic reaches some thousands of
  transactions a second, and because the waiting statement blocks even reads behind it.
  `[verified: read in source]`
- What blocks the lock attempt: a transaction that read the table and was left open, a long
  read, or the automatic vacuum process in the mode where it does not give way.
  `[verified: read in source]`
- The remedy is a low lock timeout with retries, and accepting that a deployment may fail. He
  prefers the lock timeout to the statement timeout because it applies only to acquiring the
  lock. Suggested scale: half a second, or perhaps a hundred milliseconds, depending on the
  application, with pauses that grow and are randomised between tries, but not retrying for
  hours. `[verified: read in source]`
- Two-step constraints: create a check as not valid (it already applies to new and updated
  rows), then validate it in a second transaction without the long strong lock. Later versions
  let a validated check stand in for the scan when the column is made not-null.
  `[verified: read in source]`; this agrees with W1.
- Converting a four-byte integer key to eight bytes is given as the standard hard case: a
  single `ALTER` rewrites the table; the two workable routes are a new column with a backfill,
  or a new table kept in step by triggers and swapped in.
  `[verified: read in source]`
- He says "zero downtime" is the wrong phrase for a blocked table: it is a partial outage,
  affecting only the work that touches that table. `[verified: read in source]`
- Both hosts name GitLab's migration helpers and guide (W14, W15) as the best public body of
  practice for PostgreSQL, and the GoCardless post (I1) as the account of the foreign-key
  case. `[verified: read in source]`
- Renames are flagged at the end as an application problem, not a lock problem, because many
  application servers are running. `[verified: read in source]`

### T3. Krouper and Noach, slides (GitHub, MySQL, 2016)

- Slide 7 lists what trigger-based migration had cost GitHub: some migrations stalled writes,
  some caused steady replica lag, some tables could only be migrated off-peak or at weekends,
  some not at all, and in 2016 there were outages from migrations on the busiest tables.
  `[verified: read in source]`
- Slides 11 to 15 give the design in words: the tool connects as a replica and reads row
  changes from the replication log, applies them to the shadow table, and separately copies
  existing rows chunk by chunk; all its writes go through one connection in sequence.
  `[verified: read in source]`
- Slide 21: the final swap takes a brief lock on the table, and connections can pile up during
  it; people plan to be present for it, which is why the tool can hold the cut-over until
  told. `[verified: read in source]`
- Slide 24: replica lag is watched at sub-second resolution, and the busiest tables were
  migrated at peak with lag kept under 300 milliseconds. `[verified: read in source]` The
  chart on slide 25 was not seen.
- Slide 4 lists the limits: no foreign keys, no triggers on the table, row-based logging
  needed. Agrees with W18.

### T4 and T5

- T4 (abstract only): confirms the talk exists and describes the tool as triggerless,
  controllable and light on the primary. Supports no claim beyond W17.
- T5 (speaker's recap only): the argument that schema changes are hard because the schema keeps
  changing, applications depend on it directly, and mistakes are costly; and that expand and
  contract lets old and new application versions run together. Findings are logged under W27.

---

## 3. Real incidents

### I1. GoCardless: about 15 seconds of API downtime from a foreign key (PostgreSQL)

- **What happened.** During a planned migration the API stopped answering for about 15
  seconds, then recovered when the migration went through. `[verified: read in source]`
- **The change.** Two new, empty tables that no production code used had been renamed, and
  their foreign key constraints were dropped and re-created to fix the names. The team expected
  no risk because the tables were empty. `[verified: read in source]`
- **The mechanism.** Adding a foreign key needs a lock on the referenced table as well, and
  the referenced tables were among the busiest in the system. A long-running read on a parent
  table held a lock; the `ALTER` queued behind it for a conflicting lock; every later query on
  the parent table queued behind the `ALTER`. The statement itself was fast: re-run against
  that day's backup it took a few hundred milliseconds. The damage was done by the wait.
  `[verified: read in source]`
  **Quote for checking:** "Any locks that conflict with the queued lock will queue up behind
  it."
- **The fix.** Remove long-running queries and transactions from the application and send
  analytics to a replica; log slow statements and lock waits to find them; set a lock timeout
  in migration scripts to a pause the application can bear; split schema changes into smaller
  pieces; keep the database version current. A footnote warns that a developer who leaves a
  transaction open in a console can cause the same outage. `[verified: read in source]`
- **Caveat.** The article says the lock was the strongest table lock on both tables, including
  for a constraint added as not valid. The current manual gives a weaker lock for this
  statement (written file, section 4, item 1). The queueing mechanism is unaffected; what
  changes is whether plain reads or only writes pile up.

### I2. Pulumi: 24 minutes, three quarters of requests failed (MySQL-style online DDL)

- **What happened.** On 6 October 2023, at about 17:15 UTC, a migration that modified foreign
  keys on a table reached production. For 24 minutes the service failed 74.7% of requests.
  `[verified: read in source]`
- **The mechanism.** Adding a foreign key can be done in place only under conditions (the
  post's phrase is "with an asterisk"), and the migration did not meet them, so the database
  copied the table and held a lock for a long time. Writes to that table blocked, and the
  blocked writes used up every connection in the pool, which starved the rest of the database
  and the API. `[verified: read in source]`
- **Why review missed it.** The migration had passed several non-production environments and
  peer review and was rated low risk, because the table carried under 0.2% of the traffic of
  the busiest table. The lesson they draw: at their scale a block on even a low-traffic table
  can exhaust the shared connection pool. `[verified: read in source]`
- **Response.** Alarms within three minutes, an incident call within five. The overloaded
  database also slowed the operators' own tools, and the migration finished on its own before
  mitigation was applied; recovery was immediate. `[verified: read in source]`
- **The fix.** Require, by a lint rule, that every migration states a safe algorithm and lock
  level explicitly; make pre-production closer to production load; tooling to spin up test
  databases for migrations; and separate failure domains so that connections are reserved for
  core work. They note that for busy tables they had previously used new tables, duplicated
  writes and a cut-over. `[verified: read in source]`
- **Note.** The post does not name the database product. The vocabulary (in place, algorithm
  and lock clauses) is MySQL's (W6, W7). Say "a MySQL-compatible database" only if the fact
  checker confirms it elsewhere; otherwise describe the mechanism without naming the product.

### I3. GitHub: 2 hours 50 minutes, replicas crashed at the final rename (MySQL)

- **What happened.** On 27 November 2021 from 20:40 UTC, for 2 hours 50 minutes, core services
  were degraded. `[verified: read in source]`
- **The mechanism.** A schema migration on a large table reached its last step, the rename
  that puts the new table in place. During it, a large share of the read replicas hit a
  semaphore deadlock inside the database and went into crash recovery. Load shifted to the
  healthy replicas, which were then too few; replicas that came back crashed again under load.
  The report calls it a novel failure mode. `[verified: read in source]`
- **Response.** Internal replicas were promoted into the production path, which was not
  enough. The team then removed production traffic from the broken replicas until they had
  processed the rename, choosing data integrity over availability. Writes stayed healthy
  throughout and no data was corrupted. `[verified: read in source]`
- **The fix.** Schema migrations were paused while the cause was investigated; more
  over-provisioning per cluster; and continued splitting of the cluster so that a migration can
  first be run on one part. `[verified: read in source]`
- **Why it matters here.** It is the cut-over step of a mature, widely used online migration
  process failing, at a company that says migrations are routine and "often take weeks to
  complete". The copy can be perfectly throttled and the final swap still carries risk, and
  the risk landed on the replicas, not the primary. The report does not give the root cause
  beyond the deadlock. `[verified: read in source]` for the facts; the framing is `[derived]`.

### I4. Autumn: a change that could not be undone under load (PostgreSQL)

- **What happened.** On 15 March 2026, from about 15:00 to 16:15 UTC, roughly 10% of API
  requests failed. `[verified: read in source]`
- **The change.** To make an index usable, the team changed the collation of a key column,
  table by table, on four related tables. The first table went well (they report processor use
  down 30% and a query that had taken about 150 ms becoming much faster). After the second,
  the main query stopped using its indexes because the tables now disagreed, the database's
  processor use spiked, and queries began failing. `[verified: read in source]`
- **Why rollback failed.** Reverting meant another `ALTER TABLE`, which needs an exclusive
  lock, and there were always active queries holding locks; attempts ended in repeated
  deadlocks. A code-level workaround did not take effect quickly enough under load.
  `[verified: read in source]`
- **Resolution.** With help from their database provider, they shut down all application
  connections, reverted the change, refreshed the planner's statistics and restarted, about 48
  minutes after the start. `[verified: read in source]`
- **The fix.** All future column changes to use add a new column, write both, backfill in small
  batches, build indexes concurrently, then cut over; plus a status page and a fail-open mode
  in their client libraries. `[verified: read in source]`
- **Why it matters here.** Two lessons the other incidents do not show: a schema change spread
  over several tables passes through intermediate states that may be worse than either end; and
  "we can always alter it back" is false when the table is overloaded. `[derived]`
- **Caveat.** A short same-day post from a small company. It gives no table sizes or request
  rates.

### Mentioned by a source, without an account

- GitLab's documentation says its throttling of batched data migrations exists because there
  have been incidents caused by their load on an underperforming database (W16). No incident
  is described there. `[verified: read in source]`
- T3 slide 7 says GitHub had outages in 2016 from trigger-based migrations on its busiest
  tables. No detail. `[verified: read in source]`
- T1 says the three-way wait locked up the speaker's production application "for a bit". No
  duration. `[verified: read in source]`

---

## 4. Numbers

| Number | Context | Source | Read how |
|---|---|---|---|
| About 15 seconds of API timeouts; the same migration took a few hundred milliseconds on a backup | GoCardless, PostgreSQL around version 9.4, empty new tables referencing busy ones | I1 | Source text |
| 24 minutes; 74.7% of requests failed; affected table had under 0.2% of the busiest table's traffic; alarms in 3 minutes, incident call in 5 | Pulumi, 6 October 2023 | I2 | Source text |
| 2 hours 50 minutes of degraded service; migrations "often take weeks" | GitHub, 27 November 2021, MySQL with read replicas | I3 | Source text |
| About 10% of API requests failed over about 75 minutes; revert completed about 48 minutes in | Autumn, 15 March 2026, PostgreSQL | I4 | Source text. The 75 and 48 are my subtraction from the timeline `[derived]` |
| Lock timeout of 5 seconds for the migration user | One company's practice, PostgreSQL, 2018 | T1 | Official transcript |
| Lock timeout of about half a second, or about 100 ms | Podcast host's suggestion for web workloads, 2023 | T2 | Machine-made official transcript; wording loose |
| Replica lag kept under 300 ms while migrating the busiest tables at peak; lag of 5, 10, 20 seconds described as increasingly unwelcome | GitHub with gh-ost, 2016 | T3 slide 24 | Slide text |
| The third class of problem shows up at "some thousands" of transactions per second | Podcast host's experience, not a measurement | T2 | Transcript |

No number in this file was taken from a search digest or a tool's summary.

---

## 5. Watch or read next

None of these was watched or listened to. Recommendations rest on the text read.

Beginner friendly:

1. **GoCardless, "Zero-downtime Postgres migrations - the hard parts"** (I1). About 5 minutes
   to read. The whole lock-queue problem in one small, honest story.
2. **Jumana Bahrainwala, "How to scale relational database migrations"** (T1), Deconstruct
   2018. Length not stated; the transcript is short. Recommended on the strength of the
   transcript: plain language, locks explained from nothing, and a memorable three-way wait.
   Two details are dated (see section 2).
3. **Pulumi, "Details of the Pulumi Outage on October 6, 2023"** (I2). "4 min read". Shows how
   a reviewed, tested, low-risk migration still took the service down.

Senior:

4. **Postgres FM, "Zero-downtime migrations"** (T2). 28 minutes of audio. Dense and
   conversational; assumes PostgreSQL experience. Read the show notes for its link list.
5. **GitHub Availability Report, November 2021** (I3). "2 minutes". Short, and the best
   reminder that the final swap of an online migration is still a risk.

---

## 6. Open items for the fact checker

1. The original publication date of I1, and which PostgreSQL version GoCardless ran. The page
   shows only a last-edited date.
2. The lock level for adding a foreign key in current PostgreSQL (W1 says `SHARE ROW
   EXCLUSIVE`) against I1 and T1 (`ACCESS EXCLUSIVE`). The page must not present the older
   claim as current behaviour.
3. Which database Pulumi runs (I2 does not say).
4. The event at which the T3 deck was presented (the deck page gives a date, not an event).
5. T2's transcript is machine-made. Re-read the passages on timeouts (around 9 to 11 minutes
   in) and on constraints (around 18 to 20 minutes in) before quoting anything.
6. I4 is a single short post. Treat its figures (30% processor drop, 150 ms query) as the
   company's own statements, not measurements with stated conditions.
7. Not found, and worth one more search by someone else: a first-party, dated incident report
   of a column or table dropped while old code still used it; and a first-party account of a
   backfill that overloaded a database, with numbers.
