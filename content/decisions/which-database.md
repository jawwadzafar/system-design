---
title: "Relational, document or key-value: which database?"
slug: which-database
type: decision
area: storing-data
summary: "Start with a relational database, and move to a key-value or document database only when every question fetches by a known key and you have written down why the relational one cannot do the job."
minutes: 11
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# Relational, document or key-value: which database?

## The short answer

**Start relational.** A relational database keeps data in tables and can
answer questions you did not plan for. Pick it when you cannot yet list
every question you will ask.

Leave it only when both are true: every question fetches a record by its
**key**, the name it is stored under, and you have written down why a
relational database cannot do the job. Then a key-value or document
database, which does less, may fit.

If your records only vary in what they contain, a relational database can
hold free-form records too. Every extra database is another system to run.

## Before you read

- You know that a database stores data and can be queried.
- This page assumes you have written down what the system must do. See
  [What must you know before you design?](requirements-first.md)
- A fast store that holds copies of answers is a cache, which is a
  different decision. See [Should you add a cache?](add-a-cache.md)

## In plain words

Take one customer order: order number 1001, placed by Ada, for tea and a
cup. There are three common ways to store it.

A **relational database** stores it in **tables**: grids with fixed columns
and one row for each thing. The order is a row in one table. Its two items
are rows in another, each carrying the order's number. To show the whole
order, the database combines the matching rows, which is called a **join**.
You ask in SQL (Structured Query Language), and you can ask things nobody
planned, such as "which customers bought tea last month?". It can also
change several rows as one all-or-nothing step, called a **transaction**.

A **document database** stores the whole order as one **document**: a
nested record with the items inside it. Two documents stored side by side
need not have the same **fields**, the named parts of a record.

A **key-value store** files the order under its key, a name such as
`order:1001`. The stored value is sealed: the database does not look
inside it. Most such stores let you get, set or delete one value by its
key, and little more.

![The same order stored three ways. Relational: one row in an orders table and two rows in an items table, linked by the order number 1001. Document: one nested record holding the order number, the customer and the list of items. Key-value: the key order:1001 pointing at a sealed value the database does not look inside.](../assets/which-database/one-order-three-ways.svg)

*One order, three ways to store it.*

The catch: the less a database understands about your data, the more of
the work moves into your own code.

## When to choose what

### First: list the questions

To **read** is to fetch data, and to **write** is to add or change it.
Write down every question the system must answer, such as "fetch an order
by its number" or "list a customer's orders, newest first". Discord, a chat
service, began choosing a database for its messages by writing down its
read and write patterns and a list of requirements.

### The three kinds

| Kind | Choose it when | What you give up |
|---|---|---|
| **Relational** | Default. You cannot list every question yet, or a rule spans several records, such as "every order belongs to a real customer" | Some speed when very busy. Amazon, which sells a rival kind, says relational queries cost more each and cope poorly with heavy traffic |
| **Document** | Every question fetches one whole record by its key, and the database must still read the fields inside it | Links between records are not checked. In MongoDB, a document database, your code must keep linked records in step |
| **Key-value** | Every question fetches one whole record by its key, and the database never needs to look inside | Search by any other field, joins, and rules across records. Your code does them |

Both narrower kinds share one test: "fetch by key". Whether the database
must look inside the record picks between them.

### Why relational is the default

**It lets you put off the questions.** Amazon's own guide to DynamoDB, its
key-value and document database service, says a relational design does not need the
questions in advance and can be extended when new ones arise.

**It can stand in for the others.** A 2024 survey by
Michael Stonebraker and Andrew Pavlo notes that a relational database can
act as a key-value store and can hold documents. Growing a key-value store
into something richer is not trivial, they say.

**Its failures are well known.** Dan McKinley's 2015 essay "Choose Boring
Technology" calls MySQL and Postgres, two relational databases, boring in a
good sense: how they fail is well understood.

### When to leave it

A 2007 paper from Amazon describes Dynamo, a key-value store it built for
its own services before it sold DynamoDB. Many of those services only
fetched items by key. For
them, the paper says, a relational database would be inefficient and would
limit **availability**, the share of the time a system can answer.

Discord did not leave a relational database. Its first message store was
MongoDB, a document database. Around November 2015, at about 100 million
stored messages, the data and its **index** (a lookup structure for finding
records) no longer fitted in memory, and response times became
unpredictable. Discord moved to Cassandra, which it calls a "KKV store": a
relative of key-value in which one key picks the machine that holds the
data and a second key sorts the rows there.

Both show a general-purpose database outgrown by one narrow, known pattern
at high volume. Before you follow them,
do what McKinley asks: work out how you would solve the problem with what
you already run, and write down what makes that too hard.

