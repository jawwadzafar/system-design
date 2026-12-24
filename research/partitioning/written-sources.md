# Research notes: "How is data split across machines?" (written sources)

Researcher pass over written sources for step 15 of the path (slug `partitioning`, format
`building-block`). Talks, first-party engineering posts and incidents are in
`talks-and-incidents.md`. Date of access for every URL: 2026-12-24.

**How sources were read.** Each page or PDF was downloaded with a plain request and its text
(converted with `w3m -dump` or `pdftotext`) was read directly, not through a summarising tool.
Most sources were read in the passages named in the log, found by section heading or keyword, so
most levels are `partial read`. Images, diagrams and charts were not seen, so no value that lives
only inside a figure is cited. Nothing below is claimed as read unless it was.

**Refusals and robots files.** Before fetching, the robots file of every host was read. Three
hosts were not fetched because their robots files disallow AI clients (see W30 in the log, the talks file
and "Could not source"). One host timed out. No refusal was worked around.

**Scope kept out.** Whether and when to shard is the later page `shard-a-database`; nothing here
argues that decision. Replication is the step before this one and is assumed.

Tags used in the findings:

- `[verified: read in source]` means I read the passage in the cited source during this session.
- `[unverified: memory]` means the claim comes from model memory and was not checked.
- `[derived]` means arithmetic or logic of my own.

Quotations are for the fact checker to match against the source. They are not for the page.

---

## 1. Source access log

