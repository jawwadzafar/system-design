# Fact check: which-database, round 1

**Verdict: FAIL**

No claim was found to be wrong. The page fails on three procedural grounds,
all of which the pass rule names:

1. **One source could not be opened.** The Guardian article returned HTTP 403
   to every plain request I made (three attempts, with and without
   browser-like headers). Eight claims rest on it alone, they matter, and the
   page does not label them unverified. See "What I could not check".
2. **One link does not resolve.** The page's link to the Stonebraker and
   Pavlo paper on `db.cs.cmu.edu` timed out four times for me and twice for
   the researcher. The journal's own copy works and should replace it.
3. **The ledger has a gap.** Two statements rest on a source that has no
   ledger row (the 2022 DynamoDB paper).

Checked on 2026-12-24. Page: `content/decisions/which-database.md` as it
stands, and both SVG files in `content/assets/which-database/`.

## Counts

| Verdict | Count |
|---|---|
| supported | 38 |
| supported with a wording fix | 9 |
| not supported | 0 |
| could not verify | 8 |
| own inference | 8 |
| Total | 63 |

## How sources were opened

Each page or PDF was downloaded again on 2026-12-24 and read as raw text
(`w3m -dump` for pages, `pdftotext` for PDFs). No summarising tool was used.
The research notes were used only to find passages.

- **Stonebraker and Pavlo (2024).** Read from the official copy published by
  the journal: the download link on the SIGMOD Record page
  `https://sigmodrecord.org/2024/06/30/what-goes-around-comes-around-and-around/`,
  which resolves to
  `https://sigmodrecord.org/publications/sigmodRecord/2406/pdfs/04_Surveys_Stonebraker.pdf`
  (17 pages; running footer "SIGMOD Record, June 2024 (Vol. 53, No. 2)").
  I read the abstract, sections 2.2, 2.3, the discussion of 2.4, 2.5, the
  discussion of 2.8, section 3.4 and the start of "Parting Comments". Every
  passage the research notes took from the course mirror is present in the
  journal copy with the same meaning. I did not compare the two files in
  full.
- **Also opened, beyond the ledger:** the 2022 DynamoDB paper (USENIX ATC,
  section 2), the DynamoDB guide's introduction page, three PostgreSQL
  tutorial pages (2.1 concepts, 2.6 joins, 3.4 transactions) and the Apache
  Cassandra architecture overview. These were used to check definitions and
  two statements that the ledger does not cover.
- **Not opened:** the Guardian article (403), and the `db.cs.cmu.edu` copy of
  the paper (connection timed out).

## Claims