### Records that vary are not a reason to leave

PostgreSQL's documentation says a column of JSON (JavaScript Object
Notation, a text format for nested records) can be used beside ordinary
columns in one application. The Guardian newspaper reports doing this in
2018: it moved its publishing tool from MongoDB to Postgres and kept each
document in a JSON column, so the shape of its data barely changed.

### Other kinds

- **Text search engines** such as Elasticsearch are good at searching
  text, with little or no support for transactions.
- **Graph databases** store things and the links between them. A
  relational database can do this with one table for the things and one
  for the links.
- **Time-series databases**: we read no source, and give no
  advice.

### The decision in one picture

![Three questions in order. Do you know every question you will ask of this data? If no, start relational. Does every one fetch records by a known key? If no, start relational. Have you written down why a relational database cannot do the job? If no, stay relational, and use a JSON column if your records vary in what they hold. If yes, use a narrower store: key-value if the database never needs to look inside a record, document if it does.](../assets/which-database/three-questions.svg)

In words: a "no" to any of the three questions means relational.

## What it costs

These are the costs of leaving the default.

- **Unplanned questions become expensive.** Amazon's DynamoDB guide says
  that questions outside the ones you designed for can be slow and costly.
- **Rules across records move into your code.** Take "every order belongs
  to a real customer". Dynamo, by design, had no operation that touched
  more than one item. MongoDB does not check that the customer an order
  points to exists.
- **One more system to run.** Martin Fowler, a software author who argued
  in 2011 for using several kinds of database, named the cost himself: each
  is a new interface to learn, and you must understand each one well.
  McKinley adds that each must also be monitored and tested, and that
  keeping a system reliable costs far more over the years than the
  inconvenience met while building it.

The default has costs too. PostgreSQL's documentation warns that an update
locks the whole row, so a large document changed by many users at once makes
them wait for each other.

## Rough numbers

**There is no trustworthy speed comparison.** We found no fair benchmark
(a timed test) comparing the three kinds. Such numbers depend on the
questions asked, the shape of the data and the hardware. Measure your own.

**Size limits for one record**, from each product's documentation in
December 2026:

| Product | Largest single record |
|---|---|
| DynamoDB (key-value and document) | 400 KB for an item |
| MongoDB (document) | 16 mebibytes for a document, slightly more than 16 MB |
| PostgreSQL (relational) | 1 GB for one field |

These are hard limits, not comfortable sizes. A record that holds a list
which grows without end will reach the smaller two.

**What "high volume" meant.** Discord reported over 120 million messages a
day in January 2017. A day has 24 × 60 × 60 = 86,400 seconds, so that is
120,000,000 ÷ 86,400 = about 1,400 messages a second on average.

**What ordinary scale looks like.** The Guardian judged Postgres ample for
about 2.3 million items and a few hundred people using the tool at once.
That is 2,300,000 ÷ 100,000,000 = about 2% of the message count at which
Discord's MongoDB struggled. Discord's figure describes one setup, on
hardware it did not state. It is not a general limit of MongoDB.

## How it fails

### A question you did not plan for

A new feature needs data fetched in a way the keys do not support. In a
key-value design that question can be slow and costly.

*Defence:* list the questions before choosing. If the list keeps changing,
stay relational.

### Two writes collide and leave half a record

Discord's 2017 account describes messages appearing with no author, a
field every message must have. In Cassandra, a write creates the row if it
is missing, and when two writes overlap, the later one wins column by
column. So when an edit overlapped a delete:

1. The delete removed the message's row.
2. The edit wrote the new text, which is all an edit changes.
3. That write brought the row back, holding only its key and the new
   text. The author was gone.

*Defence:* Discord treated any message with no author as damaged and
deleted it. Where the database cannot join two writes into one step, your
code needs such a rule for each pair that can overlap.

### Deleting leaves work behind

The same account describes Cassandra becoming unresponsive about six months
after it became Discord's main message store. It kept stopping for 10
seconds at a time to free memory it had used up. One channel took 20
seconds to load.

In that channel, millions of messages had been deleted, leaving one.
Cassandra keeps copies of the data on several machines. So a delete is
itself a write: a marker called a **tombstone**, kept for 10 days by
default so it can reach any copy whose machine was offline. Loading the channel meant reading past millions of markers to
find one message.

*Defence:* Discord cut the marker's lifetime to 2 days and changed its code
to skip empty stretches of a channel. Learn how your database deletes
before you depend on it.

### Running it is the hard part

