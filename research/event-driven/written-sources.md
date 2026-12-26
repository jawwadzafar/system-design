# Event-driven (step 61): written sources

Question: should the system be built around events? In scope: what
"event-driven" means, notification, state transfer and event sourcing, when it
pays, costs (flow visibility, consistency, schemas), publishing reliably. Out of
scope: queue against log, delivery guarantees and idempotency, ordering, sync
against async, sagas (all have their own pages).

Researched 2026-12-26. Robots files checked; fetched with curl (default client
name). `partial read` means passages found by search in the text, unless noted.
Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| E1 | Martin Fowler, *What do you mean by "Event-Driven"?*, 2017, https://martinfowler.com/articles/201701-event-driven.html | partial read | Read from the start through the event sourcing section |
| E2 | Microsoft, *Event-driven architecture style*, https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/event-driven | partial read | Topologies, payloads, when to use, challenges |
| E3 | Microsoft, *Event Sourcing pattern*, https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing | partial read | Trade-offs, versioning, snapshots, idempotency, when unsuitable |
| E4 | Martin Fowler, *Event Sourcing*, https://martinfowler.com/eaaDev/EventSourcing.html | partial read | Replay and external systems |
| E5 | Chris Richardson, *Transactional outbox*, https://microservices.io/patterns/data/transactional-outbox.html | partial read | Problem and forces |
| E6 | Overeem et al., *An Empirical Characterization of Event Sourced Systems and Their Schema Evolution*, arXiv 2104.01146, https://arxiv.org/pdf/2104.01146 | partial read | Abstract and introduction passages |
| E7 | AWS Lambda docs, *Event-driven architectures*, https://docs.aws.amazon.com/lambda/latest/dg/concepts-event-driven-architectures.html | partial read | Trade-offs |
| E8 | AWS Lambda docs, *Recursive loop detection*, https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html | partial read | Loop description and limit |
| E9 | Pat Helland, *Data on the Outside versus Data on the Inside*, CIDR 2005, https://www.cidrdb.org/cidr2005/papers/P12.pdf | partial read | Scattered lines on outside data and immutability; lead only |
| X1 | Helland, ACM Queue copy, https://queue.acm.org/detail.cfm?id=3025012 | could not access | HTTP 403; E9 is the conference's own copy of the earlier paper |

## Findings

### What it means
- "Event" covers different patterns (E1). Event notification: announce a
  change, expect no answer. Event-carried state transfer: the event carries
  enough data that consumers keep their own copy. Event sourcing: the recorded
  events are the source of truth and state is derived. Event sourcing need not
  be asynchronous (E1). [verified: read in source]
- An event used to tell a specific recipient to act is really a command (E1).
  [verified]

### When it fits and when not
- Unsuitable where simple request and response meets the need, where business
  transactions need strong consistency across services, or where the team lacks
  experience running asynchronous systems (E2). [verified]
- Payload choice: full data in the event costs size and risks inconsistency
  between copies; keys only keeps one system of record but needs a fetch (E2;
  E1 gives the same trade-off). [verified]
- Broker topology is decoupled but no component knows the state of a multi-step
  transaction; a mediator adds control and error handling, plus coupling and a
  possible bottleneck (E2). [verified]

### Costs and failure modes
- Flow across notifications is not written down anywhere and may only be visible
  by watching the running system (E1). [verified]
- Variable latency, eventual consistency, harder debugging (E7). [verified]
- Event sourcing changes storage, concurrency, schema change and queries, and is
  costly to adopt or leave; adopt it for parts that need it (E3). [verified]
- Events are not edited; bad events need compensating events or upcasters;
  replay needs snapshots when streams grow; consumers must be idempotent (E3).
  [verified]
- Replaying events must not resend updates to external systems (E4). [verified]
- Writing to the database and publishing to a broker cannot be made atomic
  without a distributed transaction; the outbox addresses it (E5). [verified]
  Keep short; delivery-guarantees covers it.
- A function writing to the queue that triggers it can loop and run up charges
  (E8). [verified]

### Practitioner evidence
- Interviews with 25 engineers found five challenges: evolving the event system,
  learning curve, lack of technology, rebuilding projections, data privacy (E6).
  [verified]

## Numbers

- AWS Lambda stops a detected loop after approximately 16 invocations in one
  chain (E8, page read 2026-12-26; supported services only).
- E6: 25 engineers, at least 35 event-sourced systems; interview study.

## Disagreements and open questions

- "Decoupled": E2 calls the broker topology highly decoupled; Rücker (talk
  notes) argues event chains do not by themselves reduce coupling.
- No measured comparison of delivery speed or reliability between styles found.

## Further reading picks

- E1 (10 minutes): start here, it fixes the vocabulary.
- E2 (20 minutes): when to use and challenges.
- E3 (25 minutes): before choosing event sourcing.
- E6 (long paper): what goes wrong after years.
