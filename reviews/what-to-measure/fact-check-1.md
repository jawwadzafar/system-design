# Fact check: what-to-measure, round 1

**Verdict: FAIL**

One claim is not supported (the Workbook's options for low traffic, no. 47), and
the reasoning list claims two of the Workbook's points as the project's own.
All arithmetic is correct. Checked 2026-12-26 against the pages and PDF
themselves.

Counts over 80 claims: 62 supported, 8 supported with a wording fix, 1 not
supported, 0 could not verify, 9 own inference.

## Fixes that matter most

1. **No. 47.** The Workbook does not offer three options. Besides test traffic
   and combining services, it lists changing the product or client (retries,
   fallbacks), and separately lowering the target or lengthening the window.
2. **Reasoning list, wrongly claimed.** "A grouped total can hide one broken
   service" is the Workbook's stated downside of combining services. The
   Workbook also makes the 90% point itself (the 2%-in-an-hour rule can never
   fire) and says to tune the parameters. Credit both to it.
3. **No. 1.** The short answer drops errors from USE.
4. **Nos. 40 and 50.** "Often your fault" and "a common rule" state
   frequencies no source gives.

## The burn-rate sums (does the Workbook compute them?)

- It gives the **formula** for time to fire: (1 - SLO) / error ratio x window x
  burn rate. The page's results follow from it: 51.8 s at 100% errors (1-hour
  rule), 216 min at 1% (6-hour), 28.8 min and 72 min at 3%.
- It gives **worked times only for its weaker approaches**: 0.6 s for the
  10-minute rule, 2 min 10 s for the 36-hour one. No text I read gives 52 s,
  3.6 h, 29 or 72 minutes for the recommended rules. Its plot of detection time
  against error rate was not seen.
- So "we did the sums shown here from its thresholds" is fair. Better: "from
  its formula and thresholds". The research log and ledger say the formulas
  were unreadable; they are readable in the page's HTML as alternative text.
- Multiwindow rules: the short window is met sooner in every case the page
  works (5 min and 30 min), so it does not change the answers.
- The "except" list is incomplete: the Workbook itself computes the 7 allowed
  failures, the 10% hour, 140% of budget for an hour down (the page's 60 against
  43.2), 43 minutes, and 144% at a 90% target.
- At 10 requests an hour the Workbook prints a burn rate of **1,000**. That is a
  slip in the source (10% / 0.1% = 100). The page's 100 is right. A reader who
  follows the link will see the other figure; consider saying so.

## Claims

S = supported, W = supported with a wording fix, N = not supported,
O = own inference.