| ID | Title | Author(s) | Year | URL (the copy read) | Tier | Access level | What was actually read |
|----|-------|-----------|------|---------------------|------|--------------|------------------------|
| W1 | Dynamo: Amazon's Highly Available Key-value Store | DeCandia and eight others (Amazon) | SOSP 2007 | https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf (copy on the site of Werner Vogels, an author) | 1 | partial read | Sections 4.2 (partitioning algorithm), 4.3 first two paragraphs, 4.5 first paragraphs, 6.2 (ensuring uniform load distribution, strategies 1 to 3) in full, 6.4 first two paragraphs. Figures 6, 7 and 8 not seen. |
| W2 | Consistent Hashing and Random Trees: Distributed Caching Protocols for Relieving Hot Spots on the World Wide Web | Karger, Lehman, Leighton, Levine, Lewin, Panigrahy | STOC 1997 | https://people.csail.mit.edu/karger/Papers/web.pdf (copy on David Karger's own MIT page) | 1 | partial read | Abstract; section 4 opening, 4.1 definitions (balance, monotonicity), 4.2 construction and the proof sketch of theorem 4.1, theorem 4.4. Mathematical symbols were damaged in text extraction. The caching protocol sections were not read. |
| W3 | Bigtable: A Distributed Storage System for Structured Data | Chang, Dean, Ghemawat and six others (Google) | OSDI 2006 | https://research.google.com/archive/bigtable-osdi06.pdf (Google's copy) | 1 | partial read | Section 2 "Rows"; section 5 opening; 5.1 tablet location in full; 5.2 the paragraphs on splits and merges; the benchmark sentence on hashed row keys in section 7. |
| W4 | Cassandra documentation, "Dynamo" (architecture) | Apache Software Foundation | as served 2026-12-24; a "Cassandra 5.0" label was in the page header | https://cassandra.apache.org/doc/latest/cassandra/architecture/dynamo.html | 1 | partial read | "Dataset Partitioning: Consistent Hashing", "Consistent Hashing using a Token Ring", "Multiple Tokens per Physical Node (vnodes)" in full; first paragraph of the replication section. |
| W5 | Cassandra documentation, "cassandra.yaml file configuration" | Apache Software Foundation | as served 2026-12-24 | https://cassandra.apache.org/doc/latest/cassandra/managing/configuration/cass_yaml_file.html | 1 | partial read | Only the `num_tokens` entry. |
| W6 | MongoDB Manual, "Shard Keys" | MongoDB, Inc. | manual labelled "9.0 (Current)" | https://www.mongodb.com/docs/manual/core/sharding-shard-key/ | 1 | full text read | Whole page body. |
| W7 | MongoDB Manual, "Ranged Sharding" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/ranged-sharding/ | 1 | full text read | Whole page body. Diagrams not seen. |
| W8 | MongoDB Manual, "Hashed Sharding" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/hashed-sharding/ | 1 | partial read | From the top through "Hashed vs Ranged Sharding" and the start of "Shard an Empty Collection". |
| W9 | MongoDB Manual, "Data Partitioning with Chunks" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/sharding-data-partitioning/ | 1 | full text read | Whole page body. |
| W10 | MongoDB Manual, "Sharded Cluster Balancer" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/sharding-balancer-administration/ | 1 | partial read | Introduction, first bullet of "Balancer Internals", "Migration Thresholds". |
| W11 | MongoDB Manual, "Router (mongos)" | MongoDB, Inc. | same | https://www.mongodb.com/docs/manual/core/sharded-cluster-query-router/ | 1 | partial read | The routing paragraphs and "Targeted Operations vs. Broadcast Operations" (lines found by keyword). |
| W12 | Redis Cluster specification | Redis | as served 2026-12-24 | https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/ | 1 | partial read | "Implemented subset", "Clients and Servers roles" (redirection sentence), "Key distribution model", "Hash tags", "MOVED Redirection", "Live reconfiguration", "ASK redirection". Failure detection and the rest not read. |
| W13 | Elasticsearch reference, "`_routing` field" | Elastic | current docs as served; text refers to version 9.4.0 | https://www.elastic.co/guide/en/elasticsearch/reference/current/mapping-routing-field.html (canonical address given by the page: https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/mapping-routing-field) | 1 | partial read | The routing formula, the note on the legacy formula, the default routing value. |
| W14 | Elasticsearch reference, "Index settings" (general) | Elastic | same | https://www.elastic.co/guide/en/elasticsearch/reference/current/index-modules.html | 1 | partial read | Only `index.number_of_shards` and `index.number_of_routing_shards`. |
| W15 | Elasticsearch Guide 8.19, "Split index API" | Elastic | 8.19; the page says it "is no longer updated" | https://www.elastic.co/guide/en/elasticsearch/reference/8.19/indices-split-index.html | 1 | partial read | "Description" first paragraphs and "Why doesn't Elasticsearch support incremental resharding?" in full. |
| W16 | Vitess documentation, "Vindexes" | The Vitess Authors (CNCF) | v24.0 (Stable) | https://vitess.io/docs/24.0/reference/features/vindexes/ | 1 | partial read | From "A Vindex maps column values to keyspace IDs" through "Lookup Vindex types" and the category list. Predefined vindex table not read. |
| W17 | Vitess documentation, "Shard" (concepts) | The Vitess Authors | v24.0 | https://vitess.io/docs/24.0/concepts/shard/ | 1 | full text read | Whole page body. |
| W18 | Vitess documentation, "VTGate" and "VSchema" (concepts) | The Vitess Authors | v24.0 | https://vitess.io/docs/concepts/vtgate/ and https://vitess.io/docs/concepts/vschema/ | 1 | full text read | Both page bodies (each two or three paragraphs). |
| W19 | Citus documentation, "Concepts" | Citus Data (Microsoft) | "stable" docs as served | https://docs.citusdata.com/en/stable/get_started/concepts.html | 1 | partial read | "Nodes", "Coordinator and Workers", "Sharding models", "Distributed Data" through "Shards", "Shard Placements", "Co-Location". |
| W20 | Citus documentation, "Query Processing" | Citus Data (Microsoft) | same | https://docs.citusdata.com/en/stable/develop/reference_processing.html | 1 | partial read | Opening paragraph and the planner paragraph only (lines found by keyword). |
| W21 | CockroachDB docs, "Distribution Layer" | Cockroach Labs | version label v26.4 | https://www.cockroachlabs.com/docs/stable/architecture/distribution-layer (served from docs.cockroachlabs.com) | 1 | partial read | "Overview", "Monolithic sorted map structure", "Meta ranges", "Using the monolithic sorted map", "Range descriptors", "Range splits", "Range merges" first paragraphs. |
| W22 | CockroachDB docs, "Load-Based Splitting" | Cockroach Labs | same | https://www.cockroachlabs.com/docs/stable/load-based-splitting | 1 | partial read | From the top through "Determine a split point". |
| W23 | CockroachDB docs, "Index Sequential Keys with Hash-sharded Indexes" | Cockroach Labs | same | https://www.cockroachlabs.com/docs/stable/hash-sharded-indexes | 1 | partial read | Introduction, "How hash-sharded indexes work" overview, the bucket-count paragraph. |
| W24 | CockroachDB docs, "Replication Controls" (zone configuration) | Cockroach Labs | same | https://www.cockroachlabs.com/docs/stable/configure-replication-zones | 1 | partial read | Only the `range_min_bytes` and `range_max_bytes` rows. |
| W25 | Spanner documentation, "Schemas overview" | Google Cloud | page says "Last updated 2026-12-17 UTC" | https://cloud.google.com/spanner/docs/schema-and-data-model | 1 | partial read | "Choose a primary key" (the hotspot paragraph and list), "Database splits", "Load-based splitting". |
| W26 | Spanner: Google's Globally-Distributed Database | Corbett, Dean and others (Google) | OSDI 2012 | https://research.google.com/archive/spanner-osdi2012.pdf (Google's copy) | 1 | partial read | Only the "Directories and Placement" paragraphs of section 2.2. |
| W27 | Amazon DynamoDB Developer Guide: "Partitions and data distribution", "Best practices for designing and using partition keys effectively", "Designing partition keys to distribute your workload" | Amazon Web Services | as served 2026-12-24, no date on the pages | https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.Partitions.html ; .../bp-partition-key-design.html ; .../bp-partition-key-uniform-load.html | 1 | full text read | All three page bodies. Diagrams not seen. |
| W28 | Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service | Elhemali and fourteen others (AWS) | USENIX ATC 2022 | https://www.usenix.org/system/files/atc22-elhemali.pdf (USENIX, the publisher, open access) | 1 | partial read | Section 3 paragraph on partitions; section 4 opening (throughput per partition, hot partitions, throughput dilution); 4.1 opening; 4.4 "Splitting for consumption" in full; 6.x "Metadata availability" first two paragraphs. Errata slip #1 read in full (a figure label and the acknowledgements only). |
| W29 | A Fast, Minimal Memory, Consistent Hash Algorithm | John Lamping, Eric Veach (Google) | 2014 | https://arxiv.org/pdf/1406.2294 | 1 | partial read | Abstract, introduction, the first "Related work" paragraph, the uniformity comparison (Figure 2 is a table and its text was read). Proofs and timing sections not read. |
| W30 | Karger and others (W2), publisher's copy | ACM | 1997 | ACM Digital Library | 1 | could not access | Not fetched: the ACM Digital Library robots file disallows named AI clients. The author's own copy (W2) was read instead. |
| W31 | Designing Data-Intensive Applications (the partitioning chapter) | Martin Kleppmann (2nd ed. with Chris Riccomini) | O'Reilly, 2017 and 2026 | paid book | 2 | model memory | Nothing opened. Supports no claim. Used only as a lead for the list of topics. |

