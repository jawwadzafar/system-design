---
title: "Process it as it arrives or in batches?"
slug: batch-or-stream
type: decision
stage: decisions
learned:
  - "Test whether a scheduled batch is fresh enough, from the wait you accept and the measured run time."
  - "Write a batch job that counts late and repeated records correctly and can be run again safely."
  - "Compare the machine time of a scheduled batch and a streaming job for the same output."
summary: "Use a scheduled batch when the longest wait you accept is at least four times the run time. If not, make the run faster, and only then run a job that never stops."
minutes: 10
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/batch-or-stream/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/batch-or-stream/comprehension-1.md
last_reviewed: 2026-12-26
---

# Process it as it arrives or in batches?

## The short answer

**Start with a scheduled batch job.** It runs at set times, then stops.

Ask two things: the longest a new record may wait before it shows in the
result (F), and how long one run takes (R).

- F is at least four times R: batch, started every 2R to F − 2R.
- It is not: make each run handle only what changed, or give it more
  machines, and measure again.
- Still not: a **stream** job, which never stops and updates the result as
  records arrive.

Either way, keep the raw records.

## Before you read

- [A queue or a log?](queue-or-log.md) Step 39. A log keeps every message
  for its retention period.
- [How do you make a retry safe?](idempotency.md) Doing work twice must
  change nothing.
- [What does a transaction promise?](../blocks/transactions.md) All or
  nothing.

## In plain words

The parcel tracker's drivers scan each parcel they deliver. A screen shows
how many each depot delivered each day. The scans keep coming, and the
question is when to turn them into those totals.

You can wait and run a job at set times, say every hour. It reads what it
needs, writes the totals and stops. That is **batch processing**.

Or you can keep a job running that changes a total as each scan arrives. That
is **stream processing**. Some engines do it by running a very small batch
again and again, called a **micro-batch**. Spark's streaming engine
works this way by default. Handling one record at a time is the
other kind.

This page is about results computed over many records: totals, reports,
search indexes. If each record needs its own action, such as "email this
customer", it is a background job, not a batch or stream one, and step 39 covers where it waits.

![Two ways to turn scans into totals. Batch: scans pile up, a run at set times reads them and writes new totals. Stream: each scan goes to a job that never stops, and the totals keep moving.](../assets/batch-or-stream/two-ways.svg)

*Two ways to the same totals. Our own drawing.*

## When to choose what

### Find the two numbers

**F** is the longest a record may wait, from arriving until it shows in the
result. Ask the person who reads the result what they do with it. Totals read
each morning can be hours old.

**R** is the time from a run's scheduled start until its result can be read.
Measure it on a busy day's data, including waiting for machines and starting
up.

### The test for batch

Call the time between starts T. A scan that arrives just after a run has read
its input waits for the next run, T later, and then for that run to finish.
That is T + R. If that run fails and is run again, it is T + 2R.

So a schedule passes when both are true:

1. **T + 2R is at most F.** A record is on time even after one failed run.
2. **2R is at most T.** The rerun ends before the next run starts.

Some T passes both exactly when F is at least 4R. Any T from 2R up to F − 2R
will do. This assumes you notice a failure at once, so leave a margin.

Say R is 10 minutes and the depot screen may lag 2 hours. F is 120 and 4R is
40, so use batch, starting every 20 to 100 minutes.

Suppose instead the screen may lag 30 seconds. No schedule passes.

### Shrink the run before you give it up