| No. | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Services: requests, failures, duration. Resources: busy and waiting | Short answer | W | RED write-up; Gregg: utilisation, saturation **and errors** | Add errors for resources |
| 2 | Page on fast budget loss, ticket on slow | Short answer | S | Workbook, approach 5 | |
| 3 | Also page on failed outside test or traffic drop | Short answer, rules | O | Listed. SRE book mentions rules for unexpected changes in request rates; Cloudflare 2019 had a global traffic drop alert | Could credit these |
| 4 | Do not page on a busy processor alone | Short answer | O | Follows from symptom paging (SRE book, Prometheus alerting) | |
| 5 | Little traffic: test requests or looser target | Short answer | S | Workbook, low traffic | |
| 6 | Error budget; 99.9% is 1 in 1,000 | Before you read | S | choose-slos | |
| 7 | Queued work piles up as backlog | Before you read | S | Linked page exists | |
| 8 | Monitoring collects and shows numbers; what is broken (symptom) and why (cause) | Plain words | S | SRE book, definitions; symptoms and causes | |
| 9 | Load balancer shows what users get; service and database show why; outside test checks the path | Picture, alt, SVG | O | Simplification. SRE book: load balancer catches failed requests, not wrong content | Add to reasoning list |
| 10 | Outside sees what a user sees; inside shows retried failures and coming trouble | Plain words | S | SRE book, black-box and white-box | |
| 11 | Slow database: symptom to owner, cause to caller | Plain words | S | SRE book | |
| 12 | Three lists, and they overlap | Table | S | Below | |
| 13 | Four golden signals; user-facing system | Table | S | SRE book | |
| 14 | RED: rate, errors, duration; each service; Wilkie | Table | S | Grafana write-up | |
| 15 | USE: utilisation, saturation, errors; each resource; Gregg | Table | S | Gregg, summary and definitions | |
| 16 | RED for callers, USE for machines, used together | Table | S | Grafana write-up | |
| 17 | Load balancer sees requests that reached it; outside test covers the way there | Honest numbers | O | Reasoning holds | Add to reasoning list |
| 18 | Time successes and failures apart; fast errors flatter, slow errors worse | Honest numbers | S | SRE book, latency; Amazon instrumenting | |
| 19 | Wrong content with success status, and over-limit answers, are errors | Honest numbers | S | SRE book, errors | |
| 20 | Separate caller errors | Honest numbers | S | Amazon instrumenting, errors by category of cause | |
| 21 | Do not judge by average; count over a limit | Honest numbers | S | SRE book, the tail | |
| 22 | Per-server percentiles cannot be combined; histograms can | Honest numbers | S | Prometheus histograms (quantiles) | |
| 23 | Record dependency latency and success; queue depth and wait | Explain | S | Amazon instrumenting | |
| 24 | Metrics: numbers at intervals; cheap to graph and alert; coarse | Explain | W | Workbook Monitoring: intervals, less granular, near real time. It does not say cheap | "Quick to graph and alert on" |
| 25 | Logs: records of events, more detail; Google alerts on metrics, looks for causes in logs | Explain | S | Workbook Monitoring | |
| 26 | Traces follow one request | Explain | S | OpenTelemetry Signals | |
| 27 | Amazon: one structured entry per unit of work, trace ID downstream, metrics derived | Explain | S | Amazon instrumenting | |
| 28 | Three questions, four outcomes | Picture, alt, SVG | O | Listed. Pictures match the alt text | |
| 29 | Failed nightly backup gets at least a ticket | Picture | O | Listed | |
| 30 | Page: urgent, actionable, needs judgement | Picture | S | SRE book | |
| 31 | Spend effort on symptoms | Picture | S | SRE book; Prometheus alerting | |
| 32 | Page on a cause that hurts before a ticket is read; disk filling | Picture | S | SRE book: only very definite, imminent causes; database disk example. Wording listed as own | |
| 33 | Burn rate definition | Burn | S | Workbook | |
| 34 | 0.1% is 1 (30 days); 1.44% is 14.4 | Burn | S | Workbook table; arithmetic | |
| 35 | Three starting rules: 14.4/1h/2%, 6/6h/5%, 1/3d/10%, with actions | Burn | S | Workbook tables 5-6 and 5-8 | |
| 36 | Short window one twelfth; 5 min for 1 h | Burn | S | Workbook, approach 6 | |
| 37 | Bad DNS or dead load balancer: rules may stay silent | Burn | S | Ratio needs requests; reasoning holds | |
| 38 | Team of 10 to 12 has one or two mainly on monitoring; 2016 | Costs | S | SRE book ("typically"). The web page's copyright line says 2017; the book was published in 2016 (not checked on the page) | |
| 39 | Every request and dependency call timed; tests are software that must track users; every page interrupts | Costs | S | Amazon instrumenting; Workbook artificial traffic; SRE book on page cost. Listed as own where so | |
| 40 | Caller-error jump "is often your fault" | Honest numbers | W | Amazon says invalid-request errors are most likely bugs to fix. No source for "often" or the sign-in release | "can be your fault" |
| 41 | Each label combination is its own series; no trustworthy price figure | Costs | S | Prometheus instrumentation | |
| 42 | Sampling saves overhead, can miss rare failures | Costs | S | Dapper: low-traffic workloads may miss important events. Listed as own | Could credit Dapper |
| 43 | Unused signals and rarely firing rules: remove; dashboards need audience and question | Costs | S | SRE book (rarely exercised); Amazon dashboards | |
| 44 | A rule never seen to fire may not work | Costs | O | Listed | |
| 45 | Total outage: 0.864 min, about 52 s; short window sooner | Rough numbers | S | Redone | |
| 46 | 1% errors: 1-hour never, 6-hour at 3.6 h, 5% spent; 720 h | Rough numbers | S | Redone; matches the 6-hour rule's 5% | |
| 47 | "the Workbook offers three: synthetic requests, group services, lower the target" | Too few requests | **N** | Workbook low traffic: artificial traffic; combine services; modify product (retries, more requests per failure, lower impact); then lower SLO **or increase window** | Say "several, among them", or add the retry option |
| 48 | One customer at 1% of traffic failing: page takes hours; give key customers own counts | Rough numbers | S | Follows from 46; second part listed as own | |
| 49 | 100 combinations; 5,000; histogram several times; 50 million | Series | S | Redone | |
| 50 | "A common rule says" fire only after an hour | Too late | W | Workbook shows a 1-hour duration clause one "may be tempted" to use; not said to be common | "A tempting rule" |
| 51 | Prometheus: under 10 for most; look elsewhere above 100; IDs to logs or traces | Series | S | Prometheus instrumentation; last part listed as own | |
| 52 | 1,000 req/s, average 100 ms, 1% may take 5 s | Average | S | SRE book | |
| 53 | 0.1% over 10 min spends 0.02%; could fire 144 times a day, target met | Too many | S | Workbook approach 1; redone | |
| 54 | Bigtable: email alerts off, target relaxed, to fix causes | Too many | S | SRE book (both were temporary) | |
| 55 | Alerts closed with no action; demote the rest | Too many | O | Reasoning holds | Add to reasoning list |
| 56 | Total outage waits as long as mild one; 60 against 43.2; dip restarts clock | Too late | S | Workbook approach 3 (100% and 0.2% alike; 140%); redone | |
| 57 | 10/hour: 10%, burn 100, pages; 7,200; about 7 | Too few | S | Redone; see the Workbook's 1,000 slip above | |
| 58 | Test successes hide real failures; grouped total hides a broken service; each loses something | Too few | S | Workbook, both downsides | Reasoning list: remove "grouped total" |
| 59 | Gregg: bursts at 100%, five-minute averages at or under 80% | Saturation | S | Gregg, his customer example | |
| 60 | 25 November 2020: CloudWatch used Kinesis; most metrics not processed; alarms had too little data | Fails with system | S | AWS message 11201 | |
| 61 | Keep monitoring independent; treat missing data as alarm | Fails with system | S | Google Cloud report (independence); Amazon instrumenting (zeros). Listed | |
| 62 | 2 July 2019: rule at 13:42 exhausted CPU everywhere; outside synthetic test paged 13:45 | Fails with system | S | Cloudflare timeline (times UTC) | |
| 63 | Majors: pre-summed numbers cannot answer unforeseen questions; wide records can; co-founder of vendor | Going deeper | S | charity.wtf; author bio names Honeycomb | |
| 64 | Google and Amazon build on metrics and logs | Going deeper | S | Workbook Monitoring; Amazon instrumenting | |
| 65 | Test: new question without shipping code | Going deeper | O | Listed; consistent with Majors | |
| 66 | SRE book prefers symptoms; "Amazon's articles also alarm on resources" | Going deeper | W | Dashboards article: alarms on metrics showing a limit approaching. The instrumenting article says to watch utilisation, not to alarm | "An Amazon article also alarms on limits being approached" |
| 67 | Resource alarm: earlier, names a place, may fire while users fine | Going deeper | S | Listed as own; holds | |
| 68 | Dapper, 2010: 1 in 1,024 enough for many uses on busy services | Sampling | S | Dapper 4.1 to 4.2 | |
| 69 | 100 a day traced about once in ten days; keep error counts unsampled | Sampling | S | 100/1024 a day, one per 10.2 days, if sampling is uniform; second part listed | |
| 70 | 99%: 14.4% failing; 90%: 144%, never fires; redo per target | Thresholds | W | Workbook "Extreme Availability Goals" says the 90% rule can never fire | Attribute to the Workbook |
| 71 | Latency target needs its own rules | Thresholds | S | Workbook request buckets with separate latency objectives | |
| 72 | Amazon: relying on people reading dashboards fails | Dashboards | S | Amazon dashboards | |
| 73 | Lambert 2025, incident.io: user view, system indicators, logs, traces | Dashboards | S | InfoQ transcript, QCon London 2025 | |
| 74 | "They test them by predicting a failure, applying load and checking that the graphs show it" | Dashboards | W | Transcript: state how the system should behave, apply real load, then build what is needed to see it | "They predict how it behaves under load, apply the load, and add the graphs they find missing" |
| 75 | Self-check 1 | Check yourself | S | Repeats body | |
| 76 | Self-check 2: burn 30; 29 and 72 min; 1-hour first | Check yourself | S | Redone | |
| 77 | Self-check 3 | Check yourself | S | SRE book, latency of failures | |
| 78 | SRE chapter and Workbook chapter descriptions and reading times | Read next | S | Times are labelled estimates | |
| 79 | Grafana write-up about 4 min; video not watched | Read next | S | Page shows 4 min | |
| 80 | Cloudflare 18 Nov 2025: about 20 minutes; errors that come and go mislead | Read next | W | The post says it did mislead; it also shows "12 minute read" | "about 12 minutes (the post's figure)" |


