---
title: "How fresh do reads need to be?"
slug: how-consistent
type: decision
area: consistency
summary: "Decide freshness per read: let most reads be slightly old, make sure people see their own changes, and pay for the guaranteed latest value only where someone acts on it in a way you cannot undo."
minutes: 11
status: in-review
fact_check: pending
comprehension: pending
last_reviewed: 2026-12-24
---

# How fresh do reads need to be?

## The short answer

**Decide per read, not per database.** Once data is kept on more than one
machine, a request for a value can be answered with an old one.

Most can live with that. Default to slightly old answers, plus one
promise: people always see their own changes.

Ask for the guaranteed latest value only where someone will act on it in a
way you cannot undo: taking money, granting access, or saving a new value
worked out from it. That guarantee costs more, is slower
across long distances, and can be refused when the machines cannot reach each
other.

## Before you read

- You know that a database stores data and answers queries.
- A second copy of data can be out of date. A cache is one such copy: see
  [Should you add a cache?](add-a-cache.md)
- How copies of a database are kept, and when to add them, belongs to the
  page on read replicas, which is not published yet.

## In plain words

A **write** is a request that changes data. A **read** is a request that
fetches it. With one machine holding one copy, every read sees every earlier
write.

Most systems keep several copies, each called a **replica**, on different
machines. They do it so the data survives a machine failing, and to share the
work of answering reads. A write lands on one copy first and is passed on to
the others. That takes time. The delay is called **replication lag**.

Suppose a shop changes a price from 10 to 12. The write has reached copy A.
It has not reached copy B. A reader whose request goes to copy A is told 12.
A reader sent to copy B at the same moment is told 10.

![One write changes a price to 12. Copy A has the change and copy B does not have it yet. A reader answered by copy A is told 12, and a reader answered by copy B at the same moment is told the old price, 10.](../assets/how-consistent/one-write-two-readers.svg)

An out-of-date answer like the second one is called **stale**.

A system can prevent this. It can hold the write back until every copy has
it, or check several copies on each read. Both mean waiting for more
machines. So systems offer a choice of promises about what a read may
return, from "always the latest" to "whatever this copy has". Each promise is
called a **consistency level**. The stronger the promise, the more waiting
and checking it takes to keep.

## When to choose what

### What a reader can see, level by level

A 2011 Microsoft Research report by Doug Terry describes six promises by
what a reader can observe. Each row below gives the behaviour first.

| What you can observe | Its name | What can still surprise you |
|---|---|---|
| Every read returns the latest value, whoever wrote it | **Strong** | Nothing |
| A read may be old, but never older than a set limit | **Bounded staleness** | A value up to the limit old |
| You always see your own changes | **Read your writes** | Other people's recent changes may be missing |
| What you see never goes back to an older value | **Monotonic reads** | Your first read may be very old |
| You see an old state, but one that really existed | **Consistent prefix** | It may be well out of date |
| Any copy answers with whatever it has | **Eventual** | Old values, values going backwards, and mixes that never existed |

"Eventual" promises only that if writes stop, all copies end up agreeing.
The four middle rows are not steps on one ladder: each fixes a different
surprise, and you can ask for two at once.

### The question that decides: what the read is used for

Terry's conclusion is that the level depends as much on who is reading as on
the kind of data. His example is a baseball score. The scorekeeper reads the
score, adds one and writes it back, so an old read leaves a wrong score for
good. A fan checking the score is only looking.

So ask of each read: **will someone act on this value in a way you cannot
undo, or write back a value worked out from it?**

- **Yes.** Read the latest value. Suppose a shop reads "1 left in stock" from
  a lagging copy and sells the item twice. Suppose a permission check reads
  an access list from before someone was removed.
- **No, it is only shown.** A slightly old value is fine: a count of likes, a
  list of comments, a profile page.

"It is about money" does not settle it. Eric Brewer, writing in 2012,
describes a cash machine cut off from its bank that keeps paying out up to a
limit, with the bank correcting overdrafts afterwards. If the harm is capped
and can be repaired later, an old read may be an acceptable risk.

### Cheaper ways to get what you need

- **Let people see their own changes.** After a user writes, send that user's
  reads for a short while to the copy that takes the writes, called the
  **primary**. Or hand the user a **token**, a marker of how new their last
  write was, and answer only from a copy that has caught up to it.
- **Set a limit on lag.** Stop reading from any copy that has fallen further
  behind than the limit.
- **Choose per request.** Several databases let one read ask for the latest
  value while the others take the cheaper default. Amazon DynamoDB has a flag
  on each read. Apache Cassandra, Google Spanner and Azure Cosmos DB have
  their own settings for each request.

### The decision in one picture

