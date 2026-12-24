# Fact check 1: `partitioning`

Page: `content/blocks/partitioning.md` ("How is data split across machines?"), with the
three pictures in `content/assets/partitioning/`. Checked 2026-12-24.

**Verdict: FAIL**

One claim is `not supported`. It is not a fact about partitioning: it is a statement the
ledger makes about itself. The "Our own reasoning" list says the sentence "a hash does not
spread requests" is ours, and three listed sources state the fact, two of them not credited
in that bullet (claim 114). The fix is one replacement bullet, given below. Nothing else
blocks a pass. Twenty-one claims need a wording fix, and every fix is written out. One
three-word product description could not be found in the pages read and can be deleted.
All arithmetic and all three pictures were recomputed and hold. No claim rests on a source
marked `could not access`.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 78 |
| supported with a wording fix | 21 |
| not supported | 1 |
| could not verify | 1 |
| own inference (labelled, reasoning holds) | 20 |
| Total | 121 |

## How the check was done

Every source in the ledger was downloaded again with a plain command-line request and read
as extracted text (`w3m` for pages, `pdftotext` for PDFs). No summarising tool was used.
The research notes were used only to find passages. The robots file of every host was read
first. None refuses AI clients for the paths used: the two personal or project hosts that
serve the Dynamo and Karger copies have no rule against those paths, Elastic's file allows
the `current` and `8.19` reference paths by name, and Cockroach Labs' file names AI clients
only to allow them. No request was refused, so nothing was worked around. Sources the notes
mark `could not access` (the publisher's copy of Karger's paper, Figma's and Instagram's
posts, the paid book) were not fetched.

Short names used below: DYN (Dynamo paper, 2007), KAR (Karger and others, 1997), BT
(Bigtable paper), CASS (Cassandra documentation, "Dynamo"), MH, MC, MB, MR, MK (MongoDB
manual: hashed sharding, chunks, balancer, router, shard keys), RED (Redis Cluster
specification), ES (Elastic index settings), ES819 (Elastic 8.19 split index page), VX
(Vitess vindexes), CIT (Citus concepts), CRS and CRZ (CockroachDB load-based splitting and
replication controls), SPN (Spanner schemas overview), DDG (the three DynamoDB guide
pages), DDP (DynamoDB paper, 2022), LV (Lamping and Veach, 2014), VT (Vitess talk
transcript), N21 and N23 (Notion posts), D17 and D23 (Discord posts), SLK (Slack post), AWS
(the AWS summary).

## The fixes that matter most

1. **Claim 114, the only blocker.** In the "Our own reasoning" list, replace the bullet
   that begins "The sentence that a hash does not spread requests" with:

   > - The wording that a hash spreads keys and not requests. The fact is the sources':
   >   Dynamo's paper says even keys give even load only if access is not highly skewed,
   >   DynamoDB's guide warns against one heavily requested key value, and the DynamoDB
   >   paper says hot partitions come from traffic to a few items.

2. **Claim 30.** DynamoDB's guide says a set of items with one partition key can be spread
   over as many partitions as needed. Replace "so one query can read a stretch of them from
   a single partition" with "so one query can read a stretch of them in order", and
   "stored together" with "kept close together".

3. **Claims 49 and 97.** Karger's paper, in the author's copy, has no ring. Its
   construction maps buckets and items to the unit interval and gives an item to the
   closest bucket point. The words ring, circle and clockwise do not occur in it. The ring
   is how DYN section 4.2 and LV's related work describe Karger's scheme. Replace "calls
   such a rule" with "named the idea", and "Karger's ring is one." with "The ring is one."

4. **Claim 116.** Notion states the 15 and the 5. Replace the bullet "The 2,048 ranges in
   a tebibyte, and dividing 480 by 32 and by 96." with: "The 2,048 ranges in a tebibyte,
   and the 4 hours 51 minutes. The divisions of 480 are written out by us; Notion states
   the 15 and the 5."

5. **Claims 39 and 91, two headings that say more than the text under them.** Replacements
   in the table.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The key you split by decides which requests touch one machine and which touch all | Summary, short version | own inference | Listed as ours, with the fact credited to VT. Holds: VT, MR | |