Sixteen distinct works or documentation sets were opened and read in part or in full (W1 to
W29, counting each product's documentation once: Dynamo, Karger, Bigtable, Cassandra, MongoDB,
Redis, Elasticsearch, Vitess, Citus, CockroachDB, Spanner docs, Spanner paper, DynamoDB docs,
DynamoDB paper, jump hash). First-party engineering posts are logged in `talks-and-incidents.md`.

---

## 2. Findings

### 2.1 What it is and why

- A table is cut into pieces, and each piece lives on a different machine (with its own replicas).
  DynamoDB's paper states it directly: a table "is divided into multiple partitions to handle the
  throughput and storage requirements of the table" (W28) `[verified: read in source]`.
- The limits that force it are one machine's storage and one machine's throughput. Citus: the
  cluster lets PostgreSQL "hold more data and use more CPU cores than would be possible on a
  single computer" (W19). Spanner docs: growing tables "can reach the resource limits of an
  individual server" (W25) `[verified: read in source]`.
- Names differ by product for the same idea: partition (DynamoDB, Cassandra), shard (MongoDB,
  Vitess, Citus, Elasticsearch), tablet (Bigtable), range (CockroachDB), split (Spanner), hash
  slot (Redis Cluster), chunk (MongoDB's unit inside a shard) (W3, W6, W9, W12, W17, W21, W25,
  W27) `[verified: read in source]`.
- That copies (replicas) do not add write capacity is the previous page's claim; no source here
  was read for it `[unverified: memory]`. The writer should cite the replication page's ledger.

### 2.2 Splitting by key range

- Bigtable keeps rows in lexicographic order by row key and cuts the order into contiguous row
  ranges called tablets. Quote: "Each row range is called a tablet, which is the unit of
  distribution and load balancing." (W3) `[verified: read in source]`
- What range makes cheap: reads of a short range touch few machines. Quote: "reads of short row
  ranges are efficient and typically require communication with only a small number of machines"
  (W3). The paper's example stores web pages under reversed host names so one domain's pages sit
  together `[verified: read in source]`.
- CockroachDB gives the same two reasons for a sorted key space: simple lookups and efficient
  scans (W21). MongoDB: with ranged sharding, documents with close shard key values are likely in
  the same chunk or shard, which makes range reads efficient (W7) `[verified: read in source]`.
- What range makes dear: a key that only grows sends every insert to the last range. MongoDB:
  the chunk whose upper bound is the maximum key "receives the majority incoming writes", which
  "reduces or removes the advantage of distributed writes" (W8). Spanner docs: with a
  monotonically increasing key "your inserts go to a single server, creating a hotspot" (W25).
  CockroachDB says the same of sequential keys and adds that load-based splitting cannot help,
  because no split point divides the traffic (W23) `[verified: read in source]`.
- MongoDB's stated traits of a good ranged shard key: large cardinality, low frequency, and not
  changing monotonically (W7) `[verified: read in source]`.

### 2.3 Splitting by a hash of the key

