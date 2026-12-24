# Fact check 1: how-databases-work

Page: `content/blocks/how-databases-work.md`, with the four pictures under
`content/assets/how-databases-work/`. Checked 2026-12-24.

**Verdict: FAIL**

Three things block a pass.

1. **One claim is not supported.** The page says "We call that number the
   fan-out" and the "Our own reasoning" list says "The word 'fan-out'.
   Petrov's word is branching factor." Petrov's transcript uses "fan-out"
   twice, once as a gloss on branching factor. A listed source states it, so
   it is not ours (claim 31).
2. **Six claims, and one read-next pick, could not be verified and are not
   labelled.** Everything credited to Markus Winand. The robots file of his site disallows four
   named AI clients (`Google-Extended`, `GPTBot`, `ChatGPT-User`, `CCBot`).
   My instructions and `docs/sources.md` treat a robots file that refuses AI
   clients as a refusal, so I did not request any page of the site. See
   "The Winand ruling" below: the owner may read the file differently, and
   the fixes are written so that either ruling can be applied at once.
3. **One ledger row names a source that does not contain its claim.** The
   SQLite page size of 4,096 bytes is not on the "Database File Format" page.
   It is on "Architecture of SQLite" (claim 52).

Everything else on the page held against the sources. The write-path
picture's step order matches the PostgreSQL manual. The label "More files:
slower reads" is supported. The B-tree arithmetic is right and is labelled
as ours. No claim rests on the two paid books or on Comer's survey.

## Counts

| Verdict | Count |
|---|---|
| supported | 55 |
| supported with a wording fix | 10 |
| not supported | 1 |
| could not verify | 6 |
| own inference (reasoning holds; one is unlabelled, claim 48) | 6 |
| Total | 78 |

## The Winand ruling

The file at the root of `use-the-index-luke.com` reads, in full: a sitemap
line, then `Disallow: /` for `Google-Extended`, `GPTBot`, `ChatGPT-User` and
`CCBot`. There is no wildcard rule and no Anthropic client is named.

- **Reading A (the one I applied).** The author refuses AI clients. Under
  `docs/sources.md` the pages are not fetched, text already fetched is
  deleted, and nothing from it is used. The research notes for this page do
  not record a robots check for this site. Apply the fixes marked **W**
  below; each replaces the Winand sentence with one I verified in another
  listed source, at the same length or shorter.
- **Reading B.** The file refuses four named clients and not this one. If the
  owner rules this way, record the ruling in `docs/sources.md`, and a second
  check must open the five pages, because I did not. The **W** fixes are
  then optional, except claims 31 and 33, which stand under either reading.

## Claims

