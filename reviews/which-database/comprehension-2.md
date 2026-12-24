# Comprehension review: which-database, round 2

**Verdict: PASS** (0 blocking, 8 slowing, 10 minor)

Read: `content/decisions/which-database.md` and phone screenshots 01 to 14
(light). Nothing else.

## The short answer, restated

Start with a relational database, the kind that keeps data in tables, because
it can answer questions you did not plan for. Only move to a key-value or
document database when every question you ask fetches a record by its key and
you have written down why relational cannot do the job; records that merely
differ in what they hold are not a reason, because relational can hold those
too.

I believe that is right. It matches the page's own answer to question 1.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "If your records only vary in what they contain, a relational database can hold free-form records too." | "Free-form records" is not explained here. I only understood it much later, at the JSON column section. "Only vary" also reads oddly on first pass. | minor |
| 2 | First: list the questions | "list a customer's orders, newest first" | The whole decision turns on whether a question "fetches by a known key". The page gives this example question and never says whether it passes that test. I guessed it does not (the key is the order number, not the customer), but I am not sure. | slowing |
| 3 | The three kinds (table) | "Every question fetches one whole record by its key, and the database must still read the fields inside it" | If every question fetches a whole record by key, why would the database need to read the fields? No example is given. The key-value row then says I give up "search by any other field", which suggests a document database can search by other fields, which seems to contradict "every question fetches by key". I could not tell what a document database is actually for. | slowing |
| 4 | The three kinds (table) | "Links between records are not checked ... your code must keep linked records in step" | "In step" is vague. I worked it out only when "What it costs" gave the customer example. | minor |
| 5 | When to leave it | "Dynamo, a key-value store it built for its own services before it sold DynamoDB" | Two nearly identical names. I had to re-read to see they are different things. | minor |
| 6 | When to leave it | "Discord did not leave a relational database." | The heading is "When to leave it" (relational). The second example then opens by saying it is not an example of that. I stopped and wondered why it was here; the next paragraph explains, but late. | slowing |
| 7 | When to leave it | "a 'KKV store': a relative of key-value in which one key picks the machine that holds the data and a second key sorts the rows there" | Nothing so far said data sits on several machines. "Rows" in a key-value relative? I thought key-value had sealed values, not rows. I did not form a picture; I moved on. | slowing |
| 8 | What it costs | "an update locks the whole row" | "Locks" is not defined. The rest of the sentence ("makes them wait for each other") let me guess. | minor |
| 9 | Rough numbers | "400 KB", "16 mebibytes ... slightly more than 16 MB", "1 GB" | No sense of how big these are in ordinary terms (how many orders, how much text). "Mebibytes" is a strange word and the aside about MB makes it more distracting, not less. | minor |
| 10 | Rough numbers | "2,300,000 ÷ 100,000,000 = about 2% of the message count" | Compares newspaper "items" with chat messages. I accept the point but was unsure the things are comparable. | minor |
| 11 | Two writes collide | "when two writes overlap, the later one wins column by column" | Had to re-read twice. "Column by column" only made sense after the numbered steps, which are good. It is also unclear how a delete "overlaps" an edit if step 1 finished before step 2. | slowing |
| 12 | Two writes collide | "Where the database cannot join two writes into one step" | "Join" was defined earlier as combining matching rows. Here it means something else. I think this is the "transaction" idea from earlier, but the page does not use that word here. | slowing |
| 13 | Deleting leaves work behind | "It kept stopping for 10 seconds at a time to free memory it had used up." | Not connected to the markers. Why do deleted messages use up memory? | minor |
| 14 | Deleting leaves work behind | "kept for 10 days by default so it can reach any copy whose machine was offline" | Had to re-read. I got there: a machine that was off needs to be told about the delete later. One more half-sentence would have saved the re-read. | slowing |
| 15 | Running it is the hard part | "Its stated reasons for leaving were upkeep work and fees, not documents." | "Not documents" is cryptic. I guess: they did not leave because storing documents was a bad idea. "Fees" for what, if they ran it themselves? | slowing |
| 16 | Read or watch next | heading | Nothing in the list is a video. | minor |
| 17 | Sources | "Read by research from a university course copy ... confirmed ... by the fact checker, round 1"; "whose site refuses plain requests" | Internal process talk. I do not know what "research", "round 1" or "plain requests" are. | minor |
| 18 | Going deeper | "query surface"; "strategic application"; "could lose writes it had confirmed" | Lost me somewhat, as allowed. "Confirmed" to whom? | minor (Going deeper) |