The Guardian managed its own MongoDB cluster (a group of database
machines). By its 2018 account it had two outages from database problems, each stopping publication for at least an
hour, and spent at least two months of engineering time a year managing
the database. Its stated reasons for leaving were about running the
database, not about documents.

*Defence:* if nobody on the team wants to run a database, favour a
**managed service**, where the provider runs it for you. The Guardian
moved to one.

## Going deeper

For readers with more experience.

**Three choices hide in one.** "Which database" mixes the data model
(tables, documents, sealed values), the query surface (any question, or a
few planned ones) and how the system spreads across machines. Stonebraker
and Pavlo argue the first two are converging. The SQL standard
gained a JSON type in 2016, and by the end of the 2010s almost every
non-relational system had added a SQL-like language. That leaves the third
as the real difference, in our reading.

**Some migrations change engine, not kind.** The engine is the software
underneath. Of the six published moves we read, two kept a relational or
Cassandra-style engine. Uber's 2016 account of leaving Postgres gives an
example: on a table with twelve indexes, an update to one indexed field
must reach all twelve. It also reports upgrades that took many hours.
Uber's answer was its own layer on MySQL, another relational database.
Discord's 2022 move from Cassandra to ScyllaDB, a Cassandra-compatible
database, kept the same model too.

**The default is disputed, mildly.** Fowler wrote in 2011 that a new
strategic application should no longer assume a relational store. He also
guessed that most projects are better off staying relational. Amazon's 2007
claim that relational databases limit scale looks dated to us: Stonebraker
and Pavlo argue the major advances since 2005 have been in relational
systems.

**Check the defaults.** Jepsen, a series of published database tests by
Kyle Kingsbury, reported in 2020 that MongoDB 4.2.6 with default settings
could lose writes it had confirmed. That describes one version in 2020.
The lesson that lasts is to set safety options yourself.

## Check yourself

<details>
<summary>1. In one sentence, which database should you start with?</summary>

A relational one, unless every question fetches records by a known key and
you have written down why a relational database cannot do the job.

</details>

<details>
<summary>2. Your team wants a document database because each product has different fields. What do you suggest first?</summary>

A JSON column in the relational database you already run. It holds
records with differing fields and adds no new system to run.

</details>

<details>
<summary>3. A screen backed by Cassandra takes 20 seconds to load, though it shows one message. Millions of messages in the same channel were recently deleted. What is happening?</summary>

Deletes left markers (tombstones) behind, and the read has to pass
millions of them to find the one live message. Shorten how long markers are
kept, if that is safe, and make the code skip empty ranges.

</details>

## Read or watch next

