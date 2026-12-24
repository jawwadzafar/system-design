# Comprehension review 1: how-databases-work

**Verdict: PASS.** Blocking confusions: 0. Short answer restated correctly, all
three self-check answers matched, nothing from the top through "How it fails"
stopped me. Eight non-blocking items follow; the first three are worth doing
before publishing.

Read: the page file and phone screenshots 01 to 16 (17 does not exist).
Nothing else.

## Short answer, restated without looking

A database first appends each change to a log and forces that log to disk
before it says "committed"; the real data files are updated later, and after a
crash the log is replayed. To find rows without reading the whole table it
keeps indexes, usually B-trees, which reach a row in a few page reads, and
every index has to be updated on every write.

## Blocking confusions

None.

The nearest to blocking is item 1 below. I could follow why the log is flushed
first, but I had to invent for myself where the change sits between the commit
and the checkpoint.

## The worked example, redone

- 100 entries a page. 1 level: 100. 2 levels: 100 × 100 = 10,000. 3 levels:
  10,000 × 100 = 1,000,000. 4 levels: 1,000,000 × 100 = 100,000,000.
- 100 million rows: 4 levels, so 4 index pages + 1 table page = 5 reads. Agrees
  with the page.
- Self-check, 10 billion rows: 100,000,000 × 100 = 10,000,000,000, 5 levels,
  5 + 1 = 6 reads. Agrees.
- A different size, tried on my own: 5 million rows at 100 a page. 3 levels
  reach 1,000,000, which is too few; 4 reach 100,000,000. So 4 levels, 5 reads.
  And 2 million rows at 200 a page: 200, 40,000, 8,000,000, so 3 levels,
  4 reads.

I could do it, but only by guessing the rule "take the first level count whose
reach is at least the row count". The page never states it: both its example
and its self-check use exact powers of 100. See item 2.

## Non-blocking confusions (the eight most useful)

