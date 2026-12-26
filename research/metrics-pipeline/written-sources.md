# Written sources: a metrics pipeline (step 72)

Researched 2026-12-26. Brief: collect, carry, store, query and alert on numeric
time series from many services. In scope: pull or push, buffering, cardinality,
storage and retention, late data, monitoring that survives the outage. Out of
scope (published): what to measure and alerting on targets (`what-to-measure`,
`choose-slos`), batch or stream in general.

## Source access log

Fetched with curl (default client name) after checking robots files. Figures
were not seen. "Partial" means searched passages or lines cut in display.

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Adams et al., "Monarch", PVLDB 2020, Google's copy https://storage.googleapis.com/gweb-research2023-media/pubtools/6348.pdf | partial read | Abstract, introduction, collection aggregation, scale |
| W2 | Prometheus, storage, https://prometheus.io/docs/prometheus/latest/storage/ | partial read | Local storage, retention, sizing |
| W3 | Prometheus, naming, https://prometheus.io/docs/practices/naming/ | partial read | Label cardinality warning |
| W4 | Prometheus FAQ, https://prometheus.io/docs/introduction/faq/ | partial read | Pull versus push |
| W5 | Prometheus, Pushgateway, https://prometheus.io/docs/practices/pushing/ | partial read | Pitfalls |
| W6 | Prometheus, remote write tuning, https://prometheus.io/docs/practices/remote_write/ | partial read | Queues, shards, loss, memory |
| W7 | Cloudflare, "How Cloudflare runs Prometheus at scale", 2023, https://blog.cloudflare.com/how-cloudflare-runs-prometheus-at-scale/ | partial read | Cardinality, limits, their patches |
| W8 | Grafana Mimir architecture, https://grafana.com/docs/mimir/latest/get-started/about-grafana-mimir-architecture/ | partial read | Component lines only |
| W9 | OpenTelemetry metrics data model, https://opentelemetry.io/docs/specs/otel/metrics/data-model/ | partial read | Temporality passages |
| W10 | Prometheus, Alertmanager configuration, https://prometheus.io/docs/alerting/latest/configuration/ | partial read | Route settings (added after fact check 2) |
| - | Pelkonen et al., Gorilla, VLDB 2015 | could not access | vldb.org answered 403 even for robots.txt; the research.facebook.com page showed no abstract in the text |
| - | Uber M3 posts | could not access | uber.com refused an agent earlier; not requested |

## Findings

### Collection
- Prometheus prefers pull over HTTP but calls the advantage slight, and offers a
  Pushgateway for cases that must push. (W4) [verified: read in source]
- A shared Pushgateway is a single point of failure and keeps pushed series
  until deleted by hand. (W5) [verified: read in source]
- Delta temporality lets a client drop state and pushes conversion cost
  downstream; cumulative keeps state in the client. (W9) [verified: read in source]
- Monarch usually recommends cumulative series (for metrics such as disk IOPs)
  because they survive missing points, and requires deltas where it aggregates
  during collection. (W1) [verified: fact check 1]
- Pull lets you tell that a target is down. (W4) [verified: fact check 1]

### Cardinality
- Every unique label combination is a new series; do not use unbounded values
  as labels. (W3) [verified: read in source]
- A sudden set of new label values can exhaust memory and take all monitoring
  with it, especially when values come from outside. (W7) [verified: read in source]
- Cloudflare caps series per scrape (default 200), checks server capacity before
  a limit is raised, and patches Prometheus to cap total series and drop only
  the excess. Stock behaviour fails the whole scrape. (W7) [verified: read in source]

### Buffering and storage
- Remote write reads the write-ahead log into sharded queues; one blocked shard
  stalls reading; data is lost if the outage outlasts log compaction; more
  shards cost memory. (W6) [verified: read in source]
- Prometheus local storage is not clustered or replicated. (W2)
  [verified: read in source]
- Mimir splits the write path into distributors and ingesters with write-ahead
  logs, with object storage for long-term data. (W8) [verified: read in source,
  component lines only]
- Monarch keeps recent data in memory near where it is produced, in autonomous
  zones, with recovery logs on disk, under global query and configuration. In
  partitions it keeps monitoring within a zone and returns partial data. (W1)
  [verified: read in source]

### Late data and aggregation
- Monarch aggregates during collection in time buckets with an admission window
  and rejects older deltas, so a backlog cannot stop it from catching up to
  current data, which alerting needs. It drops delayed writes. (W1)
  [verified: read in source]

- Since Mimir 3.0 there are two architectures; the preferred one, ingest
  storage, puts Kafka between write and read. (W8) [verified: fact check 1]

### Alerting route
- By default Alertmanager repeats an unchanged alert every 4 hours
  (`repeat_interval`) and `group_interval` is 5 minutes. (W10)
  [verified: fact check 2]
- Our review test, not from a source: Alertmanager 0.35.1, `group_wait` 5 s,
  `group_interval` and `repeat_interval` 1 m, one firing alert, a webhook
  received it every two minutes. (staff review 3; fact check 2 saw the same)

## Numbers

| Value | Conditions | Source |
|---|---|---|
| 1-2 bytes per sample | Prometheus local storage, average | W2 |
| 916 servers, about 4.9 billion series, about 5 million each, largest about 30 million | Cloudflare, 2023 | W7 |
| Nearly 950 billion series, about 750 TB memory, over 6 million queries per second, about 95% standing queries | Monarch, July 2019 | W1 |
| Delta period 10 s; recovery logs delayed up to about 70 s | Monarch | W1 |

Derived: 1 million series scraped every 15 s is about 67,000 samples a second,
about 5.8 billion a day, about 6 to 12 GB a day at 1-2 bytes each, before index
and replicas. The series count and interval are assumptions.

## Disagreements and open questions
- Pull (W4) versus push (W1's collection is client-written; OTel supports both).
  Re-read W1's collection section before calling Monarch push.
- Late data: drop (Monarch) versus backfill (Datadog, Fly.io).
- Downsampling and tiered retention: not covered by a source read well.
  Unverified.

## Further reading picks
- W3, very short: the cardinality rule.
- W7, long: cardinality limits in practice.
- W1, long: a global design, and freshness over completeness.
