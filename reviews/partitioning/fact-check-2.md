# Fact check 2: `partitioning`

Page: `content/blocks/partitioning.md`, with `content/assets/partitioning/what-moves.svg`.
Checked 2026-12-24 by a different checker from round 1. Scope: only what
`reviews/partitioning/changes-after-round-1.diff` changed. Unchanged text was not
re-checked.

**Verdict: FAIL**

One new clause is `not supported`: "a new machine does not change it", said of the list
of boundaries (claim 19). No source states it, the page does not label it as ours, and
the MongoDB manual, which the page cites two sentences later, says the opposite of its
own system. The fix is six words and is given below. Everything else in the scope holds:
every round 1 finding is resolved as worded, the ring passage and its worked case are
right under the Dynamo paper's stated rule, the modulo reason is right, and the ledger
lists nothing that was cut.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 30 |
| supported with a wording fix | 5 |
| not supported | 1 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 11 |
| Total | 47 |

## How the check was done

Twenty sources were downloaded again today with a plain command-line request under the
tool's default client name, and read as extracted text (`pdftotext`, `w3m`). The robots
file of every host was read first. None refuses AI clients: the two personal hosts
(the Dynamo copy and the Karger copy) have no rule against the paths, the Cassandra
project's file allows `/doc/latest`, and Cockroach Labs' file names AI clients only to
allow them. No request was refused, so nothing was retried or worked around. The research
notes were used only to find passages. Arithmetic was redone by hand and by a short
script.

Short names: DYN (Dynamo paper), KAR (Karger), BT (Bigtable paper), CASS (Cassandra
documentation), MB and MC (MongoDB manual: balancer, chunks), CRZ (CockroachDB
replication controls), DDG1 and DDG3 (DynamoDB guide: partitions page, workload page),
DDP (DynamoDB paper), LV (Lamping and Veach), N21 and N23 (Notion), D17 and D23
(Discord), SLK (Slack), AWS (the AWS summary), VX (Vitess vindexes).

## The fixes that matter most

1. **Claim 19, the only blocker.** In "Ranges that split as they grow", replace
   "and a new machine does not change it" with:

   > and the machine count is not in it

   MB, "Chunk Size and Balancing": "A sharded cluster only splits chunks when chunks must
   be migrated." In MongoDB a new shard causes migrations, and a migration can cut a
   range, so the list of boundaries does change. What the page needs here is the contrast
   with modulo, where N is inside the rule; the replacement says that and no more. It is
   our own framing, so it must also go in the "Our own reasoning" list (fix 3).

2. **Claims 24 and 25, the same root.** "Moving is separate work" is true of Bigtable,
   where the server commits a split and the master assigns tablets. It is not true of the
   system named in the next sentence, where a split happens only for a migration. And
   the manual does not give the direction of a migration; it gives the trigger (the
   difference between the shard with the most data and the one with the least) and the
   aim ("reach an even amount of data per shard").
   - Replace "Moving is separate work. MongoDB's" with "Moving, in MongoDB: the"
   - Replace "from the shard with the most data towards the shard with the least" with
     "to reach an even amount of data on each shard"
   - Ledger, MongoDB balancer row: replace "The background balancer migrating data one
     range at a time, from the shard with the most data towards the one with the least"
     with "The background balancer migrating data one range at a time, to even out the
     shards; a new shard having no data"

3. **Claim 26 and the list.** MB, "Adding and Removing Shards from the Cluster": "Adding
   a shard to a cluster creates an imbalance, since the new shard has no data. While
   MongoDB begins migrating data to the new shard immediately". So "a new machine starts
   empty" is the manual's, not ours. In the "Our own reasoning" list, replace the bullet
   that begins "The sentences that a split by itself" with:

   > - That the machine count is not in the rule, that a split alone sends nothing
   >   elsewhere, and that whole ranges go to a new machine. Bigtable's paper: a split
   >   goes in its table of locations. MongoDB's: a new shard has no data; data moves a
   >   range at a time.

4. **Claim 28.** The revision dropped "In the systems we read about", so one Redis
   behaviour now reads as a rule for all systems. Replace "A wrong guess is then
   corrected when it is made: a Redis node" with "In Redis Cluster a wrong guess is
   corrected when made: a node".

