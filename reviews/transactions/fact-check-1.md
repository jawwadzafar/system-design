# Fact check 1: transactions

**Verdict: FAIL**

Page: `content/blocks/transactions.md`, with the three SVG files in
`content/assets/transactions/`. Checked 2026-12-24.

Counts by verdict, 104 claims: supported 79; supported with a wording fix 11;
not supported 3; could not verify 3; own inference 8.

The page fails on three `not supported` items and on three `could not verify`
items that carry no label on the page. None of the six is a wrong fact about
databases as far as the sources show. The three `not supported` items are
about the page's own bookkeeping: an inference labelled as ours that two
listed sources state, a source called undated that carries a date, and a
ledger row that credits a phrase the page does not contain. The three `could
not verify` items all rest on the MySQL manual, whose site refused this
check's requests. Every fix below is written to be pasted in.

## How this was checked

Every source in the ledger was downloaded again with one plain request under a
generic client name, and its text was read directly (PDFs through `pdftotext`,
also in its layout-preserving mode; pages with tags stripped). No summarising
tool was used. The robots file of each host was read first. None that answered
refuses AI clients; jepsen.io disallows only its `/llm/` path, which was not
fetched. Figures and pictures inside the sources were not seen. No video or
audio was used.

One host refused. `dev.mysql.com` answered 403 with an error page
("Technical Difficulties") to its robots file and to both manual pages, on two
attempts some minutes apart. No other route was tried. The researcher's notes
record reading both pages earlier the same day, so the refusal may be
temporary, but this check did not open them.

The publisher's page for the 1983 paper by Haerder and Reuter also answered
403 to one plain request. It supports no claim on the page, as required.

## Fixes that matter most

In order of weight. Each gives the exact replacement.