![Three questions in order. Will someone act on the value in a way you cannot undo, or write back a value worked out from it? If yes, read the latest value. Did this person change it a moment ago? If yes, show them their own change. Is there a limit on how old it may be? If yes, set a limit on lag. If no, read from any copy.](../assets/how-consistent/three-questions.svg)

## What it costs

The latest value costs three things.

- **Money or capacity.** A strong read does more work than a read from any
  one copy. Two vendors price it at about double: see "Rough numbers".
- **Speed across distance.** If copies are in data centres far apart,
  something has to wait for a message to cross that distance. **Latency** is
  the time a request takes, and here it grows with the distance.
- **Refusals.** **Availability** is the share of requests that get an
  answer. When copies cannot reach each other, a system that promised the
  latest value has to refuse or delay requests. An eventual read can still be
  answered by whichever copy is reachable.

Old values cost something too.

- **Harder code.** Every piece of code that reads must cope with a value
  being old or missing. Amazon's account of its S3 storage service says
  customers built their own tracking systems on top of it to catch rare stale
  reads, until S3 itself was changed to be strongly consistent.
- **Harder debugging.** When two copies disagree, the answer to "what is the
  value?" depends on which copy you ask.

## Rough numbers

**Price.** Azure Cosmos DB's documentation (April 2026) says a
strong or bounded-staleness read is charged twice as much as a weaker one.
DynamoDB's documentation says an eventual read is half the cost of a
strong one.

**Distance.** A **region** is a group of data centres in one part of the
world. Cosmos DB states that with strong consistency across regions,
99 writes in 100 finish within twice the round-trip time between the two
farthest regions, plus 10 ms. At the other levels its figure is under 10 ms.
Suppose a 100 ms round trip: 2 × 100 + 10 = 210 ms.

**Within one region.** We found no trustworthy figure for how much slower a
strong read is with all copies close together.

**How often an old value shows.** Facebook measured TAO, the data store behind
its social network, for 12 days in 2015. About 0.0004% of reads of one kind
of record returned
something a strongly consistent system would not have. That is 0.0004 ÷ 100
= 0.000004, or 4 reads in every million. Suppose a billion reads a day:
1,000,000,000 × 0.000004 = 4,000 reads a day. The authors add that
Facebook's sensitive reads did not use this path at all.

**How long copies take to agree.** DynamoDB's documentation says a change
reaches other regions "typically within a second", which is not a limit.
A 2012 simulation of one style of database, using two companies' timings,
found reads usually fresh within tens of
milliseconds, but one case needed 1,364 ms before 99.9% of reads were.

## How it fails

### An old value is acted on or written back

Code reads a counter, adds one and writes the result. If the read was stale,
the write silently erases someone else's update.

The same shape took down Amazon's DynamoDB service in one region in October
2025, by Amazon's own account. An automated worker checked once that the
list of network addresses it was about to apply was newer than the one in
place. It
was then delayed. By the time it acted the check was no longer true, and it
overwrote a newer list with an old one.

*Defence:* read the latest value for anything you write back or act on, and
make the check as close to the action as you can.

### Copies fall hours behind

GitHub described this in 2018. A 43-second network break led to more than 24
hours of degraded service. For part of it, dozens of copies used for reads
were hours behind. Each request had a good chance of reaching one, so users
saw out-of-date pages as they moved around the site.

*Defence:* a limit on lag. Slack wrote in 2023 that it takes a copy out of
service once it is more than an hour behind. Watch lag as a number, and alert on it.

### A missing value is read as a real one

Twilio, which sells phone and messaging services, described a billing
failure in 2013. This was not a lagging copy. The store holding
customers' balances was restarted with a wrong configuration and came up
empty and unable to accept writes. Every balance read as zero. Each billable
event then charged the customer's card to top up, and the new balance could
not be saved, so the next event charged again. Twilio says 1.4% of customers
were affected.

*Defence:* decide what the system does when a value is missing or cannot be
confirmed. Twilio changed its system so that in that case it neither charges
cards nor suspends accounts.

### A promise quietly lapses

Cosmos DB keeps "read your writes" with a token held by the client program.
A program that has been restarted has no token, and gets eventual reads
until it writes again. In DynamoDB, a table can give strong reads while one
kind of index on it is always eventual.

*Defence:* for each read that matters, check the whole path it takes. Pass
the token along if a user moves between devices or programs.

## Going deeper

For readers with more experience.

**Strong, precisely.** The formal name is **linearizability**. Martin
Kleppmann's informal version: if operation B starts after operation A has
completed, B must see the state A left, or a newer one. This is not the C in
ACID, which is about a transaction keeping the database's rules.

