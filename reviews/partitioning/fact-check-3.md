# Fact check 3: `partitioning`

Page: `content/blocks/partitioning.md`.
Checked 2026-12-24 by a different checker from round 2. Scope: only the lines changed in
`reviews/partitioning/changes-after-round-2.diff`, and the paragraph around each, read
once. Nothing else on the page was re-checked.

**Verdict: PASS**

No changed line is `not supported`. All six replacements round 2 asked for are on the
page word for word. No wording fix remains.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 8 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, reasoning holds) | 3 |
| Total | 11 |

## How the check was done

Four sources were downloaded again today with a plain command-line request under the
tool's default client name and read as extracted text (`w3m`, `pdftotext`): the MongoDB
balancer page (MB), the Redis Cluster specification (RC), the Dynamo paper (DYN) and the
Bigtable paper (BT). The robots files of the MongoDB, Redis and Dynamo-copy hosts were
read first; none disallows the paths used, and the Redis file allows AI clients by name.
No request was refused, so nothing was retried or worked around. Round 2's report was
used only to know what wording was asked for; every passage below was found again in the
source.

## Were the replacements applied as round 2 worded them?

| Round 2 fix | Asked for | On the page | Applied |
|---|---|---|---|
| 1 | "and the machine count is not in it" | line 192, the same words | yes |
| 2a | "Moving, in MongoDB: the" | line 199, the same words | yes |
| 2b | "to reach an even amount of data on each shard" | line 200, the same words | yes |
| 2c | Balancer ledger row: "The background balancer migrating data one range at a time, to even out the shards; a new shard having no data" | line 367, the same words; the access cell also gained the part on adding and removing shards, as round 2's ledger findings asked | yes |
| 3 | The "Our own reasoning" bullet beginning "That the machine count is not in the rule" | lines 413 to 416, the same words | yes |
| 4 | "In Redis Cluster a wrong guess is corrected when made: a node" | line 120, the same words | yes |
| 5 | Dynamo ledger row: "a client library that can skip forwarding" | line 361, the same words | yes |

