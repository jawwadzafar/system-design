---
title: "How do you count things at scale?"
slug: counting
type: decision
stage: strategies
learned:
  - "Choose between counting on demand, a stored total, recomputing from records and estimating."
  - "Write a counter that a retry cannot raise twice, and repair it without losing counts."
  - "Say which numbers may be estimated or late, and which must be rebuilt from records."
summary: "Compute bills and payouts from records. For display, count when asked, store a total when that is too slow, and estimate only if even that costs too much."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/counting/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/counting/comprehension-1.md
last_reviewed: 2026-12-26
---

# How do you count things at scale?

## The short answer

**Keep a record of each thing you count, and treat every total as a copy you
can rebuild.** For a number that is only for display, count the records when
asked. When that is too slow, store a total and add to it in the same
transaction as the record.

If writers queue on that total, add in batches or split it. Estimate only if
even a stored exact total or list costs too much.

The advice flips for bills and payouts. A number you charge or pay by is never
estimated: work it out from the records.

## Before you read

- [Transactions](../blocks/transactions.md): changes succeed together or not
  at all.
- [Retries](idempotency.md): the same request can arrive twice.
- [Hot keys](hot-keys.md): combining or splitting a busy counter.

## In plain words

A doorman with a hand clicker knows how many people came in. If he clicks twice
for one person, nothing can tell you. A guest list with names can be counted
again.

Software has the same two things. A **counter** is one stored number that you
add to. An **event** is a record of one thing that happened: this video was
viewed, at this time, with this id. You can always count events again. A bare
counter gives you nothing to check it against.

```mermaid
flowchart TD
    A["A view happens"] --> B["Event: one record<br/>with an id"]
    B --> C["Stored total<br/>(a copy)"]
    C --> D["Number on screen"]
```

A total is a counter built from events. If the two ever disagree, and no events
are missing, the events win, and you set the total again from them.

Counting events each time someone asks gets slower as they pile up. PostgreSQL,
for one, has to visit the rows to count them exactly, because different
transactions can see different rows. So you store totals. Then every new event
changes the same number, and those changes wait for each other.

## When to choose what

### First: what is the number for?

- **Display**, such as views under a video. It may be a little old, and perhaps
  a little wrong.
- **Bills and payouts**, such as what a customer owes or a creator earns. They
  must be exact, and you must be able to show which events they came from.

One event stream can feed both, by different routes. A screen can read a
stored total or an estimate. A bill is worked out from the events, after a
stated cut-off, by a run you can repeat.

A write begun before the cut-off can commit after the run has read, and be
missed. So limit how long a writing transaction can last, and wait longer than
that before running.

Set a figure from the same events and a second run gives the same figure. Add
to it and the second run doubles it.

A limit that stops spending, such as a prepaid balance, cannot wait for a later
run. In the writing transaction, check and subtract in one conditional update,
or lock the row first: two writers that only read the balance can both pass.

### Then: how to count

| Method | What you get | Choose it when |
|---|---|---|
| **Count when asked** | Exact for what is stored now | Each question covers few rows, found by an index |
| **Stored total** | Exact if updated with its event | Read often, and counting each time is too slow |
| **Batched or split total** | Batched is late; split costs more to read | Writers wait on one total |
| **Total later, from events** | Exact for the events read, but late | Bills, payouts, or when what should count may need correcting later |
| **Sketch** | An estimate in little memory | Display only, and even a stored exact total or list costs too much |

For display, start at the top and move down only when a measurement makes you.
Bills and payouts go straight to totalling from events. For totalling on a
schedule or a stream, see [batch or stream](batch-or-stream.md).

A **sketch** is a small summary that answers one kind of question
approximately. Two matter here:

- **HyperLogLog** estimates how many *different* values it has seen. Two of
  them can be merged into one.
- **Count-Min** estimates how often *each item* appeared. It never reads low,
  as long as you only add.

### A total that a retry cannot raise twice

Adding one is not safe to repeat. DynamoDB's documentation says its atomic
counter can count twice on a retry. So give each event an id, and let the
database refuse an id it has seen. In PostgreSQL, where `:'id'` and the like
stand for values your program passes in:

