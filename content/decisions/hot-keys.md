---
title: "What do you do about one very hot key or tenant?"
slug: hot-keys
type: decision
stage: strategies
learned:
  - "Find the hot key or tenant, and say whether reads, writes or one caller's total work is the problem."
  - "Split a hot written key, and list what that does to reads, ordering and rules about the total."
  - "Choose how far to isolate a heavy tenant, starting with a limit."
summary: "Find the key first. Copy what is read if old values are acceptable, combine or split what is written where the parts add back, and cap a heavy tenant first."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-26, reviews/hot-keys/fact-check-2.md
comprehension: pass       # round 1, 2026-12-26, reviews/hot-keys/comprehension-1.md
last_reviewed: 2026-12-26
---

# What do you do about one very hot key or tenant?

## The short answer

**Find which key it is, then act on what it is doing.** Mostly read, and an old
value is acceptable: keep copies. Mostly written: combine writes that add up, or
split what can be put back together. One **tenant** (a customer sharing your
system) doing too much: cap it first.

When in doubt, cap: it protects everyone else without moving data.

The advice flips when the traffic is wanted and must all be served. Then a cap
is not enough, and you pay for copies, a split or separate machines.

## Before you read

- [Partitioning](../blocks/partitioning.md): one key's requests all go to one
  partition.
- [Caching](add-a-cache.md): a copy can be out of date.
- [Rate limiting](rate-limiting.md): refuse a caller's excess.

## In plain words

A supermarket opens ten tills. Then everyone wants the one assistant who can
sell a sold-out concert ticket. Nine tills stand idle while one queue reaches
the door. More tills change nothing.

Data split across machines behaves the same way. Each record is found by its
**key**, and each key lives on one machine. When one key takes a large share of
the requests, it is a **hot key**, and its machine is overloaded while the
others wait.

```mermaid
flowchart TD
    A["All requests"] --> B["Machine 1<br/>quiet"]
    A --> C["Machine 2<br/>hot key: full"]
    A --> D["Machine 3<br/>quiet"]
```

A **hot tenant** is the same trouble one level up. One customer's work, over
many keys, takes capacity that others share, and they slow down. This is often
called the **noisy neighbour** problem.

The fixes differ because the causes differ. A read can be answered from any
copy that is fresh enough. A write changes the value, so copies do not share
that work. A tenant is a question of fairness: how much of the system one
customer may have.

## When to choose what

### First: find it

A busy machine does not say which key is busy. Count per key and per tenant,
and tag metrics and logs with the tenant's id.

A counter for each of millions of keys costs too much memory. Amazon's
Builders' Library names ways to bound it, among them **heavy-hitter** algorithms,
which track only the biggest, and counting Bloom filters, compact tables of
approximate counts. Redis's command-line tool has a `--hotkeys` option, which
needs an eviction policy (the rule for what to discard) based on how often
each key is used (LFU).

Our advice: count before the cache, so hidden reads still show. Count reads
and writes separately, over short windows, and the work done where you can.

### Hot reads: copy it

Cache the value. If one cache server cannot take the rate, keep the key on
several and send each read to one. Facebook's
memcache paper copies, rather than splits, a set of keys that is fetched
together, fits on one or two servers and is read faster than one server can
answer. The paper on Slicer, a sharding system, adds replicas (extra copies of
a key) only where the application lets several servers handle that key at once.

If no reader may see an old value, do not copy: see
[how consistent](how-consistent.md). Whatever writes the value
must now update every copy. Give each an expiry time, so a missed one does
not stay wrong for ever.

### Hot writes: combine, or split

**Combine** writes that add up first. Each application server counts new views
in memory and adds its count to the stored total once a second. Readers see it
late, and a crashed server loses what it had not written. If the views must not
be lost, keep them in a queue, and save the total together with the queue
position it covers, in one transaction. The saved position says which queued views
are already counted, so one delivered again is skipped.

**Split** when each write must be stored at once, unbatched. Split only what can be put
back together when read, such as a count or a list of items. A single current
value, such as a parcel's status, cannot. Instead of one key, use several, such as `parcel-9#0` to `parcel-9#9`. DynamoDB's documentation
describes two ways to choose the suffix:

- **At random.** It spreads writes evenly. A reader must ask every suffix.
- **Calculated from an id** in the item. One item can be found directly.
  Listing everything still asks every suffix.

![Writes for one hot key go to one of several part keys, chosen by a calculation on the request id. A read of the total must ask every part and add the answers.](../assets/hot-keys/split-key.svg)

