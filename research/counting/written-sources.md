# Counting (step 64): written sources

Question: how do you count things at scale? In scope: one counter row, sharded
counters, counting from an event log, approximate counting (distinct and top
items), display caches, correcting drift. Out of scope: hot keys in general
(hot-keys), analytics stores (analytics), rate limiting, idempotency in depth.

Researched 2026-12-26. Robots files checked by script; pages and PDFs fetched
with curl (default client name). "Partial" rows were read by search and nearby
passages. Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| C1 | PostgreSQL wiki, *Slow Counting* and *Count estimate*, https://wiki.postgresql.org/wiki/Slow_Counting and https://wiki.postgresql.org/wiki/Count_estimate | partial read | Main passages of both |
| C2 | PostgreSQL docs, transaction isolation, https://www.postgresql.org/docs/current/transaction-iso.html | partial read | Concurrent updates of one row |
| C3 | AWS DynamoDB, atomic counters, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WorkingWithItems.html | partial read | Atomic counters and conditional writes |
| C4 | AWS DynamoDB, write sharding, https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html | partial read | Random and calculated suffixes |
| C5 | Firebase, distributed counters, https://firebase.google.com/docs/firestore/solutions/counters | partial read | Problem and solution |
| C6 | Apache Cassandra docs, counter column, https://cassandra.apache.org/doc/latest/cassandra/developing/cql/counter-column.html | partial read | Page text; a prerelease version of the docs |
| C7 | Flajolet, Fusy, Gandouet, Meunier, *HyperLogLog*, AofA 2007, https://algo.inria.fr/flajolet/Publications/FlFuGaMe07.pdf | partial read | Abstract, introduction, error statements |
| C8 | Heule, Nunkesser, Hall, *HyperLogLog in Practice*, https://research.google.com/pubs/archive/40671.pdf | partial read | Introduction, 64-bit hash, sparse representation |
| C9 | Cormode, Muthukrishnan, *Count-Min Sketch*, author's preprint dated 2003, https://www.cs.ox.ac.uk/people/graham.cormode/pubs/papers/cm-full.pdf | partial read | Introduction and Theorem 1 |
| C10 | Redis docs, HyperLogLog, https://redis.io/docs/latest/develop/data-types/probabilistic/hyperloglogs/ | partial read | Memory, error, merge |
| C11 | Reddit, *View Counting at Reddit*, 2017, archived copy https://web.archive.org/web/2018/https://redditblog.com/2017/05/24/view-counting-at-reddit/ | partial read | Requirements, HLL choice, pipeline. Archive used because the publisher's address now leads to a news index |
| C12 | Canva Engineering, content usage counting, https://www.canva.dev/blog/engineering/scaling-to-count-billions/ | partial read | Most of the post |
| X1 | Netflix Tech Blog, Distributed Counter Abstraction | could not access | Robots file refuses AI clients; not fetched. A news summary on InfoQ was opened and is not used |

## Findings

### Why counting gets hard
- PostgreSQL cannot keep one ready total for COUNT(*) because transactions see
  different row versions; a full count visits the rows (C1).
  [verified: read in source]
- Concurrent updates of one row wait for each other (C2).
  [verified: read in source] So one busy counter row is a queue. [derived]

### Options
- **Count when asked**, with an index on the filter (C1); an estimate from the
  catalogue is much cheaper but only as fresh as the last analyse (C1).
  [verified: read in source]
- **One counter, incremented in place.** Atomic, but not idempotent: a retry can
  count twice, a lost request not at all; fine for visitor tallies, not for
  money (C3). [verified: read in source]
- **Sharded counter.** Split into parts, write one at random, sum on read (C4,
  C5). Writes scale with the number of parts; reads cost more (C4, C5).
  [verified: read in source]
- **Keep events and aggregate.** Canva moved from incrementing counters to
  recomputing from deduplicated events, so most wrong totals are fixed by
  rerunning (C12). [verified: read in source]
- **Approximate distinct count.** HyperLogLog's standard error is about
  1.04 divided by the square root of the number of registers (C7). Sketches
  merge (C7, C10). [verified: read in source]
- **Approximate frequency.** Count-Min never underestimates non-negative counts
  and, with chosen probability, overestimates by at most a chosen fraction of
  the total of all counts (C9). [verified: read in source]
- **A pipeline.** Reddit: events in Kafka, one consumer decides whether a view
  counts, another adds it to a HyperLogLog in Redis, saved to Cassandra
  periodically (C11). [verified: read in source]

### Failure modes and defences
- Canva's categories: overcounting from a new event type wrongly included,
  missing events from a source never wired up, misclassification; hand repair
  was slow. A single sequential worker stalled on bad records (C12). Defence:
  keep raw events, recompute, compare (C12). [verified: read in source]
- Approximate counts must not be used for billing or payment. [derived from C3, C12]

## Numbers

| Number | Conditions | Source |
|---|---|---|
| 1.5 kB, about 2% error, beyond a billion items | Theoretical, 2007 paper | C7 |
| Up to 12 KB, standard error 0.81% | Redis HyperLogLog | C10 |
| Each shard can be incremented about once a second; 10 shards take 10x the writes | Firestore page, stated in a code comment (fact check 1: not in the prose) | C5 |
| Over 1 million IDs: 8 MB as 8-byte IDs against 12 KB | Reddit's illustration | C11 |
| Pipeline latency from over a day to under 1 hour; data stored down over 50% | Canva | C12 |

Derived: parts needed is about peak increments per second divided by what one
row or item sustains, measured on your store. [derived]

## Disagreements and open questions
- Canva chose exact recomputation; Reddit accepted approximation. The difference
  is what the number is used for. [derived]
- No source read measures how fast one relational counter row can be updated.
  Do not state a figure.

## Further reading picks
- C11, short: a whole approximate view counter.
- C12, medium: why recompute when money depends on it.
- C7, paper: the estimator.

## Our own SQL runs

Run on PostgreSQL 16.15; script, output and results are recorded in
`reviews/counting/code-run-1.md`.
