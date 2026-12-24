# Research notes: "What does a transaction promise?" (talks, slides and incidents)

Researcher pass over talks and first-party incident reports for step 13 of the path, a building
block page (slug `transactions`). Written sources are in `written-sources.md` and are
cross-referenced here as S-rows. Date of access for every URL: 2026-12-24.

**The honest limit.** Nothing was watched or listened to. No talk below is recorded as watched.
The strongest level reached for a talk is `transcript read`, for one talk.

**How sources were read.** Each page was downloaded with one plain request under a generic client
name and its text read directly (HTML stripped of tags), not through a summarising tool. Three web
searches were used only to find candidates; nothing is cited from a search digest. Robots files
were read first for jepsen.io (disallows only `/llm/`, which was not fetched), bailis.org (public
pages allowed), martin.kleppmann.com (a content-signals preamble with no signal line and no
disallow line: nothing restricted), speakerdeck.com, infoq.com, cockroachlabs.com and
nirvanatech.com (blog and presentation paths allowed). Where a site did not answer, the source is
logged `could not access` and no other route was tried.

Tags: `[verified: read in source]`, `[unverified: memory]`, `[derived]`, as in the written notes.
Quotations are **for checking, not for the page**, each under 25 words.

**This topic is thin on talks with transcripts.** The strong material for this page is written
(papers, manuals, Jepsen reports). The talk rows below are mostly watch-next candidates whose
content was not reached.

---

## 1. Source access log

### Talks

| ID | Title | Speaker | Event, year | URL | Length | Access level | How it was read |
|----|-------|---------|-------------|-----|--------|--------------|-----------------|
| T1 | "Transactions: myths, surprises and opportunities" | Martin Kleppmann | Strange Loop, St. Louis, 26 Sep 2015 | https://martin.kleppmann.com/2015/09/26/transactions-at-strange-loop.html (the speaker's own page, with links to slides and video) | not stated on the page | abstract only | Raw text of the speaker's page: the abstract and the reference list. The slide deck page (https://speakerdeck.com/ept/transactions-myths-surprises-and-opportunities) was fetched: it reports 103 slides, but the slides are images and its text view is empty for all but two slides, so nothing was read from the slides. Video not watched. |
| T2 | "CockroachDB: Architecture of a Geo-Distributed SQL Database" | Peter Mattis (co-founder, Cockroach Labs) | QCon New York 2019; published by InfoQ on 9 Sep 2019 | https://www.infoq.com/presentations/cockroachdb-distributed-sql/ | 52:26, as the page states | partial read | InfoQ's official transcript, raw text. Read: the two passages on transactions and isolation (about 300 words) and the closing summary line. The rest of the transcript (replication, SQL execution) is about a distributed database and outside this page; it was not read. Not `transcript read` because the whole transcript was not read. |
| T3 | Jepsen talk series: "Jepsen XVII - ACID Jazz", "Jepsen XVIII - Serializable Mom", "Elle: Practical Serializability Verification" and others | Kyle Kingsbury | various | https://jepsen.io/talks | not stated | abstract only | The listing page only: titles confirmed on the project's own site. The page gives no abstracts, transcripts, events or years for these three, so nothing is known of their content beyond the titles. Listed for completeness; not recommended on the strength of a title. |
| T4 | CMU 15-445 "Database Systems" lectures on concurrency control and logging | Andy Pavlo | Carnegie Mellon University, yearly | https://15445.courses.cs.cmu.edu/ | not stated | could not access | The course site did not answer the request (no connection). Not retried by another route. Existence of the course is `[unverified: memory]`. |

### Incidents and first-party reports

