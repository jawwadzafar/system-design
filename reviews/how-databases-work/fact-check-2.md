# Fact check 2: how-databases-work

Page: `content/blocks/how-databases-work.md`, with the pictures under
`content/assets/how-databases-work/`. Checked 2026-12-24, by a different
checker from round 1.

Scope: only what `changes-after-round-1.diff` changed. Unchanged text was not
checked again. Every source was fetched afresh for this round; nothing was
taken from the research notes or from round 1's extracts.

**Verdict: PASS**

No claim is not supported. Nothing unverifiable is left on the page. The
page's ledger is honest. Three wording fixes are listed; none blocks. One
fix is needed outside the page, in the research log (ledger finding 1).

## Counts

| Verdict | Count |
|---|---|
| supported | 33 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 6 |
| Total | 42 |

## The fixes that matter most

1. **Research log, not the page.** `research/how-databases-work/written-sources.md`
   still lists the refused site (row W32) as `partial read`, still carries
   its statements and figures, and nowhere records the refusal.
   `docs/sources.md` requires the fetched text to be deleted and the notes
   to say so. The page's ledger is right; the log is behind it.
2. **Claim 4.** "Reads are answered from the memory copy" is listed as ours.
   The 2007 survey, a listed source, states it in parts the ledger says
   were not read. Fix given.
3. **Claim 26.** "No source we could check gives one" is wider than what
   was read. The LSM paper, a listed source, gives entries per page and an
   "effective depth" in a section the ledger says was not read. Fix given.
4. **Claim 22.** "forces the page to split" drops the manual's own
   exceptions. Fix given.

## Claims

