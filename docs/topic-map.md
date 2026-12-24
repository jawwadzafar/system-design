# Topic map and roadmap

The decisions Loadbearing will cover, grouped by area, and the order they are
written in. This is a plan, not a promise: titles change as research shows
where the real decision lies.

## How to read the map

- Each row is one **decision page**, titled as the question it answers.
- **Wave** is the writing order. Wave 1 is the first release.
- **Status**: `planned`, `researching`, `drafting`, `in review`,
  `published`.
- Slugs are the file names under `content/decisions/`.

## Areas

### 1. Method: how to decide at all

| Decision | Slug | Wave |
|---|---|---|
| What do you need to know before you design anything? | `requirements-first` | 1 |
| How big is it? Estimating load on the back of an envelope | `estimate-load` | 1 |
| Which decisions are hard to reverse? | `reversible-or-not` | 2 |
| What should you promise? Choosing targets for speed and uptime | `choose-slos` | 2 |

### 2. Storing data

| Decision | Slug | Wave |
|---|---|---|
| Relational, document or key-value: which database? | `which-database` | 1 |
| One database or one per service? | `shared-or-separate-database` | 2 |
| Should you copy data to make reads fast? (normalise or denormalise) | `denormalise` | 2 |
| Where do large files go? | `blob-storage` | 3 |
| How do you change a schema without downtime? | `schema-changes` | 3 |
| What makes a good identifier? | `choose-ids` | 3 |

### 3. Scaling reads and writes

| Decision | Slug | Wave |
|---|---|---|
| **Should you add a cache?** (the exemplar, in review) | `add-a-cache` | 1 |
| Should you add read replicas? | `read-replicas` | 1 |
| When do you split a database into shards, and by what key? | `shard-a-database` | 2 |
| Bigger machine or more machines? | `scale-up-or-out` | 2 |
| What belongs at the edge? Using a CDN | `use-a-cdn` | 3 |
| What do you do about one very hot key or tenant? | `hot-keys` | 3 |

### 4. Consistency and correctness

| Decision | Slug | Wave |
|---|---|---|
| How fresh do reads need to be? | `how-consistent` | 1 |
| How do you make a retry safe? (idempotency) | `idempotency` | 1 |
| How do you change two systems at once? | `cross-service-transactions` | 2 |
| Do you need a lock, and can you trust it? | `distributed-locks` | 3 |
| Does order matter, and how do you keep it? | `ordering` | 3 |
| When do you need consensus, and what do you use for it? | `consensus` | 3 |

### 5. How parts talk

| Decision | Slug | Wave |
|---|---|---|
| Call it now or queue it for later? | `sync-or-async` | 1 |
| A queue or a log? | `queue-or-log` | 2 |
| What does "delivered" mean? Choosing delivery guarantees | `delivery-guarantees` | 2 |
| REST, gRPC or GraphQL? | `api-style` | 3 |
| How does the server tell the client something changed? | `push-or-poll` | 3 |
| Do you need an API gateway? | `api-gateway` | 3 |

### 6. Surviving failure

| Decision | Slug | Wave |
|---|---|---|
| How should a call fail? Timeouts, retries and backoff | `timeouts-and-retries` | 1 |
| What do you do when you are overloaded? | `overload` | 2 |
| How do you limit what one caller can do? | `rate-limiting` | 2 |
| How many copies, and where? | `redundancy` | 2 |
| When is a second region worth it? | `multi-region` | 3 |
| What can you lose, and for how long? Backups and recovery targets | `backup-and-recovery` | 3 |
| What still works when a dependency is down? | `degrade-gracefully` | 3 |

### 7. The shape of the system

| Decision | Slug | Wave |
|---|---|---|
| One service or many? | `monolith-or-services` | 1 |
| Where do you draw a service boundary? | `service-boundaries` | 2 |
| Where does state live? | `where-state-lives` | 2 |
| Process it as it arrives or in batches? | `batch-or-stream` | 3 |
| How do you keep tenants apart? | `multi-tenancy` | 3 |
| Should the system be built around events? | `event-driven` | 3 |

### 8. Running it

| Decision | Slug | Wave |
|---|---|---|
| What do you measure to know it works? | `what-to-measure` | 2 |
| How do you ship a change without betting the system? | `safe-deploys` | 2 |
| How much headroom do you keep? | `capacity-headroom` | 3 |
| What is it costing, and what would cut it? | `cost` | 3 |

### 9. Recurring designs

| Decision | Slug | Wave |
|---|---|---|
| Build the feed when you write or when you read? | `fan-out` | 3 |
| How do you add search? | `add-search` | 3 |
| How do you count things at scale? | `counting` | 3 |

That is 48 decision pages: 9 in wave 1, 18 in wave 2, 21 in wave 3.

## Drills

A drill asks the reader to design something, then shows a worked answer that
links back to the decision pages it used. A drill is written only after the
decisions it depends on are published.

| Drill | Leans on | Wave |
|---|---|---|
| A URL shortener | which-database, add-a-cache, estimate-load | 1 |
| A rate limiter | rate-limiting, where-state-lives | 2 |
| A notification service | sync-or-async, delivery-guarantees, idempotency | 2 |
| A news feed | fan-out, add-a-cache, shard-a-database | 3 |
| A chat service | push-or-poll, ordering | 3 |
| A payment ledger | idempotency, cross-service-transactions, how-consistent | 3 |
| A file upload and sharing service | blob-storage, use-a-cdn | 3 |
| A metrics pipeline | batch-or-stream, queue-or-log, counting | 3 |

The URL shortener is the first drill on purpose: Zero to Prod builds one
(`snip`), so a reader can compare a design answer with running code.

## Reference pages

| Page | Purpose |
|---|---|
| Numbers worth knowing | Orders of magnitude for memory, network, disk. Every number sourced and dated |
| Glossary | One-line definitions, each linking to the decision page that uses the term |
| Sources | The public version of the source library |

## Roadmap

| Phase | What | Exit |
|---|---|---|
| **1. Foundation** (now) | Docs, standards, agents and skills, leak protection, one exemplar page | Owner review |
| **2. Site and first cluster** | Build the mobile-first site. Write the remaining wave 1 pages and the first drill | Owner approves the first release |
| **3. First release** | Release checklist, full-history scan, make public, deploy | Published |
| **4. Steady growth** | Wave 2, then wave 3, a few pages at a time. Each goes through the full workflow | Ongoing |
| **5. Upkeep** | Re-check published pages on a schedule: links, numbers, new incidents | Ongoing |

The owner approved Phase 1 and all three waves on 2026-12-24. Writing proceeds
in wave order; release stays the owner's step. Progress is in [status.md](status.md).

## Why wave 1 is these nine

They are the decisions a reader meets first in real work and in the common
design exercises, and they depend on each other least. Together they also
cover every area that later pages lean on: sizing, storage, caching,
replication, consistency, retries, queues, and system shape.

## Rules for changing the map

- Add a page when a real decision has no home. Not for a technology or a term.
- Split a page when its short answer needs two verdicts.
- Merge two pages when one cannot be answered without the other.
- Record any change to waves in [status.md](status.md).