| 2 | Partitioning is also called sharding | Short version | supported | MH and MR use "shard"; LV introduction: "splitting data into a set of shards" | |
| 3 | A rule turns a key into a piece, by ranges of the key or by a hash of it | Short version | supported | BT section 2 "Rows"; DDG partitions page | |
| 4 | A request that names the key goes to one machine; one that does not must ask every machine | Short version | supported | VT: without the sharding key "it sends it to all shards, gathers the results"; MR: "mongos must query all shards" | |
| 5 | The key is very hard to change later | Short version | own inference | Listed as ours, from Slack and Notion. Holds: SLK "it was challenging to split shards and move teams" | |
| 6 | `minutes: 13` | Front matter | supported | 2,672 words of prose above "Sources" by the rule in `docs/writing-standard.md`; 2,672 ÷ 200 = 13.4 | |
| 7 | A machine is four resources, and the first to run out sets its limit | Before you read | supported | `content/blocks/one-machine.md`, short version | |
| 8 | An index finds a row by its key without reading the whole table | Before you read | supported | `content/blocks/how-databases-work.md`, short version | |
| 9 | Step 14, replication: every copy applies every write, so copies add room for reads only | Before you read | supported | `content/blocks/replication.md`, "What it costs"; step 14 in `docs/topic-map.md`. See link findings | |
| 10 | Copies do not lift the limit on writes | In plain words | supported | Same passage | |
| 11 | The DynamoDB paper: a table is divided to handle its throughput and its storage | In plain words | supported | DDP section 3: "divided into multiple partitions to handle the throughput and storage requirements of the table" | |
| 12 | The paper is from 2022; DynamoDB is a database service of AWS | In plain words | supported | DDP title page, USENIX ATC 2022 | |
| 13 | Names: partition (DynamoDB), shard (MongoDB, Elasticsearch), tablet (Bigtable), range (CockroachDB), hash slot (Redis Cluster) | In plain words | supported | DDG; MH; ES; BT section 2; CRS; RED "Key distribution model" | |
| 14 | Elasticsearch is "the search engine" | In plain words | could not verify | Neither Elastic page read says it. ES819 says only that shards have a "search-oriented data structure". General knowledge, unimportant | Replace "the database MongoDB and the search engine Elasticsearch" with "the database MongoDB and in Elasticsearch" |
| 15 | One field, the partition key, decides where a row lives; a rule gives the partition and a map gives the machine | In plain words | supported | DDG partitions page; RED "Key distribution model" and "MOVED Redirection" | |
| 16 | Picture 1 and its alt text: customer 42 goes to machine B alone; all late orders go to A, B and C | Picture 1 | own inference | Labelled "Our own drawing". The file's labels, title and description agree with the alt text and with claim 4 | |
| 17 | Discord is a chat service | In plain words | supported | D17's own summary line: "store all chat history forever" | |
| 18 | At Discord each partition of the message store was held on three machines | In plain words | supported | D17 closing section: "a 12 node cluster with a replica factor of 3"; D23: "replicated across three nodes" | |
| 19 | Bigtable keeps rows in key order; each stretch of neighbouring keys is a unit placed on a machine; Google's 2006 paper | Range | supported | BT section 2: "maintains data in lexicographic order by row key", "the unit of distribution and load balancing"; OSDI 2006 | |
| 20 | The rule is a list of boundaries | Range | supported | BT 5.1: a tablet's location is stored under its table identifier "and its end row" | |
| 21 | A read of a short range typically needs only a small number of machines | Range | supported | BT section 2, same paragraph | |
| 22 | A key that only grows sends every insert to the last range | Range | supported | SPN "Choose a primary key": "you always insert at the end of your key space"; MH: that chunk "receives the majority incoming writes" | |
| 23 | Spanner's documentation: such inserts go to a single server | Range | supported | SPN: "your inserts go to a single server, creating a hotspot" | |
| 24 | MongoDB's manual: this reduces or removes the advantage of spreading writes | Range | supported | MH "Hashed vs Ranged Sharding": "reduces or removes the advantage of distributed writes" | |
| 25 | A hash function gives a number that looks random, the same for the same key | Hash | supported | DDG partitions page describes the use; the definition is standard | |
| 26 | DynamoDB: the key goes into an internal hash function, whose output picks the partition | Hash | supported | DDG partitions page: "as input to an internal hash function. The output value from the hash function determines the partition" | |
| 27 | MongoDB recommends a hashed key for fields that only grow | Hash | supported | MH: "Hashed keys are ideal for shard keys with fields that change monotonically" | |
| 28 | Neighbours are unlikely to share a partition; a range query is more likely to go to every shard | Hash | supported | MH: close values "are unlikely to be on the same chunk or shard", "more likely to perform Broadcast Operations" | |
| 29 | Picture 2: by range A holds 1 to 3, B 4 to 6, C 7 to 9; read of 4 to 6 touches B only; new keys 10 to 12 go to C. By hash the read touches all three | Picture 2 | own inference | Labelled "Our own drawing", hash placement "made up". Redone from the file: by hash A holds 2, 6, 7; B holds 1, 5, 9; C holds 3, 4, 8. Each of the nine keys appears once in each half. Keys 4, 5 and 6 are on C, B and A, so the read touches all three. The blue outline marks 4, 5 and 6 in both halves | |
| 30 | In DynamoDB, items with one partition key are stored together, sorted by a second field, so one query reads a stretch of them from a single partition | Hash | supported with a wording fix | DDG partitions page: DynamoDB "tends to keep items which have the same value of partition key close together and in sorted order by the sort key", and "will automatically split your item collection over as many partitions as required" | Replace the sentence with: "In DynamoDB, items with the same partition key are kept close together, sorted by a second field, so one query can read a stretch of them in order." |
| 31 | The sources put the map in three places | The map | own inference | Listed as ours. No source lists the three together: DYN section 4.5 gives two (a load balancer, or a partition-aware client), RED gives the redirect | |
| 32 | MongoDB's router caches the map from configuration servers | The map | supported | MR: "caching the metadata from the config servers" | |
| 33 | Redis Cluster: a slot; a node that does not own it does not pass the request on, replies `MOVED` naming the owner, and the client sends again | The map | supported | RED: "nodes don't proxy commands"; "MOVED Redirection" | |
| 34 | Bigtable's library caches locations | The map | supported | BT 5.1: "The client library caches tablet locations" | |
| 35 | Dynamo is Amazon's earlier key-value store; the paper is from 2007 | The map | supported | DYN title and SOSP 2007 footer; DDP "History": "its predecessor Dynamo" | |
| 36 | The Dynamo paper says the client library skips a forwarding step | The map | supported with a wording fix | DYN section 4.5: "can achieve lower latency because it skips a potential forwarding step" | Replace "says this skips a forwarding step" with "says this can skip a forwarding step" |
| 37 | A stale map is corrected when a wrong guess is made; a Redis node answers `MOVED` again | The map | supported | RED: "the destination node will reply again with a MOVED error"; BT 5.1 on incorrect cached locations | |
| 38 | That costs one more trip and does not stop the request reaching the wrong machine first | The map | own inference | Listed as ours. Holds from RED | |
| 39 | Heading: "Hash modulo N moves nearly every key when N changes" | Modulo | supported with a wording fix | The text shows 75% for 3 to 4 and covers only one machine added. Doubling N moves half the keys, so "when N changes" says too much. CASS: "adding a single node might invalidate almost all of the mappings" | Replace the heading with: "### Hash modulo N moves most keys when a machine is added" |
| 40 | The plainest rule: hash mod N | Modulo | supported | CASS "Consistent Hashing using a Token Ring"; LV introduction | |
| 41 | The table: mod 3 and mod 4 of hashes 0 to 11, and which stay | Modulo | own inference | Labelled "The arithmetic is ours". Redone: mod 3 is 0 1 2 0 1 2 0 1 2 0 1 2; mod 4 is 0 1 2 3 0 1 2 3 0 1 2 3; they agree only at hashes 0, 1 and 2 | |
| 42 | Nine of twelve keys move, 75% | Modulo | own inference | 9 ÷ 12 = 0.75 | |
| 43 | Both rows repeat every 12 hashes, so the share holds for any large, evenly spread set | Modulo | own inference | 3 and 4 share no factor, so the pair of remainders repeats every 12 | |
| 44 | 25% is the least that can move; the other 50% travel between old machines | Modulo | own inference | Listed as ours. Hashes 3, 7 and 11 go to the new machine (3 of 12); the other six movers go between old machines (6 of 12). The principle is credited to LV: "it is only necessary to move 1/6 of the data" for 10 to 12 | |
| 45 | N to N + 1: rows repeat every N × (N + 1) hashes, only the first N keep their place, so 1 in N + 1 stays | Modulo | own inference | Listed as ours. Checked: h mod N = h mod (N + 1) forces the quotient by N to be a multiple of N + 1, which inside one period means h is below N | |
| 46 | From 10 to 11 machines, 10 ÷ 11 = 91% move | Modulo | own inference | 0.909 | |
| 47 | The ring: random positions; in Dynamo a key belongs to the first machine clockwise from its hash | Three rules | supported | DYN 4.2: "walking the ring clockwise to find the first node with a position larger than the item's position" | |
| 48 | A new machine takes over only the keys between the previous position and its own; the paper says arrival or departure affects only neighbours | Three rules | supported with a wording fix | Direction is right. DYN 4.2: "each node becomes responsible for the region in the ring between it and its predecessor node"; "departure or arrival of a node only affects its immediate neighbors". "The previous position" does not say whose | Replace "between the previous position and its own" with "between the machine before it and itself" |
| 49 | A 1997 paper by Karger and colleagues calls such a rule consistent hashing: a key may move to a new machine, never between two old ones | Three rules | supported with a wording fix | KAR abstract: "a special kind of hashing that we call consistent hashing". KAR 4.1: an item "may move from an old bucket to a new bucket, but not from one old bucket to another". KAR 4.2 uses the unit interval and the closest point, not a ring. Year from DYN reference 10 | Replace "calls such a rule" with "named the idea" |
| 50 | The ring does not make shares equal, because random positions leave unequal gaps | Three rules | supported | DYN 4.2: random positions lead "to non-uniform data and load distribution"; 6.2: "the ranges vary in size" | |
| 51 | Dynamo's answer is many positions per machine | Three rules | supported | DYN 4.2: "each node gets assigned to multiple points in the ring" | |
| 52 | Cassandra's documentation calls them vnodes, for virtual nodes, and says a new machine takes roughly equal data from the others | Three rules | supported with a wording fix | CASS: "Virtual Node (or vnode)"; "accepts approximately equal amounts of data from other nodes". But the name is Dynamo's: DYN 4.2 "the concept of 'virtual nodes'", and CASS says "The Dynamo paper advocates for the use of 'virtual nodes'" | Replace the two sentences with: "Dynamo's answer is to give each machine many positions, its **virtual nodes** (vnodes in the database Cassandra). Cassandra's documentation says a new machine then takes roughly equal data from the others." |
| 53 | Redis Cluster uses 16384 slots; a key's slot never changes; a separate map gives the owner | Three rules | supported | RED: "split into 16384 slots"; the slot is CRC16 of the key mod 16384 | |
| 54 | The constant is larger than any likely number of machines | Three rules | supported | RED: 16384 is the upper limit on master nodes and the suggested size is about 1000 | |
| 55 | The specification treats adding and removing a machine as one operation: moving slots | Three rules | supported | RED "Live reconfiguration": "abstracted into the same operation: moving a hash slot from one node to another" | |
| 56 | 12 slots on three machines, four each; a fourth takes one from each: 3 ÷ 12 = 25% | Three rules | own inference | Listed as ours. 12 ÷ 3 = 4; after the move each of four machines owns 3 | |
| 57 | Picture 3: 9 of 12 keys move under modulo, 3 of 12 with fixed slots | Picture 3 | own inference | Labelled "Derived on this page". Every key redone from the values drawn. Modulo: the "mod 3" row is 0 1 2 0 1 2 0 1 2 0 1 2 and the "mod 4" row is 0 1 2 3 0 1 2 3 0 1 2 3; hashes 3 to 11 change, nine keys, and exactly those nine are drawn dashed; three of them (3, 7, 11) go to machine 3 and six go between old machines, so "Most go old to old" holds. Fixed slots: owners before are 0 0 0 0 1 1 1 1 2 2 2 2 and after are 0 0 0 3 1 1 1 3 2 2 2 3; slots 3, 7 and 11 change, all to machine 3, and exactly those three are outlined. Title, description and alt text agree | |
| 58 | A Bigtable table starts as one range and is split automatically as it grows | Three rules | supported | BT section 5: "Initially, each table consists of just one tablet. As a table grows, it is automatically split" | |
| 59 | The split is a change to the map | Three rules | own inference | Listed as ours and credited in words to BT. BT 5.2: the server "commits the split by recording information for the new tablet in the METADATA table". Holds | |
| 60 | MongoDB's background balancer migrates ranges from a fuller shard to an emptier one | Three rules | supported | MB: "a background process"; a round starts on the difference between "the shard with the most data" and "the shard with the least data"; "migrates the data one range at a time" | |
| 61 | A new machine receives whole ranges | Three rules | own inference | Listed as ours and credited in words to MB. Holds. MB also allows moving a sub-range of a chunk, which is still a range | |
| 62 | Sugu Sougoumarane, a creator of Vitess, a sharding layer for MySQL, said in a 2018 talk that the router sends a query without the key to all shards and gathers the results | Costs | supported | VT: "essentially a sharding middleware for currently MySQL"; "it sends it to all shards, gathers the results"; the page names him co-creator; QCon San Francisco 2018 | |
| 63 | His order example: an order belongs to a user and a merchant and lives with one; a merchant's orders then ask every shard | Costs | supported | VT: "order is going to live with user"; "a scatter query through all the user shards" | |
| 64 | Vitess documents a separate lookup table; it costs an extra write; its row is most likely not on the same shard | Costs | supported | VX: "implemented as a MySQL lookup table"; "an extra write to the lookup table"; "most likely not going to be in the same shard" | |
| 65 | A transaction on one machine rests on that machine's log; two partitions have two logs and either can fail alone | Costs | supported | First half: `content/blocks/transactions.md`. Second half is listed as ours and holds | |
| 66 | Redis Cluster allows a multi-key command only when all keys are in one slot | Costs | supported | RED "Implemented subset": "all of the keys involved in the operation hash to the same slot" | |
| 67 | Vitess and Citus name two-phase commit; Citus spreads PostgreSQL over machines | Costs | supported | VX: "which traditionally require 2PC"; CIT: "two-phase commits (2PC)"; CIT "Nodes" | |
| 68 | The key was chosen for the queries you had | Costs | own inference | Listed as ours. Holds | |
| 69 | Slack wrote in 2020 that it had split by customer workspace | Costs | supported | SLK, dated 1 December 2020: "partitioned and scaled horizontally by workspace id" | |
| 70 | Large customers then outgrew the largest hardware | Costs | supported with a wording fix | SLK "Scale limits": "their designated shard reached the largest available hardware and we were regularly hitting the limits". Reached, not outgrew | Replace "Large customers then outgrew the largest hardware" with "Large customers' shards then reached the largest hardware" |
| 71 | Features that cross workspaces did not fit; a few machines ran hot while most were underused | Costs | supported | SLK "Stuck to one data model" and "Hot spots" | |
| 72 | Whether and when to split is a later decision page | Costs | supported | `docs/topic-map.md`, step 30, `shard-a-database` | |
| 73 | 16384 slots, as served December 2026 | Rough numbers | supported | RED | |
| 74 | "Size at which a range is split, by default": 100 to 200 MB; 128 MB; 512 MiB | Rough numbers | supported with a wording fix | Only CRZ gives a split point: `range_max_bytes`, "When a range reaches this size, CockroachDB will split it", default 512 MiB. BT: tablets are "each approximately 100-200 MB in size by default". MC: "The default range size in MongoDB is 128 megabytes". Versions 9.0 and v26.4 confirmed on the pages | Replace the first cell with "Default size of a range" and the figures with "100 to 200 MB; 128 MB; at most 512 MiB" |
| 75 | One partition is designed for at most 1,000 write units a second; a unit is one write a second of an item up to 1 KB | Rough numbers | supported | DDG key design page, both sentences | |
| 76 | 480 partitions on 32 machines, Notion, 2021 | Rough numbers | supported | N21, dated 6 October 2021: "480 logical shards evenly distributed across 32 physical databases" | |
| 77 | 1,024 × 1,024 = 1,048,576 MiB; ÷ 512 = 2,048 ranges | Rough numbers | supported with a wording fix | Arithmetic right and listed as ours. 512 MiB is the largest a range gets, so 2,048 is the fewest | Replace "At 512 MiB a range, that is 1,048,576 ÷ 512 = 2,048 ranges." with "At 512 MiB a range at most, that is at least 1,048,576 ÷ 512 = 2,048 ranges." |
| 78 | So the map has thousands of entries and is itself data to store and find | Rough numbers | own inference | Follows from claim 77; BT 5.1 stores locations in a table of their own | |
| 79 | Notion: 480 lets machines be added while shares stay equal | Rough numbers | supported | N21: "flexibility to add or remove physical hosts while preserving uniform shard distribution" | |
| 80 | In 2023 Notion went from 32 machines to 96 by moving whole partitions; 15 a machine before, 5 after | Rough numbers | supported | N23, dated 17 July 2023: "Earlier this year"; "from 32 to 96 machines"; "from having 15 schemas per shard to 5". N21: "15 per database". Both quotients are Notion's own figures | |
| 81 | No passage we read gives a measured share of data moved when a real system added a machine | Rough numbers | supported | Searched DYN 6.2, LV, N23, D23, SLK, RED, CASS. LV's "0.1%" is a property of its algorithm, not a measurement of a system. ES819's "1/N-th" is a general statement | |
| 82 | A hash spreads keys evenly; it does not spread requests, because every request for one key goes to one partition | How it fails 1 | supported | DYN 6.2: uniform keys give uniform load "assuming the access distribution of keys is not highly skewed". DDG workload page: avoid "one 'hot' (heavily requested) partition key value". DDP section 4: hot partitions "arose in applications that had traffic going consistently towards a few items". See claim 114 | |
| 83 | DynamoDB's documentation: uneven requests create hot partitions, which are throttled: requests above the partition's limit are refused | How it fails 1 | supported with a wording fix | DDG workload page: "can create 'hot' partitions that result in throttling". The meaning of throttling is not in the guide pages; it is DDP section 4: "reads and writes being rejected, called throttling", with throughput "enforced at a partition level" | In the ledger row for the DynamoDB paper, replace "a single hot item not helped by a split" with "what throttling means; a single hot item not helped by a split" |
| 84 | Discord, 2023: one busy channel's recent messages were one partition; its traffic slowed the machines holding it and every query they served | How it fails 1 | supported with a wording fix | D23, dated 6 March 2023: "One channel and bucket pair received a large amount of traffic"; "all queries to the nodes that serve the hot partition suffer latency increases". The post does not say the bucket was the recent one | Replace "One busy channel's recent messages were one partition." with "One busy channel's messages for one time window were one partition." |
| 85 | The DynamoDB paper: a partition with heavy traffic to a single item will not benefit from a split | How it fails 1 | supported | DDP "Splitting for consumption" | |
| 86 | CockroachDB's documentation says the same where one key takes 99% of the traffic | How it fails 1 | supported | CRS "Balance factor": "if 99% of the traffic is for a single key, splitting it apart ... will not have a substantial impact on performance" | |
| 87 | Discord changed database and still put a service in front that merges identical requests | How it fails 1 | supported | D23: "Hot partitions can still be a thing in ScyllaDB"; "request coalescing" | |
| 88 | In its 2017 account Discord first keyed messages by channel, so one channel was one partition and grew for ever | How it fails 2 | supported | D17, dated 13 January 2017: primary key "(channel_id, message_id)"; a channel "can exist for years and perpetually grow in size" | |
| 89 | Cassandra, its database then, warned about partitions over 100 MB | How it fails 2 | supported | D17: "warnings in the logs telling us that partitions were found over 100MB" | |
| 90 | Discord added a window of about ten days to the key; a quiet channel must query several windows | How it fails 2 | supported | D17: "about 10 days of messages within a bucket"; "rarely active Discords will have to query multiple buckets". The post's "Discords" are servers; the page's "channel" is a fair reading | |
| 91 | Heading: "The map fails, and every partition with it" | How it fails 3 | supported with a wording fix | AWS gives an error rate of "approximately 55%", not all requests. What it does say is that servers "uninvolved in the original network disruption" also became unavailable | Replace the heading with: "### The map fails, and healthy partitions with it" |
| 92 | AWS published a summary of a DynamoDB disruption that began on a Sunday, 20 September | How it fails 3 | supported | AWS, first sentence: "Early Sunday morning, September 20" | |
| 93 | The passages we read do not state the year | How it fails 3 | supported | The whole page was searched, text and markup: it gives no year for the event anywhere. The only years on it are in the site's navigation | May be tightened to: "The summary does not state the year." |
| 94 | Storage servers confirm their partitions with a metadata service; a brief network disruption made many ask at once; the lists had grown, so some answers exceeded the time limit; a server with no answer stopped taking requests and asked again, keeping the service overloaded | How it fails 3 | supported | AWS "Some DynamoDB Context" and "The DynamoDB Event", each step | |
| 95 | The error rate settled at about 55% | How it fails 3 | supported | AWS: "finally stabilizing at approximately 55%" | |
| 96 | From 2:19 am to recovery for most customers at 7:10 am was 4 hours 51 minutes | How it fails 3 | supported | AWS: "at 2:19am PDT"; "At 7:10am PDT, DynamoDB was restored to error rates low enough for most customers". Redone: 2:19 to 7:19 is 5 hours, less 9 minutes. Both times are Pacific time. The ledger row says the duration is ours; the "Our own reasoning" list does not. Fixed by claim 116 | |
| 97 | "Consistent hashing" names more than one mechanism; "Karger's ring is one" | Going deeper | supported with a wording fix | See claim 49. KAR has no ring. ES819 uses the term for a third thing | Replace "Karger's ring is one." with "The ring is one." |
| 98 | Dynamo's paper ends with a different scheme: equal fixed partitions that move whole | Going deeper | supported with a wording fix | DYN 6.2, strategy 3, to which Dynamo migrated from strategy 1. It is in section 6.2, not the end of the paper | Replace "Dynamo's paper ends with a different scheme" with "Dynamo's paper moves to a different scheme" |
| 99 | Its reason: a joining machine made others scan their stores, where a fixed partition is transferred as one file | Going deeper | supported with a wording fix | DYN 6.2: nodes "have to scan their local persistence store"; "a partition can be relocated as a unit by simply transferring the file". The paper gives other reasons too: better load balance, far less membership data, easier archival | Replace "Its reason is that" with "One reason it gives is that" |
| 100 | A 2014 paper from Google by Lamping and Veach measured how evenly a ring shares the key space | Going deeper | supported | LV "Key Distribution" and its Figure 2, a table read as text; arXiv identifier from June 2014; "Google" under the authors | |
| 101 | With 100 positions a machine the standard error of a machine's share was 0.0997; with 1,000 it was 0.0316 | Going deeper | supported with a wording fix | LV Figure 2: 0.0996996 and 0.0315723 at 100 and 1,000 points per bucket. LV defines the figure as "the standard error (σ/μ) of the fraction of hash values assigned to each bucket": the spread divided by the average share | Replace "the standard error of a machine's share was 0.0997" with "the standard error of a machine's share, as a fraction of the average, was 0.0997" |
| 102 | Cassandra: more positions give more neighbours, so more combinations of failed machines leave some data unavailable | Going deeper | supported | CASS: "more combinations of node failures where we lose availability for a portion of the token ring" | |
| 103 | Elasticsearch sets an index's number of shards when the index is created | Going deeper | supported | ES `index.number_of_shards`: "can only be set at index creation time" | |
| 104 | Its documentation explains why it will not go from N to N + 1: moving a small share of documents costs far more than in a key-value store | Going deeper | supported with a wording fix | ES819: "be it only 5% of documents ... typically comes with a much higher cost than with a key-value store". The page says it "is no longer updated"; the ledger says so, the sentence does not | Replace "Its documentation explains why" with "Its 8.19 guide explains why" |
| 105 | It splits each shard by a whole factor | Going deeper | supported | ES819: "each original primary shard is split into two or more primary shards"; "split by a factor of 2 or 3" | |
| 106 | MongoDB, Citus and Vitess hash the key and then cut the hash values into ranges | Going deeper | supported with a wording fix | CIT: "a range of integers in a hash space". MK: "shard key values (or hashed shard key values)". VX: each shard "covers a range of Keyspace ID values", and a hashing function is used "in other cases". For two of the three it is an option | Replace "hash the key" with "can hash the key" |
| 107 | Self-check 1: a range read "has to ask every machine" under hash | Check yourself | supported with a wording fix | MH: "more likely". The body keeps the hedge; the answer drops it | Replace "a range read has to ask every machine" with "a range read is likely to ask every machine" |
| 108 | Self-check 2: 4 × 5 = 20; hashes 0 to 3 stay; 20% stay, 80% move; the new machine needs 20% | Check yourself | own inference | Listed as ours. 4 ÷ 20 = 0.2; 1 ÷ 5 = 0.2 | |
| 109 | Self-check 3: one channel takes most of the traffic; a hash cannot spread it and a split cannot divide it | Check yourself | own inference | Listed as ours. Agrees with claims 82 and 85 | |
| 110 | Dynamo paper, sections 4.2 and 6.2, about three pages of sixteen | Read next | supported | The PDF has 16 pages; both sections exist under those numbers | |
| 111 | Redis specification, "Key distribution model" and "MOVED Redirection" | Read next | supported | Both headings are on the page | |
| 112 | Notion "Herding elephants" and Discord "How Discord Stores Billions of Messages" | Read next | supported | Titles and addresses confirmed | |
| 113 | We watched no video; pictures inside the sources were not seen; versions as served December 2026 | Sources | supported | Consistent with the research log; the talk row says the video was not watched | |
| 114 | "The sentence that a hash does not spread requests because every request for one key goes to one partition" is our own reasoning; Dynamo's paper states the assumption that popular keys are numerous enough | "Our own reasoning" list | not supported | The fact is stated by three listed sources, in parts the ledger says were read. DYN 6.2 says more than the bullet reports: uniform keys give uniform load "assuming the access distribution of keys is not highly skewed". DDG workload page, read in full: avoid "one 'hot' (heavily requested) partition key value"; a key where "one is by far more popular than all the others" is rated bad. DDP section 4 opening: hot partitions "arose in applications that had traffic going consistently towards a few items". Only the wording is ours | Replace the bullet with the text in fix 1 above |
| 115 | The modulo numbers are ours; Cassandra's documentation and Lamping and Veach state the conclusion in words | "Our own reasoning" list | supported | CASS: "might invalidate almost all of the mappings". LV: "the data would need to be completely rearranged". Neither gives a share for modulo. No listed source gives 1 in N + 1. ES819 says consistent hashing moves "1/N-th of the keys" from N to N + 1; the page's 1 in N + 1 for the least is the exact figure, so leave it | |
| 116 | "Dividing 480 by 32 and by 96" is our own | "Our own reasoning" list | supported with a wording fix | N21 states "15 per database" and N23 states "15 schemas per shard to 5". The ledger rows for both posts credit them with these figures, so the list contradicts the rows. The list also omits the 4 hours 51 minutes | Replace the bullet with the text in fix 4 above |
| 117 | "A split is a change to the map" and "a new machine receives whole ranges" are ours; Bigtable says a split is recorded in its table of locations; MongoDB says ranges are migrated | "Our own reasoning" list | supported | BT 5.2 and MB say exactly what the bullet credits them with. Neither says the sentences themselves. Checked also in DYN, CASS, RED, CRS, SPN | |
| 118 | Slack post by "Ganguli, Iaquinti and possibly others" | Sources | supported with a wording fix | The byline has four names: Arka Ganguli, Guido Iaquinti, Maggie Zhou, Rafael Chacón | Replace "Ganguli, Iaquinti and possibly others" with "Ganguli, Iaquinti, Zhou and Chacón" |
| 119 | Lamping and Veach's example of 10 shards grown to 12 makes the point that the least to move is the new machines' share | Sources | supported | LV introduction: "only necessary to move 1/6 of the data"; 2 of 12 is one sixth | |
| 120 | Cassandra's documentation says that under modulo, adding a node may invalidate almost all mappings | Sources | supported | CASS, quoted at claim 39 | |
| 121 | Nothing rests on the publisher's copy of Karger, on Figma's or Instagram's posts, or on Kleppmann's book | Sources, closing paragraph | supported | No claim above needed any of them. The research log has the book at `model memory`; "was not opened" is honest | |