"PG" is the PostgreSQL manual at the `current` address, which served version
19. Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A change is added to the end of a log and forced to disk before "done"; data files catch up later | Short version, 25-27 | supported | PG Write-Ahead Logging, first paragraph; PG Asynchronous Commit, second paragraph ("the server waits for the transaction's WAL records to be flushed to permanent storage before returning a success indication") | none |
| 2 | The index is most often a B-tree, a shallow tree of fixed-size pages | 27-29 | supported | MySQL, Physical Structure: InnoDB indexes other than spatial ones are B-trees; PG Indexes Introduction: "walk a few levels deep into a search tree" | none |
| 3 | "A handful of page reads"; "every structure that speeds a read is paid for on each write"; a database is a log plus structures | 22-31, summary | own inference | Labelled in the list. Reasoning holds. See claim 76 for the list wording | none |
| 4 | What the two earlier pages established | 35-39 | supported | `one-machine.md` lines 89-94 and 213-215; `one-request.md` line 167 | none |
| 5 | Plain definitions of write, read, commit, flush | 46-47, 53, 76 | own inference | Labelled | none |
| 6 | PG's promise: committed data "must be stored" where it survives power cut, OS crash and hardware failure, short of losing the storage | 48-51 | supported with a wording fix | PG Reliability, first paragraph: "should be stored in a nonvolatile area that is safe from power loss, operating system failure, and hardware failure (except failure of the nonvolatile area itself, of course)" | "must be stored" to "should be stored" |
| 7 | PostgreSQL is "a widely used open-source relational database" | 48 | supported | postgresql.org "About" page (not in the ledger): "open source object-relational database system". General introduction, no ledger row needed | none |
| 8 | With no preparation, finding one row means reading every row: a full table scan | 53-55 | supported | PG Indexes Introduction: "scan the entire test1 table, row by row"; SQLite Query Planning, "full table scan" | none |
| 9 | SQLite is "a small database engine that runs inside an application" | 55-56 | supported | sqlite.org "About" page (not in the ledger): "in-process library", "does not have a separate server process", "Small" | none |
| 10 | 7 million rows: a scan "might read megabytes" to find one 8-byte number | 56-57 | supported | SQLite Query Planning, section on tables without indexes | none |
| 11 | An index is a separate structure holding a sorted copy of the indexed values, each with a reference to its row | 59-60 | supported | PG Index-Only Scans, first paragraph: "each index is stored separately from the table's main data area"; restriction 1: a B-tree stores the original value; PG B-Tree Structure: leaf entries "point to table rows" | none |
| 12 | PG's manual compares an index to the index at the back of a book | 60-62 | supported | PG Indexes Introduction, third paragraph | none |
| 13 | Winand makes the same comparison; he wrote the free web guide "Use The Index, Luke" | 61-62 | could not verify | Site not requested (robots) | **W:** "PostgreSQL's manual compares it to the index at the back of a book." |
| 14 | Picture `three-parts.svg`, its alt text and caption | 64-66 | supported | Follows from claims 1, 11, 17. The line "More indexes: faster reads" holds only for queries that can use them; not worth a round | none |
| 15 | A write sits in the OS cache, perhaps a controller's, and the drive's; some lose contents on power failure | 72-75 | supported | PG Reliability, paragraphs 2 to 4 | none |
| 16 | The OS offers `fsync`, which forces its cache to the device | 75-76 | supported | PG Reliability says the OS gives "a way to force writes from the buffer cache to disk" and does not name the call; PG Write-Ahead Logging names it ("one fsync of the WAL file") | none |
| 17 | SQLite says a flush "takes a lot of time" | 76-77 | supported | SQLite Atomic Commit, section on flushing the rollback journal: "This step also takes a lot of time, since writing to nonvolatile storage is normally a slow operation." Said of one flush step | none |
| 18 | Setting the problem out as two bad options | 79-81 | own inference | Labelled. Both facts are in PG Write-Ahead Logging and PG Asynchronous Commit | none |
| 19 | The log-first rule: data files change only after the log records are flushed | 85-88 | supported | PG Write-Ahead Logging, first paragraph | none |
| 20 | 2007 survey by Hellerstein, Stonebraker and Hamilton: the commit log record is flushed before the commit returns | 88-91 | supported | Survey, section on the log manager, rule 3. PG Asynchronous Commit says the same of PostgreSQL | none |
| 21 | At commit only the log is flushed; after a crash the log is read and the missed changes redone | 93-95 | supported | PG Write-Ahead Logging, first and third paragraphs | none |
| 22 | Cheaper because the log is written in order and one flush can commit many transactions | 97-99 | supported | PG Write-Ahead Logging, third paragraph. The manual's condition is "many small concurrent transactions" and "may suffice"; the page's "can" keeps it. The tie to the one-machine page is ours and labelled | none |
| 23 | Checkpoint: every changed page flushed, the point marked; recovery starts from the latest; older log reused | 101-103 | supported | PG WAL Configuration, second paragraph | none |
| 24 | Picture `write-path.svg`: step order, alt text, caption, "Nothing committed is lost, because step 2 came first" | 105-107 | supported | Order checked against PG: record, then flush, then reply (Asynchronous Commit, second paragraph), then data files at a checkpoint (WAL Configuration, second paragraph), then replay from the last checkpoint. The picture is correct | none |
| 25 | The log also makes a group of changes all-or-nothing; the next step on the path is transactions | 109-110 | supported | Survey: the first rule "ensures that the actions of incomplete transactions can be undone"; `docs/topic-map.md` step 13 | none |
| 26 | Tables and indexes are stored as fixed-size pages, usually 8 kB in PostgreSQL | 114-115, 218 | supported | PG Database Page Layout, third paragraph | none |
| 27 | Sectors commonly 512 bytes; a page is 16; a power cut can leave some new and some old | 117-119 | supported | PG Reliability, paragraph on platter writes. The name "torn page" is not in any listed source (the manual says "partial page writes"); it is the common name and harmless | none |
| 28 | Defence: a full copy of the page goes in the log the first time it changes after a checkpoint | 119-121 | supported | PG WAL Configuration, fifth paragraph, when `full_page_writes` is set, the default | none |
| 29 | B-tree shape: leaf pages point to rows, pages above point one level down, one root | 125-128 | supported | PG B-Tree Indexes, "B-Tree Structure", both paragraphs | none |
| 30 | Winand: the tree is balanced, every leaf the same distance from the root | 128-129 | could not verify | Site not requested (robots) | **W:** "Petrov adds that the tree balances itself: every leaf is the same distance from the root." (Transcript: "self-balancing ... leafs ... always equidistant from the root") |
| 31 | "We call that number the fan-out", listed as ours with "Petrov's word is branching factor" | 140-141, 404 | not supported | Petrov transcript, B-Trees section: "because of the low fan-out" and "a branching factor is an amount of child pointers, like a fan-out" | Line 140: "That number is the **fan-out**." Delete the list item at 404 |
| 32 | Winand: databases put as many entries as they can in each page, often hundreds; each new level multiplies the entries | 141-143 | could not verify | Site not requested (robots) | **W:** "Petrov says the tree's height is a logarithm of the number of keys, and is the number of disk transfers a lookup needs." |
| 33 | The supposed 100 entries a page is ours | 145, 405 | supported with a wording fix | The research notes quote Winand: "every new index level supports a hundred times more entries". If that quotation is right, the hundredfold step is his and only the row counts and page reads are ours. I could not open the source | Under reading A the sentence goes with claim 32 and the list item stands. Under reading B change the list item to: "The row counts worked from Winand's hundred entries a page, the five and six page reads, and the second self-check answer." |
| 34 | 100, 10,000, 1,000,000, 100,000,000; four levels; four index pages and one table page, five reads | 145-150 | own inference | Arithmetic redone: 100^2 = 10,000; 100^3 = 1,000,000; 100^4 = 100,000,000; 4 + 1 = 5. Correct, and labelled. It assumes full pages; claim 49 says they are not, which the word "Suppose" covers | none |
| 35 | In PostgreSQL the table is stored apart from its indexes | 148-149, 296-297 | supported | PG Index-Only Scans, first paragraph | none |
| 36 | A lookup starts at the root and follows ranges down to a leaf, then fetches the row | 131-133 | supported | Petrov transcript, B-tree anatomy; PG Index-Only Scans, first paragraph | none |
| 37 | Picture `btree-lookup.svg`, alt text, caption | 135-137 | supported with a wording fix | Counts redone: 1 + 3 + 9 = 13 index pages; four pages read. But the label says "3 entries a page" and the leaf holds 13 keys (54 to 66) | In the SVG: "Illustrative: 3 entries on each upper page, not hundreds." |
| 38 | Range scan is cheap: entries sorted, leaves linked; SQLite: the next entry is often on the same page | 152-155 | supported | PG B-Tree Structure: each level is "a doubly-linked list of pages"; SQLite Query Planning: "the next row is often located on the same database page" | none |
| 39 | A B-tree changes pages in place; each write must find its leaf | 159 | supported | Petrov transcript: "B-Trees first have to locate the data" | none |
| 40 | The LSM tree defers that work and does it in batches | 159-161 | supported | O'Neil and others, abstract: "defers and batches index changes" | none |
| 41 | Bigtable, Google's storage system, described one in a 2006 paper | 161 | supported | Bigtable, related work: its memtables and SSTables are "analogous to" the LSM tree; "OSDI 2006" on each page | none |
| 42 | Write to a log, then a sorted table in memory; at a set size written as one sorted file never changed; versions of a key in several files; delete as a marker; a read merges; compaction merges files and drops replaced versions | 163-168 | supported | Bigtable, tablet serving and compactions; Petrov transcript, LSM section ("multiple versions ... for the same key located in the several different files", "tombstones", "discards the old data") | none |
| 43 | Picture `lsm-tree.svg`, alt text, caption, and the label "More files: slower reads" | 170-172 | supported | Petrov transcript: "reads will be getting more and more and more expensive because we will have to merge more and more data files"; Bigtable: reads "might need to merge updates from an arbitrary number of SSTables" | none |
| 44 | Petrov, a Cassandra committer, in a 2018 talk: LSM writes need no random disk access | 174-175 | supported | InfoQ page: "Apache Cassandra committer", QCon San Francisco 2018; transcript: "do not require random IO" | none |
| 45 | SQL says what and not how; PostgreSQL's planner costs each plan and picks the cheapest | 179-181 | supported | SQLite Query Planning, overview; PG Using EXPLAIN: the total cost "is this number that the planner seeks to minimize" | none |
| 46 | Index fetches cost much more than reading in order; 10,000 rows; 7,000 scans the table; 100 rows, or one, uses the index | 183-186 | supported | PG Using EXPLAIN, basics: "Fetching rows separately is much more expensive than reading them sequentially"; the three example plans. The 100-row plan is a bitmap index scan | none |
| 47 | Statistics gathered by sampling; "always approximate even when freshly updated" | 188-190 | supported | Quotation: PG Statistics Used by the Planner, single-column statistics. The sampling sentence is in PG Using EXPLAIN ("taken from a randomized sample of the table"), not in the part of the statistics page the ledger says was read. See ledger findings | none on the page |
| 48 | A wrong estimate gives a wrong plan with no change to the query | 190-191 | own inference | Not in the list, but both incidents show it. Holds | none |
| 49 | Link and title of the which-database page | 195-197 | supported | File exists; title matches | none |
| 50 | "Every index is updated on every write"; PG says indexes add overhead to "every change of the table"; seldom-used ones should be removed | 199-201 | supported with a wording fix | PG Indexes Introduction, last paragraph: "the system has to keep it synchronized with the table. This adds overhead to data manipulation operations." No "every". The same paragraph and PG B-Tree Indexes name heap-only updates, which touch no index | "**Every index must be kept in step with the table.** PostgreSQL's manual says this adds overhead to changes of the table, and that seldom-used ones should be removed." |
| 51 | Winand: the number of indexes is the most dominant factor in insert performance; a row can go in any block with room; an index entry belongs in one leaf, which must be found and may split | 201-204 | could not verify | Site not requested (robots). "most dominant factor" is also his wording without quotation marks | **W:** "The manual also says a table row can be stored in any page, while an index entry that does not fit its leaf forces the page to split. Petrov: the write must first find that leaf." (PG Database Page Layout, third paragraph; PG B-Tree Structure, second paragraph; transcript) |
| 52 | InnoDB index pages are between half and fifteen sixteenths full when rows arrive in random order | 205-207 | supported | MySQL, Physical Structure, third paragraph. Said of the clustered index. InnoDB is never introduced on the page; the MySQL manual's own words are "the default MySQL storage engine" | Optional, line 206: "says pages of InnoDB, MySQL's default storage engine, are between..." |
| 53 | PostgreSQL and InnoDB both allow commit without waiting; InnoDB's two relaxed settings can lose up to about a second | 208-210 | supported | PG Asynchronous Commit; MySQL, `innodb_flush_log_at_trx_commit`: settings 0 and 2, "up to one second of transactions can be lost", "not 100% guaranteed" | none |
| 54 | Compaction writes the same data again | 211-212 | supported | RocksDB Tuning Guide, worked example | none |
| 55 | Page sizes: SQLite 4,096 bytes by default; InnoDB 16 KB by default | 218-219 | supported with a wording fix | InnoDB: MySQL, Physical Structure. SQLite: the cited "Database File Format" page gives only the range 512 to 65536 and never the default. "Architecture of SQLite" says "The default page_size is 4096 bytes" | Ledger row, not the page. See ledger findings |
| 56 | Winand: indexes with millions of records have a depth of four or five; six is hardly ever seen; he names no engine | 220-222 | could not verify | Site not requested (robots) | **W:** "**Depth.** No source we could check gives one. Our four levels rest on the supposed 100 entries a page." |
| 57 | (345 × 1.0) + (10,000 × 0.01) = 445; one row through the index costed at 8.30; "the units are estimated page fetches, not time" | 223-226 | supported with a wording fix | PG Using EXPLAIN. Arithmetic redone: 345 + 100 = 445. The manual: "arbitrary units"; by tradition `seq_page_cost` is 1.0 and the rest are set relative to it | "The units are arbitrary, set so that one page read in order costs 1.0; they are not time." |
| 58 | RocksDB, an LSM engine from Meta: about 33 bytes written per byte, 1 + 2 + 10 + 10 + 10 = 33, one configuration | 227-230, 293 | supported | RocksDB Tuning Guide, level compaction example. Sum redone. The wiki address now redirects to the `meta` organisation | none |
| 59 | No engine's documentation read gives a depth for a row count; the PG parts read do not say how many entries a page holds | 232-234 | supported | Checked against every listed source I opened. None gives either. Nearest: PG B-Tree Structure, "Typically, over 99% of all pages are leaf pages", which the page could cite as a sourced reason for supposing about 100 | none required |
| 60 | No measured, dated comparison of B-tree and LSM write cost found | 234-235 | supported | None in the listed sources | none |
| 61 | GitLab.com, 24 October 2020: degraded 69 minutes for most services; an automatic job rebuilt an index and swapped it in, leaving statistics missing for it; every query using it very inefficient; rerunning statistics changed the plan | 239-244 | supported with a wording fix | GitLab issue 2885: review summary ("lead to missing table statistics for an important index which made all queries related to that index very inefficient", "69 minutes"); timeline 09:14 and 11:08. The statistics wording is right. The issue's "5 Whys" add the condition the page drops: this happens for "functional" (expression) indexes only, and "for normal indices (the majority) this isn't needed" | Line 241: "rebuilt an index on an expression and swapped it in, which left..." |
| 62 | GitLab.com is "a code hosting service" | 239-240 | supported | about.gitlab.com lists "Source Code Management"; general introduction | none |
| 63 | Neon "describes the same mechanism in its own post-mortem of 16 May 2025"; scheduled query, table of tens of millions of rows, plan changed in one region, millions of pages scanned for a couple of thousand rows; processors saturated; `ANALYZE` restored the plan | 246-251 | supported with a wording fix | Neon post dated 30 May 2025 about the outage of 16 May 2025. All the facts are there. But Neon says, under "Next steps", that it is still "understanding the exact conditions that lead to a change in execution plan", and names a wrong index chosen, not missing statistics. "Scanning millions of pages to return a couple thousand rows" is Neon's wording, unmarked | Line 246-247: "Neon, a cloud database service, describes a like failure in its post-mortem of an outage on 16 May 2025." Line 248-249: "and began scanning millions of pages for a few thousand rows." |
| 64 | Neon is "a cloud database service" | 246 | supported | Neon's own page: "Serverless Postgres" | none |
| 65 | "It shows as a busy database and a far slower query, with no deploy to blame" | 253-254 | own inference | Labelled. Holds for Neon. GitLab's own report says its incident was triggered by a change, the re-indexing job enabled that weekend, so "no deploy" is true and "nothing else changed" in the heading is loose for GitLab | none required |
| 66 | No usable index: a full scan whose cost grows with the table; PG: the planner will hardly use an index to pick 1 row of 100 | 256-259 | supported | PG Examining Index Usage: "selecting 1 out of 100 rows will hardly be" | none |
| 67 | "We read no first-party account of an outage from an index that was never created" | 259-260 | supported | No listed source is one | none |
| 68 | Winand: a range scan matching many entries visits the table once for each, scattered across blocks; rebuilding the index does not help | 262-264 | could not verify | Site not requested (robots) | **W:** "PostgreSQL's manual: matching index entries sit close together, but the rows they point to can be anywhere in the table, so fetching many of them is a lot of random access." (PG Index-Only Scans, first paragraph) |
| 69 | RocksDB slows or stops writes when flushing or compaction cannot keep up, because space and read cost would otherwise grow | 266-269 | supported | RocksDB Write Stalls, introduction and causes | none |
| 70 | Discord, a chat service, 2023: prone to falling behind on compactions; reads cost more; nodes taken out of service to catch up | 269-271 | supported | Discord post, 6 March 2023, "Our Cassandra Troubles". "prone to falling behind on compactions" is Discord's phrase, unmarked | Optional: "its Cassandra database often fell behind on compaction" |
| 71 | "We found no post-mortem of a single dated stall" | 271-272 | supported | None in the listed sources | none |
| 72 | PG: many solid-state drives do not honour a flush command by default | 274-275 | supported | PG Reliability: "many of these do not honor cache flush commands by default" | none |
| 73 | Around 2018 the project found `fsync` errors on Linux and other systems were not reported as it had assumed | 275-277 | supported | PostgreSQL wiki, Fsync Errors, introduction and research notes | none |
| 74 | "PostgreSQL now panics, stopping the server, when an `fsync` fails" | 277-278 | supported with a wording fix | Wiki: "PostgreSQL will now PANIC on fsync() failure". "Stopping the server" is not in the wiki. PG Error Handling (not in the ledger), `data_sync_retry`: by default a PANIC "on failure to flush modified data files", which "causes the database server to crash", so that it recovers from the log | "By default PostgreSQL now crashes on purpose when a flush of a data file fails, and recovers from its log." Add the ledger row given below |
| 75 | "We found no incident report in which the log itself was the cause" | 278-279 | supported | None in the listed sources | none |
| 76 | Petrov passes on a conjecture: reads, updates or "low space overhead"; bounding two sets a floor on the third. RocksDB names read, write and space amplification and calls compaction the control | 283-287 | supported with a wording fix | Transcript: "optimized for either reads, updates or memory overhead"; "setting up an upper bound for the two ... also sets a lower bound for the third one". He says "memory overhead"; RocksDB Tuning Guide, amplification factors. This conjecture is also a listed source stating the general trade, which the first "Our own reasoning" item says no source does | Line 284-285: "cheap reads, cheap updates or low memory overhead". List item, line 400: "The sources say it of indexes and of compaction; Petrov's conjecture, under Going deeper, is the nearest general statement." |
| 77 | O'Neil and colleagues, written 1995: argued from the disk costs of the day; lookups needing an immediate answer lose efficiency in some cases | 289-292 | supported | Paper, abstract ("indexed finds requiring immediate response will lose I/O efficiency in some cases") and introduction ("now in 1995") | none |
| 78 | Rows and columns; InnoDB keeps the row in the leaves of the primary key's tree and other indexes look it up a second time; the three self-check answers; the three read-next picks other than Winand's | 296-354 | supported | Survey, column store paragraph ("a big problem for OLTP, but not a major issue for append-mostly databases"); MySQL, Clustered and Secondary Indexes. Self-check 2 redone: 100^5 = 10,000,000,000; 5 + 1 = 6. Petrov's talk is 49:02 on the InfoQ page | none |