*A split makes writes cheaper to place and totals dearer to read.*

A split counter in Python, with a dictionary as the store:

```python
from collections import Counter
from threading import Lock
from zlib import crc32

N = 10
counts, seen = Counter(), set()
lock = Lock()  # acts as a transaction

def add(key, request_id):
    part = crc32(request_id.encode()) % N
    slot = f"{key}#{part}"
    with lock:
        if (key, request_id) not in seen:
            seen.add((key, request_id))
            counts[slot] += 1

def total(key):
    return sum(counts[f"{key}#{p}"]
               for p in range(N))
```

The request id is recorded under the whole key, so a retry is recognised even
if the number of parts changes. In a real store, partition
these records by request id and write record and count in one transaction. Keep
them longer than any caller retries ([duplicate requests](idempotency.md)).

### A hot tenant: limit, then isolate

Go down this list only as far as you need.

1. **Cap it.** Give each tenant a quota and refuse the excess with 429 ("too
   many requests"). Amazon's article suggests lending spare capacity and taking
   it back when others need it. Tell the customer:
   Meenakshi Jindal, in a 2023 talk, describes a client who, once told, found
   a configuration mistake.
2. **Separate the work that can wait.** Jindal advises moving a heavy tenant's
   background work to a second set of servers and slowing it there. Other work stays
   under the cap unless you go further. She also gives different operations separate thread pools, so one kind
   cannot starve another.
3. **Limit who it can hurt.** [Shuffle sharding](redundancy.md) gives each
   tenant its own small, different set of workers from the fleet (all your
   servers), so a tenant that breaks its own set rarely takes all of another's.
   It depends on clients trying another of their workers when one fails.
4. **Give it its own shard or machine.** The database extension Citus has tooling.
5. **Move it to a more isolated tier or its own deployment** (a class of
   customers run apart, or a separate copy of your system), when separating its
   data is not enough isolation.

### The decision in one picture

![First find the key or tenant. Mostly read, and an old value is acceptable: keep copies. Mostly written: combine writes that add up, or split what can be put back together. One tenant doing too much: cap it first, then isolate it only as far as needed.](../assets/hot-keys/decision.svg)

## What it costs

- **Copies can be stale.** You also pay to keep them and to update them all.
- **Combined writes are delayed**, and can be lost or applied twice unless you
  design against it.
- **A split total takes many reads.** It waits for the slowest part, and one
  failed part leaves you an error or a wrong sum. The parts are read at
  different moments, so the sum may match no single instant. Cache it if
  slightly old is acceptable.
- **A split loses one order.** Items in different parts have no shared
  sequence. If order matters for each device or user, calculate the suffix
  from that id, so each one stays in one part.
- **A split breaks rules about the whole.** "Never sell more than 100" cannot
  be checked by one part. You can give each of ten parts 10 to sell, but a
  part may then refuse while others have stock. Move stock between parts in a
  transaction.
- **A cap refuses work** you might have had room for.
- **Isolation costs machines and operations.** A tenant on its own database
  may still share your application servers, queues and connection pools.

## Rough numbers

DynamoDB's documentation, read in December 2026, limits one partition to 3,000
read or 1,000 write units (its measure of work) a second.

**How many parts.** Suppose one key takes 5,000 writes a second, each costing
one unit. You need at least 5,000 ÷ 1,000 = 5 parts. The counter above needs a
transaction, and DynamoDB charges two write units for each item in one. The
parts then carry 5,000 × 2 = 10,000 units: 10 parts at the very least. Id records, partitioned by request
id, add units elsewhere, not on the parts. Retries add more.

**Parts can collide.** Suppose 5 part keys each land at random on one of 20
partitions, each taking 1,000 writes a second. The chance that all five differ
is (20 × 19 × 18 × 17 × 16) ÷ 20⁵, about 58%. So about 42% of the time at least
two share a partition, which is then asked for at least 2,000. Take spare parts.

**Reading the total.** With 20 parts, 100 total reads a second are 2,000 part
reads; cached for one second, 20.

**Copies for reads.** For 50,000 reads a second at 20,000 per cache server,
you need at least 3 copies, and a fourth to survive losing one.

**A short local copy.** If 100 servers each keep the value for 1 second and
refetch it with one request at a time, the store sees at most about 100 reads a
second.

We found no general "too hot" threshold. Compare each key with its holder's
limit.

## How it fails

### You wait for the platform to split it

Some stores split and rebalance busy partitions by themselves. The DynamoDB
paper says splitting does not help a single hot item, or keys accessed one after another, in order. DynamoDB can also save unused capacity for bursts, up to 300 seconds
of it, so trouble may start only when that runs out.

*Spot it:* refusals while the table (all the data) as a whole has room.
*Defence:* change the key or the access pattern yourself.

### The fix moves the hot spot

If a dead cache server's keys are spread over the survivors, a hot key can
land on one and topple it too. Facebook's memcache paper describes **Gutter**,
a small spare pool that takes a failed server's requests instead. Amazon's
article warns of another case: a server that tracks request rates can itself
become a hot spot for one very busy key.

*Defence:* ask of every new component, what happens to it under the same key?

### A copy or a part is missed

A writer updates two copies of three. Or someone raises the number of parts
from 10 to 20 and the readers still add up 10, so the total is silently low.

*Defence:* expiry times on copies. We found no source on changing the number
of parts. Our advice: to raise it, update every reader before any writer. Do
not lower it while the dropped parts still hold counts.

### The limit does not limit

Grafana Labs described an outage of about two hours in March 2021. A new
tenant of its hosted metrics service sent more than expected, and a bug meant
its limit did not apply. The overload cascaded. Errors cost more processor
time than successes, gateways failed their health checks and were removed, and
returning senders caused further waves. The team tightened that tenant's
limits and added capacity, then fixed the bug and added more layers of limits.

*Spot it:* accepted traffic for a tenant above its quota. *Defence:* test the
limit by exceeding it, make refusing cheap, and have a second layer.

## Going deeper

**Split every key, or only hot ones?** Splitting all keys is one rule, and
every total read pays for it. Splitting only hot ones is cheaper, but readers
and writers must agree on which those are, and the list changes. Our advice:
tell readers to read the parts before writers start writing them, keep the
original key in the sum, and record request ids before the split.

**A tenant is not a partition.** Placing a customer by a hash of its id keeps
its data together, which is convenient until one customer is far bigger than
the rest. Datadog's 2022 slides, describing that scheme, state that coarse
sharding schemes do not work for such outliers, and that a smarter strategy is
eventually needed, and that this is okay. We read the slides,
not the talk.

**More workers per tenant, or fewer?** With shuffle sharding, more workers
spread one tenant's load better but give a worse tenant more places to do harm.
Grafana Labs describes this trade for Cortex, a metrics system. With 52 nodes
and 4 per tenant, there are about 270,000 possible sets.

**Fairness or full use.** A strict quota is predictable and wastes idle
capacity. A quota that lends spare capacity uses the machines better, but
customers come to expect the extra. Then taking it back looks like an outage
to them.

**The platform may do some of this.** DynamoDB's documentation says it may
move a heavily used item to a partition of its own, still bound by one
partition's maximum. So a single item with more writes than that must be split
by you.

## Check yourself

<details>
<summary>1. A key is mostly written and another mostly read. What differs?</summary>

Copies spread reads, but every copy must take each write. For writes, combine
them or split the key.

</details>

<details>
<summary>2. You must count likes on one viral post, shown to everyone. What would you do?</summary>

Combine them: each server adds its count to the stored total once a second, if
a delay and a loss on crash are acceptable. If no like may be lost and each must
be stored at once, split, taking both the part and the duplicate check from the
user id, so a second tap is not counted, and keep that record. Then cache the summed total for a
second or so.

</details>

<details>
<summary>3. After splitting a stock count into parts, buyers are told "sold out" while stock remains. Why?</summary>

Each part has its own share and checks only that. One has run out while others
have not. Try another part, or move stock between parts. Either way, check the
request id under the whole key in the transaction that takes the stock, or a
retry can sell a second one.

</details>

## Read or watch next

- **Amazon Builders' Library, "Fairness in multi-tenant systems"** (about 20
  minutes). Quotas and fairness.
  [Read](https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/)