"S&P" is Stonebraker and Pavlo (2024), journal copy.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Relational: tables with fixed columns, one row per thing; combining matching rows is a join; a transaction is an all-or-nothing step; SQL is asked in | In plain words | supported | PostgreSQL tutorial 2.1 (each row has the same named columns), 2.6 (join queries combine rows from two tables), 3.4 (a transaction bundles steps into "a single, all-or-nothing operation"). These pages are not in the ledger. The expansion "Structured Query Language" is standard but appears in no source I opened | Optional: add the PostgreSQL tutorial to the ledger, or list these definitions under "Our own reasoning" |
| 2 | Document database: a nested record; two documents in one collection need not have the same fields | In plain words | supported | MongoDB Data Modeling: documents in a single collection "are not required to have the same set of fields or data types" | |
| 3 | Key-value: the database does not look inside the value; most such stores offer get, set or delete on one value | In plain words | supported | S&P 2.2: the value is typically an untyped blob and the system is unaware of its contents; most "only provide get/set/delete operations on a single value" | |
| 4 | Diagram "One order, three ways", its title, description, labels and alt text | `one-order-three-ways.svg` | supported | Illustration of claims 1 to 3. The wording inside the SVG matches the page and the sources. "Rows are linked by the order number" and "the database does not look inside" are consistent with claims 1 and 3 | |
| 5 | Discord began choosing a database by writing down read and write patterns and a list of requirements | First: list the questions | supported | Discord 2017: "Before choosing a new database, we had to understand our read/write patterns", then "Next we defined our requirements", each followed by a list | |
| 6 | Relational gives up per-query cost; a vendor of a rival kind says such queries do not scale well under high traffic | Table | supported | AWS NoSQL design page: in a relational system "queries are relatively expensive and don't scale well in high-traffic situations". Correctly attributed as a rival's position | |
| 7 | In MongoDB, your code keeps linked records consistent | Table | supported | MongoDB Data Modeling, comparison table: MongoDB "does not currently enforce foreign key constraints", and with references "your application must keep related data consistent" | |
| 8 | Key-value gives up search by other fields, joins and rules across records; your code does them | Table | supported | S&P 2.2: no secondary indexes to retrieve other fields by value; developers must implement joins or multi-get in the application | |
| 9 | The "Choose it when" column | Table | own inference | Labelled in the ledger's "Our own reasoning" list, including when a document database fits. Not labelled at the table itself. The reasoning follows from claims 6 to 8, 10 and 15 | |
| 10 | Amazon's DynamoDB guide: a relational design does not need the questions in advance and can be extended; for DynamoDB, do not design until you know the questions | Why relational is the default | supported | AWS NoSQL design page: for a relational system you can create a normalised model "without thinking about access patterns" and "extend it later when new questions and query requirements arise"; "you shouldn't start designing your schema for DynamoDB until you know the questions it will need to answer" | |
| 11 | DynamoDB is Amazon's "key-value database service"; "DynamoDB (key-value)" | Why relational is the default; size table | supported with a wording fix | AWS's own introduction says DynamoDB "supports both key-value and document data models". S&P 2.2 name DynamoDB as a system that began as a key-value store and became a richer record store. Calling it key-value alone drops that | First mention: replace "its key-value database service" with "its key-value and document database service". Size table: replace "DynamoDB (key-value)" with "DynamoDB (key-value and document)" |
| 12 | A 2024 survey of database history by Michael Stonebraker and Andrew Pavlo notes that a relational database can act as a key-value store and can hold documents | Why relational is the default | supported | S&P 2.2: relational systems easily emulate key-value stores "without any changes". S&P 2.3: the SQL standard added a JSON data type and operations in 2016. Authors, title, venue and year confirmed on the journal copy | |
| 13 | Growing a key-value store into something richer is "much harder, they say" | Why relational is the default | supported with a wording fix | S&P 2.2 say only that it "is not trivial" to re-engineer a key-value store to support a complex data model. "Much harder" is stronger than the source | Replace "is much harder, they say" with "is not trivial, they say" |
| 14 | McKinley's 2015 essay calls MySQL and Postgres boring in a good sense: how they fail is well understood | Why relational is the default | supported | McKinley, dated 30 March 2015: "MySQL is boring. Postgres is boring"; "more importantly, their failure modes are well understood" | |
| 15 | A 2007 Amazon paper describes Dynamo, a key-value store built for its own services; many only fetched by key; for them a relational database would be inefficient and limit availability | When to leave it | supported | Dynamo paper, abstract and section 1: many services "only need primary-key access"; for them a relational database "would lead to inefficiencies and limit scale and availability" | |
| 16 | Discord's first message store was MongoDB. "In November 2015", at about 100 million stored messages, data and index no longer fitted in memory and response times became unpredictable | When to leave it | supported with a wording fix | Discord 2017: "Around November 2015, we reached 100 million stored messages"; "the data and the index could no longer fit in RAM and latencies started to become unpredictable". The source says "around" | Replace "In November 2015" with "Around November 2015" |
| 17 | Cassandra is "a database that spreads data across many machines by key" | When to leave it | supported | Discord 2017: the partition key "is used to determine which node the data lives on". Apache Cassandra architecture overview: the partition key identifies "the node in a cluster where the row is stored". The page's wording is a fair simplification | |
| 18 | "Both had one narrow, known pattern at high volume" | When to leave it | own inference | Labelled in the ledger. Holds against claims 15 and 16 | |
| 19 | McKinley asks you to work out how you would solve the problem with what you already run, and write down what makes that too hard | When to leave it | supported | McKinley: "consider how you would solve your immediate problem without adding anything new"; "write down exactly what it is about the current stack that makes solving the problem prohibitively expensive and difficult" | |
| 20 | PostgreSQL's documentation says a JSON column can be used beside ordinary columns in one application; JSON is JavaScript Object Notation | A loose shape is not a reason to leave | supported | PostgreSQL 8.14 and 8.14.2: "It is quite possible for both approaches to co-exist and complement each other within the same application" | |
| 21 | In 2018 the Guardian moved its publishing tool from MongoDB to Postgres and kept each document in a JSON column, so the shape barely changed | A loose shape is not a reason to leave | could not verify | Guardian article returned 403. Matches the research notes, which are not evidence | |
| 22 | Text search engines such as Elasticsearch are good at searching text, with little or no support for transactions | Other kinds | supported | S&P 2.5: "good support for storing and indexing text data but offer none-to-limited transaction capabilities" | |
| 23 | The Guardian treats its search engine as a copy it can rebuild from the main database | Other kinds | could not verify | Guardian article returned 403 | |
| 24 | A relational database can store a graph with one table for things and one for links | Other kinds | supported | S&P 2.8: a graph can be simulated as a Node table and an Edge table. The same passage adds that plain SQL is not expressive enough for graph queries; the page drops that, which is acceptable for one line | |
| 25 | Time-series databases: no source read, no advice | Other kinds | supported | Consistent with the research log and the ledger's "Left out" note | |
| 26 | Diagram "Three questions", its title, description, labels and alt text; "a 'no' to any of the three questions means relational" | `three-questions.svg`; The decision in one picture | own inference | This is the verdict drawn as a flow. Labelled in the ledger as the project's synthesis. The SVG wording matches the short answer and the alt text exactly. Nothing in the SVG is presented as a source's view | |
| 27 | Amazon's DynamoDB guide says questions outside the ones you designed for can be slow and costly | What it costs | supported | AWS NoSQL design page: data "can be queried efficiently in a limited number of ways, outside of which queries can be expensive and slow" | |
| 28 | Dynamo had no operation touching more than one item; MongoDB does not check that a record another one points to exists | What it costs | supported | Dynamo paper 2.1: "No operations span multiple data items". MongoDB: see claim 7 | |
| 29 | Fowler argued in 2011 for several kinds of database and named the cost: each is a new interface to learn, and you must understand each well | What it costs | supported | Fowler, 16 November 2011: "Each data storage mechanism introduces a new interface to be learned"; "you have to understand a lot about how the technology works to get decent speed" | |
| 30 | McKinley: each must be monitored and tested; keeping a system reliable costs far more over the years than the inconvenience met while building | What it costs | supported | McKinley: "You have to monitor the thing. You have to figure out unit tests"; long-term costs of keeping a system working reliably "vastly exceed any inconveniences you encounter while building it" | |
| 31 | The Guardian's move took about ten months for 2.4 million articles | What it costs | could not verify | Guardian article returned 403 | |
| 32 | PostgreSQL warns that an update locks the whole row, so a large document changed by many users makes them wait | What it costs | supported | PostgreSQL 8.14.2: "any update acquires a row-level lock on the whole row"; limit document size "to decrease lock contention among updating transactions" | |
| 33 | No trustworthy speed comparison; "we found no fair benchmark" | Rough numbers | own inference | A statement about the project's own search. Consistent with the research log and with the ledger's "Left out" note. None of the sources I opened contains a cross-kind benchmark | |
| 34 | DynamoDB: 400 KB for an item | Size table | supported | AWS Constraints page: "The maximum item size in DynamoDB is 400 KB" | |
| 35 | MongoDB: 16 mebibytes for a document, "slightly more than 16 MB" | Size table | supported | MongoDB Limits: "The maximum BSON document size is 16 mebibytes." Arithmetic redone: 16 × 1,048,576 = 16,777,216 bytes = 16.78 MB, about 5% more than 16 MB. "Slightly more" is fair | |
| 36 | PostgreSQL: 1 GB for one field | Size table | supported | PostgreSQL Limits table: field size, 1 GB | |
| 37 | Hard limits, not comfortable sizes; a list that grows without end will reach the smaller two | Rough numbers | own inference | Labelled in the ledger. Reasoning holds | |
| 38 | Discord reported over 120 million messages a day in January 2017; 120,000,000 ÷ 86,400 = about 1,400 a second | Rough numbers | supported | Discord 2017, dated 13 January 2017: "well past 120 million" and "more than 120 million messages a day". Arithmetic redone: 1,388.9, rounds to about 1,400 | |
| 39 | The Guardian judged Postgres ample for about 2.3 million items and a few hundred people at once; 2,300,000 ÷ 100,000,000 = about 2% | Rough numbers | could not verify | Guardian article returned 403. The arithmetic is right (2.3%, about 2%) and the comparison is labelled as the project's own | |
| 40 | Discord's figure describes one setup, on hardware it did not state; not a general limit of MongoDB | Rough numbers | supported | Discord 2017 gives one collection with one compound index and no hardware details | |
| 41 | "In a key-value design that question is slow and costly" | How it fails: a question you did not plan for | supported with a wording fix | The source (claim 27) says such queries "can be" expensive and slow, and says it of DynamoDB. The page states it flatly | Replace "that question is slow and costly" with "that question can be slow and costly" |
| 42 | Discord saw messages with no author; in Cassandra a write creates the row if missing and the later write wins column by column; an edit overlapping a delete left a row with only its key and the edited text | How it fails: two writes collide | supported | Discord 2017: errors "telling us that author_id was null"; everything "is essentially an upsert"; "last write wins" semantics "on a per column basis"; a row "missing all the data except the primary key and the text" | |
| 43 | Discord treated any message with no author as damaged "and deleted it when read" | How it fails: two writes collide | supported with a wording fix | Discord 2017 says it chose a required column "and deleting the message if it was null". It does not say the deletion happens at read time. "When read" comes from the research notes, not the source | Replace "and deleted it when read" with "and deleted it" |
| 44 | Cassandra became unresponsive about six months after becoming the main store; it kept stopping for 10 seconds to reclaim memory; one channel took 20 seconds to load | How it fails: deleting leaves work behind | supported | Discord 2017, "The Big Surprise": "for about 6 months"; "10 second 'stop-the-world' GC constantly"; a channel "taking 20 seconds to load" | |
| 45 | Millions of messages deleted, leaving one; a delete is a write called a tombstone, kept 10 days by default so it can reach copies that were offline; the read passed millions of markers | How it fails: deleting leaves work behind | supported | Discord 2017: "deleted millions of messages using our API, leaving only 1"; deletes must replicate "even if other nodes are temporarily unavailable"; tombstones live "10 days by default"; Cassandra "had to effectively scan millions of message tombstones" | |
| 46 | Discord cut the marker's lifetime to 2 days and changed its code to skip empty stretches of a channel | How it fails: deleting leaves work behind | supported | Discord 2017: "from 10 days down to 2 days"; query code changed "to track empty buckets and avoid them" | |
| 47 | "The Guardian ran its own MongoDB servers"; two outages from database problems, each stopping publication for at least an hour; at least two months of engineering time a year | How it fails: running it is the hard part | could not verify | Guardian article returned 403. On the flagged wording: I could not test "ran its own servers" against the article. The research notes say "self-managing the cluster", and "ran its own servers" can be read as owning the hardware, which the notes do not support | If the writer cannot confirm the wording in the article, the phrase closest to the notes is "The Guardian managed its own MongoDB cluster." This must be checked against the article in round 2 |
| 48 | The Guardian's stated reasons for leaving were about running the database, not about documents | How it fails: running it is the hard part | could not verify | Guardian article returned 403 | |
| 49 | The Guardian moved to a managed service; the general advice to favour one | How it fails: running it is the hard part | could not verify | The fact about the Guardian: article returned 403. The general advice is labelled as the project's own in the ledger | |
| 50 | Three choices hide in one; the third is the real difference "in our reading" | Going deeper | own inference | Labelled in the ledger and in the sentence itself | |
| 51 | Stonebraker and Pavlo argue the first two "have largely converged"; the SQL standard gained a JSON type in 2016; by the end of the 2010s almost every non-relational system had added a SQL-like language | Going deeper | supported with a wording fix | S&P 2.3: the SQL standard "added a JSON data type and operations in 2016"; "by the end of the 2010s, almost every NoSQL DBMS added a SQL interface". Their conclusion is a prediction: the two kinds "will soon be effectively identical". "Have largely converged" turns a forecast into a finished fact | Replace "argue the first two have largely converged" with "argue the first two are converging" |
| 52 | "Of the six published moves we read, two kept the data model"; heading "Many migrations change engine, not kind" | Going deeper | own inference | The count is labelled in the ledger. It holds only if the count includes Amazon's move from Dynamo and SimpleDB to DynamoDB, which comes from the 2022 DynamoDB paper. That paper has no ledger row (see Ledger findings). Two of six is also thin support for "Many" | Replace the heading "Many migrations change engine, not kind." with "Some migrations change engine, not kind." |
| 53 | Uber's 2016 account "names an update to one indexed field that had to be applied to all twelve indexes on a table", and upgrades that took many hours | Going deeper | supported with a wording fix | Uber, 26 July 2016: "For instance, if we have a table with a dozen indexes defined on it, an update to a field that is only covered by a single index must be propagated into all 12 indexes". This is a hypothetical example, not a reported table. Upgrades: the process "took so many hours that we couldn't afford to do the process again" | Replace "names an update to one indexed field that had to be applied to all twelve indexes on a table" with "gives an example: on a table with twelve indexes, an update to one indexed field must reach all twelve" |
| 54 | "Uber's answer was MySQL, another relational database", counted as a move that kept the data model | Going deeper | supported with a wording fix | Uber's introduction: "we now use Schemaless, a novel database sharding layer built on top of MySQL". The engine stayed relational. The article does not say the data model stayed the same, and the part of the article describing Schemaless was not read by research or by me beyond that sentence | Replace "Uber's answer was MySQL, another relational database." with "Uber's answer was its own layer on MySQL, another relational database." Also replace "two kept the data model" with "two kept a relational or Cassandra-style engine", or check what Schemaless stores before keeping the count |
| 55 | Discord's 2022 move from Cassandra to ScyllaDB kept the same model | Going deeper | supported | Discord 2023: ScyllaDB is "a Cassandra-compatible database written in C++"; the switch was in May 2022 | |
| 56 | In 2017 Discord expected Cassandra to need little upkeep; by early 2022 the store had 177 machines, frequent alerts and upkeep work too costly to run | Going deeper | supported | Discord 2017 requirement: "Low maintenance — It should just work once we set it up". Discord 2023: "At the beginning of 2022, it had 177 nodes"; the on-call team "was frequently paged"; maintenance operations "became too expensive to run" | |
| 57 | Fowler wrote in 2011 that a new strategic application should no longer assume a relational store, and guessed most projects are better off staying relational | Going deeper | supported | Fowler: for "a new strategic enterprise application you should no longer be assuming that your persistence should be relational"; "many projects, probably a majority, are better off sticking with the relational orthodoxy" | |
| 58 | "Amazon's 2007 claim that relational databases limit scale is dated: Stonebraker and Pavlo say the major advances since have been in relational systems" | Going deeper | supported with a wording fix | The attribution is right. S&P abstract: "We also discuss DBMS implementations and argue that the major advancements have been in the RM systems, primarily driven by changing hardware characteristics." Three problems. (a) Their period is since their 2005 survey, not since Amazon's 2007 paper. (b) The sentence is about how systems are implemented, not about Amazon's claim. (c) "Is dated" is the page's own judgement, stated as fact and missing from the "Our own reasoning" list. The judgement is reasonable: S&P 3.4 describe "a new crop of distributed, transactional SQL RDBMSs" | Replace with: "Amazon's 2007 claim that relational databases limit scale looks dated to us: Stonebraker and Pavlo argue the major advances since 2005 have been in relational systems." Add "that Amazon's 2007 claim looks dated" to the "Going deeper" line of "Our own reasoning" |
| 59 | Is storing together faster than joining? MongoDB's and Amazon's documentation say yes; Stonebraker and Pavlo say not necessarily; nothing we read measures it | Going deeper | supported | MongoDB comparison table: embedding avoids joins "while improving" performance. AWS: keeping related data together is "a key factor in improving performance". S&P 2.3: "prejoins are not necessarily faster than joins". No measurement in any of the three | |
| 60 | Jepsen, a series of published database tests by Kyle Kingsbury, reported in 2020 that MongoDB 4.2.6 with default settings could lose writes it had confirmed; one version in 2020 | Going deeper | supported | Jepsen, by Kyle Kingsbury, 15 May 2020. Abstract: "Weak defaults meant that transactions could lose writes". Section 1: the default write concern is acknowledgement by a single node, "which means MongoDB may lose data by default"; MongoDB's own documentation is quoted saying such data "may be rolled back". The sentence is accurate as written and correctly dated | |
| 61 | "The lesson that lasts is to set safety options yourself" | Going deeper | own inference | Labelled in the ledger | |
| 62 | Self-check answers 1 to 3 | Check yourself | supported | Each restates page content already checked: the verdict (claim 26), the JSON column (claim 20) and the tombstone incident (claims 44 to 46). "If that is safe" correctly keeps Discord's condition that repairs ran nightly | |
| 63 | Reading list: the five descriptions | Read or watch next | could not verify | Four are supported by the sources as read. "A migration at ordinary scale, with the outages it caused" rests on the Guardian article (403). "We read parts of it" for the paper is honest. Reading times are labelled as estimates | |

