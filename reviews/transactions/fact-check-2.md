# Fact check 2: transactions

**Verdict: PASS**

Page: `content/blocks/transactions.md`, with `lost-update.svg` and
`write-skew.svg` in `content/assets/transactions/`. Checked 2026-12-24 by a
different checker from round 1.

Scope: the changes recorded in `reviews/transactions/changes-after-round-1.diff`
only. Unchanged text was not checked again.

Counts by verdict, 46 claims: supported 36; supported with a wording fix 5;
not supported 0; could not verify 0; own inference 5.

No claim is unsupported. Nothing unverifiable is left unlabelled. The ledger
lists no source or use that was cut. Five wording fixes are listed; none
blocks the pass. Four of them exist for one reason, which is the main news of
this round: the MySQL manual answered.

## How this was checked

Each source was downloaded again with one plain request under a generic
client name and its text read directly (PDFs through `pdftotext` in its
layout-preserving mode; pages with tags stripped). No summarising tool was
used for any source text. The robots file of each host was read first; none
refuses AI clients, and jepsen.io disallows only its `/llm/` path, which was
not fetched. Pictures inside sources were not seen. No video or audio was
used. One web search was run, for claim 8.

**The MySQL site answered this round.** `dev.mysql.com` returned 200 to its
robots file (which disallows only `/get/` and `/auth/`) and to both manual
pages, each on the first and only request, made the same way as every other
request. Nothing was retried and nothing was worked around. Round 1's 403
therefore looks to have been temporary. The three MySQL claims are now read
at the source and move from `could not verify` to `supported`.

## Fixes

None blocks the pass. Each replacement is no longer than what it replaces.

**W1 to W4. The MySQL labels are honest about round 1 but are now out of
date (claims 14 to 17).** The labels are visible where each claim appears
and were true when written. After this round, "a manual our fact check could
not reach" is no longer so, and the hedges can go. This shortens the page.

W1. In "Rough numbers", replace the MySQL bullet with:

> - **MySQL with InnoDB**: repeatable read (manual for 8.4; Jepsen's 2023
>   report says the same of 8.0.34).

W2. In "What it costs", replace "PostgreSQL detects it and aborts one of the
two. Our researcher read the same of InnoDB, the storage engine of MySQL, in
a manual our fact check could not reach." with:

> PostgreSQL and InnoDB, the storage engine of MySQL, both detect it and
> abort one of the two. InnoDB's detection can be switched off.

(The second sentence carries the manual's own condition: "When deadlock
detection is enabled (the default)". It may be dropped if words are short;
"by default" after "detect it" would also do.)

W3. Replace "PostgreSQL's manual says the application must be ready to run it
again; MySQL's, as our researcher read it, says the same." with:

> PostgreSQL's manual says the application must be ready to run it again;
> MySQL's says the same of deadlocks.

W4. In the ledger, replace the access cell of the first MySQL row with:

> full text read by the researcher. The site refused fact check 1 and
> answered fact check 2, both on 2026-12-24; the passage on the default read

and of the second with:

> full text read by the researcher: the section page, not its three
> sub-pages. The site refused fact check 1 and answered fact check 2, both on
> 2026-12-24; the passage on detection and retry read

If the writer prefers to leave the page untouched, the current labels are not
false about what happened in round 1 and the page still passes; but the
ledger should then at least record that round 2 reached the site.

**W5. "The phantoms ... are inserts" turns one example into a class (claim
26).** Berenson's paper says "Snapshot Isolation does not preclude P3" and
gives one scenario, with inserts. Its Table 4 says only "Sometimes Possible".
Replace "The phantoms Berenson's paper still marks as possible under snapshot
isolation are inserts:" with:

> Berenson's example of a phantom still possible under snapshot isolation
> uses inserts:

## Claims

"Where" gives the section of the page. Sources are named as in the ledger.

