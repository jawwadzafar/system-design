# Multi-region (step 54): written sources

Question: when is a second region worth it? In scope: reasons for a second
region, the recovery patterns, what it costs in latency, money and operations,
how failover goes wrong. Out of scope (already published): redundancy and
zone arithmetic, replication mechanics, consistency models, degraded modes.
Backups and RPO/RTO in depth belong to step 55.

Researched 2026-12-26. Each host's robots file was checked, then pages and
PDFs were fetched with curl (default client name) and the extracted text read,
often by section or search hit rather than end to end. Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| M1 | AWS whitepaper, *Disaster Recovery of Workloads on AWS*, "Disaster recovery options in the cloud", https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-options-in-the-cloud.html | partial read | Most of the page: the four patterns up to multi-site |
| M2 | AWS Prescriptive Guidance, *Multi-Region fundamentals*, fundamentals 1 to 4, https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-multi-region-fundamentals/fundamental-1.html (and -2, -3, -4) | partial read | The first several thousand characters of each |
| M3 | Google Cloud, "Multi-regional deployment archetype", reviewed 2026-09-09, https://docs.cloud.google.com/architecture/deployment-archetypes/multiregional | partial read | Overview, use cases, cost note (search hits) |
| M4 | Microsoft, "Azure Cosmos DB consistency levels", https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels | partial read | Latency and RPO passages |
| M5 | AWS, DynamoDB "How global tables work", https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/V2globaltables_HowItWorks.html | partial read | Consistency mode passages |
| M6 | AWS, "Using Amazon Aurora Global Database", https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/aurora-global-database.html | partial read | Replication and switchover passages |
| M7 | Corbett et al., *Spanner: Google's Globally-Distributed Database*, OSDI 2012, Google's copy https://research.google.com/archive/spanner-osdi2012.pdf | partial read | Table 6 and the text around it |
| M8 | Nishtala et al., *Scaling Memcache at Facebook*, NSDI 2013, https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | partial read | Across-regions consistency passages |
| M9 | Google Cloud, Spanner instance configurations, https://docs.cloud.google.com/spanner/docs/instance-configurations | partial read | Availability and quorum lines (search hits) |
| M10 | Bethea (Slack), *Slack's Migration to a Cellular Architecture*, 2023, https://slack.engineering/slacks-migration-to-a-cellular-architecture/ | partial read | Opening and the incident section |
| M11 | InfoQ article, *Trade-Offs in Multi-Region Architectures: Latency vs. Cost*, https://www.infoq.com/articles/multi-region-latency-cost-tradeoffs/ | partial read | Key points and cost anatomy. Author's name not captured |
| M12 | Microsoft, "Azure region pairs and nonpaired regions", https://learn.microsoft.com/en-us/azure/reliability/regions-paired | partial read | Opening section |
| F1 | Netflix TechBlog, *Active-Active for Multi-Regional Resiliency* | could not access | Its robots file disallows AI clients. Not fetched; supports no claim |

## Findings

### What it is and when it is worth it
- Most availability and continuity goals can be met in one region; consider a
  second for goals that cannot, weighing cost and complexity (M2).
  [verified: read in source]
- AWS ties it to extreme availability needs (the example is 99.99% or higher)
  or recovery requirements that only another region meets. Unless recovery is
  needed within minutes or a few hours, waiting out a regional disruption may
  be better (M2). [verified: read in source]
- A worked argument for it: detecting, deciding and acting can take 15 minutes
  and recovery from one issue 30 to 45, against about 53 minutes a year at
  99.99% (M2). [verified: read in source]
- Other reasons: regulation and data location, and latency to distant users
  (M3, M11). [verified: read in source]
- Losing one data centre does not by itself need another region; a definition
  of disaster that includes losing a region, or a rule, does (M1).
  [verified: read in source]

### Options
- Four patterns, cheapest first: backup and restore; pilot light (data
  replicated, servers off); warm standby (a small working copy); multi-site
  active/active (M1). Pilot light cannot serve until something is switched on;
  warm standby can, at reduced capacity (M1). [verified: read in source]
- Hot standby keeps a full second region that takes no traffic. M1 says that
  if you pay for a full environment, using it actively usually makes sense.
  [verified: read in source]