**What CAP forbids is small.** The CAP theorem says a system cannot be both
perfectly consistent and perfectly available while a **partition**, a broken
network link between copies, is in progress. Brewer's 2012 article calls the
"two of three" phrasing misleading: partitions are rare, and the choice can
be made per operation. Kleppmann argues that "CP" and "AP" are poor labels for a
product: many real systems are neither.

**Latency is the everyday trade.** Daniel Abadi's PACELC adds the case with
no partition: you trade latency against consistency on every request. He
argues this shaped systems such as Dynamo and Cassandra more than CAP did.

**Quorums are not a proof.** With N copies, W acknowledging each write and R
asked on each read, W + R > N makes every read overlap the latest write.
Werner Vogels of Amazon and Cassandra's documentation call the result
strong. Abadi and Kleppmann say the overlap alone does not meet the formal
definition. Treat it as "sees the latest acknowledged write in normal
operation".

**Rare is partly a result of deciding.** Facebook's 2015 paper explains its
low rate: writes were rare, and the login system marked its reads as
critical, which sent them to the primary. The number does not show the
decision is unnecessary. The paper also reports that Facebook continuously
compares what its copies return, and alarms on spikes.

**Permissions without "always latest".** Google's paper on Zanzibar, its
permission system, calls a check against an outdated access list the "new
enemy" problem. Its answer is a token stored with each version of the
content: a check must use data at least as new as the token.

## Check yourself

<details>
<summary>1. Which reads need the guaranteed latest value?</summary>

Those where someone will act on the value in a way you cannot undo, or write
back a value worked out from it. Other reads can be slightly old, as long as
people see their own changes.

</details>

<details>
<summary>2. A user edits their profile name, reloads, and sees the old name. What do you change?</summary>

Give that user "read your writes". Send their reads to the primary for a
short while after they write, or use a token so only a copy that has their
write may answer. You do not need strong reads for everyone.

</details>

<details>
<summary>3. A "seats left" counter drifts above the true number after busy periods. What happened?</summary>

Code read the counter from a stale copy, worked out a new value and wrote it
back, erasing other updates. Read the latest value for anything you write
back.

</details>

## Read or watch next

- **Doug Terry, "Replicated Data Consistency Explained Through Baseball"**
  (report, about 25 minutes). The six levels by what a reader observes, and
  why the reader matters as much as the data.
  [Read](https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf)
- **GitHub, "October 21 post-incident analysis"** (about 14 minutes). What
  hours-stale copies look like to users.
  [Read](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/)
- **Martin Kleppmann, "Please stop calling databases CP or AP"** (about 15
  minutes). What CAP's definitions really say.
  [Read](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html)
- **Daniel Abadi, "Consistency Tradeoffs in Modern Distributed Database
  System Design"** (paper, about 20 minutes). The source of PACELC.
  [Read](https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf)

Reading times are our estimates, except GitHub's, which its page states. We
watched no video for this page.

## Sources

What each source was used for, and how much of it we read. We watched no
video; no claim on this page rests on a talk.