## Ledger findings

- **Reasoning list.** Wrong as above (grouped total; the 90% point inside "the
  sum for each target"). Partly sourced but listed as own: sampling missing
  rare failures (Dapper), traffic-drop paging (SRE book). Missing from the
  list: nos. 9, 17, 55 and the "Spot it" and "Defence" lines that no source
  gives ("users report faults first", "alerts closed with no action").
- **Workbook, Alerting on SLOs.** Recorded as "most of the body; formulas
  unreadable". The fact checker read from "Alerting considerations" to the end
  of the conclusion, with the formulas' alternative text. The level stays
  `partial read` (figures not seen); the note can say the body was read.
- **Lambert.** The fact checker read more of the transcript (the talk's body,
  by long passages), still not necessarily all. `partial read` stands.
- Other rows match the research log. Nothing rests on model memory. RED rests
  on a secondary summary (the company's own write-up) and both the ledger and
  Read next say the talk was not watched. No video is implied watched.
- The Google Cloud row supports only "keep monitoring independent"; the page
  never names that incident. Acceptable.

## Honesty rules

No copied passage found (seven-word overlap test against all 18 sources; only
article titles matched). No figure copied. Numbers carry their conditions.
Incidents are first-party.

## Link findings

All 18 external links answered 200 after redirects (the two Amazon Builders'
Library addresses go to builder.aws.com; Dapper to static.googleusercontent.com)
and hold what the page says. The relative links and both pictures exist. No
robots file checked refused the path.

## What could not be checked

- Figures and plots in the sources, including the Workbook's detection-time plot.
- The Lambert video. 
- The "2016" date for the SRE book is not printed on the chapter page.
- Pictures were rendered in headless Chromium at 360 px, light scheme only.