| # | Section | Exact words | What I did not understand | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | The log goes to disk first; write-path picture | "So at commit only the log is flushed. The changed data reaches the data files later." | Where is the changed data in the meantime? If the data files are stale until a checkpoint, how does a read one millisecond after the commit see the new value? I guessed "a copy of the page in memory", but the page never says it, and I could equally have concluded that reads consult the log. | slowing (closest to blocking) | Add one sentence after "only the log is flushed": the change is also made to the page's copy in the database's memory, reads are served from there, and the checkpoint later writes that copy to the data file. Mirror it in step 3 of the picture ("write the changed page from memory"). |
| 2 | A B-tree finds a row in a few page reads | "The number of pages read is the depth of the tree" then "four index pages and one table page: five page reads" | Two things. The first sentence says reads = depth; three sentences later reads = depth + 1. And the rule for a table that is not an exact power of 100 is never stated, so "work it for another size" rests on a guess. | slowing | Say "the number of index pages read is the depth". Add one line: "for any other size, keep multiplying until the reach is at least the row count: 5 million rows also need four levels." Consider making the self-check a non-round number (say 3 billion). |
| 3 | B-tree lookup picture | "Illustrative: 3 entries a page, not hundreds." / "leaves are linked" | The leaf page is drawn as three cells but holds keys 54 to 66, which is 13 keys, not 3. By the text's own rule, 3 entries a page and 3 levels reach 27 rows, yet the picture covers 120 keys. I tried to apply the worked example to the picture and it did not come out. Also, "leaves are linked" sits beside the arrow from the leaf down to the table page, so on the phone it reads as the name of that arrow, which is the row pointer and not the leaf link. | slowing | Either make the leaf really hold three keys (keys 1 to 27, look up one of them) or change the note to say upper pages hold 3 entries and leaves hold 13. Move "leaves are linked" off the leaf-to-table arrow: put it beside the stacked outline at the right of the leaf row, and label the downward arrow "points to the row". |
| 4 | Data is kept in fixed-size pages | "PostgreSQL's defence is to put a full copy of a page in the log the first time the page changes after a checkpoint." | Asserted, not explained. Why does a full copy help, and why only the first time? I had to work out that a log record is a small change that needs an intact page to apply to, so recovery must first restore a whole good page. I also wondered why the log itself cannot be torn. | slowing | Add one sentence: after a crash, recovery overwrites the possibly torn page with the full copy and then replays the later, smaller records on top of it. |
| 5 | The planner; How it fails; Check yourself 3 | "Look at the plan the query now gets." / "left statistics missing for that index" | I cannot act on this: the page never says how to see a plan (the word EXPLAIN appears only in the Sources). It also never says when statistics are refreshed or why they go stale, and it says statistics come from sampling the table, then speaks of statistics "for that index" without explaining the difference. | slowing | In the planner section, name the command that shows a plan (`EXPLAIN` before the query) and say in a clause that statistics are refreshed automatically from time to time and by `ANALYZE`, so they lag behind big changes to the data. |
| 6 | The other design defers the sorting | "The other design" / "a sorted table in memory" / "merge what it finds" | Other design of what: the index, the table, or the whole database? Does it replace the B-tree or sit beside it? "Table" here is not a database table, which tripped me for a moment. "Merge what it finds" does not say that the newest version wins. Nothing described is a tree, so the name is unexplained. | slowing | Open with one sentence: this is a different way to store rows by key, used in place of B-trees by engines such as Cassandra and RocksDB. Call the in-memory structure a "sorted buffer" or say "(not a database table)". Change "merge what it finds" to "take the newest version of each key". |
| 7 | Rough numbers | "(345 × 1.0) + (10,000 × 0.01) = 345 + 100 = 445 units" / "1 + 2 + 10 + 10 + 10 = 33" | Both sums check, but I do not know what the terms are. What are 1.0 and 0.01? What are the 1, the 2 and the three 10s? A sum whose terms are unnamed teaches nothing. Also the Depth bullet puzzled me: with "often hundreds" of entries a page, my arithmetic gives three levels for millions of rows, yet Winand says four or five. | slowing | Name the factors: "1.0 for each page read, 0.01 for each row examined". For 33, either name the five terms in a clause (the log, the first file, three levels of compaction, or whatever they are) or drop the sum and keep "about 33". In Depth, add a clause on why real trees run deeper than the tidy arithmetic (pages kept partly empty, wide keys), or say plainly that you cannot reconcile the two. |
| 8 | Several | "may have to split" / "InnoDB" / "any block with room" / "committed transaction" / "one flush can commit many transactions at once" | Terms used and never explained (see the list below). "Split" matters most: it is the only hint of how a B-tree grows and stays balanced, and it is given no words at all. "One flush can commit many transactions" is asserted with no mechanism. "Block" appears twice where every other sentence says "page". | minor to slowing | "Split": add "when a leaf is full it is divided into two and the page above gets one more entry". Introduce InnoDB once as "MySQL's default storage engine". Use "page" for "block". After "many transactions at once" add "because their records sit next to each other at the end of the log". Give "transaction" a five-word gloss or avoid it before the next page. |

## Terms used before they were explained, or never explained

- **transaction**: used in "In plain words" (the PostgreSQL promise) and in
  "one flush can commit many transactions"; never defined here, and not in
  "Before you read". The page defers it to the next step.
- **page**: used in the short version, in the checkpoint paragraph and in the
  write-path picture before "Data is kept in fixed-size pages" defines it.
  Tolerable, since the short version says "fixed-size pages".
- **split**: never explained.
- **InnoDB**: never introduced; I only worked out from the Sources that it is
  part of MySQL.
- **block**: used twice as a synonym for page, unannounced.
- **sector**: given a size but not said to be the unit a disk writes at once,
  which is what the torn-page argument depends on.
- **random disk access**: the "Before you read" wording is "jumping about";
  the link between the two is left to me.