## Terms used before explained, or never explained

- "free-form records" (short answer): never defined directly.
- "queries" (table: "relational queries cost more each"): assumed from "can be queried"; fine.
- "traffic" (table): not defined; guessable.
- "Postgres" and "PostgreSQL": both names used; never said to be the same thing.
- "locks" (What it costs): not defined.
- "KB", "MB", "GB", "mebibytes" (Rough numbers): not defined.
- "outages" (Running it): not defined; guessable.
- "NoSQL" (reading list and sources): never explained.
- "data model" (Records that vary: "to keep its data model nearly unchanged"): used before Going deeper half-explains it.
- "column by column" (How it fails): not explained.
- "engine", "query surface", "strategic application" (Going deeper): the first is defined, the others are not.

Explained well at first use: key, table, join, SQL, transaction, document,
field, read, write, availability, index, JSON, benchmark, tombstone, cluster,
managed service.

## Check yourself: my answers before opening

1. Relational, unless every question fetches by a known key and I have
   written down why relational cannot do it. **Matched.**
2. Keep the relational database and put the varying parts in a JSON column,
   so there is no extra system to run. **Matched.**
3. Each delete left a marker (tombstone) that is kept for days; loading the
   channel reads past millions of markers to reach the one message. Fix:
   keep markers for less time and make the code skip empty stretches.
   **Matched.**

In the screenshots the three answers are closed, as intended, and the
questions are readable.

## Pictures

- **One order, three ways** (screenshot 02): clear and readable at phone
  width. Two small tables joined by a blue line on order 1001; a nested
  record in code font; a key box with an arrow to a dashed "sealed" box. It
  shows exactly what the text above says. The best part of the page.
- **Three questions** (screenshot 05): readable at phone width, all labels
  legible. Three numbered question boxes, "no" branches to blue "Start
  relational" / "Stay relational" boxes, final "yes" to a dashed "Use a
  narrower store" box. I could follow it without the text. The line "a 'no'
  to any of the three questions means relational" underneath is a good
  summary.
- Neither picture is blank or cut off. Both tables in the body fit the
  screen. The three-column Sources table is cramped (very narrow columns,
  one row runs most of a screen) but readable.

## Where I would have stopped

After "The decision in one picture" and its one-line summary (screenshot 05).
By then I had the default, the two conditions for leaving, the JSON column
escape, and a picture to remember. As far as I can tell that is complete and
true to the rest of the page. On a phone with interruptions, "When to leave
it" is where my attention dipped first (items 6 and 7).

## The layers

I could follow everything from the top through "How it fails". Nothing
blocked me. The four failure stories are concrete and the defences are
usable. "Going deeper" lost me at "query surface" and "how the system spreads
across machines", and I did not get why the third choice is "the real
difference"; that is acceptable for that layer.

## The three changes that would help most

1. **Make the document row concrete.** Say, with one example, what "the
   database must still read the fields inside it" means when every question
   fetches by key, and resolve the apparent clash with key-value giving up
   "search by any other field" (items 3 and 2). Also say whether "list a
   customer's orders, newest first" counts as a fetch by key.
2. **Fix the Discord paragraph in "When to leave it".** Say up front why a
   story that is not about leaving relational is in this section, and either
   explain the "KKV store" sentence in beginner terms or drop the detail
   (items 6 and 7).
3. **Tighten three phrases in "How it fails".** "The later one wins column by
   column", "join two writes into one step" (reuses "join" in a new sense;
   the page already has "transaction"), and "not documents" (items 11, 12,
   15).