### (a) Round 1 findings

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | At read committed an `UPDATE` that finds its row changed by a since-committed transaction re-checks its condition and then works on the new version, credited to PostgreSQL's manual | Going deeper | supported | Manual, 13.2.1: "The search condition of the command (the WHERE clause) is re-evaluated ... If so, the second updater proceeds with its operation using the updated version of the row" | |
| 2 | So arithmetic done inside one `UPDATE` is not lost | Going deeper | supported | Same section, the example `SET balance = balance + 100.00`: "we clearly want the second statement to start with the updated version of the account's row" | |
| 3 | A value read first and written back can be lost: Hermitage's test of PostgreSQL 9.3.5 at read committed shows the first write overwritten | Going deeper | supported | `postgres.md`: "These tests were run with Postgres 9.3.5"; "Lost Update (P4)", both transactions `select` then `update`, "This unblocks T2, so T1's update is overwritten" | |
| 4 | The "Our own reasoning" list no longer claims that paragraph, and the ledger credits it to the two sources | Sources | supported | The bullet is gone. The PostgreSQL row lists "arithmetic inside one `UPDATE` not being lost"; the Hermitage row lists "the lost update at PostgreSQL's read committed". F1 resolved | |
| 5 | SQLite's page was last updated April 2022; ledger: 2022-04-18 | Rough numbers; ledger | supported | Last line of the page: "This page was last updated on 2022-04-18". F4 resolved | |
| 6 | Hermitage's tests name Oracle 11g release 2 and carry no date; the project began in 2014 | How it fails | supported | `oracle.md`: "These tests were run with Oracle" followed by a patch level of 11g release 2 (the number is not reproduced here); the file holds no year. README: its post of November 2014, "Copyright Martin Kleppmann, 2014". Table: Oracle "serializable" is "snapshot isolation". F3 resolved | |
| 7 | Ports and Grittner said the same in 2012; Oracle's 19c manual does not use those words | How it fails | supported | Ports and Grittner, section 1: "users requesting SERIALIZABLE mode actually received snapshot isolation (as they still do in the Oracle DBMS)". The 19c chapter's whole text holds no "snapshot isolation" | |
| 8 | "We found no test of a later version" | How it fails | supported | A statement about the project's own search. One search by this check for a test of Oracle 19c, 21c or 23ai found none either. It cannot be proved, and the page does not claim more than "we found" | |
| 9 | The Mattis row is gone and nothing on the page rests on the talk | Sources | supported | No row, no mention in the body. The ledger preface "We watched no video" holds. F5 resolved | |
| 10 | Table, repeatable read: lost update and write skew are not named; Berenson's paper says the ban on non-repeatable read, read broadly as it argues was meant, rules out both | Levels | supported | "forbidding P2 also precludes P4"; "neither A5A nor A5B could arise in histories where P2 is precluded"; "We now argue that a broad interpretation of the three ANSI phenomena is required". F6 resolved as worded | |
| 11 | The weaker levels release some or all read locks early; the weakest takes none | Locks | supported | Table 2: read committed "Short duration Read locks (both)"; repeatable read "Long duration data-item Read locks", "Short duration Read Predicate locks"; read uncommitted "none required". F7 resolved | |
| 12 | In Jepsen's 2023 report on MySQL 8.0.34 the database lost no committed transaction at its default flush setting and lost data when set to flush only periodically; whether the log reaches disk at commit is a setting | How it fails | supported | Report dated 2023-12-19: "With innodb_flush_log_at_trx_commit at the default setting of 1 ... did not result in the loss of committed transactions. When we adjusted that setting to 0, MySQL fsynced only once every n seconds and we observe data loss". F8 resolved | |

### (b) The three MySQL claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 13 | Jepsen's 2023 report says repeatable read is the default of 8.0.34 | Rough numbers; ledger | supported | "MySQL Repeatable Read, the default isolation level"; it also quotes the manual: "REPEATABLE READ (the default level)". "We tested MySQL 8.0.34". The ledger row now lists this use | |
| 14 | MySQL with InnoDB defaults to repeatable read (manual for 8.4), labelled as read by the researcher and refused at fact check | Rough numbers | supported with a wording fix | Read this round. Page title "MySQL 8.4 Reference Manual", section "Transaction Isolation Levels"; under REPEATABLE READ: "This is the default isolation level for InnoDB". The label was honest and visible; it is now out of date | W1 |
| 15 | InnoDB detects a deadlock and aborts one of the two, labelled as read by the researcher in a manual the fact check could not reach | What it costs | supported with a wording fix | Read this round, "Deadlocks in InnoDB": "When deadlock detection is enabled (the default) and a deadlock does occur, InnoDB detects the condition and rolls back one of the transactions (the victim)". Label honest and visible; now out of date | W2 |
| 16 | MySQL's manual says the application must be ready to run the transaction again, labelled "as our researcher read it" | What it costs | supported with a wording fix | Same page: "even if your application logic is correct, you must still handle the case where a transaction must be retried". The manual says this of deadlocks, not of serialization failures. Label honest and visible; now out of date | W3 |
| 17 | Ledger: both MySQL rows record that the site refused the fact checker on 2026-12-24 | Sources | supported with a wording fix | True of round 1, as its report records. Round 2 was answered the same day | W4 |
| 18 | "In four of the five databases this page looks at, the default is not the strongest level" | Short version | own inference | Listed as ours. The count holds, and the MySQL entry no longer hangs on an unread source | |
| 19 | "The defaults first, each from the vendor's own documentation" | Rough numbers | supported | True of all five now that the MySQL page has been read at fact check | |