Own inference rows also cover: the lookup picture's keys (claim 37 for its
one label), the second and third self-check answers (labelled), and "Take the
mechanism, and measure before believing a ranking" (labelled, holds). They
have no rows of their own.

## The "Our own reasoning" list, both directions

Listed as ours but stated by a listed source:

- **"The word 'fan-out'."** Petrov uses it. Remove (claim 31).
- **"The supposed 100 entries a page."** By the research notes' own
  quotation, Winand states the hundredfold step (claim 33).
- **The general form of the first item.** Petrov's conjecture is a general
  statement of the trade (claim 76). One clause fixes it.

Ours but not listed (none is wrong):

- "A wrong estimate gives a wrong plan, with no change to your query."
- The name "torn page".
- If the **W** fixes are applied: that roughly 100 entries a page is a fair
  supposition.

The third self-check scenario (no deploy, processors at 100%, a query going
from milliseconds to timing out) is close to the PlanetScale post in the
research notes, which is not in the ledger. Neon's post supports each part
(saturated processors, milliseconds with the right index), so the list's
"drawn from the two incidents" is tenable. No fix required.

## Ledger findings

1. **SQLite, Database File Format, "The 4,096 byte default page".** The page
   does not state a default. Replace the row's link and title with
   `[Architecture of SQLite](https://www.sqlite.org/arch.html)`, access
   "partial read: the overview and the B-tree and page cache sections" (the
   research log has it as W19). I read the passage.