- Google's version: application independent in each region, database
  replicated; synchronous replication where consistency is needed, which
  usually keeps regions within a continent (M3). [verified: read in source]

### Costs
- Asynchronous replication keeps writes fast but leaves writes stranded in a
  failed region that must be reconciled; synchronous removes that loss but
  raises write latency "by an order of magnitude" (M2), and can couple the
  regions: a quorum typically means three regions, two needed.
  [verified: read in source]
- Cosmos DB strong consistency across regions: write latency is twice the
  round trip between the two farthest regions plus 10 ms at the 99th
  percentile; multiple write regions cannot use strong consistency (M4).
  [verified: read in source]
- DynamoDB global tables: the eventual mode (default) has RPO above zero and
  resolves concurrent writes by last writer; the strong mode waits for another
  region and offers RPO zero for acknowledged writes (M5).
  [verified: read in source]
- Aurora global database replicates typically in under a second; a planned
  switchover loses no data, which is a different operation from an unplanned
  failover (M6). [verified: read in source]
- A typical multi-region setup can cost about twice a single region (M2).
  [verified: read in source]
- Cross-region calls between services are advised against, because they
  recreate the correlated failure the second region was meant to remove (M2).
  [verified: read in source]
- Readers in a non-primary region can see stale data through caches; Facebook
  used markers that send such reads to the primary region, trading latency
  for freshness (M8). [verified: read in source]

### Failure modes
- The failover depends on something in the failed region, for example a
  control plane (M2, fundamental 3; M1 advises failing over with data plane
  operations only). [verified: read in source]
- The standby has lower quotas, missing secrets or certificates, or a
  dependency that exists only in the primary (M2). [verified: read in source]
- A scaled-down standby relies on scaling during the event (M1).
  [verified: read in source]
- Replication copies corruption and deletion; active/active still needs
  backups, and recovery from a data disaster always has a non-zero recovery
  point and time (M1). [verified: read in source]

### Defences
- Keep regions independent; deploy one region at a time; watch each region
  from outside it, including replication lag (M2). [verified: read in source]
- Automate the failover action but let people decide to trigger it (M2; M1
  says manual initiation is often used because false failovers cost data and
  time). [verified: read in source]
- Test by taking a region away and checking the others carry the load (M1).
  [verified: read in source]
- A cheaper first step for one-zone failures is cells inside a region; Slack's
  outage was a zone fault that a single-region, multi-zone design let users
  see (M10). [verified: read in source]

## Numbers

| Number | Conditions | Source, date |
|---|---|---|
| Write latency = 2 x farthest round trip + 10 ms at p99 | Cosmos DB, strong consistency, more than one region | M4, read 2026-12-26 |
| Strong consistency blocked by default beyond 8,000 km between regions | Cosmos DB | M4, same |
| RPO: under 240 minutes single region; under 15 minutes multi-region with session, prefix or eventual; 0 with strong | Cosmos DB table, region outage | M4, same |
| Commit 72.3 ms single-site, 103.0 ms multi-site (means; std dev 112.8 and 52.2) | F1 on Spanner over 24 hours, leaders favoured on the US east coast | M7, 2012 |
| Cross-region replication typically under 1 s | Aurora global database | M6, read 2026-12-26 |
| About 2x cost | "Typical" multi-region versus single, AWS guidance | M2, same |
| Sync writes add up to 100 ms; active-active adds 20 to 35% operational cost | Author's own programme; no method given | M11 |

Derived: 99.99% of a year leaves about 52.6 minutes, so one 45-minute manual
recovery uses most of it. [derived]

## Disagreements and open questions
- M2 puts multi-region at about double cost; M11 gives roughly 40% incremental
  infrastructure for a new region and 20 to 35% for active-active operations.
  Different things measured; do not merge them.
- M1 suggests active/active once a full second environment exists; the Form3
  talk (talks file) chose active/standby because of latency between coasts.
- All vendor guidance is from parties who sell regions. No independent study
  of how often a second region pays off was found.

## Further reading
- M2: short, the decision in four questions. Best first read.
- M1: the pattern ladder. About 15 minutes (estimate).
- M4, the latency and RPO section: what consistency across regions costs.
- M8, the across-regions section: senior; stale reads in practice.
