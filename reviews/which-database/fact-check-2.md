# Fact check: which-database, round 2

**Verdict: FAIL**

No claim was found to be wrong, and every round 1 finding was dealt with. The
page fails on one narrow ground, the same kind that failed it in round 1:

- **Uber's site refused my request (HTTP 406), and the page does not say
  so.** Two claims that were reworded after round 1 rest on the Uber article.
  Under `docs/sources.md` ("When a site refuses the request") I mark them
  `could not verify`, and such claims stay only with a plain label on the
  page. The Uber row of the ledger carries no label. The research log already
  records that the article was read only on "a retry with browser-like
  headers" after a 406, and round 1 did the same. The fix is one ledger cell
  (Ledger finding 1).

The Guardian article, by contrast, **opened** this round: one plain request
returned HTTP 200 and the full article. All Guardian claims are now checked
against the source, so the ledger's label for that row is out of date in the
other direction (Ledger finding 2).

Checked on 2026-12-24. Page: `content/decisions/which-database.md` as it
stands, `content/assets/which-database/three-questions.svg`, and
`reviews/which-database/changes-after-round-1.diff`.

Scope of this round: every round 1 finding; every claim, number, name,
quotation and ledger row that is new or changed in the diff; every Guardian
claim; added or changed links. Claims that round 1 marked `supported` and
that the diff did not touch were not checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 26 |
| supported with a wording fix | 4 |
| not supported | 0 |
| could not verify | 2 |
| own inference | 7 |
| Total | 39 |

## How sources were opened

Each source was downloaded again on 2026-12-24 with one plain request and
read as raw text (`w3m -dump` for pages, `pdftotext` for PDFs). No
summarising tool was used.

- **The Guardian, "Bye bye Mongo, Hello Postgres".** HTTP 200 on the first
  and only request. Read in full: all three parts, about 3,600 words, by
  McMahon, Chiorean, Coleman and Askoolum, dated 30 November 2018.
- **Discord 2017 and Discord 2023.** Both 200. Read the passages named in the
  table, in context. Images not seen.
- **Stonebraker and Pavlo (2024).** The SIGMOD Record copy now linked from
  the page. 200; title, authors and the footer "SIGMOD Record, June 2024
  (Vol. 53, No. 2)" confirmed. Read the abstract and the passages in 2.2 and
  2.3 that the changed wording rests on. "S&P" below.
- **Elhemali and others (2022), the DynamoDB paper.** 200. Read the abstract
  and section 2, "History".
- **AWS "NoSQL design for DynamoDB", the DynamoDB guide's introduction, and
  MongoDB "Data Modeling".** All 200. Read the passages named.
- **Uber (2016).** HTTP 406 on my one request. I did not retry with other
  headers. A raw-text copy of the article, saved earlier today in the shared
  temporary directory (apparently by the round 1 checker, who used
  browser-like headers), contains the passages quoted below. I report what
  that copy says, but I do not count it as my own check.

## Round 1 findings: were they dealt with?

| Round 1 item | Asked for | On the page now |
|---|---|---|
| Claim 11 | DynamoDB is "key-value and document", in two places | Done, both places |
| Claim 13 | "not trivial" for "much harder" | Done |
| Claim 16 | "Around November 2015" | Done |
| Claim 41 | "can be slow and costly" | Done |
| Claim 43 | drop "when read" | Done |
| Claim 47 | "managed its own MongoDB cluster"; check against the article | Done, and now confirmed in the article (claim 26 below) |
| Claim 51 | "are converging" | Done |
| Claim 52 | heading "Some migrations..." | Done |
| Claim 53 | the twelve indexes are an example | Done |
| Claim 54 | "its own layer on MySQL"; "two kept a relational or Cassandra-style engine" | Done. One word left over: see claim 34 |
| Claim 58 | "looks dated to us"; "since 2005"; add to "Our own reasoning" | Done, all three |
| Heading "Other kinds, usually added later" | shorten or label | Shortened to "Other kinds" |
| Claim 1 (optional) | definitions under "Our own reasoning" | Done |
| Ledger 1 | add a row for the 2022 DynamoDB paper | Done, with the access level round 1 gave |
| Ledger 2 | replace the Stonebraker and Pavlo access cell | Done, word for word |
| Link | replace the `db.cs.cmu.edu` link in both places | Done, both places |
| Eight Guardian claims unverified and unlabelled | verify, cut or label | Three were cut (the rebuildable search engine; ten months; 2.4 million articles). The rest were labelled, and are now verified (claims 15, 20, 26 to 29, 38) |

