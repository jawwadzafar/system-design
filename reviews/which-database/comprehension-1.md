# Comprehension review: which-database, round 1

**Verdict: PASS** (0 blocking, 9 slowing, 9 minor through "How it fails")

Read: the page file and phone screenshots 01 to 14 (light). Nothing else.

## Short answer, restated without looking

Start with a relational database, because it keeps data in tables and can
answer questions you did not think of in advance. Only move to a key-value or
document database when every question you ask is "fetch this record by its
key" and you have written down why the relational database cannot cope; if
your records just have an untidy shape, keep them as free-form records inside
the relational database instead of adding another system.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "every question fetches records by a known key" | "Key" is the hinge of the whole rule and I do not know what one is yet. It is explained two screens later. I carried a guess until then. | slowing |
| 2 | The short answer | "records with a loose shape", "free-form records" | Neither phrase is explained here. I guessed "records that do not all look alike". The page only makes it concrete much later ("JSON column"). | slowing |
| 3 | In plain words | "Two documents in the same collection need not have the same fields." | "Collection" is never explained. "Fields" is never explained either (I guessed: the named parts of a record). | minor |
| 4 | In plain words | "a nested record" | I had to look at the picture to see what "nested" means. The picture rescued it. | minor |
| 5 | The three kinds (table) | "Per-query cost. A vendor of a rival kind says such queries do not scale well under high traffic" | This is the only stated downside of the default and I could barely parse it. Which queries are "such queries"? What does "scale" mean? Who is the vendor, and am I meant to believe them or not? I came away with "a competitor says it gets expensive when busy", which is a guess. | slowing |
| 6 | The three kinds (table) | "some rules span several records"; "rules across records" | I do not know what a "rule" is here. No example is given (something like "an order must belong to a real customer" would have done it). The phrase returns in "What it costs" still without an example. | slowing |
| 7 | The three kinds (table) | "Checked links between records ... your code keeps linked records consistent" | "Consistent" is a word I do not know in this sense. "Checked links" needed a re-read. I only understood it later, from "does not check that a record another one points to exists". | slowing |
| 8 | Short answer, table and flow chart | Short answer: leave only when "every question fetches records by a known key". Table: document when "each record is a self-contained whole". Flow chart: "Key-value for lookups by key. Document for whole records." | The rule for choosing a document database is stated differently in three places. I could not tell whether "fetch by key" is also the test for a document database, or how I would choose between the two narrower kinds once I am allowed to leave. | slowing |
| 9 | Why relational is the default / When to leave it | "DynamoDB, its key-value database service" then "Dynamo, a key-value store it built for its own services" | Two Amazon things with nearly the same name, a section apart. I assumed they were the same thing, then doubted it. The page does not say how they relate. | minor |
| 10 | When to leave it | "a relational database would be inefficient and would limit availability" | Availability is defined, but not why a relational database would limit it. I had to take it on trust. | minor |
| 11 | When to leave it | "Discord's first message store was MongoDB. ... Discord moved to Cassandra" | The heading is about leaving relational, but this story is about leaving MongoDB, which the table told me is a document database. So nobody in this story left a relational database. On a phone, having forgotten what MongoDB is, I first read it as "Discord left relational". Either way I could not see what the example proves about leaving the default. | slowing |
| 12 | When to leave it | "Cassandra, a database that spreads data across many machines by key" | Which of the three kinds is Cassandra? It is not said. Later it has "rows" and "columns", which made me think relational, yet it is plainly not the default. I never worked out where it sits. | slowing |
| 13 | When to leave it | "no longer fitted in memory, and response times became unpredictable" | Why data must fit in memory at all (it is stored on disk, surely) is not said. I accepted it. | minor |
| 14 | Other kinds | "A relational database can do this with one table for each." | One table for each what? I guessed "one for things, one for links". | minor |
| 15 | What it costs | "MongoDB does not check that a record another one points to exists." | Had to read three times to parse the sentence. Once parsed, it is clear and useful. | minor |
| 16 | What it costs | "an update locks the whole row, so a large document changed by many users at once makes them wait" | "Locks" is not explained, though the consequence is. Also unclear why a "document" is in a relational row; I worked out it means the JSON column. | minor |
| 17 | Rough numbers | "16 mebibytes for a document, slightly more than 16 MB"; "for an item"; "for one field" | "Mebibytes" is an unfamiliar unit and the gloss only half helps. Record, item, document and field are used as if interchangeable; I was not sure the three rows compare the same thing. | minor |
| 18 | How it fails: two writes collide | "a write creates the row if it is missing, and when two writes overlap, the later one wins column by column. An edit that overlapped a delete brought the row back" | I needed two re-reads and a guess to build the sequence: delete removes the row, the edit arrives, the edit re-creates the row but only writes the text column, so the author is empty. The page gives the ingredients but not the sequence. | slowing |
| 19 | How it fails: deleting | "kept for 10 days by default so it can reach copies of the data that were offline" | I do not know that a database keeps several copies of data on different machines. "Copies ... that were offline" came from nowhere. Also "kept stopping for 10 seconds at a time to reclaim memory": why a database stops to do that is not said. I still got the main point (markers pile up and must be read past). | slowing |