5. **Claim 45.** Ledger, Dynamo row: the page now says "can skip", the row still says
   "skips". Replace "the client library that skips a forwarding step" with "a client
   library that can skip forwarding".

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Round 1 claim 114: the bullet on "a hash spreads keys and not requests" now says the wording is ours and the fact is the sources', naming the Dynamo paper, the DynamoDB guide and the DynamoDB paper | "Our own reasoning" list | supported | The bullet is round 1's text word for word. DYN 6.2 ("Ensuring Uniform Load distribution"): uniform keys give uniform load "assuming the access distribution of keys is not highly skewed". DDG3: avoid "one 'hot' (heavily requested) partition key value". DDP section 4: "Hot partitions arose in applications that had traffic going consistently towards a few items" | |
| 2 | Round 1 claims 49 and 97: Karger's paper "named the idea"; "The ring is one." | Three rules; Going deeper | supported | KAR abstract: "a special kind of hashing that we call consistent hashing"; 4.1: an item "may move from an old bucket to a new bucket, but not from one old bucket to another". The words ring and clockwise do not occur in KAR. No sentence on the page now gives Karger a ring. The Karger ledger row is unchanged and accurate | |
| 3 | Round 1 claim 30: "from a single partition" is gone; items are "kept close together ... in order" | Going deeper | supported | DDG1: "tends to keep items which have the same value of partition key close together and in sorted order by the sort key"; "split your item collection over as many partitions as required". The phrase "single partition" is nowhere on the page | |
| 4 | Round 1 claim 14: Elasticsearch cut entirely | Whole page | supported | Searched the page and the three SVG files for "elastic", case ignored: no match. The names list, the "fixed count must be chosen early" item and the ledger row are gone. No remaining sentence rests on either Elastic page | |
| 5 | The hash values are a circle: after the largest value comes the smallest; each machine gets a random position | Ring | supported | DYN 4.2: "a fixed circular space or 'ring' (i.e. the largest hash value wraps around to the smallest hash value). Each node in the system is assigned a random value within this space" | |
| 6 | A new machine takes over only the keys between the machine before it and itself | Ring | supported | DYN 4.2: "each node becomes responsible for the region in the ring between it and its predecessor node on the ring". Direction is right: the stretch runs from the predecessor up to the new machine | |
| 7 | "all from the next machine clockwise" | Ring | own inference | Listed as ours. Holds under DYN 4.2: before the arrival, every key in that stretch walked clockwise past the empty position to the next machine. DYN 4.3 and 4.9 add that copies on further machines also shift; the page is speaking of the owner only, which is what 4.2 defines | |
| 8 | Ledger: Dynamo row now says "with a position larger than the key's" and "each machine answering for the stretch between the machine before it and itself" | Sources | supported | DYN 4.2: "walking the ring clockwise to find the first node with a position larger than the item's position"; and the sentence at claim 6. Both are in section 4.2, which the row records as read in full | |
| 9 | Worked case before the arrival: A, B, C at 0, 4, 8; "a key goes to the first position larger than its hash", so B owns 0 to 3, C owns 4 to 7, A owns 8 to 11 | Ring | own inference | Labelled "A worked case of ours" and listed. Redone under DYN's rule, strictly larger: hash 0 finds 4 (B), not 0, so a key at exactly a machine's position belongs to the next machine. 0 to 3 go to B; 4 to 7 to C; 8 to 11 wrap to 0, A. Matches | |
| 10 | Add D at 2: hashes 0 and 1 meet D first; two of twelve move, both from B; A and C untouched | Ring | own inference | Redone: first position larger than 0 or 1 is now 2 (D). Hash 2 itself finds 4, so it stays with B, as does 3. "0 and 1" is right under the paper's rule. It agrees with claim 6: the stretch between A at 0 and D at 2, counted from A's own position. Under the other convention (CASS: a range "excluding token 1 and including token 2") the answer would be 1 and 2; the page states the rule it uses, so there is no conflict | |
| 11 | The shares end as 4, 2, 4 and 2 | Ring | own inference | Covered by the worked-case bullet. Redone in the order A, B, C, D: A 8 to 11 (4), B 2 and 3 (2), C 4 to 7 (4), D 0 and 1 (2) | |
| 12 | Dynamo gives each machine many positions, its virtual nodes; "vnodes in the database Cassandra" | Ring | supported | DYN 4.2: "each node gets assigned to multiple points in the ring. To this end, Dynamo uses the concept of 'virtual nodes'". CASS heading: "Multiple Tokens per Physical Node (vnodes)". Round 1's wording, applied | |
| 13 | Cassandra row: "The name vnode"; the point on failure combinations is no longer listed | Sources | supported | CASS as above, and "accepts approximately equal amounts of data from other nodes"; "might invalidate almost all of the mappings". The failure-combination sentence is gone from page and row | |
| 14 | Changed picture `what-moves.svg`: four row labels reworded ("with 3 machines: hash mod 3", "with 4 machines: hash mod 4", "with 3 machines: owner of slot", twice) | Picture 3 | supported | Only labels changed. Values under them redone: 0 1 2 0 1 2 0 1 2 0 1 2 and 0 1 2 3 0 1 2 3 0 1 2 3; owners 0 0 0 0 1 1 1 1 2 2 2 2 and 0 0 0 3 1 1 1 3 2 2 2 3. "9 of 12" and "3 of 12" stand. The picture does not draw the ring, so the worked case has nothing to disagree with | |
| 15 | "Here the remainder is the machine. There is no separate map, so changing N changes the rule for every key." | Modulo | own inference | Listed as ours. Holds: N is inside the rule, so the rule is a different function for every key, though 1 key in N + 1 gets the same answer | |
| 16 | The reason: two remainders are equal only when the hash is that remainder plus a multiple of both N and N + 1, and the first such multiple after zero is N × (N + 1) | Modulo | own inference | Listed as ours ("the reason given for it"). Redone: if h mod N = h mod (N + 1) = r, then h − r divides by N and by N + 1. Neighbouring whole numbers share no factor, so their first common multiple is the product. Within one period h = r, and r is below N: the first N hashes. Against the page's example: 3 and 4, common multiples 0 and 12, so hashes 0, 1, 2 stay. A script confirmed it for N from 1 to 12 | |
| 17 | Heading: "Hash modulo N moves most keys when a machine is added" | Modulo | supported | Round 1's wording. N ÷ (N + 1) is above half for every N from 2; at N = 1 it is exactly half | |
| 18 | "Three rules": the ring text no longer says "the previous position" | Ring | supported | Round 1 claim 48, applied as worded | |
| 19 | "Here the rule is the list of boundaries, and a new machine does not change it." | Ranges | not supported | No source read says it, and it is not labelled as ours. MB "Chunk Size and Balancing": "A sharded cluster only splits chunks when chunks must be migrated." A new shard starts migrations (MB: "MongoDB begins migrating data to the new shard immediately"), so in MongoDB a new machine does lead to new boundaries. True as far as read of Bigtable and CockroachDB, where size decides a split | Replace "and a new machine does not change it" with "and the machine count is not in it", and list it as ours (fix 3) |
| 20 | A Bigtable table starts as one range and is split automatically as it grows | Ranges | supported | BT section 5: "Initially, each table consists of just one tablet. As a table grows, it is automatically split into multiple tablets" | |
| 21 | CockroachDB splits a range that reaches its size limit | Ranges | supported | CRZ, `range_max_bytes`: "The maximum size, in bytes, for a range of data in the zone. When a range reaches this size, CockroachDB will split it into two ranges. Default: 536870912 (512 MiB)". Page shows v26.4 | |
| 22 | A split by itself sends nothing to another machine, "as we read the Bigtable paper" | Ranges | own inference | Labelled in the sentence and listed. Kept to Bigtable. Holds: BT 5.2 has the tablet server commit the split itself and only then notify the master. BT section 6, outside the logged parts, agrees: "we let the child tablets share the SSTables of the parent tablet" | |
| 23 | The server holding the range commits the split by recording the new range in the table of locations | Ranges | supported | BT 5.2: "The tablet server commits the split by recording information for the new tablet in the METADATA table." The Bigtable ledger row now lists this | |
| 24 | "Moving is separate work." | Ranges | supported with a wording fix | True of Bigtable (BT 5.2: the server splits, the master assigns). The next sentence is about MongoDB, where MB says chunks are split only when they must be migrated, so there the two are one job | Replace "Moving is separate work. MongoDB's" with "Moving, in MongoDB: the" |
| 25 | MongoDB's background balancer migrates data one range at a time, from the shard with the most data towards the shard with the least | Ranges; ledger row | supported with a wording fix | MB: "a background process"; "the balancer migrates the data one range at a time". The direction is not stated. What is stated: a round starts on "the difference in the amount of data between the shard with the most data ... and the shard with the least data", and the balancer tries to "reach an even amount of data per shard" | Replace "from the shard with the most data towards the shard with the least" with "to reach an even amount of data on each shard". Ledger row: fix 2 |
| 26 | "A new machine starts empty, so whole ranges go to it", listed as our own | Ranges; "Our own reasoning" list | supported with a wording fix | The first half is MB's: "the new shard has no data". "Whole ranges" follows from "one range at a time", which the bullet already credits. Rated a wording fix and not a blocker because the passage is outside the parts the ledger records as read, so "not taken from a source" is true of how it was written | Replace the bullet with the text in fix 3 |
| 27 | "A node is one machine of the group, and the client sends its request to any of them"; Dynamo's client library "can skip" a forwarding step | The map | supported | A definition, and round 1's wording. DYN 4.5: "it skips a potential forwarding step" | |
| 28 | "A wrong guess is then corrected when it is made: a Redis node ... answers `MOVED` again" | The map | supported with a wording fix | The Redis part is unchanged and was supported in round 1. The hedge "In the systems we read about" was removed, so the first clause now speaks for every system | Replace "A wrong guess is then corrected when it is made: a Redis node" with "In Redis Cluster a wrong guess is corrected when made: a node" |
| 29 | "One change then writes to two shards." | Costs | own inference | Listed as ours. Holds from VX: "an extra write to the lookup table", whose row the page has just said is most likely on another shard | |
| 30 | A transaction "is all-or-nothing because one machine's log records it" | Costs | supported | `content/blocks/transactions.md`, "The log keeps atomicity and durability", and its summary line | |
| 31 | "Treat such a change as restricted or costly." | Costs | own inference | Listed as ours. Follows from the two facts before it: Redis restricts, Vitess and Citus need a further protocol | |
| 32 | Slack: "Large customers' shards then reached the largest hardware"; the sentence on features across workspaces is cut | Costs; ledger row | supported | SLK: "their designated shard reached the largest available hardware". The row no longer lists the cut point. Byline: Arka Ganguli, Guido Iaquinti, Maggie Zhou, Rafael Chacón, as the row now says. Dated December 1, 2020 | |
| 33 | "Default size of a range: 100 to 200 MB; 128 MB; at most 512 MiB" | Rough numbers | supported | BT: "each approximately 100-200 MB in size by default". MC: "The default range size in MongoDB is 128 megabytes". CRZ as at claim 21. MongoDB pages show 9.0 | |
| 34 | The row for 1,000 write units is cut, and the DynamoDB guide row no longer lists it | Rough numbers; Sources | supported | Neither "write unit" nor "1,000 write" is on the page | |
| 35 | "A table of one tebibyte"; "At 512 MiB a range at most, that is at least ... 2,048 ranges" | Rough numbers | own inference | Listed. 1,024 × 1,024 = 1,048,576; ÷ 512 = 2,048 | |
| 36 | Notion: 480 "divides evenly by many machine counts, 32, 40 and 48 among its examples" | Rough numbers; ledger row | supported | N21: "480 is divisible by a lot of numbers ... For example, in the future we could scale from 32 to 40 to 48 hosts". 480 ÷ 32 = 15, ÷ 40 = 12, ÷ 48 = 10 | |
| 37 | Discord is a chat service; "One busy channel's messages for one time window were one partition" | How it fails 1 | supported | D23: "One channel and bucket pair received a large amount of traffic". D17's own summary speaks of chat history | |
| 38 | Heading "One partition grows without limit"; "so a partition became one channel for one window" | How it fails 2 | supported | D17: "our new primary key became ((channel_id, bucket), message_id)", with "about 10 days of messages within a bucket" | |
| 39 | Heading "The map fails, and healthy partitions with it"; "The summary does not state the year" | How it fails 3 | supported | Round 1's wording. AWS text searched again for a four-figure year: only the current one, five times, in the site's frame | |
| 40 | The metadata service is "the keeper of the map" | How it fails 3 | supported | AWS: "The specific assignment of a group of partitions to a given server is called a 'membership.' The membership ... is managed by DynamoDB's internal metadata service." The phrase is the page's gloss and is fair | |
| 41 | "Dynamo's paper moves to a different scheme"; "One reason it gives" | Going deeper | supported | Round 1's wording. DYN 6.2: nodes "have to scan their local persistence store"; "a partition can be relocated as a unit by simply transferring the file" | |
| 42 | Heading "An even ring takes many positions"; the standard error "as a fraction of the average"; "about 10% and about 3%" | Going deeper | own inference | The reading as percentages is listed as ours and is right: LV's table gives 0.0996996 and 0.0315723 under "standard error (σ/μ)". LV's related work also says 1000 points per bucket gave "a standard deviation of 3.2%", so the second figure has the source's own support. The heading follows from the table: 0.998 at one point per bucket | |
| 43 | "A key in two parts is a middle path. Only the first part is hashed." The customer and order date as the example | Going deeper | supported | DDG1: with a partition key and a sort key, DynamoDB "calculates the hash value of the partition key". The sentence stands one line before "In DynamoDB"; it is DynamoDB's fact. The example is listed as ours | |
| 44 | Self-check 1: "a range read is likely to ask every machine" | Check yourself | supported | Round 1's wording | |
| 45 | Ledger, Dynamo row: "the client library that skips a forwarding step" | Sources | supported with a wording fix | The body now says "can skip" (claim 27); the row kept the old verb | Replace "the client library that skips a forwarding step" with "a client library that can skip forwarding" |
| 46 | Ledger: DynamoDB paper row adds "what throttling means"; DynamoDB guide row says "kept close together"; Cockroach row says "a range split when it reaches its largest size, 512 MiB by default" | Sources | supported | DDP section 4: "reads and writes being rejected, called throttling". DDG1 and CRZ as quoted above | |
| 47 | "Our own reasoning" list: "the 4 hours 51 minutes. The divisions of 480 are written out by us; Notion states the 15 and the 5" | "Our own reasoning" list | supported | Round 1's text. AWS: 2:19am and 7:10am PDT, 4 hours 51 minutes apart. N21: "15 per database". N23: "from having 15 schemas per shard to 5" | |

