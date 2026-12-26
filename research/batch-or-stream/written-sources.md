# batch-or-stream: written sources

Question: process data as it arrives, or in batches? In scope: scheduled batch,
micro-batch, record-at-a-time streaming, running both; freshness, cost,
correctness with late data, recovery and reprocessing. Out: broker choice
(queue-or-log), delivery guarantees in general (delivery-guarantees), CDC.
Accessed 2026-12-26. Pages and PDFs were fetched with curl (default client
name) and read as extracted text; no summarising tool. Long pages were read by
section or keyword search and are marked "partial read". Robots files were
read for the hosts used; static.googleusercontent.com (where one PDF link
redirected) was checked after the fetch and printed no user-agent or disallow
line.

## 1. Source access log

| ID | Source | Year | URL | Access | What was read |
|---|---|---|---|---|---|
| W1 | Google, SRE Book ch. 25, Data Processing Pipelines (Dennison) | 2017 | https://sre.google/sre-book/data-processing-pipelines/ | full text read | Whole chapter text; figures not seen |
| W2 | Google, SRE Workbook ch. 13, Data Processing Pipelines | 2018 (from memory) | https://sre.google/workbook/data-processing/ | partial read | Best practices, requirements table, idempotent and two-phase mutations, delayed and corrupt data |
| W3 | Coucke, Sodt and others, Reliable Data Processing with Minimal Toil | 2021 | https://sre.google/static/pdf/reliable_data_processing_with_minimal_toil.pdf | partial read | Background, definition of a batch job, benefits, challenges, passages on canaries and dry runs |
| W4 | Dean, Ghemawat, MapReduce | 2004 | https://storage.googleapis.com/gweb-research2023-media/pubtools/4449.pdf | partial read | Abstract, intro, 3.3 fault tolerance, 3.6 backup tasks, sort timing |
| W5 | Akidau and others, MillWheel | 2013 | https://research.google.com/pubs/archive/41378.pdf | partial read | Abstract, introduction, section 2 (motivation, requirements), passages on low watermarks |
| W6 | Akidau and others, The Dataflow Model | 2015 | https://research.google/pubs/the-dataflow-model-a-practical-approach-to-balancing-correctness-latency-and-cost-in-massive-scale-unbounded-out-of-order-data-processing/ | abstract only | Abstract. The VLDB host answered 403 to its robots file; the paper was not fetched there |
| W7 | Apache Beam programming guide | living | https://beam.apache.org/documentation/programming-guide/ | partial read | Boundedness, global window, 8.4 watermarks and late data |
| W8 | Apache Kafka 4.3, Streams core concepts | living | https://kafka.apache.org/43/streams/core-concepts/ | partial read | Time, exactly-once, out-of-order, grace period |
| W9 | Apache Spark, Structured Streaming (getting started; APIs; performance tips) | living | https://spark.apache.org/docs/latest/streaming/getting-started.html , .../apis-on-dataframes-and-datasets.html , .../performance-tips.html | partial read | Fault tolerance, watermarking guarantees, foreachBatch, continuous processing latency |
| W10 | Nathan Marz, How to beat the CAP theorem | 2011 | https://nathanmarz.com/blog/how-to-beat-the-cap-theorem.html | partial read | Paragraphs on batch layer, realtime layer, recomputation, his Cassandra story |
| W11 | Google Cloud Dataflow, streaming modes | 2026 (updated 2026-12-10) | https://docs.cloud.google.com/dataflow/docs/guides/streaming-modes | full text read | Whole page |
| W12 | Google Cloud Dataflow, streaming pipelines | 2026 | https://docs.cloud.google.com/dataflow/docs/concepts/streaming-pipelines | full text read | Whole page |
| W13 | Google Cloud BigQuery pricing (ingestion) | living | https://cloud.google.com/bigquery/pricing | partial read | Data ingestion rows; the region the figures apply to was not identified |

Not fetched or failed:
- Apache Flink documentation (nightlies.apache.org): its robots file disallows
  all paths for general clients. Not opened. `could not access`.
- uber.com engineering posts (Kappa design; batch to streaming in the data
  lake): HTTP 406. `could not access`; not retried.