| Source | Access | Used for |
|---|---|---|
| Doug Terry, [Replicated Data Consistency Explained Through Baseball](https://www.microsoft.com/en-us/research/wp-content/uploads/2011/10/ConsistencyAndBaseballReport.pdf), Microsoft Research technical report, 2011 | full text read | The six levels and what each lets a reader see; the middle four not being ordered; the level depending on who reads; the scorekeeper and the fan; the lost update on a stale read |
| Werner Vogels, [Eventually Consistent - Revisited](https://www.allthingsdistributed.com/2008/12/eventually_consistent.html), 2008 | full text read | Why copies make a read stale; the definition of eventual; sending a user to the same copy; the W + R > N rule and calling the result strong |
| Daniel Abadi, [Consistency Tradeoffs in Modern Distributed Database System Design](https://www.cs.umd.edu/~abadi/papers/abadi-pacelc.pdf), IEEE Computer, 2012 | full text read | Why holding a write back or reading several copies costs time; latency growing with distance; PACELC; quorum overlap not meeting the formal definition |
| Eric Brewer, [CAP Twelve Years Later: How the "Rules" Have Changed](https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/), IEEE Computer, 2012 (InfoQ copy) | partial read: introduction, "Why 2 of 3 is misleading", the ACID sidebar, the latency section, parts of three further sections, the cash machine sidebar | The cash machine example; what CAP says; "two of three" as misleading; choosing per operation; sending a user's reads to the primary after a write |
| Martin Kleppmann, [Please stop calling databases CP or AP](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html), 2015 | full text read | The informal definition of linearizability; the C in ACID; CP and AP as labels; quorums |
| Microsoft, [Consistency levels in Azure Cosmos DB](https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels), page updated April 2026 | full text read; animations not seen | Likes and comments as data that can be eventual; choosing per request; the token for read your writes and when it lapses; double cost of strong reads; the write latency formula and the 10 ms figure |
| AWS, [DynamoDB read consistency](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html), Developer Guide, undated | full text read | The flag on each read; eventual reads at half the cost; "typically within a second"; indexes that are always eventual |
| Apache Cassandra documentation, [Dynamo](https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html), undated | partial read: data versioning, replica synchronisation, tunable consistency, picking consistency levels | A setting on each request; calling W + R > N strong |
| Google Cloud, [Timestamp bounds](https://cloud.google.com/spanner/docs/timestamp-bounds), Spanner documentation, page updated December 2026 | full text read | A setting on each read |
| Lu and others, [Existential Consistency: Measuring and Understanding Consistency at Facebook](https://sigops.org/s/conferences/sosp/2015/current/2015-Monterey/printable/240-lu.pdf), SOSP 2015 | partial read: abstract, sections 1, 2, 3.1, 3.3, most of 3.4, 5.1 to 5.3, related work, conclusion; two tables damaged in extraction and not used | The 12-day measurement and the 0.0004% figure (from the abstract); why the rate is low; critical reads sent to the primary; the continuous checker |
| Bailis and others, [Probabilistically Bounded Staleness for Practical Partial Quorums](http://vldb.org/pvldb/vol5/p776_peterbailis_vldb2012.pdf), VLDB 2012 | partial read: abstract, section 1, the survey in section 2, parts of section 5, conclusion; figures not seen | "Tens of milliseconds"; the 1,364 ms workload |
| Pang and others, [Zanzibar: Google's Consistent, Global Authorization System](https://www.usenix.org/system/files/atc19-pang.pdf), USENIX ATC 2019 | partial read: abstract, section 2.2, section 4.1, start of 4.2 | The stale access list as a problem; the "new enemy" name; the token |
| Werner Vogels, [Diving Deep on S3 Consistency](https://www.allthingsdistributed.com/2021/04/s3-strong-consistency.html), 2021 | full text read | Customers building their own tracking on S3; S3 becoming strongly consistent |
| GitHub, [October 21 post-incident analysis](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/), 2018 | full text read; diagrams seen as captions only | The GitHub incident |
| Twilio, [Billing Incident Post-Mortem](https://www.twilio.com/en-us/blog/company/communications/billing-incident-post-mortem-breakdown-analysis-and-root-cause-html), 2013 | partial read: summary and impact, root cause, what we're doing about it; timeline skimmed | The Twilio incident |
| AWS, [Summary of the Amazon DynamoDB Service Disruption in the Northern Virginia Region](https://aws.amazon.com/message/101925/), 2025 | partial read: opening summary and the DynamoDB section | The check that went stale |
| Slack Engineering, [The Query Strikes Again](https://slack.engineering/the-query-strikes-again/), 2023 | partial read: one background passage on replicas and lag | Taking a copy out of service at one hour behind |
| InfoQ panel, [The Promises and Perils of Eschewing Distributed Coordination](https://www.infoq.com/presentations/panel-perils-distributed-coordination/), 2019 | partial read: about a third of the official transcript; video not watched | Background for "harder debugging"; no claim rests on it alone |

**Our own reasoning, not taken from a source:**

- The verdict and its default: decide per read, default to slightly old reads
  plus "read your writes". The sources support each part; the combination is
  ours.
- The three questions in the picture, and their order.
- The two reasons given for keeping several copies.
- The shop price example, the stock example and the permission example are
  hypothetical. We found no first-party incident report of a stale stock or
  permission read. The permission case follows the problem Google's Zanzibar
  paper describes.
- The examples of display-only data add a profile page to the likes and
  comments named in Cosmos DB's documentation.
- "Set a limit on lag" as general advice, drawing on Slack's practice and
  Cosmos DB's bounded staleness.
- All arithmetic in "Rough numbers". The 100 ms round trip and the billion
  reads a day are made-up inputs.
- Reading two vendors' prices as "about double".
- Describing the 2025 DynamoDB failure as the same shape as a stale
  read-then-write. Amazon describes a check that had gone stale; the
  comparison is ours. It was not a database consistency setting.
- Presenting the Twilio failure under stale reads. It was a lost and
  unwritable store, as the text says; the lesson we draw is ours.
- "Harder debugging", "watch lag as a number, and alert on it", "check the
  whole path" and "pass the token along".
- That Facebook's low rate does not show the decision is unnecessary.

Facebook's figure is for one company's system, and counts only anomalies
that happened in the sample. Terry's baseball example is constructed, not
measured. The research notes for this page are kept in the project
repository.
