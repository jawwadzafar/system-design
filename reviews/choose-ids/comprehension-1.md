**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/choose-ids.md` (step 24).
Read: the page, its three SVGs, and phone screenshots 01 to 15 (light), 02 to 05 (dark).
No blocking confusion from the top through "How it fails". Five slowing findings.

## Short answer restated

Give each record a made-up identifier that means nothing and never changes: an
8-byte counter from the database while one database does all the writing, shown
to outsiders only through a separate random identifier. If several machines must
create records on their own, use a time-ordered UUID (version 7), unless the
database splits its key range across machines, in which case use a random UUID
(version 4) so inserts do not all land on one machine.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer; table in "Then: who makes it" | "While one database does all the writing" / "Several machines create records, each stored in an ordinary B-tree" | I run five app servers that all insert into one PostgreSQL. Are those "several machines creating records"? The flowchart's wording ("without asking one database") settles it, but the short answer's first paragraph and the table row do not. In the table, "each stored" could mean each record or each machine. I guessed. | slowing |
| 2 | The decision in one picture; "The advice reverses..." | Question 1 "no" leads straight to "8-byte counter" | A database that splits its key range (Spanner, CockroachDB) looks like "one database" to my application, so question 1 answers "no" and I get a counter. But the paragraph just above says not to lead a key with a value that only grows, and a counter only grows. "What it costs" later says a counter on CockroachDB needs coordination. The flowchart never asks question 2 on the "no" branch, so I had to work out for myself that a range-split database is never the counter case. | slowing |
| 3 | The short answer; "Then: what outsiders see"; "What it costs" | "Keep that number inside the system, and show outsiders a separate random one" / "Buildkite later replaced its pair with one time-ordered UUID" | Do I need the second, public identifier only with a counter, or also with version 7 (which "tells its age")? With version 4 as the key, presumably not at all, but the page does not say. The flowchart note says "if outsiders must not learn counts or times", which hints at it. And Buildkite dropping the pair reads as the page's own example walking back the short answer. | slowing |
| 4 | Then: who makes it | "More pages must stay in memory, and pages end less full, as the databases step showed" | The reason more pages must stay in memory is stated, not explained. I got there (every page is equally likely to be the next one written) but that step is mine, not the page's. | minor |
| 5 | Then: who makes it | "An older family, after Twitter's 2010 design called Snowflake, fits in 8 bytes" | Snowflake is 8 bytes and time-ordered, which sounds better than 16 bytes. It is not in the table or the flowchart, and the page does not say when, if ever, to choose it. I inferred from "How it fails" that the machine number is the catch. | minor |
| 6 | Then: who makes it (table) | "122 random bits. 16 bytes" | 16 bytes is 128 bits. The missing 6 are explained only in the note inside the second picture. | minor |
| 7 | What it costs | "causes contention" | Term not explained here and not in "Before you read". | minor |
| 8 | What it costs | "left its time-ordered values marked as version 4" | "Marked" how? I guessed the fixed bits in the picture. Not said in the text. | minor |
| 9 | Rough numbers | "A 4-byte counter stops at 2,147,483,647" | Four bytes hold about 4.29 billion values. I know about signed integers so I filled this in, but the page does not say why the limit is half. | minor |
| 10 | Rough numbers | "How likely two random identifiers are to match. Version 4 has 122 random bits" | The page recommends version 7 for the common multi-machine case but gives the collision figure only for version 4. Version 7 has 74 random bits and they only need to differ within one millisecond; I could not tell whether that is comfortably safe. | slowing |
| 11 | How it fails: The clock steps backwards | "A generator that builds identifiers from the time of day can issue one twice" | Does this apply to version 7, the page's recommendation? The example is Snowflake, which has no random bits. With 74 random bits I would expect a repeated moment to cost ordering, not uniqueness. I could not tell whether a version 7 user needs the defence. | slowing |
| 12 | How it fails: The clock steps backwards | "reuse the last timestamp and advance a counter; the UUID standard allows the last" | What counter? Nothing up to this point says a version 7 identifier contains one. It is explained only in "Going deeper" ("Inside one millisecond"). | minor |
| 13 | How it fails: An identifier is treated as a secret | "not to assume UUIDs are hard to guess" | Earlier the page said a random identifier is the fix for guessable neighbours. Now random ones are not to be assumed hard to guess. "Second layer only" bridges it, but the two statements sit uneasily and I re-read both. | minor |
| 14 | Whole page | (absent) | Nothing says where a version 7 value comes from in practice: the database, a library, my own code. The tablet example in "Check yourself" assumes I can make one. | minor |
| 15 | Going deeper | "the index settles into at most 1,024 places where rows are appended" | I followed it only by connecting 1,024 to the 10-bit machine number myself. | minor (Going deeper) |
| 16 | Going deeper | "The two sides drift a few hundred thousand apart" | Why two servers handing out odd and even numbers drift is not said. | minor (Going deeper) |

## Terms used before explained, or never explained

- "contention" (What it costs): never explained.
- "storage engine" / "InnoDB" (What it costs): named, not explained; I could continue.
- "hexadecimal digits": only in picture alt text; the picture itself says "digits". Fine.
- "marked as version 7": the marking mechanism is only in a picture note.
- "sequence number" (Snowflake): explained in the same sentence. Fine.
- "buffers" (Going deeper): explained in place. Fine.
- "single point of failure" (Going deeper): not explained; I know it from work.
- "locality" (Going deeper heading): not explained.

Identifier, primary key, foreign key, natural key, surrogate key, UUID and
time-ordered are all defined at first use. Good.

## Self-check answers

1. Mine: an 8-byte counter from the one database that does the writing, kept
   internal. Several machines creating records without asking it moves me to a
   time-ordered UUID; a database that splits its key range moves me to a random
   UUID. **Matches.**
2. Mine: version 7 UUID made on the tablet, because the tablet has no
   connection to ask for the next number, and one PostgreSQL is an ordinary
   B-tree so time order keeps inserts at the end of the index. **Matches.** (I
   did not think to say "stored as 16 bytes".)
3. Mine: time-ordered identifiers only grow, so every insert falls in the top
   key range, which lives on one machine. Switch to version 4 so inserts spread.
   **Matches.**

## Pictures

- **Four ways to name a row.** Four stacked boxes, each with a sample value and
  one line of explanation; the first part of the version 7 value is underlined
  as the time. Readable at phone width in light and dark. The underline is
  clear in both. Good.
- **Inside each identifier.** Three bars to scale. I read it as: version 4 is
  nearly all random; version 7 puts 48 bits of time in front; Snowflake is half
  the length with time, machine, sequence. Readable in both modes. The two small
  Snowflake boxes are unlabelled inside and labelled to the right ("then 10:
  machine / then 12: sequence"); it took a second look to match them. The grey
  "6 fixed bits" block is small but its label is legible.
- **Which identifier.** Two questions, three outcomes, one footnote. Readable in
  both modes; arrows and yes/no labels are clear. The content problem is
  finding 2 above: the "no" exit of question 1 does not consider a range-split
  database.
- **Table "Then: who makes it".** Three columns fit the phone without
  scrolling, in both modes.
- No picture was blank or unreadable in the screenshots.

## Where I would have stopped

After "The decision in one picture" and its "In words" sentence. What I had by
then was a complete rule I could apply, and true as far as I can tell, with the
gaps in findings 1 to 3. I would have missed the most practical warning on the
page: 8 bytes for every column that stores a counter, not only the key itself.

## Layers

I followed everything through "How it fails" without stopping. "Going deeper"
lost me briefly at "Trading order for locality" (the 1,024 places) and at the
ticket servers' drift; neither blocked.

## The three changes that would help most

1. Make question 1 unambiguous everywhere it appears: say that many app servers
   inserting into one database is still "one database counting", and that a
   database which splits its key range is not the counter case even though the
   application sees one database (findings 1 and 2).
2. Say for each of the three kinds whether a separate public identifier is
   still needed, and reconcile the short answer with Buildkite dropping its pair
   (finding 3).
3. Say whether the recommended identifier, version 7, is exposed to the
   clock-backwards failure and to collisions, and where the "counter" in its
   defence lives (findings 10, 11, 12).
