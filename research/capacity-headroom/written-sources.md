# Capacity headroom (step 58): written sources

Question: how much headroom do you keep? In scope: why busy systems wait,
sizing for peak plus failure, how fast capacity can arrive, autoscaling
settings, hidden limits and quotas, finding the real capacity by load test.
Out of scope (already on published pages): estimating load, scaling up or out,
shedding and overload, redundancy and region patterns, the Slack January 2021
and Kinesis incidents.

Researched 2026-12-26. Robots files checked; pages and PDFs fetched with curl
(default client name). Most were read by search hit and nearby passage, not
end to end. Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| H1 | Google, *Site Reliability Engineering*, "Addressing Cascading Failures", https://sre.google/sre-book/addressing-cascading-failures/ | partial read | Capacity planning, cold cache, load testing, slack CPU passages |
| H2 | Same book, "Introduction", https://sre.google/sre-book/introduction/ | partial read | Forecasting, provisioning, efficiency |
| H3 | Same book, "Software Engineering in SRE", https://sre.google/sre-book/software-engineering-in-sre/ | partial read | Capacity planning passages |
| H4 | Same book, appendix on service best practices, https://sre.google/sre-book/service-best-practices/ | partial read | Capacity planning, overload |
| H5 | Google, *SRE Workbook*, "Managing Load", https://sre.google/workbook/managing-load/ | partial read | Autoscaling section |
| H6 | Torres and Colish, *SRE Best Practices for Capacity Management*, ;login: Winter 2020, https://sre.google/static/pdf/login_winter20_10_torres.pdf | partial read | Principles and start of provisioning |
| H7 | Furr (the page served names only Mike Furr), *Static stability using Availability Zones*, Amazon Builders' Library, 2019, https://aws.amazon.com/builders-library/static-stability-using-availability-zones/ | partial read | Control and data plane; over-provisioning passages |
| H8 | AWS Well-Architected, REL11-BP05 static stability, https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_withstand_component_failures_static_stability.html | partial read | Guidance text |
| H9 | AWS Well-Architected, REL01-BP06 quota gap, https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_manage_service_limits_suff_buffer_limits.html | partial read | Guidance text |
| H10 | Kubernetes, *Horizontal Pod Autoscaling*, https://kubernetes.io/docs/concepts/workloads/autoscaling/horizontal-pod-autoscale/ | partial read | Algorithm, readiness, stabilisation |
| H11 | Kubernetes, *Overprovision node capacity*, https://kubernetes.io/docs/tasks/administer-cluster/node-overprovisioning/ | partial read | Placeholder pods |
| H12 | Google Compute Engine, autoscaler overview, https://docs.cloud.google.com/compute/docs/autoscaler | partial read | Initialisation and stabilisation periods |
| H13 | AWS, target tracking policies, https://docs.aws.amazon.com/autoscaling/ec2/userguide/as-scaling-target-tracking.html | partial read | Target value, warm-up, scale in |
| H14 | AWS, warm pools, https://docs.aws.amazon.com/autoscaling/ec2/userguide/ec2-auto-scaling-warm-pools.html | partial read | Introduction and warning |
| H15 | AWS, RDS storage autoscaling, https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_PIOPS.Autoscaling.html | partial read | Trigger conditions and increments |
| H16 | Verma et al., *Large-scale cluster management at Google with Borg*, EuroSys 2015, https://research.google.com/pubs/archive/43438.pdf (Google's copy) | partial read | Abstract, scoring, utilisation, reclamation |
| H17 | Brooker, *Latency Sneaks Up On You*, 2021, https://brooker.co.za/blog/2021/08/05/utilization.html | full text read | Whole post; the graph not seen |
| X1 | Barroso et al., *The Datacenter as a Computer*, https://link.springer.com/book/10.1007/978-3-031-01761-2 | could not access | HTTP 503. A copy on a university course page was downloaded before the hosting rule was applied; it was deleted unread and nothing from it is used |

## Findings

### What it is and why
- Capacity planning must cover organic and launch-driven demand, forecast
  further ahead than the lead time to get capacity, and load test to connect
  raw resources to service capacity (H2). [verified: read in source]
- Target utilisation is the highest use of a resource at which the service
  still works reliably; it is set per resource class (CPU, memory, storage)
  (H6). [verified: read in source]
- Efficiency and reliability pull against each other, and adding capacity can
  take a long time (H6). [verified: read in source]
- Waiting grows without bound as utilisation nears 1. For the simplest queue
  (one server, random arrivals, unbounded queue) the mean number in the system
  is u / (1 - u). The author says real systems differ (H17).
  [verified: read in source]
- High-percentile latency is a poor efficiency measure but an early warning of
  overload (H17). [verified: read in source]

### Options and when each fits
- **Size for failure.** N + 2: peak served with the two largest instances
  out, one planned and one unplanned (H4). [verified: read in source]