Claims cut since round 1 and no longer on the page: the Guardian's search
engine as a rebuildable copy; ten months and 2.4 million articles; Discord's
177 machines and upkeep; "storing together or joining"; "do not design until
you know the questions"; how to spot an unplanned question. Each was also
removed from the "Used for" cell of its ledger row. I found no leftover.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Reworded short answer: leave only when every question fetches a record by its key and you have written down why; a key is "the name it is stored under"; a relational database "can hold free-form records too" | The short answer | own inference | The verdict is labelled as the project's synthesis in "Our own reasoning". The last clause is supported by claim 15 and PostgreSQL's JSON type (round 1, claim 20) | |
| 2 | Two documents stored side by side need not have the same fields; a field is a named part of a record | In plain words | supported | MongoDB Data Modeling: documents in a single collection "are not required to have the same set of fields or data types". The definition of "field" is listed under "Our own reasoning" | |
| 3 | Relational gives up "some speed when very busy. Amazon, which sells a rival kind, says relational queries cost more each and cope poorly with heavy traffic" | Table | supported | AWS NoSQL design: in a relational system "queries are relatively expensive and don't scale well in high-traffic situations". Amazon sells DynamoDB, so "sells a rival kind" is true (it sells relational services as well; the page does not say otherwise) | |
| 4 | "Choose it when" cells for all three kinds, and "Both narrower kinds share one test... Whether the database must look inside the record picks between them" | Table and the line under it | own inference | Labelled in "Our own reasoning" (second bullet), including the look-inside test. Consistent with S&P 2.2 (a key-value system is unaware of the value's contents) | |
| 5 | In MongoDB "your code must keep linked records in step"; links are not checked | Table | supported | MongoDB comparison table: MongoDB "does not currently enforce foreign key constraints. If you use references, your application must keep related data consistent" | |
| 6 | DynamoDB is Amazon's "key-value and document database service"; "DynamoDB (key-value and document)" | Why relational is the default; size table | supported | DynamoDB guide, introduction: DynamoDB "supports both key-value and document data models" | |
| 7 | Amazon's guide: a relational design does not need the questions in advance and can be extended | Why relational is the default | supported | AWS NoSQL design: create a normalised model "without thinking about access patterns", then "extend it later when new questions and query requirements arise" | |
| 8 | A 2024 survey by Stonebraker and Pavlo: relational can act as a key-value store; growing a key-value store into something richer "is not trivial, they say" | Why relational is the default | supported | S&P 2.2: "It is not trivial to re-engineer a KV store to make it support a complex data model, whereas RDBMSs easily emulates KV stores without any changes" | |
| 9 | Amazon built Dynamo for its own services "before it sold DynamoDB" | When to leave it | supported | DynamoDB paper, section 2: Dynamo is DynamoDB's "predecessor", "the first NoSQL database system developed at Amazon"; DynamoDB is "a public service launched in 2012" | |
| 10 | "Discord did not leave a relational database. Its first message store was MongoDB, a document database" | When to leave it | supported | Discord 2017: "Everything on Discord was stored in a single MongoDB replica set"; messages "were stored in a MongoDB collection" | |
| 11 | "Around November 2015", at about 100 million stored messages, data and index no longer fitted in memory | When to leave it | supported | Discord 2017: "Around November 2015, we reached 100 million stored messages"; "the data and the index could no longer fit in RAM and latencies started to become unpredictable" | |
| 12 | Discord calls Cassandra a "KKV store"; one key picks the machine that holds the data and a second key sorts the rows there | When to leave it | supported | Discord 2017: "The best way to describe Cassandra to a newcomer is that it is a KKV store." The partition key "is used to determine which node the data lives on"; the clustering key is "how the rows are sorted". The quotation is exact, short and marked | |
| 13 | Cassandra is "a relative of key-value" | When to leave it | own inference | Labelled in "Our own reasoning" (fourth bullet). Reasonable: Discord's own name for it is built from "key" and "value" | |
| 14 | "Both show a general-purpose database outgrown by one narrow, known pattern at high volume" | When to leave it | own inference | Labelled in "Our own reasoning". Holds for Amazon (Dynamo paper, round 1 claim 15) and Discord (claim 11) | |
| 15 | The Guardian "reports doing this in 2018: it moved its publishing tool from MongoDB to Postgres and kept each document in a JSON column, so the shape of its data barely changed" | Records that vary are not a reason to leave | supported with a wording fix | Guardian: "In April the Guardian switched off the Mongo DB cluster... after completing a migration to PostgreSQL"; Postgres "does have a JSONB column type"; "We hoped that by using the JSONB type, we could migrate off Mongo onto Postgres with minimal changes to our data model." The article states this as the aim. It does not report afterwards how much the data model changed | Replace "so the shape of its data barely changed" with "to keep its data model nearly unchanged" |
| 16 | A relational database can store a graph "with one table for the things and one for the links" | Other kinds | supported | S&P 2.8: a Node table and an Edge table | |
| 17 | Diagram "Three questions": new box text, description and alt text ("use a JSON column if your records vary in what they hold"; "key-value if the database never needs to look inside a record, document if it does") | `three-questions.svg`; The decision in one picture | own inference | The SVG text, its description and the page's alt text say the same thing as each other and as the table (claim 4). Labelled as the project's synthesis | |
| 18 | "Take 'every order belongs to a real customer'... MongoDB does not check that the customer an order points to exists" | What it costs | supported | MongoDB: see claim 5 ("A foreign key constraint enforces that a reference always points to an existing record"; MongoDB does not enforce them). The example rule is listed under "Our own reasoning" | |
| 19 | The Guardian judged Postgres ample for about 2.3 million items and a few hundred people at once; 2,300,000 ÷ 100,000,000 = about 2% | Rough numbers | supported | Guardian: "approximately 2.3m content items"; "we were confident Postgres could cope... there are normally only a few hundred concurrent users – not exactly high performance computing!" Arithmetic redone: 2.3%, about 2%. The comparison with Discord is labelled as the project's own | |
| 20 | "In a key-value design that question can be slow and costly" | How it fails: a question you did not plan for | supported | AWS NoSQL design: outside the designed ways, "queries can be expensive and slow" | |
| 21 | In Cassandra a write creates the row if missing, and the later write wins column by column | How it fails: two writes collide | supported | Discord 2017: everything Cassandra does "is essentially an upsert even if you provide only certain columns"; conflicts are resolved by "'last write wins' semantics on a per column basis" | |
| 22 | The numbered sequence: the delete removed the row; the edit wrote only the new text; that write brought the row back with only its key and the new text, the author gone | How it fails: two writes collide | own inference | Labelled in "Our own reasoning" as "our ordering of what Discord describes". Discord gives the outcome, not the steps: "we ended up with a row that was missing all the data except the primary key and the text since all Cassandra writes are upserts", and errors "telling us that author_id was null". "Which is all an edit changes" follows from Discord's rejected alternative, "Write the whole message back when editing". The ordering holds. Discord's own diagram of the race is an image and was not seen | |
| 23 | Discord treated a message with no author as damaged "and deleted it" | How it fails: two writes collide | supported | Discord 2017: "choosing a column that was required (in this case author_id) and deleting the message if it was null" | |
| 24 | Cassandra "kept stopping for 10 seconds at a time to free memory it had used up" | How it fails: deleting leaves work behind | supported | Discord 2017: "running 10 second 'stop-the-world' GC constantly"; "generating garbage faster than the JVM could collect it" | |
| 25 | "Cassandra keeps copies of the data on several machines. So a delete is itself a write: a marker called a tombstone, kept for 10 days by default so it can reach any copy whose machine was offline" | How it fails: deleting leaves work behind | supported | Discord 2017: Cassandra "has to replicate deletes to other nodes and do it even if other nodes are temporarily unavailable. Cassandra does this by treating deletes as a form of write called a 'tombstone.'" Tombstones live "10 days by default". Also "a 12 node cluster with a replica factor of 3" | |
| 26 | "The Guardian managed its own MongoDB cluster" | How it fails: running it is the hard part | supported | Guardian: "we needed to run the database cluster and OpsManager on our own infrastructure in AWS rather than using Mongo's managed database offering". The round 1 worry is settled: the article supports "managed its own cluster" | |
| 27 | Two outages from database problems, each stopping publication for at least an hour; at least two months of engineering time a year managing the database | How it fails: running it is the hard part | supported | Guardian: "two significant outages due to database problems, each preventing publication on theguardian.com for at least an hour"; "We lost at least two months of engineering time a year doing this database management work" | |
| 28 | "Its stated reasons for leaving were about running the database, not about documents" | How it fails: running it is the hard part | supported with a wording fix | Guardian: "All of these problems, combined with the hefty annual fee we were paying for the support contract and OpsManager, left us looking for an alternative". Nothing in the article blames the document model, so the second half is right. The first half drops the fee, which the article names as a reason in the same sentence | Replace the sentence with "Its stated reasons for leaving were upkeep work and fees, not documents." |
| 29 | "The Guardian moved to one" (a managed service) | How it fails: running it is the hard part | supported | Guardian: first requirement "Minimal database management required"; "ultimately choosing to use Postgres on AWS RDS"; "Database management is important and hard – and we'd rather not be doing it ourselves". The general advice is labelled as the project's own | |
| 30 | Stonebraker and Pavlo "argue the first two are converging" | Going deeper | supported | S&P 2.3: the two kinds of systems "will soon be effectively identical"; "the SQL standard added a JSON data type and operations in 2016"; "by the end of the 2010s, almost every NoSQL DBMS added a SQL interface" | |
| 31 | "Some migrations change engine, not kind"; "the engine is the software underneath"; of six published moves, "two kept a relational or Cassandra-style engine" | Going deeper | own inference | The count is labelled. The six are in the research notes: Amazon to Dynamo, Amazon to DynamoDB, Discord to Cassandra, Discord to ScyllaDB, Uber, the Guardian. Each now has a ledger row. The two are Uber (Postgres to a layer on MySQL) and Discord 2022 (Cassandra to ScyllaDB); the count holds as worded | |
| 32 | Uber's 2016 account "gives an example: on a table with twelve indexes, an update to one indexed field must reach all twelve"; upgrades took many hours | Going deeper | could not verify | Uber returned HTTP 406 to my request. The copy saved earlier today reads: "if we have a table with a dozen indexes defined on it, an update to a field that is only covered by a single index must be propagated into all 12 indexes"; the upgrade "took so many hours that we couldn't afford to do the process again". The wording is the one round 1 asked for | Label needed: see Ledger finding 1 |
| 33 | "Uber's answer was its own layer on MySQL, another relational database" | Going deeper | could not verify | Uber returned HTTP 406. The saved copy reads: "we now use Schemaless, a novel database sharding layer built on top of MySQL" | Label needed: see Ledger finding 1 |
| 34 | "Discord's 2022 move from Cassandra to ScyllaDB, a Cassandra-compatible database, kept the same model too" | Going deeper | supported with a wording fix | Discord 2023: "ScyllaDB, a Cassandra-compatible database written in C++"; "We switched our messages database over in May 2022". The words quoted on the page match the source. The fault is "too": it says Uber also kept the same model. Round 1 (claim 54) found the source does not show that, and the page's count was reworded for that reason | Replace "kept the same model too" with "kept the same model" |
| 35 | "Amazon's 2007 claim that relational databases limit scale looks dated to us: Stonebraker and Pavlo argue the major advances since 2005 have been in relational systems" | Going deeper | supported | S&P abstract: "this same evolution has continued since 2005"; "We also discuss DBMS implementations and argue that the major advancements have been in the RM systems". "Looks dated to us" is marked in the sentence and listed under "Our own reasoning" | |
| 36 | Self-check answer 2: a JSON column "holds records with differing fields and adds no new system to run" | Check yourself | supported | Restates claim 15 and PostgreSQL's JSON type | |
| 37 | Reading list, Discord: "Choosing from written requirements, then being surprised" | Read or watch next | supported | Discord 2017: "Next we defined our requirements"; a later section is titled "The Big Surprise" | |
| 38 | Reading list, the Guardian: "A migration at ordinary scale, with the outages it caused" | Read or watch next | supported with a wording fix | True as written: the Guardian reports that the migration's proxy caused three production outages of about two minutes each. But the only outages this page describes are the two hour-long ones, which came before the migration and were a reason for it. A reader will take "the outages it caused" to mean those | Replace "with the outages it caused" with "and the outages around it" |
| 39 | Reading list, Stonebraker and Pavlo: "The case for the relational default, from one side. We read parts of it", with the new link | Read or watch next | supported | The link returns the paper. The abstract argues that the relational model "continues to be the dominant data model". "We read parts of it" matches the ledger | |

## The Guardian: what the brief asked me to check

- **Did the article open?** Yes, on one ordinary request, HTTP 200. No
  workaround was needed or used.
- **Is every Guardian claim on the page in the article?** Yes: claims 15, 19,
  26, 27, 28, 29 and 38, with three wording fixes that are about emphasis,
  not truth.
- **Is every Guardian claim within what
  `research/which-database/written-sources.md` records as verified?** Yes.
  The JSONB column and "the data model barely changed", self-managing the
  cluster, two outages, the two months a year, 2.3 million items, a few
  hundred concurrent users and the managed service are all there, marked
  `[verified: read in source]`. The research note also lists "licence and
  support cost" among the reasons for leaving, which the page drops (claim
  28).