### (c) The commit rule, the lock rules, the pattern and the table

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 20 | The first three levels are defined by which of three anomalies must not happen; read uncommitted, the weakest, allows a dirty read too and is left out of the table | Levels | supported | Berenson, Table 1: ANSI READ UNCOMMITTED "Possible", "Possible", "Possible". The page's table has no such row | |
| 21 | Under the commit rule, in the lost update both transactions wrote A and transaction 1 committed first, so transaction 2's write at step 4 is refused | Levels | own inference | Covered by the list ("Walking the commit rule ... The rules are the sources'; the walks are ours") and introduced in the body by "Apply that rule to the two pictures". It holds. Berenson: a transaction "successfully commits only if no other transaction T2 with a Commit-Timestamp in T1's execution interval ... wrote data that T1 also wrote. Otherwise, T1 will abort. This feature, called First-committer-wins prevents lost updates (phenomenon P4)". Transaction 2 began at step 2, before the commit at step 3, so the two are concurrent. In Berenson the refusal comes at commit; in PostgreSQL at the `UPDATE` ("could not serialize access due to concurrent update"; Hermitage shows it). Step 4 is drawn as write and commit together, so "refused at step 4" fits both | |
| 22 | In the write skew one wrote A and the other wrote B; the rule finds no row with two writers and lets both commit | Levels | own inference | Same label. Holds. Berenson: "Write Skew (A5B) obviously can occur in a Snapshot Isolation history (e.g., H5)"; Table 4, row Snapshot, A5B "Possible". Ports and Grittner: "the two transactions modify different rows and thus do not conflict" | |
| 23 | `lost-update.svg`: the step numbers the text quotes | Isolation; Levels | supported | Walked: 1, transaction 1 reads A, 50; 2, transaction 2 reads A, 50; 3, transaction 1 writes A = 70 and commits; 4, transaction 2 writes A = 80 and commits. "Step 4" in the text is transaction 2's write, as the picture has it. The file's footer, "Step 4 used the 50 read at step 2", agrees. The only change in the diff is the weight of the "A holds" label | |
| 24 | `write-skew.svg`: writers and rows as the text states | Isolation; Levels | supported | Walked: 1 and 2, each reads A and B, total 100; 3, transaction 1 writes A = −40 and commits, total 10; 4, transaction 2 writes B = −40 and commits, total −80. No row has two writers. The text quotes no step number here. Only the weight of the "A + B" label changed | |
| 25 | Table, snapshot isolation: rules out dirty read, non-repeatable read, lost update; still lets through write skew, and some phantoms | Levels | supported | Berenson, Table 4, row Snapshot: P1, P4 and P2 "Not Possible"; P3 "Sometimes Possible"; A5B "Possible". Closing section: it avoids "some phantom anomalies (e.g., the one defined by ANSI SQL)" | |
| 26 | The phantoms Berenson's paper still marks as possible under snapshot isolation are inserts: two transactions each add a row, and the two rows together break a rule | Levels | supported with a wording fix | "Snapshot Isolation does not preclude P3. Consider a constraint that says a set of job tasks ... cannot have a sum of hours greater than 8. T1 ... adds a new task of 1 hour duration, while a concurrent transaction T2 does the same thing. Since the two transactions are inserting different data items ... this scenario is not precluded by First-Committer-Wins". One example, not a class | W5 |
| 27 | "Your database may deliver something else under these names" | Levels | supported | Hermitage's table, "So-called isolation level" against "Actual isolation level" | |
| 28 | In Berenson's table of lock rules the serializable level holds every lock to the end of the transaction | Locks | supported | Table 2, Locking SERIALIZABLE: "Long duration Read locks (both)", "Long duration Write locks". "Long duration if they are held until after the transaction commits or aborts" | |
| 29 | The transfer's exclusive lock on A is held to the end, so a report asking for A mid-transfer waits: no dirty read | Locks | own inference | Same label; introduced by "Follow the transfer". Holds. Table 2: long duration write locks at every level from read uncommitted up, and read locks requested before reading from read committed up. Berenson: "prohibiting P1 is equivalent to having well-formed reads on data items" | |
| 30 | At read committed the report drops its shared lock once it has read, the transfer changes A and commits, and the second read gets 10; hold the shared lock to the end and the transfer waits | Locks | own inference | Same label. Holds. Table 2 and "short locks are released immediately after the action completes"; "Prohibiting P2 means long-term Read locks on data items". The 10 is the page's own example, and the arithmetic holds | |
| 31 | A phantom needs a lock on a condition, covering every row that would match it, because the third account does not exist to be locked | Locks | supported | Berenson, section 2.3: a predicate lock "includes data present in the database and also any phantom data items not currently in the database but that would satisfy the predicate if they were inserted"; "Prohibiting P3 means long-term Read predicate locks" | |
| 32 | In PostgreSQL a second writer waits; if the first commits, at read committed the second goes on with the new version; at repeatable read, PostgreSQL's name for snapshot isolation, it is rolled back | Versions | supported | Manual 13.2.1 as in claim 1; 13.2.2: "the repeatable read transaction will be rolled back with the message ... could not serialize access due to concurrent update"; "implemented using a technique known ... as Snapshot Isolation" | |
| 33 | PostgreSQL's serializable level adds a check on what each transaction read; the pattern is a transaction that read something a concurrent one wrote and also wrote something a concurrent one read; the check sometimes aborts a harmless transaction | Versions plus a check | supported | Ports and Grittner, section 3.3: "If any transaction has both an incoming rw-antidependency and an outgoing one, SSI aborts one of the transactions involved"; rw-antidependencies "occur only between concurrent transactions"; "it may have false positives because not every dangerous structure is part of a cycle". The page leaves out the commit-order refinement, which narrows false positives and does not change the pattern | |
| 34 | In the write skew picture both transactions fit, since each read the row the other went on to write; one is aborted | Versions plus a check | own inference | Same label ("the serializable check"). Holds. In the picture each reads A and B; transaction 1 writes A, transaction 2 writes B. Ports and Grittner: "T1 and T3 may refer to the same transaction, for cycles of length 2 such as the one in the write-skew example" | |
| 35 | A serialization failure is a refusal by the commit rule or the check | What it costs | supported | PostgreSQL manual: repeatable read "must be prepared to retry transactions due to serialization failures"; serializable, "detection of the conditions which could cause a serialization anomaly will trigger a serialization failure" | |

