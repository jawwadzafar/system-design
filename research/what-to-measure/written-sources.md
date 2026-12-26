# What to measure (step 56): written sources

Researched 2026-12-26. Question: what do you measure to know a system works?
Out of scope: choosing targets (published `choose-slos`, which covers
indicators, objectives, error budgets, percentiles and averaging them), how to
ship a change (`safe-deploys`), capacity headroom (step 58), a metrics
pipeline (case study).

Method: pages and PDFs fetched with curl (default client name) after a
robots.txt check by script; raw text read, much of it by section or keyword
search, as the log says. Figures not seen. Amazon Builders' Library addresses
redirect to builder.aws.com, whose robots file (checked after the fetch)
allows the path.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | Google, *Site Reliability Engineering*, Monitoring Distributed Systems, https://sre.google/sre-book/monitoring-distributed-systems/ | partial read | Definitions through the start of the closing section; end not read |
| S2 | Google, *The Site Reliability Workbook*, Alerting on SLOs, https://sre.google/workbook/alerting-on-slos/ | partial read | From "Alerting considerations" to near the end; conclusion cut off. Formulas garbled by extraction |
| S3 | Same, Monitoring, https://sre.google/workbook/monitoring/ | partial read | Passages found by keyword: metrics, logs, dashboards, the three cases |
| S4 | David (surname not shown; memory says Yanacek), "Instrumenting distributed systems for operational visibility", Amazon Builders' Library, 2019, https://aws.amazon.com/builders-library/instrumenting-distributed-systems-for-operational-visibility/ | partial read | Opening, what to measure, logging practices, dependency and error metrics |
| S5 | "Building dashboards for operational visibility", same library, https://aws.amazon.com/builders-library/building-dashboards-for-operational-visibility/ | partial read | Passages on dashboards, alarms and reviews, by keyword. Author not recorded |
| S6 | "The RED Method", Grafana Labs, 2018, https://grafana.com/blog/the-red-method-how-to-instrument-your-services/ | full text read | Write-up of Tom Wilkie's talk; the video not watched |
| S7 | Brendan Gregg, The USE Method, https://www.brendangregg.com/usemethod.html | partial read | Summary, definitions, the averaging example, part of the resource table |
| S8 | Prometheus docs, instrumentation, https://prometheus.io/docs/practices/instrumentation/ | partial read | Service types, labels and cardinality, by keyword |
| S9 | Prometheus docs, alerting, https://prometheus.io/docs/practices/alerting/ | partial read | Symptom-alerting sentences only |
| S10 | Prometheus docs, histograms, https://prometheus.io/docs/practices/histograms/ | partial read | Summaries against histograms, aggregation |
| S11 | OpenTelemetry, Signals, https://opentelemetry.io/docs/concepts/signals/ | full text read | Short page |
| S12 | Sigelman and others, "Dapper", Google, 2010, https://research.google.com/pubs/archive/36356.pdf | partial read | Design goals and sampling passages |
| S13 | Charity Majors, "Observability is a many-splendored thing", 2020, https://charity.wtf/p/observability-is-a-many-splendored-thing | partial read | The part on metrics, logs, traces and unknowns. She co-founded a vendor |

Not used:

- ACM Queue (queue.acm.org): robots file answered 403; not opened.
- Cindy Sridharan's monitoring and observability essay (medium.com): the
  robots file refuses named AI clients. `could not access`.
- Opened but not read, so supporting nothing: Fowler site "Domain-Oriented
  Observability", a Gregg post on load averages, a Honeycomb glossary.
- Books (Majors and others, *Observability Engineering*): not opened.

## Findings

### What it is and why
- Monitoring is collecting and showing real-time numbers about a system. It
  should answer two questions: what is broken (symptom) and why (cause). (S1)
  [verified: read in source]
- Black-box monitoring tests what a user would see; white-box uses internals.
  Black-box pages only for problems already happening; white-box can see
  failures hidden by retries and ones about to happen. (S1) [verified]
- A dependency's slowness is a symptom to its owner and a cause to its caller.
  (S1) [verified]

### The short lists
- Four golden signals: latency, traffic, errors, saturation. If only four,
  these. (S1) [verified]
- Time successful and failed requests apart: a fast error can flatter latency,
  and a slow error is worse still. Errors include a success status with wrong
  content, and too-slow answers if a promise says so. (S1) [verified]
- RED (rate, errors, duration) for each service. (S6) USE (utilisation,
  saturation, errors) for each resource. (S7) The talk write-up calls RED
  about users and USE about machines, to be used together. (S6) [verified]