"PG" is the PostgreSQL manual at the `current` address, which served version
19. Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | PG's promise now "should be stored"; a transaction glossed as a group of changes committed together | 48-52 | supported | PG Reliability, first paragraph: "should be stored in a nonvolatile area that is safe from power loss, operating system failure, and hardware failure (except failure of the nonvolatile area itself, of course)". The gloss is a plain definition | none |
| 2 | PG's manual compares an index to the index at the back of a book; no second source named | 61-62 | supported | PG Indexes Introduction, third paragraph: "collected in an alphabetic index at the end of the book" | none |
| 3 | The change is made to a copy of the page held in memory; the data files catch up later | 93-95 | supported | Petrov transcript, B-Trees section: a "buffer pool, which kind of also helps to buffer the update operations before the data is actually reaching the disk". PG WAL Configuration, second paragraph: "At checkpoint time, all dirty data pages are flushed to disk" | none |
| 4 | "reads are answered from that copy", listed as our inference | 94-95, 410-412 | supported with a wording fix | Not contradicted by any listed source. Stated by one: Hellerstein and others, section 2.1.4, "All persistent database data is staged through the DBMS buffer pool"; section 4.4.2, "tuples reside in pages in the buffer pool"; section 4.5, the access method returns "a handle to a tuple residing in a frame in the buffer pool". These are outside the part the ledger says was read, so the label was honest when written. I read the three passages, so it is no longer ours | Delete the list item at 410-412. In the survey's ledger row, access: add "; three sentences on the buffer pool in sections 2.1.4, 4.4.2 and 4.5 (fact checker, round 2)". Used for: add "; reads served from pages in memory". In Petrov's row "changed pages held in memory before they reach disk" stays |
| 5 | Write-path picture and alt text: the checkpoint writes the changed page "from memory" to the data files | 107, `write-path.svg` | supported | PG WAL Configuration, paragraphs 2 and 6: "writing out all currently dirty buffers". Picture, description and alt text agree | none |
| 6 | Pages are "pieces of one fixed size" | 116 | supported | PG Database Page Layout: "an array of pages of a fixed size (usually 8 kB ...)" | none |
| 7 | Alex Petrov, a committer on the Cassandra database, said in a 2018 talk that the tree balances itself: every leaf is the same distance from the root | 130-132 | supported | InfoQ page: "Apache Cassandra committer", QCon San Francisco 2018. Transcript, B-Trees section: "B-Trees are self-balancing ... leafs, the bottom layer of the tree, are going to be always equidistant from the root of the tree" | none |
| 8 | Alt text of the B-tree picture: key 14, 27 keys, three entries on every page, the three ranges at each level, four pages read, one middle page of three, one leaf page of nine | 138 | supported | Matches the SVG text line for line. See "The B-tree picture" below | none |
| 9 | The picture itself: keys, marked path, labels, counts | `btree-lookup.svg` | own inference | Labelled in the list ("The picture of the lookup for key 14, and its keys"). Walked and recounted below. Correct | none |
| 10 | The number of index pages read is the depth; each page points to many below; "That number is the fan-out" | 142-144 | supported | Transcript, B-Trees section: "a branching factor is an amount of child pointers, like a fan-out, how many child pointers there will be per every node"; "height is an amount of B-Tree levels". The ledger credits "fan-out" to Petrov and the item is gone from the "ours" list | none |
| 11 | Petrov: the height is a logarithm of the number of keys, and is the number of disk transfers a lookup needs | 144-145 | supported | Transcript, B-Trees section: "height is a logarithm of the amount of keys over the nodes. And this also explains you how many disk transfers you will have to perform in order to finalize your read" | none |
| 12 | The round-up rule: keep multiplying until the reach is at least the row count; five million rows need four levels | 154-156 | own inference | Labelled ("the rule for sizes between two levels"). Redone: 100^3 = 1,000,000 is less than 5,000,000; 100^4 = 100,000,000 is at least 5,000,000; so four. Correct under the stated supposition of 100 entries on every page | none |
| 13 | Index pages read equals depth, plus one table page: 4 + 1 = 5 | 150-152 | own inference | Labelled. Redone: 100, 10,000, 1,000,000, 100,000,000; four levels; 4 + 1 = 5. Agrees with the picture's 3 + 1 = 4 | none |
| 14 | Self-check 2, now 3 billion rows: four levels are too few, five are enough, six page reads | 328-332 | own inference | Labelled. Redone: 100^4 = 100,000,000 is less than 3,000,000,000; 100^5 = 10,000,000,000 is more; 5 + 1 = 6. Correct, and it now tests the round-up rule | none |
| 15 | The LSM tree is "the other main design for keeping data sorted by key" | 165-167 | supported | Transcript, closing section: "you can use LSM Trees or B-Trees"; questions: "one of the two which are proven to work" | none |
| 16 | A write goes into a sorted buffer in memory; at a set size it is written out as one sorted file; on a read newer versions hide older ones | 170-176 | supported | Bigtable, section 5.3: "stored in memory in a sorted buffer called a memtable"; "When the memtable size reaches a threshold ... converted to an SSTable". Transcript, LSM section: "only the record with the latter or later timestamp will be picked"; records "shadowed" | none |
| 17 | LSM picture, description and alt text: "sorted buffer", "when the buffer is full", "fewer, larger ones" | 178, `lsm-tree.svg` | supported | As claim 16. Picture, description and alt text agree with each other and with the text | none |
| 18 | "Petrov says what this buys": no random disk access on an LSM write | 182-183 | supported | Transcript, LSM section: "do not require random IO" | none |
| 19 | Statistics that PostgreSQL's `ANALYZE` command gathers by sampling the table | 196-197 | supported | PG Statistics Used by the Planner, single-column statistics: "updated by the ANALYZE and VACUUM ANALYZE commands". PG Using EXPLAIN: "the statistics produced by ANALYZE are taken from a randomized sample of the table". Both passages are inside the parts the ledger names | none |
| 20 | "Every index must be kept in step with the table"; this adds overhead to changes; seldom-used ones should be removed | 207-209 | supported | PG Indexes Introduction, last paragraph: "the system has to keep it synchronized with the table. This adds overhead to data manipulation operations ... indexes that are seldom or never used in queries should be removed" | none |
| 21 | Petrov: the write must first find that leaf | 211 | supported | Transcript, B-Trees section: "When performing insertions; we have to locate the target leaf" | none |
| 22 | The manual: a table row can be stored in any page, while an index entry that does not fit its leaf "forces the page to split" | 209-211 | supported with a wording fix | PG Database Page Layout: "a particular item (row) can be stored in any page". PG B-Tree Structure: "New leaf pages are added ... when an existing leaf page cannot fit an incoming tuple. A page split operation makes room". But the next two sections of the same page, which the ledger says were mostly read, say deletion and deduplication run first and "A page split will usually be avoided" in the cases they cover | "while an index entry that does not fit its leaf can split the page" |
| 23 | InnoDB is "MySQL's default storage engine" | 213 | supported | MySQL 8.4 manual, Introduction to InnoDB (not in the ledger): "InnoDB is the default MySQL storage engine". An introduction; no ledger row needed | none |
| 24 | SQLite: 4,096 bytes by default, now cited to "Architecture of SQLite" | 225, 382 | supported | That page, "Page Cache" section: "The default page_size is 4096 bytes but can be any power of two between 512 and 65536 bytes". The section is inside the part the ledger names | none |
| 25 | A depth of four or five is no longer on the page, and no listed source gives one | 227-228 | supported | Searched the text of every listed source I could fetch for a depth, height or number of levels. None gives four or five. See claim 26 for what one does give | none |
| 26 | "**Depth.** No source we could check gives one." | 227 | supported with a wording fix | True of the parts read. But O'Neil and others, section 3.1, outside the part the ledger says was read, defines an "effective depth" (pages not found in memory on the way down) and says it "is typically about 2" for its example index of 576 million entries; its Example 3.1 supposes 180 entries on a leaf page and 200 on a page above, with 4 kB pages. That is a 1995 example and not a tree depth, so the sentence survives, but "could check" claims more than was read | "**Depth.** No passage we read gives one." |
| 27 | The scan is costed at 1.0 for each page and 0.01 for each row; the units are arbitrary, set so that one page read in order costs 1.0; not time | 229-233 | supported | PG Using EXPLAIN: "arbitrary units"; "seq_page_cost is conventionally set to 1.0 and the other cost parameters are set relative to that"; "By default, seq_page_cost is 1.0 and cpu_tuple_cost is 0.01, so the estimated cost is (345 * 1.0) + (10000 * 0.01) = 445". Redone: 345 + 100 = 445. The index scan line reads "cost=0.29..8.30" | none |
| 28 | RocksDB's example arrives at about 33 bytes written for each byte; the sum is no longer shown | 234-236 | supported | RocksDB Tuning Guide: "Total write amplification is therefore approximately 1 + 2 + 10 + 10 + 10 = 33" | none |
| 29 | The parts of PG's manual that were read do not say how many entries a page holds | 238-239 | supported | None of the twelve PG pages fetched gives a count. Nearest: "over 99% of all pages are leaf pages" | none |
| 30 | Heading "The plan changes and the query does not"; GitLab's job rebuilt "an index on an expression" | 244-249 | supported | GitLab issue 2885, "5 Whys": "a functional index had missing statistics"; "for normal indices (the majority) this isn't needed"; lessons: "Functional (\"expression\") indexes require explicitly building statistics". 69 minutes confirmed in the summary | none |
| 31 | Neon "describes a like failure in its post-mortem of an outage on 16 May 2025"; "millions of pages for a few thousand rows" | 251-254 | supported | Neon post: outage of 2025-05-16; "scanning millions of pages to return a couple thousand rows"; "We ran ANALYZE computes, which refreshed the statistics and brought the execution plan back to normal". The page no longer says the mechanism is the same, which matches Neon's "understanding the exact conditions" | none |
| 32 | PG's manual: matching index entries sit close together, the rows they point to can be anywhere in the table, so fetching many is a lot of random access | 267-270 | supported | PG Index-Only Scans, first paragraph: "usually close together in the index, the table rows they reference might be anywhere in the heap. The heap-access portion of an index scan thus involves a lot of random access into the heap, which can be slow". Inside the part the ledger names | none |
| 33 | Discord's Cassandra database "often fell behind on compaction"; it took "servers" out of service in turn | 275-277 | supported | Discord post: "We were prone to falling behind on compactions"; "take a node out of rotation to let it compact ... and then repeat". The source phrase is no longer copied | none |
| 34 | By default PostgreSQL now crashes on purpose when a flush of a data file fails, and recovers from its log | 283-285 | supported | PG Error Handling, `data_sync_retry`: "When set to off, which is the default, PostgreSQL will raise a PANIC-level error on failure to flush modified data files to the file system. This causes the database server to crash"; "the only way to avoid data loss is to recover from the WAL after any failure is reported" | none |
| 35 | Petrov's conjecture: reads, updates or "low memory overhead"; a limit on two sets a floor under the third | 290-293 | supported | Transcript, closing section: "optimized for either reads, updates or memory overhead"; "setting up an upper bound for the two ... also sets a lower bound for the third one". He uses memory and space overhead for the same thing, so "the same three" in the next sentence holds | none |
| 36 | Self-check 3: PostgreSQL's `EXPLAIN` command shows the plan; refresh with `ANALYZE` | 339-342 | supported | PG Using EXPLAIN, introduction: "You can use the EXPLAIN command to see what query plan the planner creates for any query" | none |
| 37 | "Read or watch next" no longer recommends the refused site | 346-358 | supported | Three picks remain: SQLite, the PG manual, Petrov. None is the refused site | none |
| 38 | Ledger row for Markus Winand: `could not access`, reason given, used for "Nothing"; the closing paragraph names the site beside Comer's survey | 388, 423-425 | supported | The row has no link. The author's name and the site's name appear nowhere else in the page or in the four pictures (searched) | none |
| 39 | First "ours" item now says Petrov's conjecture is the nearest general statement | 403-406 | supported | Transcript, closing section, as claim 35 | none |
| 40 | The name "torn page" is ours; the manual says partial page write | 416 | own inference | PG Reliability: "partial page writes". The word "torn" appears in no listed source I fetched. A common name, correctly labelled | none |
| 41 | "A wrong estimate gives a wrong plan with no change to the query" is ours | 198-199, 417 | own inference | Holds; both incidents show it. PG Statistics Used by the Planner says, past the part read, that misestimation is "resulting in bad plans". The second half is ours. Label stands | none |
| 42 | Ledger wording added in the diff: Petrov row, GitLab row, Discord row, Fsync wiki "last edited 2023", new Error Handling row, the moved "statistics from a sample" | 378-399 | supported | See ledger findings | none |

## The B-tree picture, walked

Read from the SVG source, not rendered.

- **Keys.** Three levels, three entries a page. Leaves: 9 pages of 3 keys,
  27 keys, numbered 1 to 27. Middle: 3 pages. Root: 1 page. Index pages:
  1 + 3 + 9 = 13. The note "Four pages read, of thirteen index pages and
  the whole table" and the footer "3 entries a page, so 27 keys" are right:
  3 × 3 × 3 = 27.
- **Root.** Cells "1 to 9", "10 to 18", "19 to 27". 14 is in "10 to 18".
  That cell is the bold one and the one inside the blue frame.
- **Middle page.** Cells "10 to 12", "13 to 15", "16 to 18", which together
  cover exactly the root entry followed. 14 is in "13 to 15": bold, framed.
  Label "one page of three": right.
- **Leaf.** Cells 13, 14, 15, exactly the range followed. 14 is bold and
  framed. Label "one leaf page of nine": right.
- **Table.** The arrow leaves the framed cell and ends at "Table page: the
  row for 14". Numbered dots 1 to 4 sit on root, middle, leaf and table.
- **Labels.** "points to the row" sits beside the arrow from the leaf entry
  to the table page: PG B-Tree Structure, "Each leaf page contains tuples
  that point to table rows". "leaves are linked" sits under the leaf page
  and clear of the arrow: PG, "each level of the tree can be used as a
  doubly-linked list of pages"; Petrov, leaf nodes "may also hold the
  pointer to the previous and the next node". No link is drawn, only the
  outline of a neighbouring page; the label is still true.
- **Round 1's objection is met.** The leaf no longer holds 13 keys under a
  label of 3 entries a page.
- **Agreement with the text.** The picture reads 3 index pages for a depth
  of 3, then 1 table page: 4. The text reads 4 index pages for a depth of
  4, then 1 table page: 5. Same rule. By the round-up rule, 27 keys at 3 a
  page need 3 levels (3, 9, 27). The caption, description and alt text say
  the same as the picture.

## The "Our own reasoning" list, both directions

Listed as ours but stated by a listed source:

- **"That reads are answered from the copy of a page in memory."** Stated by
  the 2007 survey in three passages outside the part read (claim 4). Not
  contradicted by any source.
- Nothing else. "fan-out" has gone from the list and sits in Petrov's row.

Ours and correctly listed: the round-up rule, the page reads, the second
self-check answer, "torn page", the wrong estimate, the picture.

Ours but not listed (neither is wrong, neither needs a round):

- The gloss of "transaction" at line 49. The list names write, read, commit
  and flush.
- That the supposed 100 is "supposed": already covered by the list item.

## Ledger findings

1. **Research log out of step with the ledger (fix needed).** Row W32 of
   `research/how-databases-work/written-sources.md` still gives the refused
   site `partial read`, lists five of its page paths, and the notes still
   carry its statements (the balanced tree, entries per page, the depth of
   four or five, the insert factor) and still recommend it as a pick. No
   line records the refusal. `docs/sources.md`: "its text is deleted and
   nothing from it is used; the notes record that this happened." The
   page's ledger row is correct and stricter than the log. Bring the log to
   `could not access`, strike what came from the site, and record that it
   was fetched before the robots file was read.
2. **Markus Winand row.** `could not access`, with the reason, used for
   "Nothing". Correct label, correct use. I did not request the site.
3. **Petrov row.** Label `partial read` with the part named and "video not
   watched": correct, and nothing implies the talk was watched. The
   transcript has five headed sections. Every sentence credited to him is
   in a section the row names: versions of a key in several files (On Disk
   Data Structures); no random disk access, merging, later timestamp wins
   (Log-Structured Merge-Trees); fan-out, self-balancing, equidistant
   leaves, height and disk transfers, locating the leaf, the buffer pool
   (B-Trees); the conjecture (Read, Update and Memory Overhead). "Cassandra
   committer" is in the bio and the opening. The research log still records
   only its own narrower read; the raise is credited to round 1 on the
   page, which is the rule.
4. **SQLite row.** Now "Architecture of SQLite", and the passage is there.
5. **Error Handling row.** Present, credited to round 1, and the passage is
   there.
6. **Fsync wiki row.** "last edited 2023": the footer says 5 July 2023.
   "The 2018 finding": the wiki's first paragraph, "circa 2018".
7. **Statistics and Using EXPLAIN rows.** "statistics from a sample" moved
   to Using EXPLAIN, where the sentence is; "`ANALYZE` gathering the
   statistics; the quotation" is in the single-column part of the other.
8. **Indexes: Introduction row** still says "overhead on every change". The
   page no longer says "every". Optional: "overhead on changes".
9. **Raises on offer, with this round's name.** Hellerstein and others:
   the three buffer pool sentences in sections 2.1.4, 4.4.2 and 4.5 (claim
   4). O'Neil and others: the paragraph in section 3.1 on effective depth
   and the first lines of Example 3.1 (claim 26). Both stay `partial read`.
10. No row is at `model memory` or `secondary summary`. Nothing on the page
    rests on the refused site, the two paid books or Comer's survey.

## Link findings

- Every link the diff added or moved returned status 200 and the expected
  document: SQLite "Architecture of SQLite" and PG "Error Handling".
- Also fetched this round, all status 200 and the expected document: the
  eleven other PG pages in the ledger, the SQLite pages on atomic commit and
  query planning, the two MySQL pages on index structure and index types,
  the InfoQ talk page, the Neon and Discord posts, the Fsync wiki page, the
  GitLab issue, the Bigtable and survey PDFs, and the two RocksDB wiki pages
  (these still redirect to the `meta` organisation).
- Not fetched this round, unchanged since round 1: the MySQL page of system
  variables, and the two internal links.
- The refused site has no link left on the page.

## Robots files read before fetching

PostgreSQL (both hosts), SQLite, MySQL, InfoQ, GitLab, Neon, Discord, the
survey co-author's site and the LSM paper's university host: no rule
refuses AI clients. Neon's states that AI use is allowed. GitHub's file
names AI clients, ours among them, but gives them the same allow and
disallow lists as everyone and does not disallow wiki pages; I read that as
permission, not refusal. The owner may want to confirm that reading in
`docs/sources.md`. Google's static host serves no robots file.

## Honesty rules

- **Copied text.** The three unmarked source phrases round 1 found are gone
  or reworded. The two marked quotations are unchanged.
- **Invented numbers.** None added. 27, 13 and 14 in the picture are
  labelled illustrative; five million and 3 billion are labelled examples.
- **Conditions.** GitLab's expression index is now stated. "By default" is
  on the crash claim.
- **Incidents.** Unchanged; all first-party.

## What I could not check, and why

- **The refused site.** Not requested, by instruction and by
  `docs/sources.md`. So I cannot say what it states, only that the page no
  longer rests on it.
- **Pictures inside the sources**, and the video of the talk.
- **Comer's survey and the two paid books**: not opened; the page says so.
- **Whole-document reads.** I searched the full text of each fetched
  source for depth figures and for the changed claims, and read the
  passages found and their surroundings. I did not read any long source
  end to end.
- Unchanged text, by instruction.
