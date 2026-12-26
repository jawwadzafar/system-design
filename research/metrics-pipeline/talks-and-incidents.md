# Talks and incidents: a metrics pipeline (step 72)

Researched 2026-12-26. No talk or podcast was watched or heard.

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Ian Nowland and Joel Barciauskas, Datadog metrics database (InfoQ, 2019), 45:41, https://www.infoq.com/presentations/datadog-metrics-db/ | partial read | Transcript paragraphs, cut in display |
| T2 | InfoQ podcast with Rob Skillington, 2020, https://www.infoq.com/podcasts/metrics-collection/ | partial read | Searched passages on cardinality |
| T3 | Skillington, SREcon21 slides, https://www.usenix.org/system/files/srecon21_slides_skillington.pdf | slides read | Text layer only |
| T4 | Jef Spaleta, "The Sins of High Cardinality", SREcon24 Americas, https://www.usenix.org/conference/srecon24americas/presentation/spaleta | abstract only | Abstract |
| T5 | InfoQ, high-cardinality observability, 2021, https://www.infoq.com/presentations/high-cardinality-observability/ | partial read | A few paragraphs; not relied on |
| I1 | Datadog, 8 March 2023 outage, https://www.datadoghq.com/blog/2023-03-08-multiregion-infrastructure-connectivity-issue/ | partial read | Impact, cause, recovery, lessons |
| I2 | AWS, us-east-1 event of December 2021, https://aws.amazon.com/message/12721/ | partial read | Monitoring impact |
| I3 | Grafana Labs, March 2021 Cloud Prometheus outage, https://grafana.com/blog/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/ | partial read | Nearly whole |
| I4 | GitLab, Mimir unavailable review, issue 20782, https://gitlab.com/gitlab-com/gl-infra/production/-/issues/20782 | partial read | Summary and notes. Robots rules allowed this path |
| I5 | Fly.io infra log, 28 June 2026, https://fly.io/infra-log/victoriametrics-ingestion-delays/ | full text read | Entry |
| I6 | Fly.io infra log, 19 March 2026, https://fly.io/infra-log/metrics-outage/ | full text read | Entry |
| I7 | Roblox, October 2021 outage, https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021 | partial read | Telemetry passages |

## What the talks teach
- Intake is kept simple and writes to Kafka; tag sets and points are separate
  streams and stores; scale comes from sharding Kafka. (T1) [verified]
- Recent and old data use different media, chosen by query pattern. (T1) [verified]
- For alerting, a short delay is better than evaluating incomplete data. (T1)
  [verified]
- Pre-aggregating known dashboard queries in the stream is cheaper at read time,
  but averages of averages mislead; mergeable sketches allow percentiles to be
  combined. (T1) [verified]
- Containers and more labels multiply series: the slide example goes from about
  150 thousand to 150 million possible series. (T3) [verified: slide text only;
  illustration, not a measurement]
- High dimensionality leads to high cardinality. (T2) [verified]

## Real incidents
- **Datadog, 2023 (I1).** An automatic OS update removed container network
  routes across regions. Recovery put live data and alerting before history;
  backfill finished two days later. Statically sharded stores degraded more
  gently than quorum-based metadata stores.
- **AWS, 2021 (I2).** Internal network congestion also removed operators' live
  monitoring; they fell back to logs; some customer metric data was lost.
- **Grafana Labs, 2021 (I3).** A new tenant exceeded forecast and a bug stopped
  limits applying; error paths cost more CPU than success paths; senders
  replaying backlog caused further waves.
- **GitLab (I4).** Ingesters ran out of memory from too many in-memory series:
  18 of 210 failed, quorum was lost, queries and alerting stopped.
- **Fly.io, June 2026 (I5).** Uneven load on the aggregation layer built large
  queues, so graphs and alerts were late.
- **Fly.io, March 2026 (I6).** Full storage stalled ingestion; a configuration
  mistake accepted data without forwarding it, losing about an hour for good;
  alarms did not fire.
- **Roblox, 2021 (I7).** Telemetry depended on the system that was failing.

## Numbers
- I4: 18 of 210 ingesters. I1: trigger 06:00 UTC on 8 March, all services
  operational 08:58 UTC next day. T1: trillions of points a day (2019).

## Watch or read next (none watched)
- Beginner: I6, a minute: ways monitoring loses data.
- Beginner: I3, ten minutes: one tenant and a retry wave.
- Senior: T1 transcript, 46 min video.
- Senior: I1, recovery order: live before history.

## Open items for the fact checker
- Re-read T1 passages; display was truncated. Confirm year and event.
- I4 carries no event date in the extracted text; find it before dating it.