A job that recomputes all history gets slower every month. Make each run
handle only what changed, then measure R again. [What it costs](#what-it-costs)
shows how. If R is still too long, try more machines or more parallel work.

### If it still fails, run a job that never stops

Use a streaming engine in micro-batches. Spark's documentation puts that at
about 100 milliseconds at best. Choose record-at-a-time only if you need
less than micro-batches give.

Hold the stream to F too: it must meet it while it restarts and catches up.

The time is not always in the computing. One 2026 account, of a single system,
traced its delay to the scheduler that started the jobs, and moved to
micro-batches.

### A batch job beside the stream

Add one only when both are true: someone needs the number fast, and someone
needs a final number that includes what the stream did not wait for, such as
a month's bill. The stream feeds the screen. The batch recomputes from raw
records and is the figure you invoice.

Nathan Marz, who proposed a design of this kind in 2011, has the batch result
override the realtime one, so errors in the fast path are temporary. We would
add that the price is two programs that must agree on what "delivered" means.

### The decision in one picture

![Three questions in order. First: does each record need its own action? If yes, it is a job. If no, second: is F at least four times R, where R runs from the scheduled start to a readable result? If yes: a scheduled batch every T, from 2R up to F minus 2R. If no, third: make the run handle only what changed, or give it more machines, and measure R again; if it passes now, batch. If it still does not: a job that never stops, in micro-batches, and record at a time only if that is too slow.](../assets/batch-or-stream/batch-or-stream-rule.svg)

*Our rule. No source we read states it.*

## What it costs

### A batch job that survives late and repeated scans

Scans arrive late, and twice. Each carries its **event time** (when it
happened), and the database adds its arrival time. This PostgreSQL job
recomputes every depot and day that received anything since a given moment:

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
CREATE TEMP TABLE changed ON COMMIT DROP AS
  SELECT DISTINCT depot, day FROM scans
  WHERE received_at >= :'since';
DELETE FROM depot_day
WHERE (depot, day) IN
  (SELECT depot, day FROM changed);
INSERT INTO depot_day
SELECT depot, day,
       count(DISTINCT parcel_id)
FROM scans
WHERE status = 'delivered'
  AND (depot, day) IN
    (SELECT depot, day FROM changed)
GROUP BY depot, day;
COMMIT;
```

`scans` has one row per uploaded scan, `day` in UTC, indexed on `received_at` and on
`(depot, day)`. `depot_day` has primary key `(depot, day)`.

Run it with `psql -v ON_ERROR_STOP=1`; without that, a failed run can report
success. Set `since` an hour before the last start that exited with 0, to
catch uploads that commit within an hour: a row stamped before a run can be
saved after that run has read.

- A late scan puts its day back in `changed`.
- A repeat with the same scan time lands on the same day, so the parcel counts
  once. A rerun is safe.
- Two runs at once cannot both commit a day.
- After correcting the totals query, rebuild old totals: pause the schedule
  (this counts against F) and run
  with `since` at `-infinity`. Without the pause the rebuild can fail. It
  covers days that still have scans.

### What the stream makes you keep

A **watermark** is the stream's guess that everything up to a time has arrived.
Records that arrive after that guess has passed them are **late**. A window is
a stretch of time being totalled, say one day of scans. Kafka Streams discards
a late record once the window's grace period, the extra wait, is over. Apache
Beam's default allows no extra wait. Waiting longer means holding more
unfinished totals.

## Rough numbers

**The wait.** Our sums, assuming no wait for machines: hourly with a
10-minute run gives up to about 60 + 10 = 70 minutes, or 80 with a rerun.
Daily with a 2-hour run gives 26 hours, or 28.

![A timeline. A run starts every 60 minutes and takes 10. A scan arrives just after one run has read its input. The run at minute 60 finishes at 70. If it fails and is run again, the scan appears at 80.](../assets/batch-or-stream/worst-wait.svg)

*Derived from T = 60 and R = 10, both supposed.*

**The machines.** Compare the same input and the same output. Suppose a
batch run takes 10 minutes on 4 machines, and a streaming job needs 2
machines all day.

- Stream: 2 × 24 = 48 machine-hours a day.
- Batch every hour: 24 runs × 4 × 10/60 = 16.
- Batch every 20 minutes: 72 runs × 4 × 10/60 = 48.

So batch is not cheaper by nature. It saves when the stream's machines would
mostly wait and you can give batch machines back between runs. Frequent runs
lose that, unless each run also gets shorter. Put your own figures in; we found
no general measurement.

Authors at Google and elsewhere wrote in 2021 that batch can also run off-peak
on unused machines, close to free for a large enough fleet, or on cheaper
interruptible ones.

## How it fails

### The batch stops and nobody notices

The hosting company Fly.io wrote in 2026 that a newly chosen scheduler never
started its periodic job manager. For about five hours, scheduled jobs,
including billing usage totals, were not queued. They restarted it and filled
in the missing billing data.

*Defence:* alarm on the age of the last successful run, not on job errors. A
job that never ran raises none.

### Runs take longer than the gap between them

A Google chapter on pipelines says runs miss their deadline as data grows, and
that a schedule tighter than the work allows stacks runs or kills one. It also
describes the slowest piece, one huge depot say, setting the finish time.

*Defence:* alarm when R passes half of T, which is our test failing.

### A step reads input that is not finished

A later job starts on time although the earlier one has not finished, and
publishes a total from half the data. Google's workbook says stale is almost
always better than wrong.

*Defence:* each step waits for the one before to report success, not for a
clock time.

### A stream cannot go back far enough

A stream that was down, or wrong, has to read old records again, and a log
keeps them only for its retention. A 2018 InfoQ account of a Netflix talk
reports retention as short as four to six hours in places, so raw data was
also kept elsewhere for one to two days. Herman Schaaf of the travel company
Skyscanner said in 2020 that replaying one of its chains of stream jobs took
about 30 steps, rarely practised.

*Defence:* keep raw records somewhere longer-lived. Rehearse a replay into a
new table, then switch readers to it. Make anything that sends messages skip
them during a replay.

### A restart counts things twice

A Netflix team reports that restarting a stream job from its **checkpoint**,
its saved place and state, produced duplicates. Spark's end-to-end
exactly-once promise (each record's effect counted once) needs a source that can be read again, checkpoints and
writes that are safe to repeat.

*Defence:* write totals that replace, not amounts that add.

## Going deeper

**How long to wait is a measured choice.** A Netflix team replaced a batch
join, which could wait a day, with a stream join. They tried waits of 4 to 5
hours and chose one that reaches about the 99th percentile of the batch
result: nearly all of it, not all. The 2015 Dataflow paper, by Akidau and others, says
correctness, delay and cost cannot all be optimised at once for unending,
out-of-order data. We read only its summary.

**Whether batch is a stepping stone is argued.** A Google chapter from 2017
advises that if a problem is continuous, or will grow to be, you should not
use a periodic pipeline. A 2021 paper from the same company treats batch as a
normal choice and describes how to harden it. Our default follows the second
for systems far smaller than Google's.

**Moving is not all gain.** The same Netflix join team reports that
operations work grew: they had to watch event-time progress and state size.
Shriya Arora of Netflix, as InfoQ reports her talk, warned against streaming
everything, and suggested micro-batches may be the cheaper move when results
are only needed sooner and you have already built much in batch.

**Exactly-once does not settle it.** Spark, Kafka Streams and Google's
Dataflow service each describe a way to count every record's effect once. That
deals with repeats from failures inside the pipeline. It does not bring back a
record that arrived after the stream stopped waiting, or undo a bug. Replaying
raw records covers the bug. A final figure that must include late records is
what calls for the batch job beside the stream.

**A scan with a wrong clock** lands on the wrong day in either design.
Compare it with the arrival time and flag large gaps.

## Check yourself

<details>
<summary>1. When is a scheduled batch enough?</summary>

When the longest wait you accept is at least four times the run time,
measured from the scheduled start. Run it every T from 2R up to F − 2R.

</details>

<details>
<summary>2. A shop's stock report may be 15 minutes old. A full run takes 6 minutes; a run over only changed rows takes 2. What do you build?</summary>

The full run fails: 4 × 6 = 24. The smaller one passes: 4 × 2 = 8. Batch,
starting every 4 to 11 minutes.

</details>

<details>
<summary>3. A stream's daily total is a little below the raw records, and nothing logged an error. What happened?</summary>

Probably records arrived after the stream stopped waiting and were
discarded. Count what is dropped, and recompute the final figure from raw
records.

</details>

## Read or watch next

- **Google, "Data Processing Pipelines"** (about 20 minutes). Why periodic
  jobs decay, and the case against them. Read in full.
  [Read](https://sre.google/sre-book/data-processing-pipelines/)
- **Google, the workbook chapter on pipelines** (long). Freshness targets,
  late and bad data. Read in part.
  [Read](https://sre.google/workbook/data-processing/)
- **InfoQ, "Migrating Batch ETL to Stream Processing"** (9 minutes). When
  not to stream. ETL is extract, transform, load. Read in full.
  [Read](https://www.infoq.com/articles/netflix-migrating-stream-processing/)
- **Nathan Marz, "How to beat the CAP theorem"** (about 20 minutes). The
  case for recomputing from raw data. Read in part.
  [Read](https://nathanmarz.com/blog/how-to-beat-the-cap-theorem.html)

Reading times are our estimates, except InfoQ's.

## Sources

What each source was used for, and how much of it we read. We watched no
video. Figures in the sources were not seen. Documentation is as served in
December 2026.

| Source | Access | Used for |
|---|---|---|
| Dan Dennison, Google, [SRE Book, Data Processing Pipelines](https://sre.google/sre-book/data-processing-pipelines/), 2017 | full text read | Overlapping and killed runs; the slowest piece setting the finish; advice against periodic pipelines for continuous problems |
| Google, [SRE Workbook, Data Processing Pipelines](https://sre.google/workbook/data-processing/) | partial read: best practices, the requirements table, idempotent and two-phase changes, delayed and bad data | A step starting before its input is complete; stale against wrong; rerunning safely |
| Coucke, Sodt and others, Google and elsewhere, [Reliable Data Processing with Minimal Toil](https://sre.google/static/pdf/reliable_data_processing_with_minimal_toil.pdf), 2021 | partial read: background, definition, benefits, challenges, canaries and dry runs | What a batch job is; spare and interruptible capacity and the fleet-size condition; batch as a normal choice |
| Apache Spark, Structured Streaming [overview](https://spark.apache.org/docs/latest/streaming/index.html), [getting started](https://spark.apache.org/docs/latest/streaming/getting-started.html) and [APIs](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html) | partial read: the default engine, fault tolerance, watermarking, foreachBatch, processing modes | Micro-batch by default; about 100 milliseconds; what exactly-once needs |
| Apache Beam, [Programming Guide](https://beam.apache.org/documentation/programming-guide/) | partial read: boundedness, windows, watermarks and late data | Watermarks, late data, the default of none allowed |
| Apache Kafka, [Streams Core Concepts](https://kafka.apache.org/43/streams/core-concepts/), version 4.3 | partial read: time, exactly-once, out-of-order data, grace period | Discarding after the grace period; waiting needs state |
| Google Cloud, [Dataflow streaming modes](https://docs.cloud.google.com/dataflow/docs/guides/streaming-modes), updated December 2026 | full text read | Exactly-once by default |
| Akidau and others, [The Dataflow Model](https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/), 2015 | abstract only | Correctness, delay and cost |
| Nathan Marz, [How to beat the CAP theorem](https://nathanmarz.com/blog/how-to-beat-the-cap-theorem.html), 2011 | partial read: the batch and realtime layers and recomputation | Raw data kept; batch overriding realtime; two layers |
| Parveen Saini, [InfoQ article on moving a pipeline to micro-batch](https://www.infoq.com/articles/micro-batch-streaming-lessons-learned/), 2026 | partial read: longer paragraphs, each cut short | The scheduler as the source of delay; the move to micro-batches |
| Herman Schaaf, [From Batch to Streaming to Both](https://www.infoq.com/presentations/skyscanner-streaming/), QCon London 2020 | partial read: transcript passages, the replay ones in full | The 30-step replay |
| Sonali Sharma and Shriya Arora, [a Netflix streaming join](https://www.infoq.com/presentations/netflix-event-stream-flink/), InfoQ presentation, 2020 | partial read: selected transcript paragraphs; completeness, duplicates, operations and recovery in full | The 4 to 5 hour wait; duplicates on restart; operations work |
| Daniel Bryant, InfoQ, [write-up of Shriya Arora's 2017 talk](https://www.infoq.com/articles/netflix-migrating-stream-processing/), 2018 | full text read (of the write-up; the talk itself is a secondary summary) | Retention of four to six hours and the raw copy; the warning about streaming everything |
| Fly.io, [infrastructure log, the periodic scheduler](https://fly.io/infra-log/sidekiq-scheduler-redis/), 2026 | full text read | The jobs not queued for about five hours, and the backfill |

**Our own reasoning, not taken from a source:**

- The rule, the four-times test, the two conditions, the picture, and the
  alarm when R passes half of T.
- Adding machines to shorten a run, holding a stream to F while it restarts,
  and what exactly-once does not cover.
- The two programs that must agree, in a batch and stream pair.
- The rule for adding a batch job beside a stream. Two layers over raw data
  are Marz's.
- The SQL, its table layout, the one-hour overlap and `-infinity`. We ran it
  on PostgreSQL 16 with a repeated scan, a scan for an older day, a rerun, two
  runs at once, a rebuild beside an ordinary run, and the exit codes.
- Every sum and supposed figure, the parcel tracker's screen, the shop
  report, and all three drawings.
- Alarming on the age of the last successful run, replaying into a new table, and replacing totals
  instead of adding.

**Left out because we could not verify it:** the Kappa design, which replays
a log instead of running a batch path; criticisms of running two layers; and
any price. Several accounts could not be read because their sites refuse
automated readers, and nothing here rests on them.