**F1. The inference under "One statement or two" is not ours: both halves are
stated by listed sources (claim 91, and the "Our own reasoning" list).** The
PostgreSQL manual, in the same paragraph the page cites, says that after the
re-check "the second updater proceeds with its operation using the updated
version of the row", and then gives `SET balance = balance + 100.00` as the
case where "we clearly want the second statement to start with the updated
version of the account's row" (section 13.2.1). That is the first half.
Hermitage's PostgreSQL test file shows the second half directly: at read
committed, two transactions each `select` the row, each `update` it to a value
fixed in advance, the second blocks, and on the first one's commit "T1's
update is overwritten" (`postgres.md`, "Lost Update (P4)"). Berenson's paper
says the same of read committed in general ("P4 is possible at the READ
COMMITTED isolation level"), and Bailis's 2014 post says read committed allows
"lost updates during concurrent read-modify-write operations". Replace the
paragraph with:

> **One statement or two.** At read committed, PostgreSQL's manual says, an
> `UPDATE` that finds its row changed by a transaction that has since
> committed re-checks its condition and then works on the new version. So
> arithmetic done inside one `UPDATE` is not lost. A value read first and
> written back later can be: Hermitage's test of PostgreSQL 9.3.5 at read
> committed shows the first write overwritten.

In the "Our own reasoning" list, delete the bullet "The inference under 'One
statement or two', marked there."

**F2. The MySQL manual could not be opened, and three places on the page rest
on it with no label (claims 50, 52, 59; claim 4 depends on 59).** The default
itself is corroborated by a source this check did open: Jepsen's report on
MySQL 8.0.34 calls repeatable read "the default isolation level" and quotes
the manual saying so. The manual for 8.4, InnoDB's deadlock detection and the
manual's advice to retry were not verified. Either have the check re-run on
these claims once the site answers, or label them. The labels:

In "Rough numbers", replace the MySQL bullet with:

> - **MySQL with InnoDB**: repeatable read (manual for 8.4, read by our
>   researcher; the site refused our fact check. Jepsen's 2023 report says the
>   same of 8.0.34).

In "What it costs", replace "PostgreSQL and InnoDB, the storage engine of
MySQL, both detect it and abort one of the two." with:

> PostgreSQL detects it and aborts one of the two. Our researcher read the
> same of InnoDB, the storage engine of MySQL, in a manual our fact check
> could not reach.

and replace "Both manuals say the application must be ready to run it again.
PostgreSQL's adds that the retry" with:

> PostgreSQL's manual says the application must be ready to run it again;
> MySQL's, as our researcher read it, says the same. PostgreSQL's adds that
> the retry

In the ledger, add to both MySQL rows' access cell: "; the site refused the
fact checker's request on 2026-12-24".

**F3. Oracle's "serializable" as snapshot isolation: the page does not say
what was tested or when (claim 74).** Hermitage's table gives no versions, but
its test files do. The Oracle file opens: "These tests were run with Oracle"
followed by a patch level of 11g release 2. The file carries no date; the
project began in 2014. The PostgreSQL file names 9.3.5 and the MySQL file
5.6.21. So the page's evidence for Oracle is a test of a 2013-era release and
a remark from 2012. Replace the Oracle bullet with:

> - Oracle's "serializable" behaved as snapshot isolation in Hermitage's
>   tests, which name Oracle 11g release 2 and carry no date (the project
>   began in 2014). Ports and Grittner said the same in 2012. We found no test
>   of a later version. Oracle's 19c manual does not use those words.

In the ledger's Hermitage row, replace "The table does not state the versions
tested" with:

> The table does not state the versions tested; the test files do: PostgreSQL
> 9.3.5, MySQL 5.6.21, Oracle 11g release 2 (the first lines of those three
> files and the PostgreSQL lost-update test read by the fact checker,
> 2026-12-24)

**F4. SQLite's page is not undated (claim 64).** Its last line reads "This
page was last updated on 2022-04-18". In "Rough numbers" replace "(page
undated, read December 2026)" with:

> (page last updated April 2022, read December 2026)

In the ledger replace "undated, read 2026" with "last updated 2022-04-18, read
2026".

**F5. The Mattis row credits a phrase that is not on the page (claim 98).**
The row says his remark "lies behind our 'weaker than you assume'". Those
words appear nowhere in the page, and nothing in the body rests on the talk.
The remark itself is real: in InfoQ's transcript he calls serializable "the
one you might imagine". Replace the row's "Used for" cell with:

> Background only. Supports no claim on the page

or delete the row.

**F6. The "repeatable read" row drops a condition its own source states
(claim 37).** It is true that the standard does not name lost update or write
skew. But Berenson's paper does not leave it there. It argues the standard
meant the broad reading of non-repeatable read, and says of that reading:
"forbidding P2 also precludes P4" and "neither A5A nor A5B could arise in
histories where P2 is precluded". Its Table 4 marks lost update and write skew
"Not Possible" at repeatable read. Under the strict reading the protection is
missing ("the ANSI SQL definition of Table 1, forbidding anomalies A1 and A2,
does not" protect a rule across rows). Jepsen's 2020 report says the same.
Replace the cell "Phantom. On lost update and write skew the standard is
silent" with:

> Phantom. Lost update and write skew are not named; Berenson's paper says the
> ban on non-repeatable read, read broadly as it argues was meant, rules out
> both

**F7. Read locks released early (claim 43).** Table 2 of Berenson's paper was
read legibly this time. It gives: read committed, "Short duration Read locks
(both)", meaning on items and on conditions; repeatable read, "Long duration
data-item Read locks" and "Short duration Read Predicate locks"; read
uncommitted, "none required"; serializable, "Long duration Read locks (both)".
The paper defines short: "Typically, short locks are released immediately
after the action completes." So "Read committed holds one only while it reads"
is supported. "The weaker levels release read locks early" is loose:
repeatable read keeps its locks on rows to the end, and the weakest level
takes none. Replace "The weaker levels release read locks early." with:

> The weaker levels release some or all read locks early; the weakest takes
> none.

**F8. "In the same Jepsen report" points at the wrong report (claim 84).** The
last Jepsen report named before that sentence is the one on PostgreSQL 12.3.
The crash test is in the MySQL report. Replace "In the same Jepsen report
MySQL lost" with:

> In Jepsen's 2023 report on MySQL 8.0.34, the database lost

## Claims

"Where" gives the section of the page. Sources are named as in the ledger.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A transaction is a group of changes treated as one: all or none, and others see them whole or not at all | Short version | supported | PostgreSQL tutorial: "bundles multiple steps into a single, all-or-nothing operation. The intermediate states between the steps are not visible to other concurrent transactions" | |
| 2 | The first half is kept by the log | Short version | supported | Gray, "Logging and locking"; PostgreSQL WAL page | |
| 3 | Isolation is a menu of levels; know which you run at and what its name means there | Short version | own inference | Listed as ours. Holds: Hermitage exists to "nail down precisely what different database systems actually mean with their isolation levels" | |
| 4 | In four of the five databases looked at, the default is not the strongest level | Short version | own inference | Listed as ours. The count holds from claims 58 to 63, but the MySQL entry rests on claim 59 | See F2 |
| 5 | What the default lets through is wrong data with no error | Short version | supported | Ports and Grittner, section 1: "silent data corruption" | |
| 6 | The default level is rarely the strongest | Summary line | supported | Bailis and others: "only three out of 18 databases provided serializability by default". Ports and Grittner: PostgreSQL, "like many other databases, uses its weakest isolation level ... by default". Both are from 2012 to 2013 | |
| 7 | Scattered disk writes can become writes at the end of one file, a log | Before you read | supported | `content/blocks/one-machine.md` says this | |
| 8 | Each call to a database is a wait for your code | Before you read | supported | `content/blocks/one-request.md`, the hop-by-hop figure | |
| 9 | Each change is flushed to the log before the database replies "committed" | Before you read; How it works | supported | `content/blocks/how-databases-work.md`; PostgreSQL tutorial: "logged in permanent storage (i.e., on disk) before the transaction is reported complete" | |
| 10 | A transaction ends in a commit or an abort | In plain words | supported | Gray: "exactly one of two outcomes: committed or aborted" | |
| 11 | The bank example: 50 in each account, a transfer of 40 | In plain words | own inference | Listed as ours, "on the pattern of Berenson's examples". Berenson's H1 is a transfer of 40 between two balances of 50 | |
| 12 | Figure `all-or-nothing.svg`, its alt text and caption: commit gives 10 and 90, abort or crash gives 50 and 50, the half-done state is never left or shown | In plain words | supported | Arithmetic holds. PostgreSQL tutorial for both halves | |
| 13 | Four promises, known by their initials as ACID | In plain words | supported | Mattis transcript: "ACID ... atomicity, consistency, isolation, and durability". Bailis 2013 uses "I" and "C" in ACID. The page claims nothing about the word's origin | |
| 14 | Atomicity: all of the changes happen, or none | In plain words | supported | Gray, abstract; PostgreSQL tutorial | |
| 15 | Consistency: from one state that satisfies your rules to another; the rules are yours | In plain words | supported | Gray: "Transactions preserve the system consistency constraints"; Berenson, section 2.1 | |
| 16 | This is not the consistency of copies of data | In plain words | own inference | Listed as ours. No listed source states the contrast in a sentence; checked in Bailis's two posts, the 2014 paper and Kleppmann's abstract | |
| 17 | Isolation; its full form equals some one-at-a-time order and is called serializable | In plain words | supported | PostgreSQL "Transaction Isolation", first paragraph; Bailis 2013 | |
| 18 | Durability: once acknowledged, the change survives a crash | In plain words | supported | PostgreSQL tutorial: "completed and acknowledged ... won't be lost even if a crash ensues" | |
| 19 | Jim Gray set out the mechanism in a 1981 paper | The log | supported | The paper is dated June 1981 | |
| 20 | A log record carries the transaction's name, the item, old value and new value | The log | supported | Gray's list of record fields | |
| 21 | The commit is itself a record written to the log | The log | supported | Gray: "transaction commit is signaled by writing the commit record to the log" | |
| 22 | To abort, go through the transaction's records and put each old value back | The log | supported | Gray: "to undo a transaction, one undoes each action i[n] its log" | |
| 23 | After a crash it redoes the changes of every committed transaction and undoes the incomplete ones | The log | supported with a wording fix | Gray's redo is conditional: "In the event that the current state of an object is lost". PostgreSQL: "changes that have not been applied to the data pages can be redone" | Replace the sentence with: "After a crash it redoes committed changes that were lost, and undoes the changes of transactions that were incomplete." |
| 24 | So the transfer is durable once its commit record is on disk, and atomic because an uncommitted one is undone | The log | supported | Follows from claims 21 to 23 | |
| 25 | The log does nothing for two transactions both in flight | Isolation | own inference | Listed as ours. Holds; no listed source states it | |
| 26 | The anomaly names and the examples come from a 1995 paper by Berenson and five co-authors, Gray among them, that criticised the standard | Isolation; Read next | supported with a wording fix | Six authors, 1995, Gray among them: correct. But the paper says dirty read, non-repeatable read and phantom are the standard's own three phenomena | Replace "Their names, and the examples these are modelled on, come from" with "Three of the names are the SQL standard's. The other two, and the examples these are modelled on, come from". In "Read next" replace "Where the anomaly names and snapshot isolation come from." with "Where two of the anomaly names and snapshot isolation come from." |
| 27 | Dirty read: a reader mid-transfer sees 10 and 50, a total of 60, not 100 | Isolation | supported | Berenson, history H1: "T2 reads an inconsistent state where the total balance is 60" | |
| 28 | Non-repeatable read: reads 50, the transfer commits, reads 10 | Isolation | supported | Berenson, P2 and A2. Amounts listed as ours | |
| 29 | Lost update: two deposits of 20 and 30 both read 50; 70 then 80; should be 100 | Isolation | supported | Berenson, P4 and H4. Arithmetic holds. Amounts listed as ours | |
| 30 | Phantom: two rows, a third account opens, the same query returns three | Isolation | supported | Berenson, P3; PostgreSQL's definition of phantom read | |
| 31 | Write skew: either account may go negative if the sum does not; two withdrawals of 90; minus 40 each, minus 80 | Isolation | supported | Berenson, H5 and the paragraph after A5B: balances "allowed to go negative as long as the sum ... remains non-negative"; H5 writes minus 40 to each of two balances of 50. Arithmetic holds | |
| 32 | Figure `lost-update.svg`, alt text and caption | Isolation | supported | Steps in order: T1 reads 50, T2 reads 50, T1 writes 70 and commits, T2 writes 80 and commits. This is Berenson's P4 with the roles swapped. The final value and the "should be 100" hold. The alt text and the `desc` in the file agree with the drawing. Read committed lets it through and snapshot isolation stops step 4, as the table says | |
| 33 | Figure `write-skew.svg`, alt text and caption | Isolation | supported | Steps in order: both read 100, T1 writes A as minus 40 and commits (total 10), T2 writes B as minus 40 and commits (total minus 80). The running totals hold. No row has two writers, so first-committer-wins lets both commit; this is Berenson's A5B. Only the table's serializable row rules it out, as the page says | |
| 34 | The two transactions change different rows, so a check for two writers of one row sees no conflict | Isolation | supported | Ports and Grittner, section 2: "the two transactions modify different rows and thus do not conflict" | |
| 35 | The standard names four levels; serializable is defined as above, the others by three anomalies; lost update and write skew are not in its table | Levels | supported | Berenson, section 1 and Table 1. Note: PostgreSQL's manual, also listed, shows a fourth column, "serialization anomaly", in its version of the table. The count of three rests on Berenson | |
| 36 | Snapshot isolation is described by Berenson and not named by the standard; reads see committed data as of the start; a commit succeeds only if no concurrent committed transaction wrote what this one wrote | Levels | supported | Berenson, section 4.2, "First-committer-wins" | |
| 37 | Table, read committed: rules out dirty read; lets through non-repeatable read, lost update, phantom, write skew | Levels | supported | Berenson, Table 4, row READ COMMITTED: P1 "Not Possible"; P4, P2, P3 and A5B "Possible". Read legibly with layout-preserving extraction | |
| 38 | Table, repeatable read as the standard defines it: rules out dirty and non-repeatable read; lets through phantom; silent on lost update and write skew | Levels | supported with a wording fix | Berenson, Table 1 for the first two cells. For the last, see F6 | See F6 |
| 39 | Table, snapshot isolation: rules out dirty read, non-repeatable read, lost update, and phantom as the standard words it; lets through write skew | Levels | supported | Berenson, Remark 10 ("preclude anomalies A1, A2 and A3"); "First-committer-wins prevents lost updates"; Table 4, row Snapshot: phantom "Sometimes Possible", write skew "Possible" | |
| 40 | Table, serializable: rules out all five | Levels | supported | Berenson, Table 4, last row; PostgreSQL manual | |
| 41 | What a database does under each name differs | Levels | supported | Hermitage's results table | |
| 42 | A shared lock before reading, an exclusive lock before writing; two locks conflict if either is exclusive; the later request waits | Locks | supported | Berenson, section 2.3; Gray: "If the object is already locked, then the requestor waits" | |
| 43 | If every transaction locks what it touches and takes no new lock after releasing one, the outcome is serializable | Locks | supported | Berenson: "well-formed two-phase locking guarantees serializability" | |
| 44 | The weaker levels release read locks early; read committed holds one only while it reads | Locks | supported with a wording fix | Berenson, Table 2, quoted in F7 | See F7 |
| 45 | Several versions of a row; a reader gets the version committed as of its snapshot; the quotation | Versions | supported | PostgreSQL "Introduction" to concurrency control. The quotation is exact | |
| 46 | A snapshot per statement gives read committed; one per transaction gives snapshot isolation | Versions | supported | PostgreSQL "Transaction Isolation", sections 13.2.1 and 13.2.2 | |
| 47 | In PostgreSQL a second writer of a row waits; at repeatable read it is rolled back if the first commits | Versions | supported | Same page: "will be rolled back with the message ... could not serialize access due to concurrent update" | |
| 48 | PostgreSQL's serializable level tracks which transactions read data a concurrent one wrote and aborts one on a dangerous pattern | Versions plus a check | supported | Ports and Grittner, section 3: the "dangerous structure" | |
| 49 | Ports and Grittner built it and say the check sometimes aborts a harmless transaction | Versions plus a check | supported | Same: "it may have false positives" | |
| 50 | InnoDB detects a deadlock and aborts one of the two | What it costs | could not verify | MySQL manual refused the request | See F2 |
| 51 | Under locks a request waits; PostgreSQL waits with no time limit unless a deadlock is found, so an open transaction blocks others | What it costs | supported | PostgreSQL "Explicit Locking", 13.3.4: "will wait indefinitely ... (e.g., while waiting for user input)" | |
| 52 | The MySQL manual says the application must be ready to retry | What it costs | could not verify | MySQL manual refused the request | See F2 |
| 53 | Deadlock: two transfers update the same two rows in opposite orders; PostgreSQL detects it and aborts one | What it costs | supported | PostgreSQL 13.3.4, the example with two account rows | |
| 54 | PostgreSQL's manual says the application must be ready to run the transaction again | What it costs | supported | "must be prepared to retry transactions due to serialization failures"; for deadlocks, "can be handled on-the-fly by retrying" | |
| 55 | The retry repeats the whole transaction; anything read in the failed attempt must be discarded | What it costs | supported | "retry the whole transaction from the beginning"; "must not depend on results read during a transaction that later aborted" | |
| 56 | If the transaction also did something outside the database, the retry does it again | What it costs | own inference | Listed as ours. Holds | |
| 57 | Oracle's manual warns that many applications at serializable can seriously reduce throughput; SQL Server's says to use serializable only when necessary | What it costs | supported | Oracle 19c Concepts: "running many applications in serializable mode can seriously compromise application throughput". Microsoft: "Because concurrency is lower, use this option only when necessary" | |
| 58 | PostgreSQL's default is read committed (manual for version 19, read December 2026) | Rough numbers | supported | "Read Committed is the default isolation level in PostgreSQL". The page title says version 19 | |
| 59 | MySQL InnoDB's default is repeatable read (manual for 8.4) | Rough numbers | could not verify | MySQL manual refused the request. Jepsen's MySQL report, which this check did read, says "MySQL Repeatable Read, the default isolation level" of 8.0.34 | See F2 |
| 60 | Oracle's default is read committed (manual for 19c) | Rough numbers | supported | "Oracle Database offers the read committed (default) and serializable isolation levels" | |
| 61 | SQL Server's default is read committed built with locks (page for SQL Server 2022, updated November 2026) | Rough numbers | supported with a wording fix | "This option is the SQL Server default"; READ_COMMITTED_SNAPSHOT off is "the default on SQL Server". Page metadata: updated 2026-11-02. The page's link carries no version and now opens the SQL Server 2025 view. This check read both views; they agree | Replace "(page for SQL Server 2022, updated November 2026)" with "(page updated November 2026; its views for SQL Server 2022 and 2025 agree)" |
| 62 | The same page says Azure SQL Database turns on a version-based read committed by default | Rough numbers | supported | "READ_COMMITTED_SNAPSHOT ON is the default on Azure SQL Database" | |
| 63 | SQLite is serializable, by allowing one writer at a time | Rough numbers | supported | "SQLite implements serializable transactions by actually serializing the writes. There can only be a single writer" | |
| 64 | SQLite's page is undated | Rough numbers; ledger | not supported | The page ends "This page was last updated on 2022-04-18" | See F4 |
| 65 | Bailis and colleagues surveyed the documentation of 18 databases as of January 2013, for a 2014 paper; three serializable by default, eight not offering it | Rough numbers | supported with a wording fix | Table 2's caption: "as of January 2013"; text: "only three out of 18 ... and eight did not provide serializability as an option at all". Neither the paper nor the post says "documentation"; the paper says "surveyed the default and maximum isolation guarantees" | Replace "surveyed the documentation of 18 databases" with "surveyed the default and strongest isolation levels of 18 databases" |
| 66 | The versions are old, among them MySQL 5.6 and Oracle 11g | Rough numbers | supported | Both are rows of Table 2 | |
| 67 | Ports and Grittner: less than 7% against snapshot isolation, their own benchmarks, version 9.1, 2012; read in the abstract only | Rough numbers | supported | Abstract: "a performance cost of less than 7% relative to snapshot isolation" | |
| 68 | No current, sourced figure was found for commit time, waits, deadlocks, or the share retried at serializable in general | Rough numbers | supported with a wording fix | True as worded, because of "current" and "in general". But two listed sources hold figures the reader is not told of. Gray: "waits seem to be rare (one transaction in 1000 [Beeri])". Ports and Grittner, section 3: "the workloads we evaluate in Section 8 have a serialization failure rate well under 1%" | Replace the paragraph with: "**No trustworthy number.** We print no general figure for how long a commit takes, how often transactions wait or deadlock, or what share must be retried at serializable. Our sources hold two, both too narrow to generalise: Gray in 1981 cites about one transaction in 1,000 waiting, and Ports and Grittner report a serialization failure rate well under 1% in their 2012 benchmarks." |
| 69 | Hermitage is a test suite Martin Kleppmann started in 2014 to pin down what databases mean by their level names | How it fails | supported | README, first paragraphs. The year is from the README's link to his post of November 2014 and from Jepsen's "Kleppmann's 2014 Hermitage" | |
| 70 | Jepsen tests databases against the guarantees they claim | How it fails | supported | Both Jepsen reports do exactly this | |
| 71 | PostgreSQL's "repeatable read" is snapshot isolation, as its own manual says | How it fails | supported | "implemented using a technique known ... as Snapshot Isolation"; Hermitage's table; Jepsen 2020 | |
| 72 | It lets write skew through | How it fails | supported | Hermitage: G2-item not prevented at PostgreSQL "repeatable read"; the manual's own example in 13.2.3; Jepsen 2020 on version 12.3 | |
| 73 | MySQL's default "repeatable read" lets a lost update through; Jepsen showed it on 8.0.34 in December 2023 and listed it as unresolved | How it fails | supported | Report dated 2023-12-19; section 3.3; the summary table marks "Lost update at Repeatable Read" as "Unresolved". Hermitage's P4 cell agrees | |
| 74 | Oracle's "serializable" behaves as snapshot isolation in Hermitage's tests, and Ports and Grittner said the same in 2012 | How it fails | supported with a wording fix | Hermitage's table: Oracle "serializable" is "snapshot isolation". Ports and Grittner: "as they still do in the Oracle DBMS". The version and date are missing | See F3 |
| 75 | Oracle's manual does not use those words | How it fails | supported | The whole text of the 19c chapter was searched: "snapshot isolation" does not occur | |
| 76 | None of these raises an error; Ports and Grittner write that such anomalies typically appear as silent data corruption, found much later and hard to reproduce | How it fails | supported with a wording fix | Their sentence is about snapshot isolation only: "snapshot isolation anomalies ... typically manifest themselves as silent data corruption". "Much later" is "in many cases" | Replace "such anomalies typically appear as silent data corruption, found much later and hard to reproduce" with "anomalies under snapshot isolation typically appear as silent data corruption, often found much later and hard to reproduce" |
| 77 | June 2020: Jepsen reported that PostgreSQL 12.3, on one machine with no crash and no network fault, committed serializable transactions that no one-at-a-time order explains | How it fails | supported | Report dated 2020-06-12: "on a single PostgreSQL instance were not, in fact, serializable"; "our findings here do not require process crashes" | |
| 78 | With three concurrent transactions the conflict check could blame the wrong one | How it fails | supported | "given three concurrent transactions ... flagging the wrong transaction" | |
| 79 | The code had been essentially untouched since 2011; confirmed in five versions | How it fails | supported | "essentially untouched since the introduction of serializable snapshot isolation in 2011"; 9.5.22, 10.13, 11.8, 12.3 and 13 | |
| 80 | A 2017 study by Warszawski and Bailis of Stanford examined 12 self-hosted shop applications and found 22 flaws, such as overspending a gift voucher by sending requests at once | How it fails | supported | ACIDRain abstract and section 1; the "Voucher Invariant" paragraph | |
| 81 | In 17 the whole operation was not inside one transaction; those happen even at the strongest level | How it fails | supported | "17 vulnerabilities, due to incorrect transaction usage, manifest even under the strongest transactional guarantees" | |
| 82 | Nirvana, 2024: serializable, up to 30 retries; over 1 million requests, 1.9 million serialization errors, about 1,000 transactions failing every retry, on the first day | How it fails | supported | Post dated January 25, 2024: "over 1M requests and ... 1.9M serialization errors"; "approximately 1000 transactions failed completely" | |
| 83 | Many transactions updated the same row; later a scan of a ten-row table marked the whole table as read | How it fails | supported | "they all try to update the same resource row concurrently"; "SeqScan on the resources table ... (about ten rows)"; PostgreSQL manual: a sequential scan needs "a relation-level predicate lock" | |
| 84 | In "the same Jepsen report" MySQL lost no committed transaction at its default flush setting and lost data when set to flush only periodically | How it fails | supported with a wording fix | Jepsen MySQL 8.0.34, discussion: default setting of 1, "did not result in the loss of committed transactions"; at 0, "fsynced only once every n seconds and we observe data loss". The report meant is not the one last named | See F8 |
| 85 | No first-party account was found of a double spend with a weak level named as the cause | How it fails | supported | Nothing in the page's sources contradicts it. The exchange statement quoted in ACIDRain names no level and is second-hand | |
| 86 | PostgreSQL's manual says snapshot isolation may be called repeatable read: the standard sets minimum protections | Going deeper | supported | "specifically allowed by the standard, which only describes the minimum protections" | |
| 87 | Jepsen 2020: weaker than repeatable read as later formalised; the standard is ambiguous enough to permit the name | Going deeper | supported | "weaker than repeatable read, at least as defined by Berenson, Adya, Bailis, et al. This is not necessarily wrong: the ANSI SQL standard is ambiguous" | |
| 88 | Snapshot isolation and lock-based repeatable read each allow something the other forbids | Going deeper | supported | Berenson, Remark 9 | |
| 89 | Berenson calls "three anomalies ruled out means serializable" a common misconception; write skew is the counter-example | Going deeper | supported | "a common misconception that disallowing the three phenomena implies serializability"; Remark 10 with H5 | |
| 90 | Bailis ties consistency to isolation | Going deeper | supported | 2013 post: "Without serializability, ACID, particularly consistency, is generally not guaranteed" | |
| 91 | "We infer" that arithmetic inside one `UPDATE` is not lost while a value read first and written back can be | Going deeper; own-reasoning list | not supported | As a fact it holds. As "ours" it does not: see F1 | See F1 |
| 92 | An `UPDATE` that finds its row changed by a committed transaction re-checks its condition against the new version | Going deeper | supported | PostgreSQL 13.2.1: "The search condition of the command (the WHERE clause) is re-evaluated" | |
| 93 | Hermitage marks PostgreSQL's read committed as not preventing lost update | Going deeper | supported | Table, P4 cell; test file, on version 9.3.5 | Folded into F1 |
| 94 | Bailis: the anomalies are race conditions and need concurrency; his conjecture about low traffic | Going deeper | supported | 2014 post: "really just different kinds of race conditions"; "these are still conjectures" | |
| 95 | A transaction across several machines needs more than one log | Going deeper | supported | Gray: "Multiple logs frequently arise in distributed systems" | |
| 96 | Self-check 1 and its answer | Check yourself | own inference | Listed as ours. Agrees with claims 14 to 18 and 6 | |
| 97 | Self-check 2 (the clinic) and 3 (the points) and their answers | Check yourself | own inference | Listed as ours. The clinic follows Ports and Grittner's two doctors, as the list says. The answers agree with claims 72 and 73 | |
| 98 | Ledger: Mattis's remark "lies behind our 'weaker than you assume'" | Sources | not supported | The phrase is not on the page | See F5 |
| 99 | Read next: PostgreSQL page about 4,000 words; Jepsen report about 3,000 words | Read next | supported | Counted: about 3,800 and about 3,000 | |
| 100 | Read next: Berenson, "about 10 dense pages", "two tables did not extract cleanly" | Read next | supported with a wording fix | The linked file is 13 pages. Both tables are legible with layout-preserving extraction | Replace "(about 10 dense pages)" with "(13 dense pages)" and "Read in full; two tables did not extract cleanly." with "Read in full." |
| 101 | Read next: Hermitage, table and legend read; Kleppmann's talk at Strange Loop 2015, abstract only | Read next | supported | README; the speaker's page: "St. Louis, Missouri, US, 26 Sep 2015" | |
| 102 | Ledger preface: the PostgreSQL manual at the `current` address was version 19 | Sources | supported | Page titles say "Documentation: 19" | |
| 103 | The 1983 paper could not be opened, and the page says nothing of where the word ACID comes from | Sources | supported | The publisher answered 403 to this check too. The page makes no claim of origin | |
| 104 | Cahill's paper and thesis not opened; the exchange's statement left out; two books not opened and nothing rests on them | Sources | supported | Consistent with the research log and with the page: none of the four is used | |

## Ledger findings

- **Access levels.** Every row's level matches the research log. Nothing on
  the page rests on a source at `model memory` or `secondary summary`. No talk
  is implied to have been watched: the Mattis row says "video not watched" and
  the Kleppmann row says "abstract only".
- **Berenson row.** Its note "Table 2 was read row by row from scrambled text
  and Table 4 was not legible; nothing rests on Table 4" can be replaced. The
  fact checker read both tables legibly on 2026-12-24 with layout-preserving
  text extraction. Table 4 agrees with every cell of the page's table that it
  covers (claims 37, 39, 40) and is the basis of F6. Suggested text: "full
  text read: all five sections. Tables 2 and 4 re-read legibly by the fact
  checker, 2026-12-24".
- **Hermitage row.** Raise as in F3: the fact checker read the first lines of
  three test files and the PostgreSQL lost-update test.
- **Oracle row.** The fact checker searched the whole chapter text for the
  words "snapshot isolation" and found none, so "that the manual does not call
  its serializable level snapshot isolation" now rests on the full chapter,
  not only the parts listed.
- **Jepsen MySQL row.** The fact checker read the opening of section 3.3, the
  summary table and the discussion paragraph on crash safety. They support
  the row as written.
- **Ports and Grittner row.** The sentence on a serialization failure rate
  "well under 1%" is in section 3, inside the range the row says was read. See
  claim 68.
- **Mattis row.** See F5.
- **SQLite row.** See F4.
- **MySQL rows.** See F2.
- **"Our own reasoning" list, checked in both directions.** Seven of the eight
  bullets hold as ours: no listed source states them. One does not: the
  inference under "One statement or two" (F1). In the other direction, no
  statement of our own reasoning was found on the page that is missing from
  the list. Claim 24 and claim 95 read like inferences but are supported by
  Gray directly.
- **"We could not source" statements.** Claims 68, 85, 103 and 104. Three hold
  as written. Claim 68 holds only through its qualifiers and should disclose
  the two figures the sources do contain.
- **Honesty rules.** No copied text beyond one short marked quotation. No
  figure copied. No invented number: every number on the page was found in its
  source with its conditions. The incident accounts are first-party (Nirvana)
  or the tester's own report (Jepsen); the study by Warszawski and Bailis is
  presented as a study, not an incident.

## Link findings

- All internal links resolve, and each link text matches the target's title.
- External links: 21 of 23 answer 200 and point to what the page says.
- The two MySQL manual links answered 403 to this check (see above).
- The Microsoft link has no version in it and now opens the view for SQL
  Server 2025, not 2022. See claim 61.
- The link text "Watch" for Kleppmann's talk leads to the speaker's page,
  which links to the video. Acceptable.

## What could not be checked and why

- The two MySQL manual pages: the site refused. Claims 50, 52 and 59.
- Pictures inside sources (Jepsen's anomaly diagrams, Berenson's Figure 2 as a
  drawing, Nirvana's images): not seen.
- The date of Hermitage's Oracle tests: the test file gives a version and no
  date. The repository's history was not examined.
- Whether anything has changed in MySQL since Jepsen's 2023 "Unresolved": the
  page claims only what the report listed, so nothing rests on this.
- The benchmark sections of Ports and Grittner: not read beyond the two
  sentences quoted under claim 68.
