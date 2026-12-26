# Redundancy (step 51): talks and incidents

Researched 2026-12-26. Nothing was watched or listened to. Pages were fetched
with curl (default client name) and the extracted text read; graphs and slides
were not seen. Long transcripts were read by searching and reading the matching
paragraphs, so they are logged as partial.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| T1 | Brooker, "Greenwater, Washington: an Availability Story", QCon Plus November 2020, posted 2021, 19:56 per page, https://www.infoq.com/presentations/availability-defining-designing-people/ | transcript read | Whole transcript (long paragraphs' ends were cut in display) |
| T2 | Bethea, "Slack's Migration to a Cellular Architecture", QCon San Francisco 2024, 45:34 per page, https://www.infoq.com/presentations/slack-cellular-architecture/ | partial read | Transcript paragraphs on drains, state, capacity, rollout; paragraph ends cut |
| T3 | Barto, "How to Test Your Fault Isolation Boundaries in the Cloud", InfoQ, posted 2023, 46:58 per page, https://www.infoq.com/presentations/fault-isolation-cloud/ | partial read | Story, failure domains, tests and takeaways; paragraph ends cut |
| T4 | Cockcroft, "Continuous Resilience", InfoQ, posted 2020, 19:20 per page, https://www.infoq.com/presentations/hazard-analysis-model/ | partial read | Zone scenario passages |
| I1 | Bethea, "Slack's Migration to a Cellular Architecture", 2023, https://slack.engineering/slacks-migration-to-a-cellular-architecture/ | full text read | Whole post |
| I2 | Prince, Cloudflare control plane and analytics outage, November 2023, https://blog.cloudflare.com/post-mortem-on-cloudflare-control-plane-and-analytics-outage/ | full text read | Whole post |
| I3 | GitHub, "October 21 post-incident analysis", 2018, https://github.blog/news-insights/company-news/oct21-post-incident-analysis/ | partial read | Background, timeline to backlog processing; the end not read |
| I4 | Google Cloud, europe-west9 incident, April 2023, https://status.cloud.google.com/incidents/dS9ps52MUnxQfyDGPfkY | partial read | Passages mentioning zones, region, water and fire |
| I5 | AWS, US East event of 29 June 2012, https://aws.amazon.com/message/67457/ | partial read | Power, control plane, ELB and RDS paragraphs (ends of long ones cut) |
| I6 | AWS, EC2 and EBS disruption, April 2011, https://aws.amazon.com/message/65648/ | partial read | Architecture and first day of the event |
| I7 | AWS, S3 disruption of 28 February 2017, https://aws.amazon.com/message/41926/ | full text read | Whole summary |
| I8 | Cloudflare, outage of 18 November 2025, https://blog.cloudflare.com/18-november-2025-outage/ | partial read | Opening and impact |
| I9 | AWS DynamoDB events (2015, message 5467D2; October 2025, message 101925) | partial read | A few passages; not used for a main point |

Not used: InfoQ article on cloud region failure and other search hits not
opened. No SREcon talk on the subject was located by search (the search
returned program pages only).

## What each talk teaches

- T1 [verified: read in transcript]: a second copy helps only against
  uncorrelated threats; a second house on the same road adds nothing when the
  road is the weak part. Correlation sets a practical ceiling on availability. A
  shared part bounds everything built on it, including what customers build.
  Counting postmortems under-weights a rare shared failure with a large blast
  radius. Ask who is affected and who fails together, not only the percentage.
- T2 [verified: read in transcript]: Slack treats each zone as a cell and
  drains it. Stateless services silo easily; strongly consistent stores need a
  primary moved. Removing a zone removes capacity, so they practised drains
  weekly, raising the share gradually.
- T3 [verified: read in transcript], the speaker's account of an unnamed bank:
  one node of a three-node cluster was lost to a zone disruption; staff failed
  over to the secondary system, which sat in the same physical zone and was also
  affected. His demo: losing a zone did little; losing a regional dependency was
  severe. Simulated failures are cleaner than real grey ones.
- T4 [verified: read in transcript]: three-zone design assumes independent
  failure (distance, separate power); an automatic response needs no operator,
  and confused operators can make it worse. Zone failover testing is worth doing.

## Real incidents

1. **Slack, 30 June 2021 (I1).** A faulty network link in one zone caused grey
   failure: components disagreed about which backends were up, so a multi-zone
   design still showed errors to users. Fix: zone-local serving plus a drain
   control at the edge, graceful, gradual to 1%, working without the bad zone.
2. **Cloudflare, November 2023 (I2).** One of three facilities lost power. The
   high-availability cluster mostly worked, but some services in it depended on
   Kafka and ClickHouse that ran only in the failed building; newer products had
   not been onboarded. The other two facilities had been tested offline; full
   loss of the third had never been. Failover to disaster recovery then met a
   thundering herd.
3. **GitHub, October 2018 (I3).** A 43-second network break led automated
   database failover to promote the other coast. Both sides then held writes the
   other lacked; applications could not cope with cross-country latency. 24 h
   11 min degraded. Lesson: cross-region automatic failover needs the whole
   system to work afterwards.
4. **Google europe-west9, April 2023 (I4).** A water leak and fire took down a
   building. The regional Spanner replicas were not spread across the three
   buildings, so quorum was lost and the region's control planes failed.
5. **AWS US East, June 2012 (I5).** A storm; in one datacentre generators failed
   to hold voltage and batteries ran out. Most Multi-AZ databases failed over; a
   small number did not because of a bug. Load balancer control plane backlogged
   while customers launched replacements: recovery that depended on making
   changes was slow. Single-zone databases had to wait for power.
6. **AWS EBS, April 2011 (I6).** A network change went wrong in one zone; many
   volumes sought new replicas at once, used up spare capacity, and long
   timeouts let it spill into the regional control plane.
7. **Not stopped by redundancy.** S3 2017 (I7): a mistyped command removed too
   much capacity; restart was slow; fixes were limits in the tool and smaller
   cells. Cloudflare 2025 (I8): a bad configuration file propagated to all
   machines. Copies that share software and config fail together.

## Numbers

| Number | Source | Context |
|---|---|---|
| Drain within 5 minutes; 99.99% SLA allows under 1 hour a year | I1 | Slack's goal in 2023 |
| 43 seconds of lost connectivity; 24 h 11 min degradation | I3 | GitHub 2018 |
| About 7% of region's EC2 instances in the affected zone | I5 | June 2012 |
| About 13% of volumes in the zone stuck at one point | I6 | April 2011 |
| Failover in under a minute for Multi-AZ database | I5 | Stated design, 2012 |
| Traffic weights per zone about 33% | T2 | Three-zone example |

## Watch or read next (none watched)

Beginner friendly:
- T1, 19:56: correlation, explained with a small town. Start here.
- I1, short read: why multi-zone did not hide one bad zone.

Senior:
- T2, 45:34: what moving to drainable zones took.
- I2: hidden dependencies and an untested whole-building loss.
- T3, 46:58: how to test that the redundancy works.

## Open items for the fact checker
- T1 to T4: check wording against the transcript; paragraph ends were cut when
  displayed. Cockcroft's and Barto's event and year: only the InfoQ "Recorded
  at" date was read.
- I3 end and I6 later days not read.
- I5: RDS and generator details from paragraphs whose tails were cut.