### (d) Other new statements

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 36 | Three of the anomaly names are the SQL standard's; the other two, and the examples, come from the 1995 paper. "Read next": where two of the names and snapshot isolation come from | Isolation; Read next | supported | Berenson, abstract: "ANSI SQL-92 defines Isolation Levels in terms of phenomena: Dirty Reads, Non-Repeatable Reads, and Phantoms ... in addition new phenomena that better characterize isolation types are introduced ... Snapshot Isolation, is defined". P4 and A5B are defined there | |
| 37 | After a crash the database redoes committed changes that were lost and undoes those of incomplete transactions | The log | supported | Round 1's own replacement for its claim 23, taken up word for word | |
| 38 | Phantom: no row it had read changed; the set matching its condition did. Write skew: a total of 100, 100 − 90 leaves 10, each account goes from 50 to −40, total −80 | Isolation | supported | Arithmetic redone: 50 − 90 = −40; −40 + −40 = −80. Agrees with the picture. Berenson, P3 and H5 | |
| 39 | PostgreSQL waits with no time limit unless a deadlock is found; a transaction left open blocks others | What it costs | supported | "So long as no deadlock situation is detected, a transaction ... will wait indefinitely ... (e.g., while waiting for user input)". Only "described next" is new | |
| 40 | SQL Server: read committed, built with locks (page updated November 2026; its views for SQL Server 2022 and 2025 agree) | Rough numbers | supported | "This option is the SQL Server default"; "READ_COMMITTED_SNAPSHOT is set to OFF (the default on SQL Server), the Database Engine uses shared locks". Page metadata: updated 2026-11-02. The address with the 2022 view and the address without one returned the same article text. Note: the page's own "article date" field reads 2025-09-26; the November 2026 date is its last update | |
| 41 | Bailis and colleagues surveyed the default and strongest isolation levels of 18 databases as of January 2013 | Rough numbers | supported | Table 2's caption, "Default and maximum isolation levels for ACID and NewSQL databases as of January 2013"; "only three out of 18 databases" | |
| 42 | Ports and Grittner: less than 7% against snapshot isolation, version 9.1, 2012; "We did not read the benchmark sections" | Rough numbers | supported | Abstract: "a performance cost of less than 7% relative to snapshot isolation". The second half matches the ledger row | |
| 43 | Gray in 1981 cites about one transaction in 1,000 waiting; Ports and Grittner report a serialization failure rate well under 1% in their 2012 benchmarks; the page prints no general figure | Rough numbers | supported | Gray: "waits seem to be rare (one transaction in 1000 [Beeri])". Ports and Grittner, section 3.3: "the workloads we evaluate in Section 8 have a serialization failure rate well under 1%" | |
| 44 | Ports and Grittner: anomalies under snapshot isolation typically appear as silent data corruption, often found much later and hard to reproduce | How it fails | supported | "snapshot isolation anomalies ... typically manifest themselves as silent data corruption ... In many cases, the invalid data is not discovered until much later" | |
| 45 | Jepsen: the PostgreSQL fault was confirmed in five versions | How it fails | supported | "present in PostgreSQL 9.5.22, 10.13, 11.8, 12.3, and 13". The "untouched since 2011" remark was cut from the body and is not in the ledger | |
| 46 | `minutes: 14`; "13 dense pages" for Berenson | Front matter; Read next | supported | The body above "Sources" is just under the 2,800-word ceiling, and that count divided by 200 rounds to 14. The PDF's pages are numbered to 13 | |