- **Static stability.** Have the spare running before the zone fails, because
  launching replacements depends on the control plane and on free machines in
  the other zones (H7, H8). AWS example: three zones, 50 percent over, each at
  66 percent of its load-tested level (H7). It costs more than launching on
  failure, and more zones reduce the extra needed (H8).
  [verified: read in source]
- **Autoscale.** Scale up readily and down slowly; keep far enough from the
  bottleneck to absorb spikes while new instances start; keep spare for both
  overload protection and redundancy (H5). [verified: read in source]
- AWS advises the highest target that still leaves a buffer for unexpected
  increases; instances in warm-up do not permit scale in (H13).
  [verified: read in source]
- Kubernetes: desired replicas = current x (current metric / target), rounded
  up; tolerance 0.1 and scale-down stabilisation 5 minutes by default; pods
  still starting are treated cautiously (H10). [verified: read in source]
- Google Compute Engine: initialisation period 60 seconds by default;
  scale-in waits on a 10 minute stabilisation period by default; predictive
  mode creates machines ahead by the initialisation period (H12).
  [verified: read in source]
- **Keep a warm reserve.** Placeholder pods at negative priority hold space
  and are evicted first when real work needs it (H11). Warm pools help only
  where boot is very slow, and add cost (H14). [verified: read in source]
- **Storage.** RDS autoscaling acts when free space is at or below 10 percent
  for five minutes, if turned on, adds the largest of 10 GiB, 10 percent, or predicted 7
  hour growth, up to a maximum you set, at most four storage changes in 24 hours, none until the last has finished
  storage optimisation
  (H15). Check these again; AWS changes them. [verified: read in source]
- **Share and reclaim.** Borg keeps deliberate headroom for growth, spikes and
  failures, and lends unused reservations to batch work that can be killed;
  separating the two would need 20 to 30 percent more machines in the median
  cell (H16). [verified: read in source]

### Failure modes and defences
- A cache the service cannot live without makes a cold restart a capacity
  problem (H1). [verified: read in source]
- Spare CPU that is only borrowed from neighbours can vanish (H1).
  [verified: read in source]
- Autoscaling counts unhealthy instances in its average and may not act;
  bugs or a stuck dependency can scale a job until quota is gone. Set minimum,
  maximum, enough quota, and a kill switch (H5). [verified: read in source]
- Quotas must leave room for failover, including resources that cannot be
  reached but are still running and count against the limit (H9). [verified: read in source]
- Load test until it breaks, per component, and keep tracking (H1, H4).
  [verified: read in source]

## Numbers
- H1 example: clusters that break at 5,000 QPS with a 19,000 QPS peak need
  about six for N + 2. [verified: read in source]
- H7: 66 percent per zone with three zones, against load-tested level.
- H16: about 20 percent of the workload runs on reclaimed resources in a
  median cell; one Google fleet, 2015 paper.

Derived:
- Surviving one of z equal zones needs z / (z - 1) of the peak requirement:
  2 zones 200 percent, 3 zones 150, 4 zones 133. [derived]
- u / (1 - u): 0.5 gives 1, 0.8 gives 4, 0.9 gives 9, 0.99 gives 99. [derived]
- H1: 19,000 / 5,000 = 3.8, so 4 clusters for load, plus 2. [derived]

## Disagreements and open questions
- H7 and H8 want the spare running in advance; H5 and H13 lean on autoscaling.
  They answer different events: failure and ordinary growth. [derived]
- No source gives a general safe utilisation percentage. Do not state one.
- H16 is batch plus serving at very large scale; small fleets cannot assume
  the same gain.

## Further reading picks
- H17: a few minutes; why the last tens of percent hurt.
- H7: why the spare must already be running.
- H5, autoscaling section: what goes wrong and how to fence it.
- H16, sections on utilisation: for senior readers.

## Sums rerun after review round 1 (2026-12-26, inputs made up)
- 9,000 / 750 = 12; 6 a zone, 18; 500 each.
- Climb 300 x 6 = 1,800. Rule may ask at 500 x 1.1 = 550; spare 750 - 550 =
  200; 1,800 / 200 = 9.
- 6 servers: ask at 3,300 (min 1), arrive min 7; 4,500 passed at min 5.
- 8: ask at 4,400, load on arrival 6,200 > 6,000. 9: ask at 4,950 (min 6.5),
  arrive 12.5 at 6,750 = 9 x 750.
- Minimum 15 less one zone = 10; 10 x 200 = 2,000 >= 1,800.
- 18 x 20 = 360; 24 x 20 = 480; 30 x 20 = 600.
- Aim 450: 9,000 / 450 = 20, 21 across zones; + 7 = 28; x 20 = 560; x 15 = 420.
- Self-check 2: 30 x 15 = 450; 40 x 15 = 600; 40 x 12 = 480.