## The "Our own reasoning" list, both directions

**Listed as ours, but a source states part of it**

- "A new machine starts empty" (claim 26). MB states it of a new shard. Fix 3.
- "About 3%" (claim 42). LV gives 3.2% in its own words for 1,000 points. No change
  needed: the bullet claims only the reading of the two table figures.

**On the page as ours, but missing from the list**

- "A new machine does not change it" (claim 19). After the replacement, the new clause
  is our framing and fix 3 lists it.

**Listed as ours, and it is**

The ring's worked case and "all from the next machine clockwise" (claims 7, 9, 10, 11):
the Dynamo paper has no worked numbers and does not say which machine gives up the keys.
The reason for 1 in N + 1 and "no separate map" (15, 16): neither is in CASS or LV. The
split that sends nothing (22), credited to Bigtable in words and accurately. "Restricted
or costly" and "writes to two shards" (29, 31). The customer and order date (43).

## Ledger findings

- **Nothing cut is still listed.** Checked row by row against the diff: no Elastic row;
  no failure-combination point in the Cassandra row; no "hashing into ranges" in the
  Vitess row, no "hashed values in ranges" in the Citus row, and the MongoDB "Shard Keys"
  page is gone with its use; no write-unit use in the DynamoDB guide row; no "three
  copies" in the Discord 2017 row, and that post is gone from "Read or watch next". The
  Discord 2017 row stays because "How it fails" still uses it.
- **Access levels** are unchanged by the revision and match round 1's findings.
- **Read beyond the log in this check**, with no need to raise a level: MB "Adding and
  Removing Shards from the Cluster" and "Chunk Size and Balancing" (claims 19, 24, 26);
  BT section 6, one sentence (claim 22). If fix 2's ledger wording is taken, add "the
  part on adding and removing shards" to the balancer row's access cell.
- Dynamo row: one verb out of step with the body (claim 45).
- Honesty rules: no copied text beyond short phrases, no invented number. The worked
  ring case and the modulo reason are labelled as ours where they appear and in the list.

## Link findings

All twenty addresses fetched for this round answered with success. The Bigtable and both
CockroachDB addresses still arrive by redirect at the pages the ledger describes. No link
was added by the revision; one (Discord, in "Read or watch next") was removed. Other
links were not re-checked.

## What could not be checked, and why

- Nothing in scope was left unverified.
- Pictures inside the sources were not seen; no claim in scope depends on one. The Lamping
  and Veach figures come from a table read as text.
- The Dynamo PDF extracts in two columns out of order. Section 4.2 was pieced together
  from the extracted text and every quoted sentence was read whole.