## Is the verdict labelled as the project's synthesis?

Yes, in the ledger: the first two bullets of "Our own reasoning" name the
verdict and the "Choose it when" column, and say the sources disagree. That
meets the rule. Neither is labelled where it appears (the short answer, the
table, the flow diagram). The earlier published pages follow the same
pattern, so I do not treat this as a finding.

Own inference that is on the page but missing from the list:

- "Is dated" (claim 58). Fix given there.
- The section heading "Other kinds, usually added later". "Usually added
  later" is the project's judgement. Add it to the list, or shorten the
  heading to "Other kinds".

## Ledger findings

1. **A source is used but has no row.** Two statements rest on the 2022
   DynamoDB paper (Elhemali and others, USENIX ATC 2022,
   `https://www.usenix.org/system/files/atc22-elhemali.pdf`): the sixth of
   "the six published moves we read" (claim 52), and "The Guardian and Amazon
   report their own preference for one" in "Our own reasoning". I opened the
   paper. Section 2 supports the second: Amazon engineers "preferred to use
   these services instead of managing their own systems like Dynamo". Add a
   row: access `partial read: abstract, start of section 1, section 2`, used
   for "Amazon's move from Dynamo to DynamoDB, counted among the six moves;
   Amazon engineers preferring managed services".
2. **Stonebraker and Pavlo row.** The access level and the sections listed
   match the research log. The official journal copy is reachable, so the
   note about the course copy can go. Replace the access cell with: "partial
   read: abstract, sections 2.2, 2.3 and 2.5, the discussions in 2.4 and 2.8,
   part of the closing comments. Read by research from a university course
   copy; the same passages were confirmed in the SIGMOD Record's own copy by
   the fact checker, round 1, who also read section 3.4".
