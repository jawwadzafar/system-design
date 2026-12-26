# Multi-region (step 54): talks and incidents

Researched 2026-12-26. Robots files checked; pages fetched with curl (default
client name). Nothing was watched or listened to.

## Source access log

| ID | Source | Access | How and what |
|---|---|---|---|
| T1 | McFarlane and Holditch (Form3), talk on single cloud to triple active multi-cloud, QCon London 2026 (page dated 2026-09-11), https://www.infoq.com/presentations/form3-multicloud-architecture/ | partial read | Raw transcript text: design, US active/standby, failover decision, parts of Q&A |
| T2 | Strachan (Rippling), *Understanding Architectures for Multi-Region Data Residency*, QCon San Francisco 2023 (page dated 2024-05-24), https://www.infoq.com/presentations/architecture-multi-region-storage/ | partial read | Raw transcript passages found by search, most of the talk |
| T3 | Meshenberg (Netflix), *How Netflix Leverages Multiple Regions to Increase Availability*, QCon (page dated 2014-09-21), 46:57, https://www.infoq.com/presentations/netflix-availability-regions/ | abstract only | No transcript on the page |
| T4 | Moghaddas (Mollie), *Failover Without Fear*, SREcon25 EMEA, https://www.usenix.org/conference/srecon25emea/presentation/moghaddas | abstract only | Slides and video not opened |
| I1 | AWS, summary of the DynamoDB disruption in us-east-1, October 2025, https://aws.amazon.com/message/101925/ | partial read | Overview and the DynamoDB section; search hits elsewhere |
| I2 | AWS, summary of the us-east-1 event of 7 December 2021, https://aws.amazon.com/message/12721/ | partial read | Search hits on network, control plane and dashboard passages |
| I3 | Google Cloud, europe-west9 incident report, April 2023, https://status.cloud.google.com/incidents/dS9ps52MUnxQfyDGPfkY | partial read | Summary, regional impact, timeline and remediation lines |
| I4 | GitHub, *October 21 post-incident analysis*, 2018, https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | partial read | Background and timeline, to the recovery phase |
| I5 | Cloudflare, post mortem on the control plane and analytics outage, November 2023, https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/ | partial read | Architecture, failure, disaster recovery and lessons |
| X1 | Netflix TechBlog on active-active | could not access | Robots file disallows AI clients |
| X2 | OVHcloud newsroom on the Strasbourg fire | could not access | Robots file disallows an AI client |
| X3 | A guessed InfoQ address for an active-active talk | could not access | HTTP 404 |

## What the talks teach
- Active/standby can be the right answer for a firm that already runs active
  everywhere: consensus across a continent would have broken Form3's latency
  targets in the US, so it ran East Coast primary and West Coast standby with
  restore from backups, accepting non-zero RTO and RPO (T1). [verified]
- A failover needs a decision rule. Theirs: is the provider likely to take
  significantly longer to recover than the rehearsed failover time, counting
  that you must later move back (T1). [verified]
- During the October 2025 AWS outage they did not fail over; in hindsight the
  customer's outage would have been longer had they done so. Data restore was
  the bottleneck, and they then started on continuous replication (T1).
  [verified as the speakers' account]
- Asynchronous replication of an outbox or timers can fire work in the wrong
  place; they replicate the records but not the outbox (T1). [verified]
- External parties limit failover: a payment scheme took address changes only
  by form, hours later (T1). [verified]
- For data location rules, choose an indivisible unit (for them, a company)
  that lives wholly in one region and route by it; rarely used cross-region
  paths rot; last-writer-wins global databases silently drop one of two
  concurrent commits (T2). [verified]

## Real incidents
- **AWS, 19 to 20 October 2025** (I1). A defect in DynamoDB's DNS automation
  left clients unable to resolve the regional endpoint in us-east-1. Customers
  with global tables could use replicas in other regions, with prolonged
  replication lag. Knock-on effects in EC2 and load balancers lasted into the
  afternoon.
- **AWS, 7 December 2021** (I2). Congestion on an internal network hit control
  planes and monitoring while running instances carried on; tooling meant to
  move the status dashboard to a standby region was also impaired.
- **Google europe-west9, April 2023** (I3). A water leak led to a fire. A
  regional database had two of three quorum replicas in one building, so the
  whole region's control plane lost quorum. A region label did not guarantee
  correct placement inside it.
- **GitHub, October 2018** (I4). A 43-second link loss led automated failover
  to promote West Coast databases; both sides held writes the other lacked;
  the applications could not tolerate cross-country latency. Degradation
  lasted 24 hours 11 minutes, much of it restoring from backups.
  Fix direction: serve from several sites and tolerate losing one.
- **Cloudflare, November 2023** (I5). Power loss at one of three nearby data
  centres exposed dependencies on services that ran only there; the full
  facility had never been taken offline in a test. Failover to the European
  disaster recovery site met a thundering herd, and newer products had no
  tested recovery.

## Numbers
| Number | Context | Source |
|---|---|---|
| 43 s cut, 24 h 11 min degraded | GitHub 2018 | I4 |
| Backups every 4 hours; restore of multiple terabytes took hours | GitHub MySQL, 2018 | I4 |
| Outage 2 Nov 11:44 UTC to 4 Nov 04:25 UTC; most control plane back at the DR site by 2 Nov 17:57 | Cloudflare | I5 |
| Primary event 23:48 to 02:40 PDT; last impacts ended 14:20 | AWS 2025 | I1 |

## Watch or read next (none watched)
Beginner friendly: T1 (transcript; length not stated); I4 (short, clear
story). Senior: I3 (placement and quorum); I5 (hidden dependencies); T2
(data residency; length not stated).

## Open items for the fact checker
- Whether T1's UK platform and US platform claims are kept apart.
- The I1 statement about global tables, in its exact wording.
- T3 and T4 support no claim beyond their abstracts.