## Ledger findings

- **Nothing cut is still listed.** Checked one by one against the diff:
  - Mattis: no row, no mention.
  - Kleppmann's talk: no row and no "Read next" entry. The Hermitage row and
    the body still name Kleppmann as the suite's founder, which is a
    different matter and is supported.
  - The Azure SQL Database default: gone from the body; the Microsoft row now
    reads "The default and its locks".
  - Bailis's conjecture: the paragraph is gone and so is the row for his 2014
    post. The 2013 post's row remains and is still used ("Consistency depends
    on isolation").
  - The cost of old row versions: the bullet is gone, and the Berenson row no
    longer lists it.
  - Also cut cleanly: SQL Server's "only when necessary" (Microsoft row), the
    versions in the 2014 survey (Bailis row), the two-phase locking result
    (Berenson row).
- **New uses are listed.** Berenson: what read uncommitted allows, the broad
  reading, the commit rule, phantoms through inserted rows, which locks each
  level holds, the lock on a condition. Gray: one in 1,000. Ports and
  Grittner: the pattern, the failure rate. Jepsen MySQL: the default of
  8.0.34. Hermitage: the PostgreSQL lost update and the Oracle version.
  PostgreSQL: the second writer going on at read committed, arithmetic inside
  one `UPDATE`.
- **One use is thin but not false.** The Ports and Grittner row still lists
  "write skew escaping a check on rows". The sentence that carried it was
  cut; the point survives inside the commit-rule walk (claim 22). Acceptable.
- **Access levels.** The Berenson, Hermitage and Microsoft rows were raised
  as round 1 asked, each naming the fact checker and the date. No row claims
  more than was read. Nothing on the page rests on `model memory` or
  `secondary summary`. No talk remains on the page.
- **MySQL rows.** See W4. This check read the passage on the default in the
  first page and the passage on detection and retry in the second; it did not
  read either page end to end, so the level "full text read" stays the
  researcher's.
- **Jepsen MySQL row.** This check read the passage naming the default, the
  version line and the crash paragraph. They support the row.
- **"Our own reasoning" list, both directions.** The "One statement or two"
  bullet is gone, rightly (claim 4). The new bullet on the three walks covers
  claims 21, 22, 29, 30 and 34, and each walk is also signalled where it
  appears ("Apply that rule to the two pictures", "Follow the transfer", "In
  the write skew picture"). The consistency bullet was reworded to match the
  shortened body sentence. In the other direction, no new statement of the
  page's own reasoning was found that the list omits: claims 25 to 28, 31 to
  33 and 35 are each stated by a source.
- **Honesty rules.** No new copied text; the one marked quotation is
  unchanged. No invented number: the two figures added in "No trustworthy
  number" are in their sources with their conditions, and the page says they
  are too narrow to generalise.

## Link findings

- The 19 source addresses fetched this round all answered 200 and point to
  what the page says, including both MySQL manual links, which round 1 could
  not open.
- Links in unchanged text that this round had no reason to open (the Nirvana
  post, the ACIDRain paper, Bailis's 2013 post, two PostgreSQL manual pages)
  were checked in round 1 and not again.
- The link to Kleppmann's talk is gone with its entry.
- The Microsoft link carries no version and opens the latest view; the page
  now says so in effect ("its views for SQL Server 2022 and 2025 agree").

## What could not be checked and why

- Whether a test of a later Oracle version exists anywhere (claim 8): one
  search found none; absence cannot be proved.
- Pictures inside sources: not seen.
- The benchmark sections of Ports and Grittner: not read, as the page itself
  now says.
- Rendering of the two SVG files: they were read as source, not viewed. The
  diff changes only the weight of one label in each.