- DynamoDB feeds the partition key to "an internal hash function" whose output picks the
  partition; items "are not stored in sorted order" across partitions (W27)
  `[verified: read in source]`.
- What hashing buys is even spread, and what it costs is range reads. MongoDB: hashed sharding
  gives "a more even data distribution ... at the cost of reducing Targeted Operations vs.
  Broadcast Operations"; after hashing, close key values are unlikely to share a chunk, so a range
  query is more likely broadcast to all shards (W8) `[verified: read in source]`.
- MongoDB recommends hashed keys exactly for fields that change monotonically, such as ObjectId
  values or timestamps (W8) `[verified: read in source]`.
- The compound key is the usual middle path: hash one part to choose the partition, sort by a
  second part inside it. DynamoDB: items with the same partition key are stored together "in
  sorted order by the sort key", and a Query can return a sort-key range within one partition key
  (W27). CockroachDB's hash-sharded index adds a hidden computed "shard column" in front of a
  sequential column, trading "a small performance impact on reading sequential data" (W23).
  Spanner docs list three ways to avoid the growing-key hotspot: hash the key, use a random
  (version 4) UUID, or bit-reverse sequential values (W25) `[verified: read in source]`.
- Hash-then-range hybrids are common: several systems hash the key and then cut the hash space
  into ranges. Citus stores, per shard, a min and max value "in a hash space" and finds the shard
  whose range contains the hashed value (W19). Vitess shards each cover a range of keyspace IDs,
  and a hashing vindex maps the column to a keyspace ID (W16, W17). MongoDB divides "shard key
  values (or hashed shard key values) into non-overlapping ranges" (W6). DynamoDB's 2022 paper
  says each partition "hosts a disjoint and contiguous part of the table's key-range" (W28)
  `[verified: read in source]`.

### 2.4 How a request finds the right machine

Three arrangements appear in the sources, and the same systems often support two of them.

- **A routing tier in front.** MongoDB's `mongos` "tracks what data is on which shard by caching
  the metadata from the config servers" (W11). Vitess VTGate is "a lightweight proxy server that
  routes traffic to the correct VTTablet servers and returns consolidated results" (W18). Citus
  applications send queries to the coordinator, which routes each to one worker or fans it out,
  "consulting its metadata tables" (W19). DynamoDB request routers look up routing information
  from a metadata service (W28) `[verified: read in source]`.
- **Any node accepts the request and forwards or redirects.** Dynamo: "Any storage node in
  Dynamo is eligible to receive client get and put operations for any key" (W1). CockroachDB: any
  node that receives a request looks the key up in the meta ranges (W21). Redis Cluster nodes do
  not proxy; a node that does not own the slot answers with a `MOVED` error naming the owner, and
  the client retries there (W12) `[verified: read in source]`.
- **The client knows the map.** Dynamo offers "a partition-aware client library that routes
  requests directly to the appropriate coordinator nodes", which "can achieve lower latency
  because it skips a potential forwarding step" (W1). Bigtable's client library caches tablet
  locations, and "most clients never communicate with the master" (W3). Redis clients "should try
  to memorize" the slot-to-node map, though they are not required to (W12)
  `[verified: read in source]`.
- The map itself is data that must be stored and found. Bigtable uses a three-level hierarchy
  (a file in Chubby, a root tablet, METADATA tablets) "analogous to that of a B+ tree" (W3).
  CockroachDB uses a two-level index of meta ranges at the start of the key space; the location of
  the first level is spread to all nodes by gossip (W21). Citus keeps it in ordinary metadata
  tables on the coordinator (W19) `[verified: read in source]`.
- Stale maps are handled by correction, not by keeping every cache current. Bigtable: a client
  that finds a cached location wrong "recursively moves up the tablet location hierarchy" (W3).
  Redis: even if the configuration changed meanwhile, the destination replies again with `MOVED`
  (W12). DynamoDB: if the membership given by its metadata store is stale, the storage node
  contacted answers with the latest membership or an error that triggers another lookup (W28,
  the paragraph on MemDS partition membership, also read)
  `[verified: read in source]`.

### 2.5 Adding and removing machines

- **Why "hash modulo N" fails.** Cassandra docs describe naive hashing as the hash of the key
  modulo the number of buckets, and say that "adding a single node might invalidate almost all of
  the mappings" (W4). The jump hash paper gives a worked case: data split across 10 shards by
  `h(key) mod 10`, grown to 12, "would need to be completely rearranged", though "it is only
  necessary to move 1/6 of the data" to end up balanced across 12 (W29)
  `[verified: read in source]`.
- **Consistent hashing.** Karger and others define it informally as a hash function that "changes
  minimally as the range of the function changes" (W2). The property that matters is
  monotonicity: when buckets are added, an item may move from an old bucket to a new one, "but not
  from one old bucket to another" (W2). Dynamo's description of the ring: each node gets a random
  position; a key is hashed onto the ring and belongs to the first node clockwise; so "departure
  or arrival of a node only affects its immediate neighbors" (W1) `[verified: read in source]`.