The diff changes nothing outside these places.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | "In Redis Cluster a wrong guess is corrected when made: a node that no longer owns the slot answers `MOVED` again." | The map | supported | RC, "MOVED Redirection": a node that does not serve the slot "will reply to the client with a MOVED error"; and "even if the client waits a long time before reissuing the query, and in the meantime the cluster configuration changed, the destination node will reply again with a MOVED error if the hash slot ... is now served by another node. The same happens if the contacted node had no updated information." The claim is now limited to Redis Cluster | |
| 2 | "Here the rule is the list of boundaries, and the machine count is not in it." | Ranges | own inference | Now listed in "Our own reasoning" ("That the machine count is not in the rule"). The reasoning holds: a list of boundaries is made of key values only, and which machine holds each range is the separate map. It is the contrast with modulo, where N is inside the rule. It makes no claim about what a new machine causes, so MB's "A sharded cluster only splits chunks when chunks must be migrated" no longer contradicts it | |
| 3 | "Moving, in MongoDB: the background balancer migrates data one range at a time" | Ranges | supported | MB introduction: "The MongoDB balancer is a background process". MB, on migration: "To migrate data from a shard, the balancer migrates the data one range at a time." The sentence no longer says moving is separate work | |
| 4 | "to reach an even amount of data on each shard" | Ranges | supported | MB introduction: "the balancer attempts to automatically migrate data between shards and reach an even amount of data per shard while respecting the zones". The page words it as the aim ("to reach"), which is what "attempts to" says. No direction of migration is claimed any more | |
| 5 | "A new machine starts empty" (text unchanged; now credited to MongoDB's manual in the list) | Ranges; "Our own reasoning" list | supported | MB, "Adding and Removing Shards from the Cluster": "Adding a shard to a cluster creates an imbalance, since the new shard has no data. While MongoDB begins migrating data to the new shard immediately" | |
| 6 | "so whole ranges go to it" | Ranges; "Our own reasoning" list | own inference | Listed as ours. Holds from the two MB passages at claims 3 and 5: migration is by the range, and migration to the new shard starts at once. A range may be cut before it is moved (MB: chunks are split "when chunks must be migrated"), but what travels is still a range | |
| 7 | A split alone sends nothing elsewhere (text unchanged; bullet reworded) | "Our own reasoning" list | own inference | Listed as ours, and the sentence itself says "as we read the Bigtable paper". Holds: BT 5.2, "Tablet splits are treated specially since they are initiated by a tablet server. The tablet server commits the split by recording information for the new tablet in the METADATA table. When the split has committed, it notifies the master." | |
| 8 | The bullet's credits: "Bigtable's paper: a split goes in its table of locations. MongoDB's: a new shard has no data; data moves a range at a time." | "Our own reasoning" list | supported | BT 5.2 as at claim 7. MB as at claims 3 and 5. The bullet now puts "a new shard has no data" with the source and keeps only the three inferences as ours | |
| 9 | Ledger, Dynamo row: "a client library that can skip forwarding" | Sources | supported | DYN 4.5: the second strategy "can achieve lower latency because it skips a potential forwarding step". The cell now agrees with the body ("says this can skip a forwarding step") | |
| 10 | Ledger, balancer row, used for: "The background balancer migrating data one range at a time, to even out the shards; a new shard having no data" | Sources | supported | MB as at claims 3, 4 and 5. Each item is used on the page, and nothing the row lists was cut | |
| 11 | Ledger, balancer row, access: "partial read: the introduction, the first point of the internals, the migration thresholds, and the part on adding and removing shards (that part read by the fact checker)" | Sources | supported | Round 2's report records that its checker read "Adding and Removing Shards from the Cluster" beyond the log. The cell says who read it and does not raise the level above partial read. This check read the same part again | |

## The paragraphs around the changes

- **The map, last paragraph.** "A copy of the map can be out of date." stays general and
  is plainly true of a cached copy. The next sentence is now Redis Cluster's alone. "That
  costs one more trip, and does not stop the request reaching the wrong machine first"
  still follows from it and is still listed as ours. The paragraph follows.
- **Ranges that split as they grow, first paragraph.** The new clause sits before the
  Bigtable and CockroachDB sentences on splitting and conflicts with neither. The
  paragraph follows.
- **Ranges that split as they grow, second paragraph.** It opens by naming MongoDB, gives
  the balancer's unit and aim, then the new shard. It no longer says that splitting and
  moving are separate jobs in MongoDB, and nothing in it or before it says so by
  implication: the splitting sentences name only Bigtable and CockroachDB. The paragraph
  follows.
- **"Our own reasoning" list.** Checked both ways for the changed bullet. What it calls
  ours is ours (claims 2, 6, 7). What it credits to sources is in them (claim 8).

## Ledger findings

- The two changed rows are accurate (claims 9, 10, 11). Access levels are unchanged
  except the balancer row's added part, which is attributed to the fact checker and
  stays at partial read.
- Nothing on the changed lines rests on model memory or a secondary summary.
- Read beyond the log in this check: MB "Chunk Size and Balancing", one sentence, to
  test claims 2 and 6. No level needs raising for it.
- Honesty rules, changed lines only: no copied text beyond short phrases, no number
  added, the Redis behaviour now carries its condition.

## Link findings

The four addresses behind the changed lines answered with success today: the MongoDB
balancer page (shown as 9.0, current), the Redis Cluster specification, the Dynamo copy,
and the Bigtable address, which still arrives by redirect at Google's copy of the paper.
The revision added and removed no link. Other links were not re-checked.

## What could not be checked, and why

- Nothing in scope was left unverified.
- Everything outside the diff was out of scope by instruction and was not looked at
  again.
- The Dynamo PDF extracts in two columns; the quoted sentence in 4.5 was read whole.
