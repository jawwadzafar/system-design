# Multi-tenancy (step 60): written sources

Question: how do you keep tenants apart? In scope: how much to share (silo,
pool, mixed), keeping data apart, noisy neighbours, containing and recovering
one tenant. Out of scope: rate limiting mechanics (rate-limiting), shard keys
and hot keys (shard-a-database, hot-keys), shared databases between services.

Researched 2026-12-26. Robots files checked; fetched with curl (default client
name). `partial read` means passages found by search in the page text, unless
noted. Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| M1 | AWS, *SaaS Lens*, "Silo, Pool, and Bridge Models", https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/silo-pool-and-bridge-models.html | full text read | The short page |
| M2 | Microsoft, *Tenancy models for a multitenant solution*, https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/considerations/tenancy-models | partial read | Tenants and deployments, isolation spectrum, single-tenant benefits and risks |
| M3 | Microsoft, *Noisy Neighbor antipattern*, https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor | partial read | Problem, fixes, detection |
| M4 | PostgreSQL docs, *Row Security Policies* (current), https://www.postgresql.org/docs/current/ddl-rowsecurity.html | partial read | Default deny, bypass, integrity checks, backups, race |
| M5 | David Yanacek, *Fairness in multi-tenant systems*, Amazon Builders' Library, https://builder.aws.com/content/3Eupj3d2bo4fEvlzYbICMZNhQ3B/fairness-in-multi-tenant-systems (author shown as "David"; surname from memory) | partial read | Introduction, fairness, quotas |
| M6 | Colm MacCárthaigh, *Workload isolation using shuffle-sharding*, Builders' Library, https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding (author from memory) | partial read | Sharding, shuffle sharding, Route 53 |
| M7 | Citus 13.0.1 docs, *Multi-tenant Applications*, https://docs.citusdata.com/en/stable/use_cases/multi_tenant.html | partial read | Introduction |
| X1 | Salesforce, platform multitenant architecture, https://architect.salesforce.com/fundamentals/platform-multitenant-architecture | could not access | Not fetched: a crude robots filter flagged its content-signal line (ai-train=no, ai-input=yes) and it was not retried |

## Findings

### What it is
- Tenants sharing resources gives lower cost and simpler operation; one
  application change reaches all of them (M5, M7, M3). [verified: read in source]
- Isolation is a spectrum, chosen per tier: the web tier and queues can be
  shared while data stores are separate (M2). [verified: read in source]

### Options and when each fits
- Silo: dedicated resources per tenant, though identity, onboarding and
  operations stay shared. Pool: shared. Bridge: a mix, for example chosen per
  service by regulation and noisy-neighbour behaviour (M1). [verified]
- In a shared deployment, separation usually rests on application code and a
  tenant identifier in the database; dedicated deployments ("stamps") separate
  by infrastructure (M2). [verified]
- Dedicated per tenant: less risk of leakage and of neighbours affecting each
  other; costly, and updates across many copies take time (M2). Few customers
  or strict requirements favour it; very many favour sharing (M2). [verified]

### Keeping data apart
- PostgreSQL row security: once enabled, no matching policy means no rows.
  Table owners normally bypass it (unless FORCE is set); superusers and
  BYPASSRLS roles always do (M4). [verified]
- Unique and foreign key checks bypass row security, so they can leak that a
  value exists (M4). [verified] So tenant-scoped uniqueness should include the
  tenant identifier. [derived]
- Backups can silently omit rows if row security applies; a setting makes this
  an error instead (M4, setting behaviour partly read). [verified]

### Noisy neighbours
- One heavy tenant, or many with the same peak, can exhaust shared capacity
  (M3). Detect with usage tracked per tenant (M3). [verified]
- Fixes: quotas and throttling, reserved capacity, rebalancing tenants across
  stamps, limits on expensive operations (M3). [verified]
- Load shedding alone does not isolate tenants; per-tenant quotas make the
  unplanned excess of one tenant be rejected. The quota can reject requests
  even when the service had spare capacity (M5). [verified]
- Shuffle sharding: give each customer a small, mostly distinct subset of
  workers, so one bad tenant takes down its subset only; others survive if
  their clients retry around the shared worker (M6). [verified]

## Numbers

- 8 workers: 4 fixed shards of 2 means a bad tenant affects a quarter. Pairs
  chosen freely give 28 combinations (M6). Illustration, not a measurement.
- Route 53: 2048 virtual name servers, 4 per customer domain (M6, article
  undated in what was read).
- Derived: C(8,2) = 28, so the chance that another random tenant has the exact
  same pair is 1 in 28. [derived]

## Disagreements and open questions

- "Silo" is a matter of degree: M1 keeps shared control functions, M2 treats
  isolation as a continuum. No real conflict.
- Not found: a measured cost comparison of pooled against siloed.

## Further reading picks

- M2 (about 15 minutes): the clearest survey of the choice.
- M6 (about 10 minutes): one idea, well explained.
- M5 (long): quotas and fairness in practice.
- M4 (20 minutes): read before relying on row security.