No blocking confusion from the top through "How it fails".

### Going deeper (does not affect the verdict)

- "query surface", "largely converged", "non-relational system": lost me in the first paragraph. I did not understand what "the third" being "the real difference" means for my choice.
- "change engine, not kind": "engine" is not explained.
- "an update to one indexed field that had to be applied to all twelve indexes": I could not follow why that is bad.
- "ScyllaDB": named with no description at all.
- "a new strategic application": I do not know what makes an application strategic.
- "could lose writes it had confirmed": I understood this one, and it was alarming and useful.
- "Is storing together faster than joining?": understandable, and I liked that it admits nobody measured it.

## Terms used before explained, or never explained

- **key**: used in the short answer, explained in "In plain words".
- **loose shape / free-form records**: used in the short answer, never defined; made concrete only by "JSON column".
- **collection**: never explained.
- **field**: never explained.
- **nested**: never explained in words; the picture shows it.
- **rules (across records)**: never explained or exemplified.
- **consistent**: never explained.
- **scale / high traffic**: never explained.
- **vendor**: never explained.
- **lock**: never explained.
- **mebibyte**: half explained.
- **copies of the data (on other machines)**: never explained.
- **reclaim memory**: never explained.
- **outage**: never explained (guessable).
- **Cassandra's kind**: never stated.
- **Dynamo vs DynamoDB**: relation never stated.
- **NoSQL**: appears only in a link title in "Read or watch next", never explained.
- Going deeper: query surface, engine, indexed field, ScyllaDB, non-relational, strategic application.

Explained well at first use: table, join, SQL, transaction, document, read, write, availability, index, JSON, benchmark, tombstone, managed service.

## Check yourself: my answers before opening

1. **Mine:** A relational database, unless every question is a fetch by a known key and you have written down why relational cannot do the job. **Page:** the same. **Match.**
2. **Mine:** Try a JSON column inside the relational database first; it holds records with differing fields without adding another system to run. **Page:** the same, plus "keeps joins and transactions for everything else". **Match.**
3. **Mine:** Each delete left a marker (tombstone) behind, so loading the channel reads past millions of markers to reach the one real message; shorten how long markers are kept and make the code skip empty stretches. **Page:** the same. **Match.**

All three match. Question 3 can be answered by recall of one passage; it tests memory more than understanding, but I could answer it.

## Pictures

- **One order, three ways** (screenshot 02): Shows the same order as two linked tables, as one nested record, and as a key pointing at a sealed box. Fully readable at phone width; all text legible, nothing clipped. It is the most helpful thing on the page and fixed my uncertainty about "nested" and "join". Small point: the blue connector from the orders row to the two item rows is not labelled as "join", though the note under it ("Rows are linked by the order number") is enough.
- **The decision in one picture** (screenshot 05): Three numbered questions with yes/no arrows ending in "Start relational", "Stay relational" or "Use a narrower store". Readable at phone width; text is legible and not clipped. The dashed amber box for the narrower store reads as "caution", which suits it. It does not help me choose between key-value and document (see confusion 8).
- Neither picture is blank or broken in the screenshots.
- Not pictures, but seen on the phone: the three-column "three kinds" table is cramped but readable. The Sources table is very tall and narrow (three screens of four-word lines); readable, tiring.

## Where I would have stopped

After "The decision in one picture" and its one-line summary (screenshot 05). By then I had the rule, the three kinds, why relational is the default, and the flow chart. As far as I can tell from the page, that is complete and true to the short answer. I would have missed the costs and failures, but would not have left with a wrong idea, apart from possibly believing Discord left a relational database (confusion 11).

A reader on a phone who stops after the short answer box alone has a usable rule but two unexplained phrases in it ("known key", "loose shape").

## Layers

I could follow everything down to and including "How it fails", with re-reading at the points listed. The two Cassandra failure stories were the hardest part: I got the lesson of each but had to assemble the mechanism myself. "Going deeper" lost me in its first paragraph ("query surface", "converged") and only the last item ("Check the defaults") landed fully.

## The three changes that would help most

1. **Sort out the Discord and Cassandra story.** Say which kind Cassandra is, and say plainly that Discord left a document database, not a relational one, so the reader knows what the example is evidence for. Lay out the edit-versus-delete collision as an ordered sequence, and explain that the database keeps copies on several machines before mentioning "copies ... that were offline".
2. **Rewrite the relational "What you give up" cell and give "rules across records" one concrete example.** The only stated downside of the default is the least clear sentence on the page ("such queries do not scale well under high traffic"), and "rules" is used three times without ever being shown.
3. **Make the short answer self-contained and the document rule consistent.** Explain "key" and "loose shape" in a few words where they first appear, and state one test for when a document database fits, the same in the short answer, the table and the flow chart, including how to choose between document and key-value.
