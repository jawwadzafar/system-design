# Degrade gracefully (step 52): written sources

Researched 2026-12-26. Question: what still works when a dependency is down?
Out of scope: timeouts, retries, circuit breaker mechanics
(`timeouts-and-retries`), shedding and overload (`overload`), cache strategy
(`add-a-cache`).

Method: pages fetched with curl (default client name), robots.txt checked by
script before each host's page, tags stripped, raw text read. Diagrams and
graphs are images and were not seen. No host used here refused.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| S1 | Gabrielson, "Avoiding fallback in distributed systems", Amazon Builders' Library, 2019, https://aws.amazon.com/builders-library/avoiding-fallback-in-distributed-systems/ | full text read | Whole article |
| S2 | Furr, "Static stability using Availability Zones", same, 2019, https://aws.amazon.com/builders-library/static-stability-using-availability-zones/ | full text read | Whole article; diagrams not seen |
| S3 | AWS Well-Architected, REL05-BP01 graceful degradation, https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/rel_mitigate_interaction_failure_graceful_degradation.html | full text read | Whole page. It carries a notice that this whitepaper copy is historical and the Framework is current |
| S4 | AWS Well-Architected, "Availability", https://docs.aws.amazon.com/wellarchitected/latest/reliability-pillar/availability.html | partial read | Passages on hard, soft and redundant dependencies, found by search in the text |
| S5 | Google SRE book, "Addressing Cascading Failures", https://sre.google/sre-book/addressing-cascading-failures/ | partial read | Queue management, load shedding and graceful degradation |
| S6 | Treynor Sloss, "A Collection of Best Practices for Production Services", SRE book appendix, https://sre.google/sre-book/service-best-practices/ | partial read | Fail sanely, progressive rollouts, SLOs, error budgets |
| S7 | Netflix Hystrix wiki, "How To Use", https://raw.githubusercontent.com/wiki/Netflix/Hystrix/How-To-Use.md | partial read | Fallback section and fail-fast, fail-silent passages. The library is no longer developed: unverified, memory |
| S8 | Microsoft, Bulkhead pattern, https://learn.microsoft.com/en-us/azure/architecture/patterns/bulkhead | partial read | Context, solution, considerations |

## Findings

### What it is and why
- Graceful degradation turns a hard dependency (its failure fails you) into a
  soft one (you lose a part, keep the core), by serving stale data, other data
  or no data. S3, S4. [verified: read in source]
- Which part is core is a business decision, and for some flows the right
  answer is to refuse (consistency over availability, as in payments). S3.
  [verified: read in source]
- Availability of hard dependencies multiplies with your own. S4.
  [verified: read in source]
- S5 uses the same phrase for something else: doing cheaper work under
  overload. The page should say which it means. [derived]

### The options and when each fits
- Omit the feature: show the page without recommendations. S3.
  [verified: read in source]
- Serve the last known or default value: defaults baked into images for a
  parameter store (S3); keep previous configuration when new input is bad (S6).
  Defaults go stale and need testing (S3). [verified: read in source]
- Accept the write and do it later through a queue while the primary database
  is down; read from replicas. S3. [verified: read in source]
- Static stability: have everything needed already in place, so nothing new
  has to be fetched or created during the failure. A data plane keeps working
  from state it holds while the control plane is down, without updates. Zonal
  example: three zones provisioned 50 percent over need. S2.
  [verified: read in source]
- Fail fast and let the caller handle it: the preferred choice in S1; S7 says
  writes and batch work should usually propagate the error.
  [verified: read in source]
- Fail closed against fail open: see the incident notes. [derived]
- Isolate resources per dependency (bulkheads), so a hanging one cannot use up
  every connection or thread. S8. [verified: read in source]

### Costs
- Spare capacity paid for all year (S2); extra operational modes (S1); stale
  answers (S3). [verified: read in source]

### Failure modes
- Fallback code runs rarely, is hard to test, and may hold a latent bug. S1,
  S5. [verified: read in source]
- A fallback can move load onto something that cannot take it. Amazon retail,
  about 2001: caches failed together, web servers queried the database
  directly, the database locked up, and the whole site and fulfilment stopped.
  S1. [verified: read in source]
- Retries can become a hidden fallback mode. S1. [verified: read in source]
- Throwing away local state because a refresh failed. S3.
  [verified: read in source]

### Defences
- Keep the degraded path much simpler than the main one and test it (S3); run
  both paths all the time, which turns fallback into failover (S1); exercise
  it on a few servers (S5); alert when servers are degraded and keep a way to
  switch it off (S5). [verified: read in source]
- Push data ahead of need (credentials that stay valid for hours). S1.
  [verified: read in source]

## Numbers
- AWS example: two hard dependencies at 99.99% each with a 99.99% service give
  about 99.97%. S4, read 2026-12-26; assumes independent failures.
- Derived: three hard dependencies at 99.9% inside a perfect service give
  0.999 cubed, about 99.7%, roughly 26 hours a year. [derived]
- S2: three zones, 50 percent over-provisioned, each at 66 percent of tested
  load.

## Disagreements and open questions
- S1 says Amazon almost never uses fallback; S3 (also AWS) recommends graceful
  degradation and also says to generally avoid fallback; S7 advises a fallback
  for most read commands. The reconciliation: leaving a part out, or using
  data already held, is different from switching to a second untested way of
  fetching the same thing. [derived] S3 itself lists a queue and replicas as
  degradation, which are second paths and need the same testing.
- Not verified: Nygard, *Release It!* (model memory only; supports nothing).

## Further reading picks
- S1, about 15 minutes: the best case against fallbacks.
- S2, about 20 minutes: static stability with concrete numbers.
- S3, 5 minutes: a checklist.
- S5, graceful degradation section, 5 minutes: cautions on degraded modes.