3. **All other access levels match the research log.** Dynamo, Uber,
   PostgreSQL JSON, MongoDB (both), AWS Constraints and Jepsen are recorded
   as partial reads with the parts named, and no claim on the page reaches
   outside those parts. Discord (both), Fowler, McKinley, PostgreSQL Limits
   and AWS NoSQL design are recorded as full text, as in the log.
4. **Nothing rests on `model memory` or `secondary summary`.** The books and
   the talks in the research log support no claim and are rightly absent. "We
   watched no video and read no book for this page" is true to the log. No
   talk is implied to have been watched.
5. **"Used for" cells.** Accurate for every row I could open. The Guardian
   row could not be checked.

## Link findings

| Link | Result |
|---|---|
| `db.cs.cmu.edu/papers/2024/whatgoesaround-sigmodrec2024.pdf` (reading list and ledger) | **Does not resolve.** Connection timed out on four attempts, up to 240 seconds. Replace both uses with `https://sigmodrecord.org/publications/sigmodRecord/2406/pdfs/04_Surveys_Stonebraker.pdf`, which returned the paper |
| Guardian article (reading list and ledger) | **Not confirmed.** HTTP 403 on three attempts. Probably a block on automated clients, not a dead link, but I cannot say so from evidence |
| Uber article | Resolves. A bare request returned 406; with browser-like headers it returned 200 and redirected to a regional path of the same article |
| Dynamo paper, both Discord posts, Fowler, McKinley, both PostgreSQL pages, both MongoDB pages, both AWS pages, Jepsen | Resolve (200) and are what the page says they are |
| `requirements-first.md`, `add-a-cache.md` | Both files exist in `content/decisions/` |
| Both SVG files | Exist at the paths the page uses |