- **Discord, "How Discord Stores Billions of Messages"** (about 15
  minutes). Choosing from written requirements, then being surprised.
  [Read](https://discord.com/blog/how-discord-stores-billions-of-messages)
- **The Guardian, "Bye bye Mongo, Hello Postgres"** (about 20 minutes). A
  migration at ordinary scale, with the outages it caused.
  [Read](https://www.theguardian.com/info/2018/nov/30/bye-bye-mongo-hello-postgres)
- **Dan McKinley, "Choose Boring Technology"** (about 10 minutes). Why
  every extra database has a price.
  [Read](https://mcfunley.com/choose-boring-technology)
- **AWS, "NoSQL design for DynamoDB"** (about 5 minutes). How key-value
  design reverses relational design.
  [Read](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html)
- **Stonebraker and Pavlo, "What Goes Around Comes Around... And
  Around..."** (a long paper). The case for the relational default, from
  one side. We read parts of it.
  [Paper](https://sigmodrecord.org/publications/sigmodRecord/2406/pdfs/04_Surveys_Stonebraker.pdf)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no
video and read no book for this page.

| Source | Access | Used for |
|---|---|---|
| DeCandia and others, [Dynamo: Amazon's Highly Available Key-value Store](https://www.allthingsdistributed.com/2007/10/amazons_dynamo.html), SOSP 2007 | partial read: abstract, section 1, section 2 to the start of 2.2 | Why Amazon left relational databases for some services; no operation across items |
| Stonebraker and Pavlo, [What Goes Around Comes Around... And Around...](https://sigmodrecord.org/publications/sigmodRecord/2406/pdfs/04_Surveys_Stonebraker.pdf), SIGMOD Record, 2024 | partial read: abstract, sections 2.2, 2.3 and 2.5, the discussions in 2.4 and 2.8, part of the closing comments. Read by research from a university course copy; the same passages were confirmed in the SIGMOD Record's own copy by the fact checker, round 1, who also read section 3.4 | What a key-value store offers and leaves to your code; relational standing in for the others; search engines and transactions; graphs as tables; convergence; advances in relational systems |
| Elhemali and others, [Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service](https://www.usenix.org/system/files/atc22-elhemali.pdf), USENIX ATC 2022 | partial read: abstract, start of section 1, section 2 | Amazon's move from Dynamo to DynamoDB, counted among the six moves; Dynamo coming before DynamoDB; Amazon engineers preferring managed services |
| Discord, [How Discord Stores Billions of Messages](https://discord.com/blog/how-discord-stores-billions-of-messages), 2017 | full text read; images not seen | Writing down patterns first; MongoDB at 100 million messages; Cassandra as a "KKV store" with copies on several machines; 120 million messages a day; the edit and delete collision; the tombstone incident |
| Discord, [How Discord Stores Trillions of Messages](https://discord.com/blog/how-discord-stores-trillions-of-messages), 2023 | full text read; images not seen | The move to ScyllaDB, a Cassandra-compatible database |
| The Guardian, [Bye bye Mongo, Hello Postgres](https://www.theguardian.com/info/2018/nov/30/bye-bye-mongo-hello-postgres), 2018 | full text read by research; the fact checker could not open it in round 1 (the site refused the request), so these claims rest on the research read alone until round 2 | The move to Postgres with a JSON column; managing its own cluster; two outages; time spent managing the database; reasons for leaving; 2.3 million items and a few hundred users; the managed service |
| Uber, [Why Uber Engineering Switched from Postgres to MySQL](https://www.uber.com/blog/postgres-to-mysql-migration/), 2016 | partial read: introduction, the write amplification passage, the ends of the corruption and upgrade passages, the conclusion | The twelve-index example; slow upgrades; the move to its own layer on MySQL |
| Martin Fowler, [Polyglot Persistence](https://martinfowler.com/bliki/PolyglotPersistence.html), 2011 | full text read; diagram not seen | The cost of each extra store; the case against assuming relational; his guess that most projects stay relational |
| Dan McKinley, [Choose Boring Technology](https://mcfunley.com/choose-boring-technology), 2015 | full text read | Boring technology and known failures; the question to ask before adding a store; long-run cost |
| PostgreSQL documentation, [PostgreSQL Limits](https://www.postgresql.org/docs/current/limits.html) | full text read | The 1 GB field limit |
| PostgreSQL documentation, [JSON Types](https://www.postgresql.org/docs/current/datatype-json.html) | partial read: introduction and "Designing JSON Documents" | JSON beside ordinary columns; the whole-row lock |
| MongoDB Manual, [Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/) | partial read: overview, use cases, document relationships, comparison table | Documents need not share fields; links not checked |
| MongoDB Manual, [Limits and Thresholds](https://www.mongodb.com/docs/manual/reference/limits/) | partial read: the document size entry | The 16 mebibyte limit |
| AWS, [NoSQL design for DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-general-nosql-design.html) | full text read | Relational flexibility and its cost under traffic; unplanned questions |
| AWS, [Constraints in Amazon DynamoDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/Constraints.html) | partial read: the item size entry | The 400 KB limit |
| Kyle Kingsbury, [Jepsen: MongoDB 4.2.6](https://jepsen.io/analyses/mongodb-4.2.6), 2020 | partial read: abstract, section 1, start of section 2, section 5 | Default settings losing confirmed writes |

**Our own reasoning, not taken from a source:**

- The verdict: relational as the default, and the two conditions for
  leaving it. The sources disagree; this is our synthesis of them.
- The "Choose it when" column of the table, and the test that picks
  between document and key-value: whether the database must look inside
  the record.
- The plain definitions of table, join, transaction, field, read and
  write, and the example rule "every order belongs to a real customer".
- "A general-purpose database outgrown by one narrow, known pattern at
  high volume", about Amazon and Discord, and calling Cassandra a relative
  of key-value.
- The order example, and the line that the less a database understands,
  the more your code does.
- The arithmetic in "Rough numbers", the comparison of the Guardian with
  Discord, and the warning about a list that grows without end.
- "If the list keeps changing, stay relational".
- "Your code needs such a rule for each pair that can overlap", and
  "learn how your database deletes".
- The advice to favour a managed service. The Guardian and Amazon report
  their own preference for one; the general advice is ours.
- In "Going deeper": the three choices hidden in one, the reading that the
  third is the real difference, the count of two moves in six, that
  Amazon's 2007 claim looks dated, and "set safety options yourself".
- The numbered sequence of the edit and delete collision is our ordering
  of what Discord describes.

**Left out because we could not verify it:** any speed comparison between
kinds, anything about time-series databases, and the cause of a data
corruption bug that Uber's article describes in a passage we did not read.
The research notes and review reports for this page are kept in the project
repository.