- Utilisation averaged over minutes can hide saturation: Gregg reports CPU
  bursts at full while five-minute averages stayed at or under 80%. (S7)
  [verified]
- Queue work needs queue depth and time spent in the queue (S4) [verified].
  Online, offline and batch systems need different measures. (S8) [verified
  that the page splits them; per-type lists not read]
- Measure from several places: each component's own view and what it sees of
  its dependencies; log latency and availability of every dependency call.
  (S4) [verified]
- Separate caller's errors from the server's own. Emit 1 or 0 per request so
  that the mean is availability, and a missing series is noticeable. (S4)
  [verified]

### Metrics, logs, traces
- Metrics are numbers at intervals; logs are records of events. Google's
  metrics are near real time and coarse, logs finer and later; it alerts on
  metrics and finds causes in logs. (S3) [verified]
- Amazon writes one structured log entry per unit of work and derives
  metrics from it, with a trace ID passed to every downstream call. (S4)
  [verified]
- A trace is the path of a request through the application. (S11) [verified]
- Each label combination is its own stored series; Prometheus advises keeping
  cardinality under 10 for most metrics and looking elsewhere above 100.
  (S8) [verified]. So per-user questions belong in logs or traces. [derived]
- Majors argues pre-aggregated metrics cannot answer questions nobody
  foresaw; wide events with many fields can. (S13) [verified as her view]
- Percentiles computed on each server cannot be combined; histograms can.
  (S10) [verified] (`choose-slos` already covers this: only link.)

### Alerting
- A page should be urgent, actionable and need judgement; spend effort on
  symptoms rather than causes. (S1, S9) [verified]
- Judge a rule by precision, recall, detection time and reset time. (S2)
  [verified]
- Burn rate: how fast the budget is being used relative to the target period.
  Suggested start: page at 2% of budget in 1 hour (14.4) or 5% in 6 hours
  (6); ticket at 10% in 3 days (1); confirm with a short window one twelfth
  of the long one. (S2) [verified]
- A duration clause ("for 1h") makes a total outage wait as long as a mild
  one and resets on any dip. (S2) [verified]
- Low traffic breaks ratios: at 10 requests an hour one failure is a 10%
  error rate. Options: synthetic traffic, grouping services, a lower target.
  Synthetic success can hide real users' failures. (S2) [verified]
- Over-alerting case: Google's Bigtable team turned off email alerts and
  relaxed the target to fix causes. (S1) [verified]

### Dashboards
- Alarms must do the watching; Amazon found processes relying on people
  reading dashboards fail. Dashboards are built for a named audience and
  question. (S5) [verified]

### Costs and failure modes
- A Google SRE team of 10 to 12 typically has one or two members mainly on
  monitoring. (S1) [verified; old, 2016-era]
- Unused signals and rarely exercised rules are candidates for removal. (S1)
  [verified]
- Tracing has overhead; Dapper found one request in thousands enough for many
  uses. (S12) [verified] Rare failures may then be missed. [derived]

## Numbers

| Number | Source | Conditions |
|---|---|---|
| Page at burn rate 14.4 over 1 h (and 5 m); 6 over 6 h (and 30 m) | S2 | Starting values for a 99.9% target over 30 days |
| Burn 1, 2, 10, 1000 exhausts budget in 30 d, 15 d, 3 d, 43 min | S2 | Same target |
| 0.1% error for 10 minutes uses 0.02% of budget; such a rule could fire 144 times a day | S2 | Naive threshold rule |
| Average 100 ms at 1,000 requests a second, 1% may take 5 s | S1 | Illustration, not a measurement |
| Label cardinality under 10; reconsider over 100 | S8 | Prometheus guidance |
| One trace per 1,024 requests | S12 | Google, 2010, high-volume services |

Derived: 14.4 x 1 h / 720 h = 2% of a 30-day budget. A metric with 20
endpoints, 5 status classes and 50 hosts is 5,000 series; adding 10,000 users
makes 50 million.

## Disagreements and open questions
- S13 says metrics, logs and traces are not observability; S3 and S4 build
  operations on metrics and logs. Present as a question of what you can ask.
- S1 prefers symptom paging; S4 and S5 also alarm on resources (and see the
  Amazon deployment article in `safe-deploys`, which rolls back on CPU).
- Not verified: any figure for the cost of logs or metrics storage.

## Further reading picks
- S1: the four signals and what deserves a page. About 30 minutes (estimate).
- S2: the alert rules worked through. Longer, for seniors.
- S4: what to record per request.
- S7: a resource checklist, short.