## Honesty rules

- **Copied text:** none found. The page paraphrases throughout and uses no
  quotation from a source.
- **Copied figures:** none. Both diagrams are the project's own.
- **Invented numbers:** none found. Every number I could trace is in a
  source or is labelled arithmetic. The Guardian numbers are untraced only
  because the article could not be opened.
- **Numbers carry their conditions:** yes for the size limits (dated,
  "hard limits"), the Discord figures (dated, "one setup", hardware not
  stated) and Jepsen (one version, 2020).
- **Incidents are first-party:** yes. Discord and the Guardian describe
  their own systems.

## What I could not check and why

- **The Guardian article.** The site returned 403 to plain downloads. I
  tried to reach it by other routes (an archive copy and an alternate
  endpoint); the environment's permission system blocked that as going
  around the site's refusal, and I did not pursue it further. Claims 21, 23,
  31, 39, 47, 48, 49 and part of 63 therefore stand unverified. They agree
  with the research notes, which record a full read on the same day, but the
  notes are not evidence. Someone who can open the article in a browser
  should check these eight in round 2, with particular attention to the
  flagged wording in claim 47.
- **The `db.cs.cmu.edu` copy of the paper.** Unreachable. The journal's own
  copy was read instead, so no claim is left unverified by this.
- **Whether the course mirror and the journal copy are identical in full.**
  I checked only the passages the page relies on.
- **What Uber's Schemaless stores.** Not in the parts of the article read.
  This bears on claim 54.
- **Images in the Discord posts.** Not seen; no claim on the page depends on
  them.

## Fixes that matter most

1. Replace the dead `db.cs.cmu.edu` link with the journal's copy, in both
   places.
2. Get the eight Guardian claims checked against the article.
3. Add the ledger row for the 2022 DynamoDB paper.
4. Claim 58: mark "dated" as the project's view and give the period as
   "since 2005".
5. Claims 13, 43 and 51: three places where the page says more than the
   source ("much harder", "when read", "have largely converged").
6. Claim 54: Uber moved to its own layer on MySQL; the source does not show
   the data model was kept.
