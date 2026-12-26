# batch-or-stream: talks and incidents

Accessed 2026-12-26. Nothing was watched or heard. Pages were fetched with curl
(default client name) and read as extracted text, not through a summarising
tool. Web search was used only to find candidates.

## 1. Source access log

| ID | Title, speaker | Event, year | URL | Length | Access |
|---|---|---|---|---|---|
| T1 | "From Batch to Streaming to Both", Herman Schaaf (Skyscanner) | QCon London 2020 | https://www.infoq.com/presentations/skyscanner-streaming/ | 41:47 (page) | partial read: transcript passages, mostly cut at 500 characters; replay and repeatability paragraphs in full |
| T2 | Netflix stateful streaming join, Sonali Sharma and Shriya Arora | InfoQ presentation, page dated 2020-06-04 | https://www.infoq.com/presentations/netflix-event-stream-flink/ | 43:48 (page) | partial read: transcript paragraphs selected by keyword (cut at 600 characters), with completeness, duplicates, operations and recovery paragraphs in full. Event name not confirmed |
| T3 | "Migrating Batch ETL to Stream Processing: A Netflix Case Study", Daniel Bryant's write-up of Shriya Arora's talk | QCon New York 2017; article 2018 | https://www.infoq.com/articles/netflix-migrating-stream-processing/ | article, 9 min | full text read (of the write-up). The talk itself: secondary summary |
| T4 | Parveen Saini, article on moving a delta-index pipeline to micro-batch | InfoQ article, 2026 | https://www.infoq.com/articles/micro-batch-streaming-lessons-learned/ | article | partial read: paragraphs over 150 characters, each cut at 600 |
| T5 | Martin Kleppmann, "Turning the database inside-out" | Strange Loop 2014 | https://martin.kleppmann.com/2015/03/04/turning-the-database-inside-out.html | not stated | partial read: keyword lines on precomputation only. Not used for a claim |
| I1 | Cloudflare, incident of 2024-11-14, lost logs | 2024 | https://blog.cloudflare.com/cloudflare-incident-on-november-14-2024-resulting-in-lost-logs/ | 9 min | full text read |
| I2 | Fly.io infra log, Sidekiq periodic scheduler not running | 2026 | https://fly.io/infra-log/sidekiq-scheduler-redis/ | short | full text read |

Failed or discarded: Uber's "Kappa" and data-lake posts (HTTP 406, not
retried); netflixtechblog.com (robots refuses); scraped mirror sites returned
by search (discarded); Kappa+ slides on SlideShare (not opened).

## 2. What each source teaches

**T1.** [verified: read in source] Skyscanner moved from batch to streaming,
then added a path straight to the archive. Replaying their chained stream jobs
after a late-found bug was hard: the revenue pipeline had a replay procedure of
about 30 steps that they rarely exercised. Transforming only in the archive,
repeatably, meant re-reading a day's data and rewriting it. The speaker calls
the result a Lambda architecture, with about 1-minute latency on the Kafka
path and about 5 minutes on the micro-batch path. He says avoiding replays may
not suit every case.

**T2.** [verified: read in source] A large batch join became a stateful stream
join. Batch could wait a day for data; the stream waits 4 to 5 hours, chosen to
reach about the 99th percentile of the batch result. Restarting from a
checkpoint produces duplicates. Operations work grew: event-time progress and
state size must be watched. Recovery was the biggest difficulty, because
Kafka's retention at their volume is too short to reprocess old data. They
report faster data and savings from not holding raw events.

**T3.** [verified: read in source, as a write-up] The source-of-discovery
batch job could take over eight hours, with about 24 hours from event to
analysis. The speaker warned against streaming everything. If results are only
needed sooner and the team is invested in batch, micro-batch may be the
cheaper move. A failed batch job can be rerun from stored data; a stream may
lose events if the fault outlasts the log's retention (four to six hours in
places), so raw data was also kept in HDFS for one to two days for replay.
Batch failures need urgent attention, stream failures immediate.

**T4.** [verified: read in source] The team's delay came from the scheduler
and orchestration, not computation. They tried record-level streaming and
dropped it because the indexing logic needed complete groups. Micro-batch with
a 30-second trigger took worst-case freshness from about ten minutes to about
thirty seconds (one system, their measure, not percentiles). Success-file
markers broke under continuous polling. They skip to the latest partition
after lag, which is safe only because windows overlap; they say this is wrong
where every event must be replayed in order. Long-running jobs are restarted
daily on purpose. One author's account of an unnamed system.

## 3. Real incidents

- **I1, Cloudflare, 2024-11-14.** [verified: read in source] A blank
  configuration made a forwarder "fail open" and send logs for all customers;
  the buffering layer had to create about 40 times more buffers, its
  protections had not been configured, and it needed a full restart. The bad
  config was reverted within five minutes; impact lasted about 3.5 hours and
  about 55% of logs in that window were lost. Lessons stated: configure the
  safeguards and run overload tests. Relevance: a continuous pipeline has to
  survive a sudden surge live; it is a buffering failure, not evidence that
  batch would have avoided it.
- **I2, Fly.io, 2026-09-02.** [verified: read in source] A newly elected
  scheduler never initialised its periodic job manager, so scheduled jobs,
  including billing usage aggregation, were not enqueued for about five hours.
  They restarted it and backfilled the billing usage; they are adding
  monitoring for missed jobs. Relevance: a batch failure can be silent, and
  backfill repairs it when the inputs are still there.

## 4. Numbers

| Number | Source | Context |
|---|---|---|
| 1 min and about 5 min latency on the two paths | T1 | Skyscanner, 2020 |
| Replay procedure of about 30 steps | T1 | Their revenue pipeline |
| 4 to 5 hour state expiry, about p99 of the batch result | T2 | Netflix join, c. 2020 |
| Over 8 hours batch job; 24 hour analysis latency | T3 | Netflix, 2017, via write-up |
| Kafka retention as low as 4 to 6 hours | T3 | Netflix, 2017, via write-up |
| Worst case about 10 min to 30 s | T4 | One pipeline, 2026 |
| About 55% of logs lost over about 3.5 h; 40x buffers | I1 | Cloudflare, 2024 |

## 5. Watch or read next

None was watched.
- Beginner: T3, a 9-minute write-up of when not to stream.
- Senior: T2 (43:48), recovery and completeness in a real migration.
- Senior: T1 (41:47), why one company added batch back.
- Either: I1, a 9-minute incident account of a continuous pipeline overloaded.

## 6. Open items for the fact checker

- Re-read T1, T2 and T4 passages in full: parts were seen cut off.
- T3 is InfoQ's account of the talk; attribute it that way.
- T2 was given after T3 by partly the same team; confirm whether it is the
  same pipeline before connecting them (do not connect them otherwise).
- Kappa architecture and Uber's backfill design are unsupported here.