- **statistics** (for an index, as against for a table): never distinguished.
- **nodes**: in the Discord sentence; not defined and not in "Before you read".
- **key**: used in the picture and the LSM section without a gloss; I know it.
- Going deeper only: **amplification** (bolded, not defined), **bounding two
  sets a floor on the third**, **primary key** (I know it), **transaction
  processing**, **warehouse**.

## Check yourself: my answers before opening

1. A log that makes writes safe (flushed before the commit returns) and
   structures, chiefly B-tree indexes, that make reads fast. The second costs
   work on every write, since each index must be updated, plus space.
   **Matched.**
2. 100, 10,000, 1,000,000, 100,000,000, 10,000,000,000: five levels. Five index
   pages plus one table page: six reads. **Matched.**
3. The planner has switched that query to a worse plan because its statistics
   are stale or missing. Check the current plan and run `ANALYZE`.
   **Matched**, though I do not know from this page how to look at a plan
   (item 5).

## Pictures

All four render on the phone, none blank, all text legible without zooming.

1. **Three parts** (shot 02). The log, index pages and table pages as three
   stacked boxes; blue arrows from a bracket on the right reach all three
   ("one write changes all three"); a black arrow runs from index to table
   ("a read"). Readable, and it agrees with the text and caption. Rough edge:
   the blue arrows start from nowhere, and the read arrow starts at the index
   box, so neither shows where the request comes in. The legend rescues it.
2. **Write path** (shots 03 to 04). Three numbered boxes, step 2 outlined in
   red, a dashed arrow "later, at a checkpoint" to step 3, and a crash note.
   Readable and agrees with the text. It is split across a screenshot
   boundary, which is only how the shots were cut. It has the same gap as the
   prose: it does not show where the changed page waits (item 1).
3. **B-tree lookup** (shots 04 to 05). Root, middle and leaf rows of three
   cells each, the chosen cell outlined in blue, numbered 1 to 4, ending at a
   table page. Readable, and the path 41 to 80, 54 to 66, 62 matches the text.
   Two faults, both in item 3: the leaf holds 13 keys under a note that says
   3 entries a page, and "leaves are linked" labels the wrong arrow. The
   stacked outline behind rows 2 and 3 does suggest "more pages like this",
   and "one page of three" and "one leaf page of nine" add up to the thirteen
   index pages in the note (1 + 3 + 9). The picture has three index levels and
   four reads, the paragraph below has four levels and five reads; that is
   consistent, but the two numbers so close together made me re-check.
4. **LSM tree** (shot 06). Four numbered boxes with dashed arrows "when the
   table is full" and "in the background", and a note on reads. Readable and
   agrees with the text. It is a list drawn as boxes: it does not show several
   files existing at once or being merged, which is the one thing a picture
   could have shown better than the prose.

## Where I would have stopped

After the B-tree section and its worked example. By then I had the whole of
the short version, and as far as I can tell it was complete and true. The LSM
section reads as a second topic and I would have skimmed it on a phone. I
would have come back for "How it fails", which is the most useful part for
someone on call.

The Sources run to about five phone screens (shots 12 to 16). They are at the
end, so they cost nothing, but the in-line attributions ("PostgreSQL's manual
says", "Winand adds", "a 2007 survey by ... adds") interrupt nearly every
paragraph of the mechanism and make it harder to hold the thread between
interruptions.

## Layers

I followed everything from the top through "How it fails". The parts that
needed a second read were the torn-page paragraph, the two unexplained sums in
"Rough numbers", and "statistics missing for that index".

"Going deeper" lost me at "bounding two sets a floor on the third" and at
"amplification", which is bolded as if defined and is not. "Where the row
lives" and "Rows or columns" were clear.

## The three changes that would help most

1. Say where a committed change lives before the checkpoint: in the page's
   copy in memory, which reads use (item 1).
2. Fix the B-tree picture: make the leaf agree with "3 entries a page", and
   move "leaves are linked" off the arrow that points to the table row
   (item 3).
3. State the rule for table sizes that are not exact powers, and say "index
   pages read" equals depth, with the table page as one more (item 2).
