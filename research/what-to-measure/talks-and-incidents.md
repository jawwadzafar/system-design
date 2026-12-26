# What to measure (step 56): talks and incidents

Researched 2026-12-26. Same question and scope as `written-sources.md`.
No talk was watched. Fetched with curl (default client name) after a
robots.txt check by script; raw text read by section or keyword.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Martha Lambert, "From Dashboard Soup to Observability Lasagna", QCon London 2025, https://www.infoq.com/presentations/observability-layers/ | partial read | Official transcript: main sections found by keyword, lines long but some cut |
| T2 | Anika Mukherji, "Prod Lessons: Deployment Validation and Graceful Degradation", InfoQ, page dated 2022, https://www.infoq.com/presentations/pinterest-deployment-validation-degradation/ | partial read | Transcript: the canary and degradation sections |
| T3 | Tom Wilkie, The RED Method, GrafanaCon EU 2018, https://grafana.com/blog/the-red-method-how-to-instrument-your-services/ | secondary summary | Grafana's own write-up, read in full; talk not watched |
| I1 | Cloudflare, outage of 2 July 2019, https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/ | partial read | Timeline and process passages |
| I2 | Cloudflare, 18 November 2025 outage, https://blog.cloudflare.com/18-november-2025-outage/ | partial read | Impact, diagnosis, timeline passages |
| I3 | Google Cloud incident, 12 June 2025, https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW | partial read | Root cause, response, remediation |
| I4 | AWS, Kinesis event of 25 November 2020, https://aws.amazon.com/message/11201/ | partial read | Passages on alarms and CloudWatch |
| I5 | Meta, "More details about the October 4 outage", 2021, https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/ | partial read | Mechanism and obstacles |

Failed or discarded: several InfoQ and USENIX addresses guessed from memory
answered 404 and are not cited. A further InfoQ talk (continuous delivery for
platforms) was fetched but not read. ACM Queue answered 403.

## What the talks teach
- T1 [verified in transcript]: dashboards made one per incident get lost.
  incident.io layers them: an overview answering how broken it looks to users,
  a system view with its service indicators, then logs, then traces, each
  linking down. They test dashboards by predicting a failure, applying load
  and checking that the graphs show it. For a queue they watch the oldest
  item's age and capacity used.
- T2 [verified]: Pinterest reused existing dashboards and alert thresholds as
  the pass or fail signal for canaries; wrapping optional calls in one helper
  also gave latency and success metrics per dependency.
- T3 [secondary]: the same three measures on every service let people be on
  call for code they did not write.

## Real incidents

| Incident | What measurement showed or did not | Mechanism | Fix | Access |
|---|---|---|---|---|
| Cloudflare 2019 (I1) | A synthetic test from outside paged within 3 minutes of the deploy | A WAF rule exhausted CPU everywhere | Global kill of the WAF | partial |
| Cloudflare Nov 2025 (I2) | Errors came and went, so an attack was suspected first; an automated test detected at 11:31 | A generated file grew past a limit; good and bad versions alternated | Stop generation, restore previous file | partial |
| Google Cloud 2025 (I3) | Some customers' monitoring ran on the failed platform, leaving no signal; status reporting was down too | A crash on a new policy path | Keep monitoring and communication independent | partial |
| AWS 2020 (I4) | CloudWatch used Kinesis, so metrics were mostly not processed and alarms went to "insufficient data" | Kinesis failure | See report | partial |
| Meta 2021 (I5) | Internal tools for investigating broke with DNS | Backbone disconnected, DNS withdrew itself | See report | partial |

Lesson across I3 to I5 [derived]: monitoring must not share the failure it is
meant to report, and missing data should itself alert.

## Numbers
- I1: change deployed 13:42, first page 13:45 (2 July 2019). Read in text.
- I2: failures from 11:20, detection 11:31, core traffic largely normal 14:30,
  all normal 17:06 (UTC, 18 November 2025). Read in text.

## Watch or read next
None watched.
- Beginner: T3 write-up (about 4 minutes, stated on the page).
- Beginner: T1 transcript (QCon London 2025), layered dashboards.
- Senior: I2, how intermittent symptoms mislead.
- Senior: I4, monitoring that depended on the failed service.

## Open items for the fact checker
- Re-open I4 for the exact "INSUFFICIENT_DATA" wording and date.
- Check the 11:31 detection time in I2 (the line was found by search).
- T1: read the whole transcript before quoting anything.