- **Virtual nodes.** Dynamo names two faults of the basic ring: random positions give
  "non-uniform data and load distribution", and the scheme ignores differences in machine
  capacity. Its fix: "each node gets assigned to multiple points in the ring", called tokens (W1).
  The original paper already needed this: each bucket is "replicated" a number of times
  proportional to log(C) on the unit interval to get balance (W2). Cassandra states the benefits
  (a new node takes roughly equal data from the others; a dead node's load spreads over many) and
  the costs (more token neighbours means more failure combinations that lose availability for
  part of the ring; slower repair and other cluster-wide maintenance) (W4)
  `[verified: read in source]`.
- **A fixed number of partitions, moved whole.** Dynamo itself moved to this. Its "strategy 3"
  divides the hash space into Q equal partitions and gives each of S nodes Q/S of them; when
  membership changes, whole partitions change hands. The paper's reasons: with random tokens a
  joining node made others scan their stores to hand over key ranges, and bootstrapping "has
  taken almost a day to complete" in busy season; with fixed partitions "a partition can be
  relocated as a unit by simply transferring the file" (W1). Redis Cluster is the plainest
  example: 16384 hash slots, and "Adding or removing a node is abstracted into the same
  operation: moving a hash slot from one node to another" (W12). Citus fixes the shard count per
  table when it is distributed, then moves shard placements between workers (W19)
  `[verified: read in source]`.
- **The price of a fixed count.** Elasticsearch fixes the number of primary shards at index
  creation because routing is `hash(_routing) % num_primary_shards` (W13, W14). Its documentation
  explains why it does not offer N to N+1: shards are Lucene indices, and moving even a small
  share of documents out of one costs much more than in a key-value store, so it only splits each
  shard by a whole factor (W15). Dynamo notes the cost on its side: with strategy 3, "changing
  the node membership requires coordination" (W1) `[verified: read in source]`.
- **Ranges that split and merge automatically.** Bigtable: a table starts as one tablet and "is
  automatically split into multiple tablets" as it grows; the tablet server commits a split by
  recording the new tablet in the METADATA table; reads and writes "can continue while tablets are
  split and merged" (W3). CockroachDB splits a range in two when it reaches the default size, and
  merges small neighbours (W21). MongoDB starts a populated collection as one chunk and has a
  background balancer migrate ranges when shards differ by more than a threshold (W7, W9, W10).
  Spanner "automatically adds and removes split boundaries based on size and load" (W25)
  `[verified: read in source]`.
- **Splitting by load as well as size.** CockroachDB, Spanner and DynamoDB all split a busy range
  even when it is small (W22, W25, W28). DynamoDB picks the split point from "key distribution the
  partition has observed", which it says works better than splitting in the middle (W28)
  `[verified: read in source]`.
- **Jump consistent hash.** Needs no stored ring, but buckets must be numbered sequentially, so
  an arbitrary bucket cannot be removed; the authors say this makes it fit data storage more than
  web caching (W29) `[verified: read in source]`.

### 2.6 Skew and hot keys

- Hashing evens out keys, not traffic. Dynamo's design "assumes that even where there is a
  significant skew in the access distribution there are enough keys in the popular end" to spread
  load (W1). DynamoDB docs: a design that does not spread requests "can create 'hot' partitions
  that result in throttling" (W27). Their table of examples rates a status code with few values,
  a creation date rounded to a period, and a device ID where one device dominates as bad (W27)
  `[verified: read in source]`.
- Splitting cannot fix one hot key. DynamoDB paper: "a partition receiving high traffic to a
  single item or a partition where the key range is accessed sequentially will not benefit from
  split" (W28). CockroachDB: if 99% of traffic is for a single key, splitting it away "will not
  have a substantial impact" (W22). Spanner stops when "a split covers a single row" (W25).
  MongoDB: a chunk that represents a single shard key value cannot be split and becomes a "jumbo
  chunk" (W9) `[verified: read in source]`.
- Uneven tenants: Citus offers `isolate_tenant_to_new_shard` to give one tenant ID its own shard
  (W19, the function name appears in the trade-off table; its page was not read)
  `[verified: read in source]`.

### 2.7 What gets harder

- **Queries across partitions.** A query without the partition key goes to every shard. MongoDB:
  such "scatter/gather" queries make `mongos` "query all shards, wait for their responses" (W11).
  Vitess: without a suitable vindex, "VTGate would have to scatter the query to all shards"
  (W16). Citus needs the distribution column in joins and WHERE clauses for single-node queries
  (W19) `[verified: read in source]`.
- **Secondary indexes, per partition or global.** DynamoDB global secondary indexes are stored
  "separately from the data in its base table" in their own partitions (W27). Vitess's lookup
  vindex is a separate table mapping a column value to keyspace IDs, "informally referred to as
  cross-shard indexes", and "the lookup row is most likely not going to be in the same shard" as
  the row it points to; the price is "an extra write to the lookup table" (W16). The per-partition
  form is implicit in Vitess's note that each MySQL shard still needs its own ordinary indexes
  (W16). The terms "local index" and "global index" as a pair were not read in a primary source
  here `[verified: read in source]` for the quoted parts, `[unverified: memory]` for the naming.
- **Transactions across partitions.** Vitess mentions two-phase commit as the price its
  "consistent lookup" vindex avoids (W16). Citus runs two-phase commit for writes to reference
  tables (W19). Redis Cluster allows multi-key commands only when all keys hash to the same slot,
  and offers hash tags to force that (W12). The mechanism of two-phase commit was not researched
  here; it belongs to another page `[verified: read in source]` for the quoted parts.
- **Keeping related rows together.** Citus co-location places shards of related tables that share
  a distribution column on the same node so joins stay on one node (W19). Spanner interleaves
  child rows with their parent row in the same split (W25). Redis hash tags: only the substring
  between braces is hashed (W12) `[verified: read in source]`.

### 2.8 Failure modes seen in these sources

- A hot partition throttles or slows requests while the rest of the fleet idles (W27, W28).
- "Throughput dilution": DynamoDB once divided a partition's allotted throughput equally among
  its children on a size split, so the hot part could have "less available performance than it
  did before the split"; the paper says this led customers to over-provision (W28).
- The routing map as a point of failure: DynamoDB's request routers cached table routing, with a
  cache hit rate of about 99.75%, and a fleet of routers starting with empty caches all hit the
  metadata service at once, which "could make the system unstable" (W28). The 2015 event in
  `talks-and-incidents.md` is the same shape.
- Vnodes raise the odds of some range being unavailable when several nodes fail (W4).
- A split the system cannot make: jumbo chunks in MongoDB (W9).

All `[verified: read in source]`.

---

## 3. Numbers

Every figure below was read in the source text on 2026-12-24. Year is the source's year.

| Figure | What it measures | Source | Year |
|---|---|---|---|
| 16384 | Hash slots in Redis Cluster's key space; also the upper limit on master nodes. "the suggested max size of nodes is on the order of ~ 1000 nodes" | W12 | spec as served 2026 |
| `CRC16(key) mod 16384` | Redis slot function; 14 of the 16 CRC bits are used | W12 | same |
| 100 to 200 MB | Default size at which a Bigtable table is split into tablets ("each approximately 100-200 MB in size by default") | W3 | 2006 |
| ten to a thousand | Tablets per Bigtable tablet server, "typically" | W3 | 2006 |
| 3 and up to 6 | Network round trips for a Bigtable client to find a tablet with an empty cache, and with a stale cache | W3 | 2006 |
| 128 MB, about 1 KB | Limit on METADATA tablet size, and memory per METADATA row; the paper says three levels then address 2 to the power 34 tablets. The exponents were flattened in extraction ("234 tablets (or 261 bytes"); check against the PDF | W3 | 2006 |
| 512 MiB (536870912 bytes) | CockroachDB default `range_max_bytes`, the size at which a range is split. Default `range_min_bytes` is 128 MiB | W24 | docs v26.4, 2026 |
| 2500 queries per second | CockroachDB default `kv.range_split.load_qps_threshold`, above which a range becomes eligible for a load-based split | W22 | same |
| 2 to the power 36 ranges, 4 EiB | What CockroachDB's two-level meta index can address "by default". The page's arithmetic uses 2 to the power 26 bytes (64 MiB) per range, which differs from the 512 MiB default above | W21 | same |
| 128 megabytes | MongoDB default range (chunk) size | W9 | manual 9.0, 2026 |
| 384 MB | Data-size difference between two shards (three times the range size) before MongoDB's balancer migrates | W10 | same |
| one at a time | A MongoDB shard takes part in at most one migration at once; a cluster of n shards runs at most n/2 at once | W10 | same |
| 1024 | Elasticsearch limit on shards per index (a safety limit, changeable by a system property). Default number of primary shards is 1 | W14 | current docs, 2026 |
| 1/N-th | Share of keys consistent hashing relocates "when growing the number of shards from N to N+1", as Elasticsearch's docs put it | W15 | guide 8.19 |
| 1/6 | Share of data that must move to go from 10 balanced shards to 12 | W29 | 2014 |
| 0.0316 standard error at 1000 points per bucket | Spread of key-space share per bucket for the Karger ring; 0.0997 at 100 points, 0.315 at 10, 0.998 at 1. At 1000 points about 1% of buckets are at least 8% larger or smaller than average | W29 (its own measurement) | 2014 |
| "thousands of bytes of storage per candidate shard" | Memory the ring needs per bucket for a fairly even spread, per the jump hash authors | W29 | 2014 |
| 256, then 16 | Cassandra's default tokens per node: 256 in 2.x with random allocation (W4); the configuration page read lists "Default Value: 16" for `num_tokens`, and also says that if left unspecified Cassandra uses 1 token for legacy compatibility (W5) | W4, W5 | docs as served 2026 |
| up to 2 * (RF - 1) | Additional ring neighbours each extra token introduces | W4 | same |
| S = 30 nodes, N = 3 | The system size and replica count Dynamo used to compare its three partitioning strategies | W1 | 2007 |
| 20% and 10% | Dynamo's "imbalance ratio" (share of nodes whose load is more than 15% from the average) at low load and at high load, over 24 hours | W1 | 2007 |
| "almost a day" | Time a Dynamo node took to bootstrap under strategy 2 in busy season | W1 | 2007 |
| three orders of magnitude | Reduction in membership information per node, strategy 3 against strategy 1 | W1 | 2007 |
| 3,000 read units and 1,000 write units per second | Designed maximum capacity of one DynamoDB partition. One read unit is one strongly consistent read a second of an item up to 4 KB; one write unit is one write a second of an item up to 1 KB | W27 | docs as served 2026 |
| 3200 WCU gives four partitions of 800; 6000 WCU gives eight of 750 | The 2022 paper's worked example of the original design, assuming a 1000 WCU maximum per partition | W28 | 2022 |
| about 99.75 percent | Cache hit rate of DynamoDB request routers on table routing information, original design | W28 | 2022 |
| "in the order of minutes" | How long a DynamoDB partition split usually takes | W28 | 2022 |
| 50 MB "in a few seconds" | Expected time to move a Spanner directory | W26 | 2012 |
| hundreds of shards | "some Vitess users have hundreds of shards in some keyspaces" | W17 | docs v24.0 |
| 1-10k and 1-1M+ | Citus's stated tenant counts for schema-based and row-based sharding | W19 | docs as served 2026 |

### Derived arithmetic `[derived]`

- **Modulo, N to N+1.** With a uniform hash `h`, a key keeps its bucket only if
  `h mod N = h mod (N+1)`. Over one full cycle of N(N+1) hash values, exactly N satisfy this
  (the values 0 to N-1). So the share that stays is 1/(N+1) and the share that moves is N/(N+1).
  For 10 to 11 machines, 10/11, about 91%, of keys move. Consistent hashing moves about 1/11,
  about 9%.
- **Modulo, 10 to 12** (the jump paper's case). Values 0 to 59 form one cycle; only 0 to 9 keep
  their bucket, so 1/6 stays and 5/6, about 83%, moves, against the 1/6 that must move (W29).
  The paper says "completely rearranged"; the arithmetic says five sixths.
- **Redis slots per node.** 16384 slots over 6 masters is about 2731 each; adding a seventh needs
  about 2341 slots (one seventh) moved to it.
- **Bigtable tablets in a terabyte.** At 100 to 200 MB a tablet, 1 TB is about 5,000 to 10,000
  tablets.
- **CockroachDB ranges in a terabyte.** At 512 MiB a range, 1 TiB is 2,048 ranges at most size.

---

## 4. Disagreements and open questions

- **"Consistent hashing" means different things.** Karger's and Dynamo's sense is a ring with
  random points. Elasticsearch's split page says its routing shards are a hashing space "to
  distribute documents across shards with consistent hashing" (W15), yet its routing is a hash
  modulo a fixed count (W13). Dynamo's own final scheme (strategy 3) is closer to fixed
  partitions than to the ring it is famous for (W1). The page should name the mechanism, not
  only the label.
- **Elasticsearch routing changed.** For indices created from 9.4.0 the formula is
  `hash(_routing) % num_primary_shards`; older indices use a formula with
  `number_of_routing_shards` (W13, W14). The split rationale was read on the 8.19 guide, which
  is no longer updated (W15). Whether the current docs keep that rationale was not checked.
- **MongoDB initial chunks.** The hashed sharding page says that from 8.0 an empty hashed
  collection gets 1 chunk per shard (W8); the chunks page says 2 chunks per shard (W9). Do not
  quote either number.
- **Cassandra `num_tokens`.** "Default Value: 16" and "default of 1 token" when unspecified
  appear in the same entry (W5). Likely the shipped file sets 16; not confirmed.
- **CockroachDB range size.** The meta-range capacity arithmetic assumes 64 MiB ranges while the
  configured default is 512 MiB (W21, W24).
- **CockroachDB hash-sharded bucket count.** The examples show 16 buckets; the default of the
  cluster setting was not read as a stated number.
- **DynamoDB's hash function and whether a partition holds a range of hashes.** The docs say
  only "an internal hash function" (W27); the paper says partitions hold a contiguous part of the
  key range (W28). That the range is over hashed keys is my reading `[derived]`, not a sentence
  read.
- **Not verified:** that replicas do not add write capacity (previous page's claim); the terms
  "local" and "global" secondary index outside DynamoDB; rendezvous hashing (mentioned in W29,
  passage not read); how two-phase commit works.
- Figures 6 to 8 of the Dynamo paper, and every diagram in the documentation pages, were not
  seen.

---

## 5. Further reading picks

1. **Dynamo paper, sections 4.2 and 6.2** (W1). About three pages of a 16-page paper. The ring,
   virtual nodes, and then the honest account of why they moved to fixed equal partitions.
2. **Redis Cluster specification, "Key distribution model" and "Redirection and resharding"**
   (W12). A few screens. The simplest complete design: fixed slots, a map, and two redirect
   replies.
3. **Bigtable paper, sections 2 and 5.1 to 5.2** (W3). About two pages. Range partitioning, a
   location hierarchy and splitting, from the system later ones copied.
4. **DynamoDB 2022 paper, section 4** (W28). About three pages of twelve. What a hash-partitioned
   service learned about hot partitions over ten years.
5. **Jump consistent hash paper, introduction** (W29). Two pages. The clearest short statement of
   why modulo fails, with a five-line alternative.
6. **Elasticsearch, "Why doesn't Elasticsearch support incremental resharding?"** (W15). Three
   paragraphs. A reasoned case for a fixed partition count.

---

## 6. Quotations for checking (not for the page)

Each is under 25 words and was copied from the text read.

- W1: "departure or arrival of a node only affects its immediate neighbors and other nodes remain
  unaffected."
- W1: "instead of mapping a node to a single point in the circle, each node gets assigned to
  multiple points in the ring."
- W1: "a partition can be relocated as a unit by simply transferring the file"
- W2: "a consistent hash function is one which changes minimally as the range of the function
  changes."
- W2: "an item may move from an old bucket to a new bucket, but not from one old bucket to
  another."
- W3: "The row range for a table is dynamically partitioned. Each row range is called a tablet"
- W3: "As a table grows, it is automatically split into multiple tablets, each approximately
  100-200 MB in size by default."
- W4: "In this naive scheme, however, adding a single node might invalidate almost all of the
  mappings."
- W8: "the chunk with an upper bound of MaxKey receives the majority incoming writes."
- W9: "The default range size in MongoDB is 128 megabytes."
- W12: "The cluster's key space is split into 16384 slots"
- W12: "moving a hash slot from one node to another."
- W14: "This setting can only be set at index creation time."
- W15: "Consistent hashing only requires 1/N-th of the keys to be relocated when growing the
  number of shards from N to N+1."
- W16: "In the absence of a Secondary Vindex, VTGate would have to scatter the query to all
  shards."
- W19: "it hashes the value of the distribution column in the row, and checks which shard's
  range contains the hashed value."
- W21: "As soon as a range reaches the default range size, it splits into two ranges."
- W25: "Spanner automatically adds and removes split boundaries based on size and load"
- W27: "Every partition in a DynamoDB table is designed to deliver a maximum capacity of 3,000
  read units per second and 1,000 write units per second."
- W28: "The split point in the key range is chosen based on key distribution the partition has
  observed."
- W29: "it is only necessary to move 1/6 of the data stored in the 10 shards in order to end up
  with the data balanced among 12 shards."

---

## 7. Could not source

- **Karger and others, publisher's copy** (W30): the ACM Digital Library robots file disallows
  named AI clients, so it was not fetched. The author-hosted copy (W2) was read and is the copy
  to name in the ledger.
- **Figma, "How Figma's databases team lived to tell the scale"**: the site's robots file
  disallows named AI clients. Not fetched. Supports no claim. (Logged in
  `talks-and-incidents.md`.)
- **Instagram, "Sharding & IDs at Instagram"**: the host did not answer (timed out twice), and
  the platform that serves it disallows named AI clients in its robots file. Not read. Supports
  no claim.
- **Designing Data-Intensive Applications** (W31): paid; `model memory` only; supports no claim.
- **No primary source was read** for: the pairing of "local" and "global" secondary indexes as
  general terms; rendezvous hashing; how cross-partition transactions commit (two-phase commit);
  a measured figure for how much data moved in a real node addition (the sources give the
  theoretical share, 1/N-th, and Dynamo's "almost a day" bootstrap, but no measured share).
- **No figure was found** for a typical number of virtual nodes other than Cassandra's 256 and
  16, nor for a DynamoDB partition's storage size limit (the pages read give throughput limits
  only).
