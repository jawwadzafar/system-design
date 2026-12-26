# Redundancy (step 51): written sources

Question: how many copies, and where? In scope: single points of failure, N+1,
zones and regions, correlated failure, static stability, availability
arithmetic. Out of scope: replication mechanics (step block), SLO setting,
degraded modes.

Researched 2026-12-26. Pages and PDFs fetched with curl (default client name)
and the extracted text read. Figures and diagrams were not seen. Equations set
as images may be missing from the extracted text.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Furr (AWS), *Static stability using Availability Zones*, Builders' Library, 2019, https://builder.aws.com/content/3K9SiqiJ369TGkkGzqPM95BuYWI/static-stability-using-availability-zones | full text read | Whole article |
| W2 | AWS whitepaper, *AWS Fault Isolation Boundaries*, "Static stability", https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/static-stability.html | partial read | The static stability section, not the whole paper |
| W3 | AWS whitepaper, *Availability and Beyond*, "Availability with redundancy", https://docs.aws.amazon.com/whitepapers/latest/availability-and-beyond-improving-resilience/availability-with-redundancy.html | partial read | That section |
| W4 | AWS Well-Architected, Reliability Pillar, "Availability", https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html | partial read | That section; page marked for historical reference |
| W5 | MacCarthaigh (AWS), *Workload isolation using shuffle-sharding*, 2019, https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding | partial read | Most of the article; the end was not read. The page names the author only as "Colm"; surname from memory |
| W6 | Ford et al., *Availability in Globally Distributed Storage Systems*, OSDI 2010, authors' employer copy https://research.google.com/pubs/archive/36737.pdf | partial read | Introduction, failure and burst sections, placement, model results and tables |
| W7 | Nath, Yu, Gibbons, Seshan, *Subtleties in Tolerating Correlated Failures in Wide-area Storage Systems*, NSDI 2006, https://www.usenix.org/legacy/events/nsdi06/tech/full_papers/nath/nath.pdf | partial read | Abstract, introduction, diminishing-returns passages |
| W8 | Huang et al., *Gray Failure: The Achilles' Heel of Cloud-Scale Systems*, HotOS 2017, https://www.microsoft.com/en-us/research/wp-content/uploads/2017/06/paper-1.pdf | partial read | Sections 1 to 3 |
| W9 | Google SRE book, "Embracing Risk", https://sre.google/sre-book/embracing-risk/ | partial read | Cost of reliability and risk tolerance passages |
| W10 | Google SRE book, "Availability Table", https://sre.google/sre-book/availability-table/ | full text read | The table |
| W11 | Google SRE book, "Managing Critical State", https://sre.google/sre-book/managing-critical-state/ | partial read | Replica count and placement passages |
| W12 | Google SRE book, "Addressing Cascading Failures", https://sre.google/sre-book/addressing-cascading-failures/ | partial read | Capacity planning passage (N + 2) |
| W13 | Google Cloud, infrastructure reliability guide, "Design reliable infrastructure", reviewed 2026-09-23, https://docs.cloud.google.com/architecture/infra-reliability-guide/design | partial read | Single-zone and multi-zone sections |
| W14 | Same guide, "Building blocks", https://docs.cloud.google.com/architecture/infra-reliability-guide/building-blocks | partial read | Failure domains and target levels |
| W15 | Microsoft, "What are Azure availability zones?", https://learn.microsoft.com/en-us/azure/reliability/availability-zones-overview | partial read | Zone, zonal and zone-redundant passages |
| W16 | Microsoft, Well-Architected, reliability targets, https://learn.microsoft.com/en-us/azure/well-architected/reliability/metrics | partial read | Composite SLO passages |
| W17 | Treynor et al., "The Calculus of Service Availability", ACM Queue 2017, https://queue.acm.org/detail.cfm?id=3096459 | could not access | HTTP 403. A guessed address on sre.google returned 404. Not used |

## Findings

### What it is and why
- A single point of failure is a component whose failure takes the stack down;
  remove it by deploying redundant resources in separate places (W13).
  [verified: read in source]
- A failure domain is a resource or group that can fail independently of others;
  a VM is a small one, a zone or region a large one (W14). [verified: read in source]
- Zones have separate power, cooling and networking; they do not protect
  against a whole-region outage (W15). [verified: read in source]

### The arithmetic
- Hard dependencies multiply: a service and two hard dependencies at 99.99%
  each give about 99.97% (W4). [verified: read in source]
- Independent redundant parts: unavailability multiplies, so two at 99.9%
  give 99.9999% in theory (W4, W3). [verified: read in source]
- With s spares the workload fails only if s+1 parts fail; cost rises at least
  linearly with spares, plus complexity to detect failure, steer traffic and
  manage capacity (W3). [verified: read in source]
- The unit of failure decides the spares: if a zone can fail, a spare machine
  in the same zone is not enough (W3). [verified: read in source]

### Options and when each fits
- Single zone: tolerates instance failure only; a zone outage means waiting.
  Fits workloads that tolerate downtime (W13). [verified: read in source]
- Multi-zone: survives a zone, not a region. Multi-region: for business-critical
  workloads; more resources, cross-location traffic, data and complexity (W13).
  [verified: read in source]