| ID | Title | Author, organisation | Date | URL | Access level | How it was read |
|----|-------|----------------------|------|-----|--------------|-----------------|
| I1 | Flexcoin's closing statement (the exchange's own account of the theft) | Flexcoin | March 2014 | http://flexcoin.com/ | could not access | The site no longer answers. The statement is known here only as quoted inside S24 (the ACIDRain paper, author-hosted, `partial read`), which is a secondary route to it. |
| I2 | "PostgreSQL 12.3" (Jepsen analysis; the bug was confirmed and fixed by PostgreSQL contributors) | Kyle Kingsbury, Jepsen | 2020-06-12 | https://jepsen.io/analyses/postgresql-12.3 | partial read | Same reading as S20: abstract, background, start of test design, opening of results, cause of the bug, start of discussion, final recommendation. Jepsen is the tester, not the vendor; the report names the PostgreSQL contributor who found the cause. |
| I3 | "ACIDRain: Concurrency-Related Attacks on Database-Backed Web Applications" | Todd Warszawski, Peter Bailis (Stanford) | 2017 | http://www.bailis.org/papers/acidrain-sigmod2017.pdf | partial read | Same reading as S24: abstract and passages found by search. Researchers' findings in other people's software, not a first-party incident. |
| I4 | "Investigating serialization anomalies in PostgreSQL" | Sarthak Agrawal, Nirvana (an insurance technology company), engineering blog | 25 Jan 2024 (the page also shows a later date, 21 Dec 2026, probably a republish) | https://www.nirvanatech.com/blog/investigating-serialization-anomalies-in-postgresql | partial read | Raw text from the start through "Reason behind re-occurring failures" (most of the post). The code and table images were not seen. The "Final solution" section was not read. |
| I5 | "MySQL 8.0.34" (Jepsen analysis) | Peter Alvaro, Kyle Kingsbury, Jepsen | 2023-12-19 | https://jepsen.io/analyses/mysql-8.0.34 | partial read | Same reading as S21, plus the opening of section 3.6 and one paragraph of the discussion on crash safety. |

### Discarded candidates

- Search results that were tutorials or personal posts describing a race in the author's own
  side project or an unnamed employer's system (several on dev.to, Medium and personal sites):
  not first-party incident reports by a named organisation, not opened.
- A security consultancy's post on database race conditions: a guide, not an incident; not opened.
- InfoQ articles on isolation levels (two): articles, not talks; tier 2 at best and not needed
  beside the manuals; not opened.
- InfoQ talks on DynamoDB transactions and on data in microservices: about transactions across
  machines or services, out of scope for this page; not opened.

---

## 2. What each accessed source teaches

### T1, Kleppmann at Strange Loop (abstract only)

- The speaker's own summary frames the purpose of transactions as making application code simpler
  by reducing the failure handling the programmer must do. `[verified: read in source]`
- It says transactions earned a reputation for being slow with "the traditional implementation of
  serializability (2-phase locking)" and that the reputation "was somewhat deserved". `[verified]`
- It lists as a question the talk answers: what race conditions arise under "read committed" and
  "repeatable read". `[verified]` What the talk says in answer was not read.
- The reference list names the same primary sources used in the written notes (Berenson, Cahill,
  Bailis's HAT paper, Ports and Grittner, Gray's degrees of consistency, Hermitage). `[verified]`
  That is a reason to trust it as a watch-next pick, not evidence for any claim.

### T2, Mattis at QCon New York 2019 (two passages)

- Describes serializable as the level a person would imagine by default: transactions run "as if
  in some serial order". `[verified]`
- Says serializable is "not actually the strongest isolation, but it's right near the top".
  `[verified]` (He does not say what is stronger in the passage read.)
- Says weaker levels are "a frequent source of bugs", sometimes ones developers do not know they
  have, and cites the ACIDRain paper as evidence. `[verified]` He misattributes nothing material:
  ACIDRain is from Stanford (S24).
- Shows isolation concretely: a key written by an uncommitted transaction is marked and other
  transactions cannot read it until commit. `[verified]`
- This is a vendor's talk about a database that chose serializable as its default (confirmed by
  S23's table, which stars "serializable" for CockroachDB). A vendor explaining its own choice:
  use for the framing, not as neutral evidence that weaker levels are wrong.

---

## 3. Real incidents

### I1. Flexcoin, March 2014: concurrent transfers overdrew accounts (secondary route only)

- **What happened, as quoted in S24 from Flexcoin's statement:** an attacker sent thousands of
  simultaneous transfer requests between accounts, moving coins until the sending account was
  overdrawn "before balances were updated", repeated across accounts, then withdrew. S24 reports
  that all coins held by the exchange were stolen and it shut down. `[verified: read in S24]`,
  not in Flexcoin's own page.
- **Mechanism:** a check-then-update race on a balance: the lost update or write skew pattern.
  The statement as quoted does not name an isolation level or a database. Calling it a
  "read committed" failure would be an inference. `[derived]`