## The "Our own reasoning" list, both directions

**Listed as ours, but a listed source states it**

1. Hash and requests (claim 114). Not supported as written. Fix 1.
2. The divisions of 480 (claim 116). The quotients are Notion's. Fix 4.

**Listed as ours, and it is**

The modulo example and its shares (claims 41 to 46, 108); the twelve-slot example (56);
sorting the map into three places and the rules into three (31); the redirect sentence
(38); two logs (65); the key chosen for past queries (68); the split and whole ranges
(59, 61, 117), credited in words and accurately; the 2,048 (77); the pictures (16, 29, 57).
Each was searched for in the Cassandra documentation, Lamping and Veach, the Dynamo and
Bigtable papers and the other listed sources. None states the numbers or the sentences.

**On the page as ours, but missing from the list**

The 4 hours 51 minutes (claim 96). The ledger row says "we took" it; the list should too.
Fix 4 adds it.

## Ledger findings

- Access levels match the research log for every row. No row is above what the log
  records. No talk is implied to have been watched.
- Nothing on the page rests on a source at `model memory` or `secondary summary`.
- Karger row: accurate as written (the name, and a key moving to a new bucket and not
  between old ones). The page's body goes further than the row; see claims 49 and 97.
- DynamoDB paper row: the meaning of throttling rests on it and is not listed (claim 83).
- Slack row: byline incomplete (claim 118).
- AWS row: this check searched the whole summary for a year and found none. The sections
  on other services were skimmed for dates only, so the level stays `partial read`.