- O'Reilly (Akidau's "Streaming 101/102", Kreps's "Questioning the Lambda
  Architecture"): the library survey records 403. Not tried. Not used.
- netflixtechblog.com: robots file names AI clients and disallows all. Not opened.
- Kleppmann, DDIA: paid; not used.

## 2. Findings

### What the choice is
- Bounded data comes from a fixed source such as a file; unbounded data comes
  from a continuously updating one. In Beam, bounded can run as a batch job,
  unbounded must run as a streaming job. (W7) [verified: read in source]
- A batch job does a finite amount of work, usually by scanning data, then
  stops; it can be scheduled, one-off or triggered. (W3) [verified: read in source]
- Periodic and continuous pipelines sit on one frequency continuum. (W1) [verified: read in source]
- Micro-batch: Spark's default engine runs a stream as a series of small
  batches; a separate experimental continuous mode processes continuously. (W9) [verified: read in source]
- The Dataflow paper frames the tension as correctness, latency and cost,
  which cannot all be optimised at once for unbounded out-of-order data. (W6) [verified: read in source, abstract]

### When batch fits
- Compute- and often cost-efficient when near real-time data is not needed;
  can run off-peak on spare or preemptible capacity. Uses named: analysis,
  reports, indexing, correctness checks, bulk imports, ML preprocessing. (W3) [verified: read in source]
  The same document says such spare capacity is essentially free only given a
  large enough fleet.
- Recovery by re-running: MapReduce's main fault-tolerance mechanism is
  re-execution of tasks. (W4) [verified: read in source]
