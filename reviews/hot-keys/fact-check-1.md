# Fact check: hot-keys, round 1

**Verdict: FAIL**

One claim is not supported (no. 27, one phrase). The rest holds, with the wording
fixes below. Checked 2026-12-26 against the pages and PDFs themselves.

Counts (60 claims): supported 31, supported with a wording fix 10, not supported 1,
could not verify 0, own inference 18.

## Fix first

1. **No. 27.** Shuffle sharding: the tenant does not choose its workers. The
   operator assigns them. Replace "of its own choosing from the fleet" with
   "assigned to it from the fleet".
2. **No. 16.** Slicer: drop or correct "(a reader may see an old value)".
3. **No. 14.** Facebook replication applies to a category of keys under stated
   conditions, not to one hot key picked out.
4. **No. 24, 25.** Attribute the "mistake on their side" advice to Jindal, not to
   what reads as Amazon's article; do not present thread pools as a heavy-tenant
   step.
5. **No. 50.** The changed-part-count advice covers only adding parts, and misses
   that retries move and can count twice.

## Claims

S = supported, W = supported with a wording fix, N = not supported, O = own
inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Read: copy; write: combine or split; tenant: cap first | Short answer, summary, diagram | O | Labelled in ledger. Holds | none |
| 2 | Cap when in doubt; flips if traffic must be served | Short answer | O | Labelled. Holds | none |
| 3 | A key lives on one machine; a hot key overloads it while others wait; more machines do not help | In plain words, first diagram, Before you read | S | DynamoDB paper 4.4: a single hot item does not benefit from a split | none |
| 4 | Noisy neighbour: one tenant's work slows others | In plain words | S | Microsoft, Context and problem | none |
| 5 | Reads can use any fresh enough copy; writes are not shared by copies; tenants are fairness | In plain words, self-check 1 | O | Holds | none |
| 6 | Tenant id on metrics and logs | Find it | S | Jindal transcript, logs and tracing passages | none |
| 7 | Amazon names "two ways" to bound memory: heavy hitters and counting Bloom filters | Find it | W | Fairness article lists three names: Heavy Hitters, Top Talkers, Counting Bloom filters, all as algorithms | "names, among others" or drop "two ways" |
| 8 | What heavy hitters and counting Bloom filters are | Find it | S | Standard definitions, consistent with the article | none |
| 9 | `redis-cli --hotkeys` needs an LFU eviction policy | Find it | S | Redis CLI page: only works when maxmemory-policy is *lfu | none |
| 10 | Count before the cache, reads apart from writes, short windows, cost | Find it | O | Labelled | none |
| 11 | With millions of keys a counter each costs too much | Find it | S | Fairness article, high cardinality | none |
| 12 | Cache the value | Hot reads | S | Memcache paper, general use | none |
| 13 | Send each read to one of several copies | Hot reads | S | Memcache paper, replication within pools | none |
| 14 | Facebook's paper "describes such replication" for a rate far beyond one server | Hot reads | W | It replicates a *category* of keys in a pool, when (1) many keys are fetched together, (2) the data set fits in one or two servers, (3) the rate is far above one server | Say it replicates a whole group of keys, under those conditions |
| 15 | Slicer adds replicas for hot parts | Hot reads | S | Slicer section 2: raises replication for hot slices ("asymmetric key redundancy") | none. The "replicas" are extra tasks assigned to a slice |
| 16 | Only where weaker consistency (a reader may see an old value) is acceptable | Hot reads | W | Slicer: where "weaker semantics" are correct. Its examples include read-only data and event aggregation over a strongly consistent store, where no old value is implied. Section 4.5: strong consistency allows at most one replica | "only where it is acceptable for different servers to handle the same key at once (no strict single owner)" |
| 17 | Write must reach every copy; expiry so a missed one does not stay wrong | Hot reads | O | Labelled. Holds if refill reads the source of truth | none |
| 18 | Combine: total in memory, write each second; late, lost on crash; queue and safe retry | Hot writes | O | Labelled. Slicer supports the combining idea (3.3) | none. Optional: several servers must add to the stored total, not overwrite it (Slicer relies on append semantics) |
| 19 | Split into suffixed keys; two ways: random, calculated | Hot writes | S | AWS write sharding page | none |
| 20 | Random spreads evenly, reader asks every suffix; calculated finds one item, listing asks all | Hot writes | S | Same page, both sections | none |
| 21 | SVG split-key: one write to one of parts #0 to #9, total reads all 10; alt text and caption | Figure | S | Matches AWS page and the code | none |
| 22 | Code works; suffix from request id so a retry is recognised; random suffix could count twice | Code | O | Ran it: 100 ids sent twice give total 100. Holds while N is unchanged and a retry reuses the id | See no. 50 |
| 23 | Quota per tenant, refuse with 429, lend spare capacity and take it back | Tenant 1 | S | Fairness article: quotas, 429, unplanned capacity | none |
| 24 | "Tell the customer: the cause may be a mistake on their side" | Tenant 1 | W | Placed after "Amazon's article suggests". The story is Jindal's: after being told, the client found a configuration error | Name Jindal |
| 25 | Jindal (2023): move a heavy tenant's background work to a second set of servers; separate thread pools by operation | Tenant 2 | W | Transcript, "Slow down": applies to asynchronously processed requests; synchronous ones must be throttled; the tenant's legitimate work slows too, so tell them. Thread pools are a separate preventive design step (operations not starving each other), not a response to a heavy tenant | Add "only for work that can wait; the rest must be throttled". Move or reframe thread pools ("she also splits thread pools by operation so one kind cannot starve another") |
| 26 | It was a 2023 conference talk | Tenant 2 | S | InfoQ, QCon New York 2023 | none |
| 27 | Shuffle sharding gives each tenant a few workers "of its own choosing" | Tenant 3 | **N** | MacCarthaigh: "we assign our customers" to virtual shards. The customer chooses nothing | "assigned to it" |
| 28 | It depends on clients getting round a failed worker | Tenant 3 | S | Same: requestors must be fault tolerant, for example with retries | none |
| 29 | Citus has tooling to give a tenant its own shard or machine | Tenant 4 | S | Citus, tenant isolation: `isolate_tenant_to_new_shard`, then move the shard | none |
| 30 | Own tier or deployment for stronger isolation | Tenant 5 | W | Microsoft lists these under actions *clients* can take: move to a tier with stronger isolation, or a single-tenant instance. The page words it as the provider giving each customer "its own tier" | "Move it to a more isolated tier or its own deployment" (a tier is not owned by one customer) |
| 31 | SVG decision picture and alt text | Figure | O | Same as no. 1. Matches the text | none |
| 32 | Stale copies; delayed, lost or doubled combined writes | What it costs | O | Labelled | none |
| 33 | A split total takes many reads; slowest part; partial failure; no single instant | What it costs | O | Many reads is in the AWS page; the rest holds | none |
| 34 | Split loses one order; suffix from device or user id keeps each in one part | What it costs | O | Labelled. Holds | none |
| 35 | Split breaks rules about the whole; a share per part; moving stock needs a transaction | What it costs, self-check 3 | O | Labelled. Mostly holds. "needs a transaction" is stronger than needed: take from one first, then add to the other, cannot oversell, though stock can be stranded | "a transaction, or a move that takes before it gives". Self-check 3 "Try another part" also means a retry can no longer be found from its id alone: say so or say the request records which part sold |
| 36 | A cap refuses work you might have had room for | What it costs | S | Fairness article, quotas section | none |
| 37 | Isolation costs; a tenant's own database still shares servers, queues, pools | What it costs | O | Labelled | none |
| 38 | DynamoDB partition: 3,000 read or 1,000 write units a second | Rough numbers | S | Burst and adaptive capacity page | none |
| 39 | 5,000 / 1,000 = 5 parts; recording ids "at least" doubles writes; 10 at the very least | Rough numbers | W | Sum correct as a lower bound. In DynamoDB a transaction costs two WCUs per item (Transactions page), so counter plus id in one partition is 4 units per write: 20 parts. The bound of 10 also assumes the id record shares the part's partition key | Add "with DynamoDB transactions, about 20" and state the assumption |
| 40 | Collision: 58% all different, 42% share and take 2,000 | Rough numbers | W | Recomputed 0.581 and 0.419. Three or more may share | "at least 2,000" |
| 41 | 20 parts x 100 = 2,000; cached 1 s, 20 | Rough numbers | S | Arithmetic | none |
| 42 | 50,000 / 20,000: at least 3 copies | Rough numbers | S | Arithmetic | none |
| 43 | 100 servers, 1 s, one refill at a time: about 100 reads a second at most | Rough numbers | S | Arithmetic | none |
| 44 | No general threshold found | Rough numbers | S | None in the sources opened | none |
| 45 | Some stores split and rebalance; splitting does not help a single hot item or keys "written in sequence" | How it fails | W | DynamoDB paper 4.4 says the key range is *accessed* sequentially | "accessed in sequence" |
| 46 | Burst: up to 300 seconds; trouble may start when it runs out | How it fails | S | AWS burst page; paper 4.1.1 | none |
| 47 | Rehashing onto survivors can topple another server; Gutter, a small spare pool | How it fails | S | Memcache paper, failures: Gutter about 1% of servers | none |
| 48 | A rate-tracking server can be a hot spot | How it fails | S | Fairness article, consistent hashing for admission control | none |
| 49 | A missed copy, or readers adding 10 of 20 parts, gives wrong results | How it fails | O | Labelled. Holds | none |
| 50 | Update every reader before any writer | How it fails | O | Labelled. Holds only when *adding* parts; removing needs the reverse (or keep reading the old parts). With `crc32 % N`, a retry after N changes can pick a new part and count twice | "When adding parts, ..." and warn about retries |
| 51 | Grafana: about two hours, March 2021, bug in limit, cascade, error path costlier, gateways removed, waves, tighter limit plus capacity, bug fixed, more layers | How it fails | S | Post of 2021-03-27. Extra layers were announced as being introduced | none |
| 52 | Spot and defend: traffic above quota; test by exceeding; cheap refusal; second layer | How it fails | O | Labelled in part. Holds | none |
| 53 | Split all or only hot keys; readers first; keep the original key in the sum | Going deeper | O | Labelled. Holds | none |
| 54 | Datadog slides: coarse schemes do not work for outliers; smarter strategy eventually needed | Going deeper | W | Slide lesson ends "and that's okay", which the page drops; it changes the tone from a fault to an expected stage. The closing slide says a smart strategy will be needed | Add "and say that is acceptable for a while" or "and that this is expected" |
| 55 | More workers spread load, isolate worse; 52 nodes, 4 each, about 270,000 sets | Going deeper | S | Grafana Cortex post; recomputed 270,725 | none |
| 56 | Strict quota wastes capacity; lending breeds expectation | Going deeper | O | Labelled | none |
| 57 | DynamoDB may isolate a hot item, bound by one partition's maximum; more writes must be split by you | Going deeper | S | Burst and adaptive capacity page, isolate frequently accessed items | none |
| 58 | Self-check 2: split the counter, or combine if delay and loss are acceptable | Check yourself | S | Follows nos. 18 to 22. It leads with splitting, while the page says combine first | Optional: lead with combining |
| 59 | Titles, topics of the four reading picks | Read next | S | Opened all four | none |
| 60 | Ledger years, venues, access statements | Sources | S | Pages and PDFs | none |

## Ledger findings

- Access levels match the research logs. Nothing rests on `model memory` or a
  secondary summary. No talk or video is implied to have been watched.
- Every page-level item of our own reasoning is covered by the list, or is a
  direct consequence of it. The "Spot it / Defence" lines under the Grafana case
  are only partly listed (testing by exceeding is; cheap refusal and a second
  layer follow from the incident).
- The Jindal row credits "the tenant's own mistake" but the page body does not
  name her there (no. 24).
- If nos. 39's DynamoDB transaction cost is used, add the AWS page
  `developerguide/transaction-apis.html` to the ledger (I read the passage on
  two units per item).

## Link findings

- All external links returned 200. The two Builders' Library links redirect from
  `aws.amazon.com` to `builder.aws.com`; `redundancy.md` already links the new
  address. Use the same here (not blocking).
- The Slicer PDF redirects to `files.usenix.org`; the Datadog slides resolve on
  `www.usenix.org`.
- The internal link targets exist.

## Not checked

- Graphs, diagrams and slide images; talk audio. Nothing on the page depends on
  them.
- No copied text of any length was found in the passages compared.
