# The path

Loadbearing is one ordered path through system design, from what a design is
to full case studies. It is read from the top. Each page assumes the pages
before it and nothing else.

The order and the titles live in `content/topic-map.json`, which the site, the
checks and this page all read. The tables below are written from it by
`python3 scripts/progress.py`; change the JSON, not the tables.

## Why this order

1. **Foundations.** What system design is, and how to capture a design:
   requirements, targets, estimates, which choices are hard to undo, a method,
   and how to write a design down and draw it. Nothing here needs a
   technology.
2. **Building blocks.** The parts every system is made from, explained from
   first principles: what one request does, what one machine can do, what a
   network does to you, how a database stores and finds data, and how copies,
   partitions, caches, load balancers, queues, clocks and agreement work.
3. **Trade-offs and decisions.** The choices you make with those parts. Each
   page settles one question. Caching, replicas and the like are here, after
   the blocks they rest on.
4. **Strategies.** How a system stays up under failure and load, how it is
   run, and the designs that recur.
5. **Case studies and drills.** Design a whole system, then compare with a
   worked answer that uses everything before it.

Pages are written strictly in this order, starting from page one. Pages that
were written before the path existed keep their text and sit at their new
positions; three of them ended up early in the path, six later.

## The path

<!-- progress:start -->
72 of 72 pages published.

### Foundations: how to approach a design

What system design is, and how to capture one: requirements, targets, estimates, a method, and how to write it down and draw it.

| # | Page | Format |
|---|---|---|
| 1 | What is system design, and what is a design for? `what-is-system-design` (published) | foundation |
| 2 | What must you know before you design? `requirements-first` (published) | decision |
| 3 | What should you promise? Targets for speed and uptime `choose-slos` (published) | decision |
| 4 | How big is it? Estimating load `estimate-load` (published) | decision |
| 5 | Which decisions are hard to reverse? `reversible-or-not` (published) | decision |
| 6 | How do you get from a blank page to a design? `design-method` (published) | foundation |
| 7 | How do you write a design down? `write-it-down` (published) | foundation |
| 8 | How do you draw a system? `draw-a-system` (published) | foundation |

### Building blocks, from first principles

The parts every system is made from, and why each behaves as it does.

| # | Page | Format |
|---|---|---|
| 9 | What happens to one request? `one-request` (published) | building-block |
| 10 | What can one machine do? `one-machine` (published) | building-block |
| 11 | What can go wrong between two machines? `unreliable-networks` (published) | building-block |
| 12 | How does a database store and find data? `how-databases-work` (published) | building-block |
| 13 | What does a transaction promise? `transactions` (published) | building-block |
| 14 | How do copies of data stay in step? `replication` (published) | building-block |
| 15 | How is data split across machines? `partitioning` (published) | building-block |
| 16 | How does a cache work? `how-caches-work` (published) | building-block |
| 17 | How is traffic spread across machines? `load-balancing` (published) | building-block |
| 18 | How do queues and logs work? `queues-and-logs` (published) | building-block |
| 19 | Why can machines not agree on the time? `time-and-order` (published) | building-block |
| 20 | How do machines agree on one answer? `agreement` (published) | building-block |

### Trade-offs and decisions

The choices you make with those parts: storing data, scaling it, keeping it correct, connecting services, and shaping the system.