```sql
WITH new AS (
  INSERT INTO views
    (event_id, video,
     happened_at, arrived_at)
  VALUES (:'id', :'video',
          :'happened_at', now())
  ON CONFLICT (event_id) DO NOTHING
  RETURNING video
)
INSERT INTO totals AS t (video, n)
SELECT video, 1 FROM new
ON CONFLICT (video) DO UPDATE
  SET n = t.n + 1;
```

`event_id` is the primary key of `views`, and `video` that of `totals`. A
repeat inserts no event, so adds nothing. As one statement, it does both or
neither.

The id and `happened_at` must be set once, where the view happens, and sent
again unchanged. A new id on each attempt counts each attempt.

A queue may [deliver an event twice](delivery-guarantees.md). The same check
covers it: mark the message done only after this statement commits.

A batch held only in memory is lost in a crash, and saving it again can add it
twice. So keep the views in a queue (see [hot keys](hot-keys.md)) and, for each
batch, in one transaction:

1. Store the batch's events, refusing ids already seen, as above.
2. Add to the total only the number of events newly inserted.
3. Save the queue position: how far down the queue the total now reaches.

The position skips messages already counted. The id check catches one view sent
twice, which sits at two positions.

Sketches differ here. Adding the same visitor to HyperLogLog again does not
make a new visitor. Count-Min counts a repeat again.

### The decision in one picture

![Three questions. Is the number for a bill or payout? If yes, keep every event and compute the total from them, never an estimate. If no, ask three things: do you need different visitors or counts per item, is a stored exact total or list still too costly, and will an estimate do? If all three are yes, use a sketch. Otherwise: is counting when asked fast enough? If yes, count when asked. If no, store a total, and batch or split it if writers wait.](../assets/counting/decision.svg)

## What it costs

- **Events take space.** Here the id and the event are one row. Delete old
  rows and a later repeat counts again, and a repair then counts only what is
  left.
- **One total row is a queue.** Each writer waits for the one before it to
  commit. Make the total the last thing the transaction does.
- **A later total is behind.** Say on the screen or bill what time it covers.
- **A sketch gives up the list.** You keep a summary, so you cannot show which
  visitors made up the number.
- **Two records of one fact.** The total and the events can disagree, so
  someone has to check, and know how to repair.
- **Recomputing is work.** A run over every event takes longer as they pile up.
  Keep old, closed periods as finished totals, and keep their events so you can
  redo them.
- **A cached total is older still.** A [cache](add-a-cache.md) spares the
  database repeated reads of a popular number.

## Rough numbers

**One row.** Suppose a writer keeps the total's row locked for 5 ms, until it
commits. Then that row takes at most 1 ÷ 0.005 = 200 additions a second.
Measure your own: we found no trustworthy figure for a relational database.

For a document store, a comment in the sample code of Firestore's counter guide
(read December 2026) puts the rate for each part of a split counter at one
write a second. The
guide says 10 parts take 10 times as many writes as one.

**Keeping events.** Suppose 1,000 views a second and 100 bytes per event. That
is 86.4 million events and 8.64 GB a day, before indexes.

**Different visitors.** Reddit's 2017 illustration: a million visitor ids of 8
bytes each take 8 MB, against 12 KB in HyperLogLog.

**How wrong.** HyperLogLog's **standard error**, the typical size of its miss,
is about 1.04 ÷ √m, where m is the number of small slots it keeps. Four times
the slots halves it. Redis states 0.81% for its version, in up to 12 KB. On a
million visitors that is about 8,100. It is a typical miss, not a limit.

**The bound on Count-Min's miss** depends on the total of *all* counts. Suppose you size it
to read high by at most 0.1% of that total, with high probability. With 10
million events that is 10,000. Fine for an item with a million; the guarantee
says nothing useful for one with 50.

## How it fails

### The repair loses counts

A stored total can **drift** from its events, through a bug or a hand edit.
Checking is easy to get right: read the total and count the events in *one*
statement, so both come from the same moment.

Repair is not. This looks right:

```sql
UPDATE totals SET n =
  (SELECT count(*) FROM views
   WHERE video = 'v1')
WHERE video = 'v1';
```