2. **Markus Winand.** Under reading A the row becomes: access `could not
   access`: "the site's robots file refuses AI clients; text fetched before
   that was noticed supports nothing", used for nothing. The read-next pick
   at lines 340-343 then loses "We read the prose; its figures were not
   seen." Either drop the pick or end it "Listed on its standing; we did not
   read it." The closing paragraph gains his name beside Comer's.
3. **PostgreSQL wiki, Fsync Errors, "undated".** The page footer says it was
   last edited on 5 July 2023. Use "last edited 2023".
4. **Statistics Used by the Planner, "Statistics from a sample".** That
   sentence is in Using EXPLAIN. Move "statistics from a sample" to the
   Using EXPLAIN row.
5. **New row needed if the fix to claim 74 is taken:** PostgreSQL manual,
   `[Error Handling](https://www.postgresql.org/docs/current/runtime-config-error-handling.html)`,
   version 19, 2026, partial read: the entry on `data_sync_retry`. Used for:
   the server crashing on a failed flush.
6. **Discord.** The access cell reads "full text read for the earlier page on
   choosing a database; the passage on compactions reread for this page".
   The research log for this page says `partial read (this session)` and
   the earlier log says `full text read`. The cell is truthful and follows
   the wording already published on `one-machine`. It passes. It would be
   plainer led by this page's level: "partial read: the passage on
   compactions (read in full for the earlier page on choosing a database)".