| # | Page | Format |
|---|---|---|
| 21 | Relational, document or key-value: which database? `which-database` (published) | decision |
| 22 | Should you copy data to make reads fast? `denormalise` (published) | decision |
| 23 | One database or one per service? `shared-or-separate-database` (published) | decision |
| 24 | What makes a good identifier? `choose-ids` (published) | decision |
| 25 | Where do large files go? `blob-storage` (published) | decision |
| 26 | How do you change a schema without downtime? `schema-changes` (published) | decision |
| 27 | Should you add a cache? `add-a-cache` (published) | decision |
| 28 | Should you add read replicas? `read-replicas` (published) | decision |
| 29 | Bigger machine or more machines? `scale-up-or-out` (published) | decision |
| 30 | When do you split a database into shards, and by what key? `shard-a-database` (published) | decision |
| 31 | What belongs at the edge? Using a CDN `use-a-cdn` (published) | decision |
| 32 | How fresh do reads need to be? `how-consistent` (published) | decision |
| 33 | How do you make a retry safe? `idempotency` (published) | decision |
| 34 | How do you change two systems at once? `cross-service-transactions` (published) | decision |
| 35 | Do you need a lock, and can you trust it? `distributed-locks` (published) | decision |
| 36 | Does order matter, and how do you keep it? `ordering` (published) | decision |
| 37 | When do you need consensus, and what do you use for it? `consensus` (published) | decision |
| 38 | Call it now or queue it for later? `sync-or-async` (published) | decision |
| 39 | A queue or a log? `queue-or-log` (published) | decision |
| 40 | What does "delivered" mean? Choosing delivery guarantees `delivery-guarantees` (published) | decision |
| 41 | REST, gRPC or GraphQL? `api-style` (published) | decision |
| 42 | How does the server tell the client something changed? `push-or-poll` (published) | decision |
| 43 | Do you need an API gateway? `api-gateway` (published) | decision |
| 44 | One service or many? `monolith-or-services` (published) | decision |
| 45 | Where do you draw a service boundary? `service-boundaries` (published) | decision |
| 46 | Where does state live? `where-state-lives` (published) | decision |
| 47 | Process it as it arrives or in batches? `batch-or-stream` (published) | decision |

### Strategies: surviving, running and growing

How systems stay up under failure and load, how they are run, and the designs that recur.

| # | Page | Format |
|---|---|---|
| 48 | How should a call fail? Timeouts, retries and backoff `timeouts-and-retries` (published) | decision |
| 49 | What do you do when you are overloaded? `overload` (published) | decision |
| 50 | How do you limit what one caller can do? `rate-limiting` (published) | decision |
| 51 | How many copies, and where? `redundancy` (published) | decision |
| 52 | What still works when a dependency is down? `degrade-gracefully` (published) | decision |
| 53 | What do you do about one very hot key or tenant? `hot-keys` (published) | decision |
| 54 | When is a second region worth it? `multi-region` (published) | decision |
| 55 | What can you lose, and for how long? Backups and recovery targets `backup-and-recovery` (published) | decision |
| 56 | What do you measure to know it works? `what-to-measure` (published) | decision |
| 57 | How do you ship a change without betting the system? `safe-deploys` (published) | decision |
| 58 | How much headroom do you keep? `capacity-headroom` (published) | decision |
| 59 | What is it costing, and what would cut it? `cost` (published) | decision |
| 60 | How do you keep tenants apart? `multi-tenancy` (published) | decision |
| 61 | Should the system be built around events? `event-driven` (published) | decision |
| 62 | Build the feed when you write or when you read? `fan-out` (published) | decision |
| 63 | How do you add search? `add-search` (published) | decision |
| 64 | How do you count things at scale? `counting` (published) | decision |

### Case studies and drills

Design a whole system yourself, then compare with a worked answer that uses everything before it.

| # | Page | Format |
|---|---|---|
| 65 | A URL shortener `url-shortener` (published) | case-study |
| 66 | A rate limiter `rate-limiter` (published) | case-study |
| 67 | A notification service `notification-service` (published) | case-study |
| 68 | A news feed `news-feed` (published) | case-study |
| 69 | A chat service `chat-service` (published) | case-study |
| 70 | A payment ledger `payment-ledger` (published) | case-study |
| 71 | A file upload and sharing service `file-sharing` (published) | case-study |
| 72 | A metrics pipeline `metrics-pipeline` (published) | case-study |
<!-- progress:end -->

## Formats

Each page has one of four formats, defined in
[writing-standard.md](writing-standard.md): **foundation**, **building
block**, **decision** and **case study**. Strategy pages use the decision
format.

## Reference pages, later

| Page | Purpose |
|---|---|
| Numbers worth knowing | Orders of magnitude for memory, network, disk. Every number sourced and dated |
| Glossary | One-line definitions, each linking to the page that teaches the term |

## Rules for changing the path

- A page is added when the path has a gap a reader would fall into.
- A page moves earlier when later pages keep having to explain what it covers.
- Split a page when its short answer needs two verdicts. Merge two when one
  cannot be read without the other.
- Record changes in [status.md](status.md).

## History

Until 2026-12-24 this was a map of 48 separate decision pages in three waves,
with 8 drills. The owner asked for one ordered path that teaches foundations
here, and this replaced it. See [decisions.md](decisions.md).