- **Fix:** none; the exchange closed.
- **Use on the page:** only with a label that the exchange's statement was read as quoted in the
  ACIDRain paper, since the original site is gone. No amount of money is given here because none
  was read in the passage.

### I2. PostgreSQL, 2020: "serializable" was not serializable

- **What happened:** Jepsen tested PostgreSQL 12.3 on a single machine and found that
  transactions at the serializable level could produce results no serial order explains (the
  anomaly it calls G2-item, of which write skew is the familiar case). `[verified]` For checking:
  "were not, in fact, serializable".
- **Mechanism:** with three concurrent transactions, the conflict detector could attribute both
  the old and new versions of a row to the updating transaction's id instead of the id of the
  transaction that created the row, so it flagged the wrong transaction and let a commit through.
  Every instance seen involved at least one freshly inserted row. `[verified]`
- **Scope:** the code had been "essentially untouched" since SSI was added in 2011; the bug was
  confirmed in 9.5.22, 10.13, 11.8, 12.3 and the then-unreleased 13. `[verified]`
- **Fix:** a PostgreSQL contributor (Peter Geoghegan is named) wrote a patch and a regression
  test; the report says it was scheduled for the minor release of 13 August 2020. `[verified]`
  That the release shipped with the fix on that date was not checked in PostgreSQL's release notes.
- **Second finding, not a bug:** PostgreSQL's "repeatable read" is snapshot isolation and allows
  the same anomaly; Jepsen calls this permitted by the standard's ambiguity and recommends the
  documentation say so. `[verified]`
- **Lesson for the page:** a level's name is a claim that can be tested, and even a careful,
  widely used implementation held a nine-year-old fault. Under normal operation, with no crash or
  network fault needed. `[verified]`

### I3. ACIDRain, 2017: isolation anomalies as an attack on shops

- **What was found:** analysing 12 self-hosted e-commerce applications, the authors identified 22
  vulnerabilities, for example spending a gift voucher more times than its limit by sending
  concurrent requests. `[verified]`
- **Mechanism, two kinds:** "level-based" (the database runs below serializable, so a race is
  permitted) and "scope-based" (the application did not put the whole operation inside one
  transaction). 17 of the 22 were scope-based and occur even at the strongest level; all 22
  occur under the default isolation of popular databases. `[verified]`
- **Lesson:** raising the isolation level fixes only the first kind. The transaction boundary is
  the application's job.
- Not first-party: the affected projects' own responses were not read.

### I4. Nirvana, 2024: serializable in production, a retry storm

- **What happened:** a service ran its transactions at PostgreSQL's serializable level with a
  retry loop of up to 30 attempts. On the first day in production it recorded over 1 million
  requests and 1.9 million serialization errors, and about 1,000 transactions failed after
  exhausting every retry. `[verified]` For checking: "over 1M requests and … 1.9M serialization
  errors".
- **Mechanism 1:** many transactions updated the same resource row, so genuine conflicts were
  frequent. First fix: an in-process mutex, possible only because the service ran as one instance.
  `[verified]`
- **Mechanism 2:** after that fix and a cut to 10 retries, a failure rate below 2% still
  exhausted the retries of more than 100 requests. The cause was the granularity of PostgreSQL's
  read tracking: a sequential scan marks the whole table as read, and the planner chose a
  sequential scan on a table of about ten rows, so unrelated transactions were judged to conflict.
  `[verified]` This matches S4, which says a sequential scan "will always necessitate a
  relation-level predicate lock".
- **Evidence for the cause:** padding the small table with extra rows so the planner used the
  index dropped the failure rate to 0.001%, by their report. `[verified]`
- **Also in the post:** behaviour differed between test and production because table sizes
  differed, so a fix that passed locally did nothing in production. `[verified]`
- **Lesson for the page:** serializable is correct but not free. Its cost arrives as aborted
  transactions; a bounded retry loop can run out; and the abort rate depends on query plans, not
  only on real conflicts.
- These are one company's self-reported figures for one workload. The final fix was not read.

### I5. MySQL and Amazon RDS, 2023: the default level and a managed service

- **Finding 1:** at MySQL 8.0.34's default level, repeatable read, two transactions can read the
  same value and both write, losing one update. `[verified]` For checking: "MySQL's Repeatable
  Read still allows G2-item, G-single, and lost update".