- **Is the page's label accurate?** It was when written. It is not now: see
  Ledger finding 2.

## Ledger findings

1. **Uber row: the access cell hides a refused request. This is the failing
   item.** The research log says of this source: "First fetch returned HTTP
   406; a retry with browser-like headers succeeded." Round 1 records the
   same. My plain request got 406. `docs/sources.md` allows claims on such a
   source to stay only with a plain label, and notes that pages researched
   before the rule "say so in their ledgers". Add to the end of the Uber
   access cell: "The site refuses plain requests (406). Research and the
   round 1 fact checker read it with browser-like headers, before the
   project's rule against that; round 2 did not re-check it". The
   alternative is to cut the three Uber sentences and change the count of
   moves.
2. **Guardian row: the label is out of date.** The cell says the site refused
   the fact checker and the claims "were not re-checked". In round 2 the site
   answered and I read the whole article. Replace the access cell with:
   "full text read by research and, after one refused attempt in round 1, by
   the fact checker in round 2". The "Used for" cell is accurate.
3. **DynamoDB paper row.** Matches the research log (S2: abstract, start of
   section 1, all of section 2). All three "Used for" items are in section 2
   as I read it.
4. **Stonebraker and Pavlo row.** Matches round 1's wording exactly.
   "Storing together or joining" was removed from "Used for", matching the
   cut. Accurate.