- This check read beyond the logged parts in two places, without need to raise a level:
  the "History" paragraph of the DynamoDB paper (for "earlier", claim 35) and the whole
  DynamoDB workload page (already `full text read`).
- Honesty rules: no copied text beyond short phrases, no copied figure, no invented
  number. The one incident is first-party. Numbers carry their conditions after the fixes
  at claims 74, 77, 101 and 104.

## Link findings

All 29 external addresses in the page answered with success. Four arrive by redirect and
still show the page the ledger describes; the ledger may keep the addresses it has:

- Elastic "Index settings" now lands on the site's new documentation address
  (`/docs/reference/elasticsearch/index-settings/index-modules`).
- Both CockroachDB addresses land on the `docs.cockroachlabs.com` host.
- The Spanner address lands on the `docs.cloud.google.com` host.
- The Bigtable address lands on Google's static file host.

Internal links `one-machine.md`, `how-databases-work.md` and `transactions.md` exist.
"Step 14, on replication" has no link. `content/blocks/replication.md` exists and is in
review; link it when it is published.

## What could not be checked, and why

- "The search engine" for Elasticsearch (claim 14): not in the pages read. Delete it.
- Pictures and charts inside the sources were not seen. No claim on the page depends on
  one: the Lamping and Veach figures come from a table whose text was read.
- Mathematical symbols in the Karger PDF are damaged in text extraction. The sentences
  the page relies on are plain prose and were read intact.
- No video was watched. The talk was read in its official transcript, in the passages the
  ledger names.