- Zonal resources give no zone resilience by themselves; zone-redundant ones are
  spread by the provider (W15). [verified: read in source]
- Active-active stateless fleet across three zones, or active-standby database
  with the standby in another zone (W1). [verified: read in source]
- Majority quorum: 2f+1 replicas tolerate f failures. Three tolerate one, so a
  planned outage plus one failure stops it; the chapter advises five (W11).
  [verified: read in source]
- Adding a replica to a majority system can lower availability: six need four,
  so only a third may be down, against two of five (W11). [verified: read in source]
- Capacity planning written as N + 2: example of clusters each breaking at
  5,000 QPS, peak 19,000 QPS, about six clusters (W12). [verified: read in source]

### Static stability
- Provision the capacity needed after a zone loss in advance; scaling up on
  failure depends on the control plane and start-up dependencies just when they
  may be impaired (W1). [verified: read in source]
- With three zones that means 50% over-provisioning, each zone at about two
  thirds of load-tested level (W1). [verified: read in source]
- The data plane keeps its existing state and works without the control plane;
  it does not see updates meanwhile (W1, W2). [verified: read in source]
- A recovery path that changes nothing dynamically is more reliable (W2).
  [verified: read in source]

### Failure modes
- Correlated failure dominates. In a year of Google storage cells, about 37% of
  failures were in bursts of two or more nodes; large bursts tracked racks (W6).
  [verified: read in source]
- W6 found models must include correlation; rack-aware placement typically
  tripled stripe MTTF for small and medium bursts with large encodings.
  [verified: read in source]
- Under real traces, extra replicas or fragments gave strongly diminishing
  returns, and the better design under independence could be the worse one
  under correlation (W7). [verified: read in source]
- Gray failure: the failure detector sees health while users see failure, so
  redundancy does not engage (W8). [verified: read in source]
- More redundancy can hurt: with high fan-out, more core switches raise the
  chance a request meets a grey one (W8). [verified: read in source]
- Recovery can spread failure: a storage server with a capacity fault kept
  receiving writes, and removing it loaded the rest (W8). [verified: read in source]
- Cross-zone chaining: if a zone is impaired and calls cross zones freely, the
  chance a request avoids it is (2/3)^N for N regional services; zone-local
  calls keep it at 2/3 (W1). [verified: read in source]

### Defences
- Spread replicas across failure domains; across cells or datacentres (W6).
- Keep calls within a zone; deploy zone by zone on different days (W1).
- Shuffle sharding: 8 workers, shards of 2 give 28 shards, so one bad customer
  fully affects 1/28 rather than 1/4; needs clients that retry around a shared
  worker (W5). [verified: read in source]

### Cost
- Each added increment of reliability may cost 100x the previous one; users may
  not notice above what their own network delivers (W9). [verified: read in source]
- Cost of redundant resources and the engineering time not spent on features
  (W9). [verified: read in source]

## Numbers

| Number | Source and date | Conditions |
|---|---|---|
| Design targets: single zone 99.9%, multi-zone 99.99%, multi-region 99.999% | W13, W14, reviewed 2026-09-23 | Google Cloud targets, footnoted, not SLAs |
| Example aggregate: single zone 99.78% (about 1 h 35 min a month); two zones 99.91% (about 39 min) | W13 | Product of the SLAs of the tiers listed there; application faults excluded |
| Three replicas MTTF in days: 6.82E6 with correlated failures against 1.35E9 without; R=2: 1.47E5 against 4.99E5 | W6, 2010 | Model for Google storage cells; table layout came out of pdftotext, check |
| Two sites of two copies with 1-day recovery: 1.08E10 days, against 1.40E8 for four copies in one cell | W6 | Same model |
| 37% of node failures in bursts of at least two | W6 | 120 s window, Google cells |
| Node MTTF 4.3 months, disk 10 to 50 years, rack 10.2 years | W6 | Transient failures included for nodes |

Derived [derived]:
- Over a 30-day month (43,200 min): 99.9% allows 43.2 min, 99.99% 4.3 min.
- Capacity to survive one zone loss: two zones with 100% of peak each is 200% of need;
  three zones with 50% each is 150%. In general z zones tolerating one loss
  need z/(z-1) of peak: 2, 1.5, 1.33 for z = 2, 3, 4.
- The 99.9999% from two 99.9% copies holds only if failures are independent and
  failover is instant and perfect. If a shared part is 99.95%, the whole cannot
  exceed 99.95%.

## Disagreements and open questions
- W3 and W4 compute with independence; W6 and W7 show it fails in practice. The
  page should present the multiplication as an upper bound.
- W11 says five replicas; W1 uses primary plus standby for a database. Different
  problems (consensus quorum against failover), not a contradiction.
- W7 says diminishing returns come from the mix of burst sizes, not from
  correlation alone. Do not overstate.
- Not verified: any figure for how often whole zones or regions fail. No
  published rate was found. Cross-zone transfer prices were not researched.
- W17 (the dependency "extra nine" rule of thumb) is not used.

## Further reading picks
- W1, about 15 minutes: the clearest account of spare capacity across zones.
- W8, 6 pages: why redundancy does not help when the detector is blind.
- W6, 14 pages (senior): measured correlated failure.
- W3, short: the spares formula and where to stop.
