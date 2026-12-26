# Hot keys (step 53): written sources

Researched 2026-12-26. Question: what do you do about one very hot key or
tenant? Out of scope: how partitioning works and how to choose a shard key
(published `partitioning` and `shard-a-database`), cache design
(`add-a-cache`), general shedding (`overload`). Those pages already cover
recognising a hot key and why more machines do not help.

Method: pages and PDFs fetched with curl (default client name) after a
robots.txt check by script; raw text read. Figures not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | Yanacek, "Fairness in multi-tenant systems", Amazon Builders' Library, 2020, https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/ | full text read | Whole article; graphs not seen. Byline shows only a first name on the page: author surname is memory |
| S2 | MacCarthaigh, "Workload isolation using shuffle-sharding", same, 2019, https://aws.amazon.com/builders-library/workload-isolation-using-shuffle-sharding/ | full text read | Whole article; diagrams not seen. Page byline shows "Colm" |
| S3 | DynamoDB Developer Guide, write sharding, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html | full text read | Whole page |
| S4 | DynamoDB Developer Guide, burst and adaptive capacity, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/burst-adaptive-capacity.html | full text read | Whole page |
| S5 | Elhemali and others, "Amazon DynamoDB", USENIX ATC 2022, https://www.usenix.org/system/files/atc22-elhemali.pdf | partial read | Section 4, admission control, balancing, splitting |
| S6 | Nishtala and others, "Scaling Memcache at Facebook", NSDI 2013, https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf | partial read | Leases, stale values, replication within pools (start), Gutter |
| S7 | Adya and others, "Slicer", OSDI 2016, https://www.usenix.org/system/files/conference/osdi16/osdi16-adya.pdf | partial read | Key redundancy and hot key aggregation passages |
| S8 | Citus docs, cluster management, https://docs.citusdata.com/en/stable/admin_guide/cluster_management.html | partial read | Tenant isolation |
| S9 | Microsoft, Noisy Neighbor antipattern, https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor | partial read | Context, solutions, considerations |
| S10 | Redis CLI docs, https://redis.io/docs/latest/develop/tools/cli/ | partial read | The `--hotkeys` option line |
| S11 | Wilkie, "How shuffle sharding in Cortex...", Grafana Labs, 2021, https://grafana.com/blog/how-shuffle-sharding-in-cortex-leads-to-better-scalability-and-more-isolation-for-prometheus/ | full text read | Whole post; graphs not seen |
| S12 | Cloud Bigtable schema design, https://docs.cloud.google.com/bigtable/docs/schema-design | partial read | Lines on hotspots, found by search. Little used |

## Findings

### What it is and why
- A hot key or tenant takes a large share of one machine while others idle.
  Splitting by key range does not help when the traffic is for one item (S5);
  one cache key can be 20% of a server's requests (S6). [verified: read in source]
- A noisy neighbour is one tenant degrading others on shared resources. S9.
  [verified: read in source]

### Find it first
- Count per key or tenant; with huge numbers of keys, use heavy-hitter or
  top-talker algorithms or counting Bloom filters to bound memory. S1.
  [verified: read in source]
- Redis can sample for hot keys, only under an LFU eviction policy. S10.
  [verified: read in source]

### The options and when each fits
- Limit it: a per-tenant quota so the excess of one is rejected and others
  keep their service; a 429 rather than a 5xx; let tenants burst into unused
  capacity and pull back when others need it. S1. [verified: read in source]
- Hot reads: copy it. Cache it; replicate the key across several servers
  (S6 does this when rate far exceeds one server; S7 adds replicas for hot
  slices, only where weaker consistency is acceptable). S6, S7.
  [verified: read in source]
- Stampede on one key after invalidation: leases let one client refill and
  make others wait or accept stale data. S6. [verified: read in source]
- Hot writes: split the key into N suffixed keys. Random suffix spreads best
  but reads must query all N; a suffix computed from an id lets one item be
  read directly, listing still needs all N. S3. [verified: read in source]
- Combine writes before storing: tasks aggregate events per key; several tasks
  for a hot key rely on the store's append semantics. S7.
  [verified: read in source]
- Move it: give the big tenant its own shard and node (S8 tooling); provider
  may isolate a hot item to its own partition, up to that partition's maximum
  (S4). [verified: read in source]
- Contain it: shuffle sharding gives each tenant a small random set of
  workers so a bad one touches few others, provided clients can work around a
  failed worker (S2). More workers per tenant balances load better but
  isolates worse (S11). [verified: read in source]
- Separate tiers or single tenancy for those who need stronger isolation. S9.
  [verified: read in source]

### Costs
- Splitting a key makes every whole read a scatter and merge (S3). Quotas
  reject requests the service could have served (S1). Copies can be stale
  (S6, S7). Dedicated shards cost capacity and operations. [derived for the last]

### Failure modes
- Rehashing a dead cache server's keys onto the rest can move a hot key onto
  another server and topple it; Gutter, a small spare pool, takes them
  instead. S6. [verified: read in source]
- A rate-tracking server itself becomes a hot spot for a very busy throttle
  key. S1. [verified: read in source]
- Automatic fixes have limits: splitting does not help a single hot item or a
  sequential key range (S5); DynamoDB's earlier static division of throughput
  left hot partitions worse after splitting (S5). [verified: read in source]
- Burst capacity runs out and throttling follows. S4. [verified: read in source]

## Numbers
- DynamoDB partition limit: 3,000 reads or 1,000 writes (units per second),
  S4, read 2026-12-26. The page text omits the unit words in one sentence.
  Burst retains up to 300 seconds of unused capacity (S4).
- S3 example: suffixes 1 to 200.
- S6: leases cut peak database query rate from 17K/s to 1.3K/s for keys prone
  to stampedes, one week of data, 2013.
- S2: 8 workers in pairs give 28 shuffle shards; Route 53 uses 2,048 virtual
  name servers, 4 per domain, about 730 billion shards.
- S11: 52 nodes, shards of 4: about 270,000 combinations.
- Derived: a key taking 5,000 writes a second against a 1,000 limit needs at
  least 5 suffixes, more for headroom and unevenness. [derived]

## Disagreements and open questions
- S4 presents adaptive capacity as current; S5 says global admission control
  replaced it. The docs describe behaviour, the paper the mechanism; say the
  platform rebalances automatically and do not rest on the name.
- No source gives a general threshold for how hot is too hot.
- How to shrink or change the number of suffixes later: not found.

## Further reading picks
- S1 (20 minutes): quotas and fairness.
- S2 (10 minutes): shuffle sharding.
- S3 (5 minutes): write splitting.
- S5 section 4 (20 minutes): how a real service learned about hot partitions.