- **Amazon Builders' Library, "Workload isolation using shuffle-sharding"**
  (about 10 minutes).
  [Read](https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding)
- **DynamoDB, write sharding** (about 5 minutes). The two kinds of suffix.
  [Read](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html)
- **"Amazon DynamoDB"** paper, section 4 (about 20 minutes). How one service
  learned about hot partitions.
  [Read](https://www.usenix.org/system/files/atc22-elhemali.pdf)

Reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. For talks we read
slides or transcripts. We did not watch any video.

| Source | Access | Used for |
|---|---|---|
| Amazon Builders' Library, [Fairness in multi-tenant systems](https://aws.amazon.com/builders-library/fairness-in-multi-tenant-systems/), 2020 | full text read; graphs not seen | Bounding the memory of counters; quotas, 429 and spare capacity; a rate tracker as a hot spot |
| Amazon Builders' Library, [Workload isolation using shuffle-sharding](https://builder.aws.com/content/3F06NpJ8YeoIGP8VHTw4n81pFn8/workload-isolation-using-shuffle-sharding), 2019 | full text read; diagrams not seen | Shuffle sharding and its condition about clients |
| AWS, [DynamoDB write sharding](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-sharding.html) | full text read | Splitting a key; random and calculated suffixes |
| AWS, [DynamoDB transactions](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/transaction-apis.html), read 26 December 2026 by the page's reviewers | partial read: capacity management for transactions | Two write units for each item; cancelled transactions use capacity |
| AWS, [DynamoDB burst and adaptive capacity](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/burst-adaptive-capacity.html), read 26 December 2026 | full text read | Partition limits; 300 seconds of burst; isolating a hot item |
| Elhemali and others, [Amazon DynamoDB](https://www.usenix.org/system/files/atc22-elhemali.pdf), USENIX ATC 2022 | partial read: section 4 | Rebalancing and splitting; what splitting does not help |
| Nishtala and others, [Scaling Memcache at Facebook](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf), NSDI 2013 | partial read: leases, stale values, replication, Gutter | Replicating groups of keys; Gutter and rehashing onto survivors |
| Adya and others, [Slicer](https://www.usenix.org/system/files/conference/osdi16/osdi16-adya.pdf), OSDI 2016 | partial read: key redundancy and hot key aggregation | Replicas for hot parts; combining writes per key |
| Citus, [cluster management](https://docs.citusdata.com/en/stable/admin_guide/cluster_management.html) | partial read: tenant isolation | Tooling to give a tenant its own shard |
| Microsoft, [Noisy Neighbor antipattern](https://learn.microsoft.com/en-us/azure/architecture/antipatterns/noisy-neighbor/noisy-neighbor) | partial read: context, solutions, considerations | The noisy neighbour; separate tiers and single tenancy |
| Redis, [command-line tool](https://redis.io/docs/latest/develop/tools/cli/) | partial read: the `--hotkeys` line | Finding hot keys in Redis |
| Grafana Labs, [How shuffle sharding in Cortex leads to better scalability](https://grafana.com/blog/how-shuffle-sharding-in-cortex-leads-to-better-scalability-and-more-isolation-for-prometheus/), 2021 | full text read; graphs not seen | Workers per tenant; the 52-node figure |
| Meenakshi Jindal, [Survival Strategies for the Noisy Neighbor Apocalypse](https://www.infoq.com/presentations/noisy-neighbor), QCon New York 2023 | transcript read; slides not seen | Tenant ids on metrics and logs; slowing background work; thread pools; a client's configuration mistake |
| McKaig and Khan, [How the Metrics Backend Works at Datadog](https://www.usenix.net/system/files/sre22amer_slides_mckaig.pdf), SREcon22 Americas | slides read | The two lessons about very big customers |
| Grafana Labs, [How we responded to a 2-hour outage](https://grafana.com/blog/how-we-responded-to-a-2-hour-outage-in-our-grafana-cloud-hosted-prometheus-service/), 2021 | full text read | The March 2021 outage |

**Our own reasoning, not taken from a source:**

- The order of choices: cap when in doubt, and combine before splitting.
- Counting before the cache, reads apart from writes, short windows and cost.
- Keeping one hot key on several cache servers, and expiry times on the copies.
- Not using copies where a reader may not see an old value.
- The risks of combining writes (late, lost or added twice) and saving the queue
  position with the total.
- Splitting only what can be put back together, recording request ids under
  the whole key so retries are recognised, and the code.
- What a split does to totals, ordering and rules about the whole, and the
  remedies, including a share of stock for each part.
- That a tenant on its own database may still share other things.
- A spare copy in case one cache server dies.
- All the arithmetic in "Rough numbers", including the collision chance.
- The missed copy or part, the rules for changing the number of parts or
  starting a split, and testing a limit by exceeding it, with cheap refusal and
  a second layer.
- The effect of lending and then taking back spare capacity.

The research notes and review reports for this page are kept in the project
repository.