5. **Discord rows.** 2017: "Cassandra as a 'KKV store' with copies on several
   machines" is supported (claims 12 and 25); "expecting little upkeep" was
   removed with the claim. 2023: now only "The move to ScyllaDB, a
   Cassandra-compatible database", which is what the page uses.
6. **MongoDB and AWS rows.** "Storing together" and "knowing the questions
   first" were removed, matching the cuts.
7. **"Our own reasoning" list.** Every item round 1 asked for is there: the
   look-inside test, the plain definitions, "a relative of key-value", "looks
   dated", and the ordering of the collision. "The Guardian and Amazon report
   their own preference" for a managed service is now supported for both
   (Guardian: "we'd rather not be doing it ourselves"; DynamoDB paper:
   engineers "preferred to use these services instead of managing their own
   systems like Dynamo").
8. **Nothing rests on `model memory` or `secondary summary`.** No talk is
   implied to have been watched.

## Link findings

| Link | Result |
|---|---|
| `sigmodrecord.org/publications/sigmodRecord/2406/pdfs/04_Surveys_Stonebraker.pdf` (new; reading list and ledger) | Resolves (200). It is the paper |
| `usenix.org/system/files/atc22-elhemali.pdf` (new; ledger) | Resolves (200). It is the paper |
| Guardian article (reading list and ledger) | Resolves (200) on a plain request. It is the article |
| Uber article (unchanged) | **HTTP 406** on a plain request. Not retried. See Ledger finding 1 |
| Both Discord posts, AWS NoSQL design, AWS Constraints, MongoDB Data Modeling, MongoDB Limits, both PostgreSQL pages, Dynamo paper, Fowler, McKinley, Jepsen | Resolve (200) |
| `requirements-first.md`, `add-a-cache.md`, both SVG files | Exist |

The old `db.cs.cmu.edu` link is gone from the page.

## Honesty rules

- **Copied text:** one quotation, "KKV store", two words, marked and
  attributed. Nothing else is quoted.
- **Copied figures:** none.
- **Invented numbers:** none. No number was added by the revision.
- **Numbers carry their conditions:** unchanged from round 1, and still met.
- **Incidents are first-party:** yes.

## What I could not check and why

- **The Uber article by my own request.** The site returned 406 and I did
  not work around it. Claims 32 and 33 agree with a text copy made earlier
  today with browser-like headers, and with round 1's report.
- **Discord's diagram of the edit and delete race.** It is an image. Claim 22
  rests on the text around it.
- **Whether Discord's data model was unchanged in the move to ScyllaDB**
  beyond "Cassandra-compatible" and a straight copy of the data. Round 1
  accepted this; I found nothing against it.
- **Claims that round 1 supported and the diff did not touch.** Out of scope.

## Fixes that matter most

1. Uber ledger row: add the label about the refused request (Ledger finding
   1). This alone turns the verdict.
2. Guardian ledger row: replace the out-of-date label (Ledger finding 2).
3. Claim 34: drop "too".
4. Claim 28: name the fees among the Guardian's reasons.
5. Claim 15: the JSON column was chosen to keep the data model; the article
   does not report the result.
6. Claim 38: "the outages around it".
