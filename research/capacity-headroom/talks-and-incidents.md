# Capacity headroom (step 58): talks and incidents

Researched 2026-12-26. Robots files checked; pages and PDFs fetched with curl
(default client name). Nothing was watched or listened to.

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | Evan Smith (Hosted Graphite), *Capacity Planning in Four Parts*, SREcon18 Europe, https://www.usenix.org/conference/srecon18europe/presentation/smith | slides read | Text of the slide PDF at https://www.usenix.org/sites/default/files/conference/protected-files/srecon18emea_slides_smith.pdf (served without login) |
| T2 | Praval Panwar (Microsoft), *Infinity Is Not a Strategy*, SREcon26 Americas, https://www.usenix.org/system/files/srecon26amer_slides_panwar.pdf | partial read | Slide text, passages on overcommit, reserve margin and buffers |
| I1 | Canva, incident report on the 12 November 2024 API gateway outage, https://www.canva.dev/blog/engineering/canva-incident-report-api-gateway-outage/ | partial read | Cause, scaling attempts, fixes |
| I2 | Datadog, *2023-03-08 incident: platform-level recovery*, https://www.datadoghq.com/blog/engineering/2023-03-08-deep-dive-into-platform-level-recovery/ | partial read | Capacity limits section and timeline |
| I3 | Grafana Labs, *How a production outage was caused using Kubernetes pod priorities*, 2019, https://grafana.com/blog/how-a-production-outage-was-caused-using-kubernetes-pod-priorities/ | partial read | Story, cause, recovery |

No conference transcript on this subject was found in one search.

## What the talks teach
- Aim for an acceptable level of risk at the lowest cost; find the driver
  metric that predicts load; make the plan say when to change capacity; the
  buffer must cover the lead time; revisit every 1 to 3 months at first (T1,
  slide text). [verified as slide text]
- Keep reserve above forecast peak, require objectives to hold with one zone
  or region gone, choose overcommit from utilisation data, and decide in
  advance what to shed (T2, slide text). [verified as slide text]

## Real incidents
- **Canva, 12 November 2024** (I1). A slow asset download released over
  270,000 waiting requests at once, which met a performance regression in the
  API gateway. Memory grew, the kernel killed all gateway containers within
  two minutes, faster than autoscaling could replace them; replacements died
  as soon as they took traffic, and raising the count by hand did not help.
  Traffic was blocked at the CDN to recover. A fix was a higher baseline task
  count and more memory per task.
- **Datadog, March 2023** (I2). The outage was not caused by headroom. In
  recovery, scaling out hit a 15,500 instance limit of the network peering
  group (14:18 UTC, all EU1 clusters) and, later, a shortage of subnet IP
  space (18:45, three clusters). Affected clusters usually used about 40
  percent of their IPs, with a target maximum of 66 percent. Some workloads
  tried to scale past twice their normal replicas. Corrected after fact check 1.
- **Grafana Cloud, July 2019** (I3). To avoid keeping a big empty slot for
  upgrades, priority classes were rolled out, with "medium" as the default. The
  existing production ingesters had not yet been marked high and had no
  priority. A new Cortex cluster whose config set none got the default,
  outranked them and pushed them out. About 26 minutes; scaling up restored
  the clusters, and a proxy memory fix followed. Corrected after fact check 1.

## Numbers
As above, from I1 to I3, read in raw page text.

## Watch or read next
Not watched.
- Beginner: T1 slides, a worked planning loop.
- Senior: I2, limits found only during recovery; I1, why autoscaling cannot
  save a fleet that dies faster than it starts.

## Open items for the fact checker
- I1: read the whole report before naming the regression's mechanism.