- **Finding 2:** on Amazon RDS for MySQL in its recommended multi-zone cluster profile,
  transactions at serializable were not serializable even in healthy clusters, which the authors
  suspect is tied to a replica setting (`replica_preserve_commit_order` off by default there).
  `[verified]` in the opening of 3.6 and two lines found by search; the argument between was not
  read. This involves read replicas, so it sits on the edge of this page's scope: one sentence at
  most, pointing to the later step on copies of data.
- **Status:** the report's summary table lists the lost update and RDS findings as "Unresolved"
  on its date. `[verified]` Whether anything changed since was not checked.
- **Crash safety:** with the default log flush setting no committed transaction was lost in
  their crash test; with the setting at 0 data was lost. `[verified]` (See S21 in the written
  notes.)

---

## 4. Numbers

| Number | Source | Date | Context | Read how |
|---|---|---|---|---|
| Over 1 million requests, 1.9 million serialization errors, about 1,000 transactions failed after 30 retries, on day one | I4 | Jan 2024 | One service, PostgreSQL serializable, hot row contention, self-reported | Raw text |
| Failure rate below 2%, more than 100 requests exhausting 10 retries; then 0.001% after forcing index scans | I4 | Jan 2024 | Same service after the first fix; production table of over 10 million rows, small table of about ten rows | Raw text |
| 22 vulnerabilities across 12 applications, 17 scope-based | I3 | 2017 | Authors' analysis tool on open-source shop software | Raw text |
| Bug present in five PostgreSQL versions (9.5.22, 10.13, 11.8, 12.3, 13 in development); code unchanged since 2011 | I2 | June 2020 | Jepsen with PostgreSQL contributors | Raw text |
| Talk length 52:26 | T2 | page read 2026-12-24 | Stated on the InfoQ page | Raw text |

No number was read only through a tool's digest.

---

## 5. Watch or read next

None of these was watched.

Beginner friendly:

- **Kleppmann, "Transactions: myths, surprises and opportunities"** (T1), Strange Loop 2015.
  Length not stated on the page read. Reason: the speaker's own abstract promises exactly this
  page's ground (what ACID means, the races under weak isolation), and its reference list is the
  primary literature. Recommended on the abstract only: the ledger must say `abstract only`.
- **PostgreSQL tutorial, "Transactions"** (S8). A ten-minute read. Reason: the bank transfer
  example and BEGIN, COMMIT, ROLLBACK and savepoints in a real database.

Senior:

- **Jepsen, "PostgreSQL 12.3"** (I2). About 3,000 words. Reason: how a serializability claim is
  tested, and what a failure looks like.
- **Nirvana, "Investigating serialization anomalies in PostgreSQL"** (I4). About 2,500 words.
  Reason: a first-hand account of what serializable costs in production and why.
- **Mattis, "CockroachDB: Architecture of a Geo-Distributed SQL Database"** (T2), 52:26, with an
  official transcript. Reason: a designer's case for making serializable the default. Mostly about
  a distributed database, so it belongs with the later step; only two passages were read.

---

## 6. Open items for the fact checker

1. I1 rests on a quotation inside S24. Flexcoin's own page could not be reached. Decide whether
   the page may use it with a label, or cut it.
2. I2: confirm in PostgreSQL's own release notes that the fix shipped in the August 2020 minor
   releases. Not checked here.
3. I4: the "Final solution" section and the images (schema and SQL) were not read. Re-read before
   the page describes the transaction's shape.
4. I5: section 3.6 was read only at its opening; the RDS claim should be re-read in full or kept
   to the abstract's wording.
5. T2: `partial read`, two passages. If the page quotes or leans on it, read the surrounding
   transcript.
6. T1 and T3 support no claim. T3 is a list of titles.
7. The site for T4 did not answer; it is not a refusal by policy, but nothing was read.

---

## 7. Could not source

- A watched or transcribed talk devoted to isolation levels on a single database: none found with
  an official transcript. T1 is abstract only; its slides are images.
- Flexcoin's own statement (I1): site gone.
- A first-party postmortem from a named company where a weak isolation level caused a double
  spend or lost update in production, with the level named. Searches returned tutorials and
  personal posts only. I4 is first-party but is about the cost of the strong level, not a fault
  of a weak one.
- University lecture material (T4): site unreachable.
- Any Jepsen talk content (T3): titles only.