It can count the events, then wait for a writer that holds the total's row, then
overwrite that writer's addition with the old count. Lock the row first:

```sql
BEGIN;
SELECT n FROM totals
WHERE video = 'v1' FOR UPDATE;
-- now run the UPDATE above
COMMIT;
```

This is for PostgreSQL's default isolation level, Read Committed, and one
existing total row per video, changed in the same transaction as its event.

This page gives no repair for a split total, where this one writes the full count
into every part. Nor for one batched after its events are stored: this counts
events not yet added, and the batch adds them again.

Every event behind the total must still exist. Writers to that video wait while
you count, holding database connections, which can run out. The stall
lasts as long as the count, so index `views (video)`.

### The total is right about the wrong events

Canva's engineering blog describes a usage count that decides payments. Its
problems included a new kind of event wrongly counted, a source of events never
connected, and events put in the wrong category. Repair by hand was slow. It
moved from adding to counters to recomputing from events with duplicates
removed, so most wrong totals are fixed by running again, as long as the source
events are right.

*Defence:* keep the raw events. A total that matches them can still be wrong if
they are incomplete, so also compare with what the source system says it did.

### A late event changes a finished number

A phone that was offline sends Monday's views on Wednesday. A daily total for
Monday changes after someone has read it, perhaps after billing it.

*Defence:* store when each event happened and when it arrived, as the SQL above
does. For bills, close
a period after a stated wait, and put anything later on the next statement as
an adjustment.

### A missing count looks like zero

TikTok reported in 2020 that the stream carrying its view counts fell millions of
items behind, and 225,611 hashtags showed 0 views. One cause was redundant
writing: each attribute was written about 150 times, once per country. Its fixes
included a slower fallback search and monitoring of the lag.

*Defence:* show "not available" or the last known figure with its time, never
zero. Alarm on how far the counting is behind.

## Going deeper

**Use decides whether you may estimate; size decides whether you need to.**
Reddit's 2017 account chose an
estimate for view counts: events go into Kafka, a log; one program decides
whether a view counts; another adds it to a HyperLogLog in Redis, saved now and
then to the Cassandra database. Canva chose exact recomputation. Both are large.

**Merging is why sketches suit time ranges.** Hourly visitor *numbers* cannot
be added into a day's, since one person may appear in many hours. Hourly
sketches can be merged, and the merged one estimates the day's different
visitors.

**Recomputing has its own limits.** Canva reports that a single worker,
working through records in order, stalled on bad ones. Decide what a run does with an
event it cannot read: set it aside, count how many, and do not call the total
final while that number is not zero.

**Exactness need not be slow.** Canva reports that replacing its running
counters with recomputation in Snowflake, a database service built for large
analyses, took the delay of its
pipeline from over a day to under an hour and cut stored data by more than half.
It also says the move added infrastructure to run.

**Two routes will disagree.** The number on screen and the number on the bill
come from different moments and perhaps different rules. Label the screen
figure as provisional, and be ready to explain the gap.

**An estimate of the whole table is nearly free.** PostgreSQL keeps one in its
catalogue, its records about its own tables. It is only as fresh as the last
time the database vacuumed (cleaned up) or analysed the table. It can serve "about 2 million results"
where nobody needs the last digit.

## Check yourself

<details>
<summary>1. Which numbers may you estimate, and which not?</summary>

Numbers only for display may be estimated, if even a stored exact total or list
costs too much. Anything you charge or pay by is computed exactly from the
records.

</details>

<details>
<summary>2. A page must show how many different people read each article this month. Exact lists have become too large. What do you do?</summary>

If it is for display, and even stored exact lists cost too much, keep a
HyperLogLog per article per day and merge the month's. Do not add daily
numbers: one person may read on many days and would be counted each time. If
authors are paid by it, keep the records and compute exactly.

</details>

<details>
<summary>3. After a nightly job "corrects" totals, some are slightly lower than their events. Nothing else writes wrong values. Why?</summary>

The job counts and overwrites while writers are adding, so it replaces a newer
total with an older count. With one total row per video, lock it before
counting.

</details>

## Read or watch next