- Recomputing from an append-only master dataset repairs both buggy code and
  bad input, because queries are functions of the raw data. (W10) [verified: read in source; this is the author's argument]

### When streaming fits
- Streaming processing is generally better for low-latency uses; an API that
  serves both eases a later move. (W2) [verified: read in source]
- Google's SRE chapter advises: if a problem is continuous, or will grow to be,
  do not use a periodic pipeline. (W1) [verified: read in source] This is
  Google's scale and its own Workflow system; present as their view.
- Streaming autoscaling matters because load varies; batch jobs take whatever
  is free. (W2) [verified: read in source]
- With event-time processing a downstream stage can start on each finished
  portion instead of waiting for the whole upstream stage. (W2) [verified: read in source]

### Costs and difficulties of streaming
- Event time and processing time differ; records arrive out of order. (W7, W8) [verified: read in source]
- A watermark is the system's expectation that data for a window has all
  arrived; anything after is late. Beam's default allows no late data;
  allowed lateness and triggers change that. (W7) [verified: read in source]
- Kafka Streams discards a record that arrives after a window's grace period. (W8) [verified: read in source]
- Spark: a watermark delay guarantees data less late than the delay is kept,
  but later data is not guaranteed to be dropped. State older than the
  threshold is cleared to bound memory. (W9) [verified: read in source]
- Waiting longer for late data trades latency and cost for correctness, and
  needs state kept meanwhile. (W8) [verified: read in source]
- Exactly-once end to end in Spark needs a replayable source, checkpoints and
  idempotent sinks; foreachBatch is at-least-once by default. (W9) [verified: read in source]
- Dataflow streaming is exactly-once by default; at-least-once mode can lower
  cost and latency and produces some duplicates. (W11) [verified: read in source]

### Failure modes of batch
- Periodic pipelines start healthy and grow fragile: overrun deadlines,
  resource exhaustion, hanging chunks; a restart without checkpoints redoes
  everything. (W1) [verified: read in source]
- The slowest chunk (skewed key, slow machine) sets completion time. (W1, W4) [verified: read in source]
- Shortening the schedule hits a floor set by scheduling delay; runs stack up
  or a nearly finished run is killed by the next. (W1) [verified: read in source]
- Metrics reported only at completion, so a failed run tells nothing. (W1) [verified: read in source]
- All workers start at once (thundering herd); independent schedules can
  coincide on a shared resource. (W1) [verified: read in source]
- A bad batch job can change the whole dataset in one go; its output feeds
  other jobs. (W3) [verified: read in source]
- A downstream job can start before its input is complete. Stale is almost
  always better than incorrect; make stages wait on real dependencies. (W2) [verified: read in source]

### Defences
- Idempotent mutations, so reprocessing gives the same result; two-phase
  mutations (write, validate, then apply). (W2) [verified: read in source]
- Checkpoint long jobs. (W2) [verified: read in source]
- Freshness and correctness SLOs, measured end to end, not per stage. (W2) [verified: read in source]
- Canaries and dry runs for batch code. (W2, W3) [verified: read in source]
- Plan to reprocess: selective reprocessing of affected users cuts the cost. (W2) [verified: read in source]
- Backup copies of slow tasks near the end of a job. (W4) [verified: read in source]

### Running both
- Lambda: batch layer over immutable raw data plus a realtime layer for the
  last few hours, merged at query time; the batch output overrides the
  realtime one, so realtime errors are temporary. (W10) [verified: read in source]
- Cost: two systems and a merge. (W10 describes the two; the maintenance
  burden as a criticism is [unverified: memory], Kreps 2014, not opened.)

## 3. Numbers

| Number | Source | Conditions |
|---|---|---|
| Spark micro-batch: about 100 ms latency at best, exactly-once | W9 | Vendor doc, default engine, "latest" docs on 2026-12-26 |
| Spark continuous mode: about 1 ms, at-least-once | W9 | Experimental; supported queries only |
| MapReduce sort: 891 s; 1283 s with backup tasks disabled (44% longer) | W4 | 10^10 100-byte records, Google cluster, 2004 |
| Dataflow at-least-once duplicate baseline: typically under 1% | W11 | Vendor statement; spikes on worker failure |
| SRE Book: well below about 40 minutes a roughly 20-minute job risks overlapping runs | W1 | One illustrative Google example; the figure was not seen |
| BigQuery: batch load free on the shared pool; streaming inserts $0.01 per 200 MiB (1 KB minimum per row); gRPC Storage Write $0.025 per GiB, first 2 TiB a month free | W13 | List prices 2026-12-26, region not identified; no capacity guarantee for the free load pool. Fact checker to confirm which API each price belongs to |

Derived arithmetic [derived]: with a schedule every T and a run time R, a
record that arrives just after a run has read its input is visible after about
T + R. Hourly with a 10-minute run gives up to about 70 minutes; daily with a
2-hour run gives up to about 26 hours. This ignores queueing for resources.

## 4. Disagreements and open questions

- W1 pushes toward continuous processing for anything continuous; W3 (same
  company, later) keeps batch as a normal, cheaper choice and hardens it.
- W10 keeps a batch layer for correctness; engines since then claim
  exactly-once (W8, W9, W11). Whether that removes the need is a design
  judgement; no source read settles it. W8 itself mentions that Lambda was
  used where exactly-once was required.
- "Streaming costs more" has no general measurement in anything read. State it
  only with mechanism: always-on resources and state. [derived]
- Not verified: Kappa architecture from a first-party written source.

## 5. Further reading picks

1. SRE Book ch. 25 (W1): about 20 minutes (estimate); why periodic pipelines decay.
2. SRE Workbook ch. 13 (W2): long; freshness SLOs, late and corrupt data.
3. Beam guide, watermarks section (W7): short; the late-data model.
4. Marz, 2011 (W10): the case for recomputation, from Lambda's author.
5. Dataflow paper (W6): senior. Only its abstract was read here.

## 6. Revision log, 2026-12-26

- Spark streaming overview, https://spark.apache.org/docs/latest/streaming/index.html:
  read by the round 1 fact checker (quoted in its report): the default is a
  micro-batch engine, latency "as low as 100 milliseconds".
- PostgreSQL 16.15 (local container `postgres:16`), the page's SQL block
  extracted to a file and run with `psql -f`. Tables indexed on
  `scans(received_at)` and `scans(depot, day)`. Results:
  - first run with `since=-infinity`: exit 0, correct totals.
  - repeated scan plus a scan for an older day: repeat not counted, older day added.
  - rerun: same rows.
  - two overlapping runs (first slowed with `pg_sleep`): the second failed with
    "could not serialize access due to concurrent delete", exit 3.
  - `-infinity` rebuild with an ordinary run committing during it: ordinary run
    exit 0, rebuild failed with the same error, exit 3.
  - same without `ON_ERROR_STOP`: two errors, then exit 0.