7. **GitLab.** I read the whole issue body, including the incident response
   analysis, the "5 Whys", lessons and corrective actions; comments not
   read. The level may be raised to "full text read of the issue body;
   comments not read (fact checker, round 1)".
8. **Petrov.** I read the transcript continuously from the section on
   on-disk data structures through the closing trade-off; the opening and
   the questions only in matched lines. The level stays `partial read`; the
   part may be restated as "the sections on on-disk structures, LSM trees,
   B-trees and the closing trade-off (fact checker, round 1)". Video not
   watched.
9. **All other rows** match the research log. No row is at `model memory` or
   `secondary summary`. No talk is implied to have been watched.
10. **The two paid books and Comer's survey** support nothing. The name
    usually given to Petrov's conjecture, which the notes mark as memory, is
    not on the page.
11. The O'Neil row has no link. The reason is recorded in the research log
    and is a repository rule; the copy opened for me at the first author's
    university page.

## Link findings

- All three internal links resolve to existing files with the stated titles.
- Every external link in the ledger and in "Read or watch next" returned
  status 200 and the expected document, except the two below.
- `use-the-index-luke.com/sql/anatomy` (lines 343 and 384): not requested.
  Not checked.
- The two RocksDB wiki links resolve by redirect to the same pages under the
  `meta` organisation. They work; updating them is optional.

## Honesty rules

- **Copied text.** Two quotations are short and marked. Three source phrases
  run unmarked: Winand's "most dominant factor" (claim 51, goes with the
  fix), Neon's "scanning millions of pages to return a couple thousand rows"
  (claim 63, fix given) and Discord's "prone to falling behind on
  compactions" (claim 70, optional fix).
- **Invented numbers.** None. Every figure is a source's default or example,
  or labelled arithmetic.
- **Conditions.** Carried, except GitLab's expression index (claim 61).
- **Incidents.** All four accounts are first-party.

## What I could not check, and why

- **Everything from "Use The Index, Luke"** (claims 13, 30, 32, 51, 56, 68,
  the read-next pick, and the quotation behind claim 33). The site's robots
  file disallows four named AI clients, so I made no request beyond the
  robots file itself.
- **Pictures inside the sources.** I read text only.
- **The video of Petrov's talk.** Not watched.
- **Comments on the GitLab issue**, and the other posts in Neon's series.
- I fetched six first-party pages that are not in the ledger, to check
  introductions and two fixes: postgresql.org "About", the PostgreSQL manual
  pages on error handling and on logging, sqlite.org "About" and
  "Architecture of SQLite", the MySQL manual's InnoDB introduction, and
  about.gitlab.com.