- **Reddit, "View Counting at Reddit"** (short). A whole approximate counter.
  Read in part, in an archived copy.
  [Read](https://web.archive.org/web/2018/https://redditblog.com/2017/05/24/view-counting-at-reddit/)
- **Canva, "Scaling to count billions"** (2024, medium). Why recompute when money
  depends on it. Read most of it.
  [Read](https://www.canva.dev/blog/engineering/scaling-to-count-billions/)
- **Flajolet and others, "HyperLogLog"** (paper, long). The estimator. Read in
  part.
  [Read](https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf)
- **TikTok, hashtag view count post-mortem** (short). Read in full.
  [Read](https://newsroom.tiktok.com/en-us/hashtag-view-count-display-issue-post-mortem)

Lengths are our estimates.

## Sources

What each source was used for, and how much of it we read. We watched no video.
Figures in the sources were not seen. Documentation is as served in December
2026.

| Source | Access | Used for |
|---|---|---|
| PostgreSQL wiki, [Slow Counting](https://wiki.postgresql.org/wiki/Slow_Counting) and [Count estimate](https://wiki.postgresql.org/wiki/Count_estimate) | partial read: main passages | Why an exact count visits rows; counting with an index; the catalogue estimate |
| PostgreSQL, [Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html) | partial read: concurrent updates of one row | Writers of one row wait |
| AWS, [DynamoDB atomic counters](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html) | partial read: atomic counters and conditional writes | A retry can count twice |
| AWS, [DynamoDB write sharding](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html) | partial read: random and calculated suffixes | A split total costs more to read |
| Firebase, [Distributed counters](https://firebase.google.com/docs/firestore/solutions/counters) | partial read: problem, solution, sample code and limitations | Once a second per part (sample code); 10 parts; a split total costs more to read |
| Flajolet, Fusy, Gandouet and Meunier, [HyperLogLog](https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf), 2007 | partial read: abstract, introduction, error statements | The error formula; merging |
| Redis, [HyperLogLog](https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/) | partial read: memory, error, merge | 12 KB and 0.81% |
| Cormode and Muthukrishnan, [Count-Min Sketch](https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/cm-full.pdf), preprint, 2003 | partial read: introduction and Theorem 1 | Never low; the bound on reading high |
| Reddit, [View Counting at Reddit](https://web.archive.org/web/2018/https://redditblog.com/2017/05/24/view-counting-at-reddit/), 2017 | partial read: requirements, choice, pipeline | The pipeline and the 8 MB illustration |
| Canva, [Scaling to count billions](https://www.canva.dev/blog/engineering/scaling-to-count-billions/) | partial read: most of the post, 2024 | The payment count, its faults, recomputation, the stalled worker, delay and storage |
| TikTok, [Hashtag view count display issue](https://newsroom.tiktok.com/en-us/hashtag-view-count-display-issue-post-mortem), 2020 | full text read | The incident and its figures |

**Our own reasoning, not taken from a source:**

- The default, the split between display and bills, the table's advice and the
  picture; how to check a spending limit in the writing transaction.
- The doorman, the SQL, the event id made once, and storing a batch's events
  with its total. We ran the SQL on PostgreSQL 16: 16 clients sent 16,000 attempts
  with 500 ids and the total was 500. The locked repair lost nothing in three
  runs beside writers; the unlocked one lost counts in all three. We also
  reproduced the batched and split faults, a batch holding one id twice, and a bill run that changed when it
  did not wait for an open write.
- What the repair needs (one total row, every event, an index) and its effect on
  connections; waiting before a bill run.
- Events winning over totals, repeatable recomputation, labelling a late total,
  the list a sketch gives up, two records of one fact, use against size, and
  that exactness need not be slow.
- Every supposed figure and sum, including the Count-Min example, and that four
  times the slots halves the error.
- Putting the total last in a transaction, checking drift in one statement,
  comparing with the source system, keeping closed periods, starting at the top
  of the table, marking a message done after the commit, late events and closing a period, showing
  "not available" instead of zero, not adding visitor numbers, setting aside
  unreadable events, what a repeat does to each sketch, and labelling a screen figure provisional.

The research notes and review reports for this page are kept in the project
repository.
