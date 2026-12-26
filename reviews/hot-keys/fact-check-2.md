# Fact check: hot-keys, round 2

**Verdict: PASS**

No claim is unsupported. Two wording fixes remain; neither blocks. Checked
2026-12-26. Scope: round 1's unsupported claim and wording fixes, and claims
added or changed since (including the answers to staff review 1).

Counts (27 claims): supported 12, supported with a wording fix 2, not supported
0, could not verify 0, own inference 13.

## Fix (not blocking)

1. **No. 1.** Round 1's fix was not applied. Amazon does not name "two ways": it
   names Heavy Hitters, Top Talkers and Counting Bloom filters, as examples.
   Write "names ways to bound it, among them ...".
2. **No. 13.** "Acceptable for a while": the slide says "and that's okay", with
   no time limit. Drop "for a while". (Round 1 suggested those words; that was
   my error.)

## Claims

S = supported, W = supported with a wording fix, O = own inference.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Amazon "names two ways" to bound counter memory | Find it | W | Fairness article: "algorithms like Heavy Hitters, Top Talkers, and Counting Bloom filters" | See above |
| 2 | Facebook replicates a group of keys fetched together that fits in one or two servers, at a rate beyond one server | Hot reads | S | Memcache 3.2.3, conditions 1 to 3 | none |
| 3 | Slicer adds replicas only where different servers may handle one key at once | Hot reads | S | Slicer 4.5: consistency means at most one replica; plural replicas need the application to coordinate them | none |
| 4 | A client told of the slowdown found a configuration mistake (now attributed to Jindal) | Tenant 1 | S | Transcript, "Slow down" | none |
| 5 | Move background work to a second set of servers; the rest can only be limited; separate thread pools by operation | Tenant 2 | S | Same: only asynchronous work can move, synchronous is throttled; thread pools by operation | none |
| 6 | Workers are assigned to each tenant | Tenant 3 | S | Shuffle-sharding article: "we assign our customers" | none |
| 7 | More isolated tier or own deployment | Tenant 5 | S | Microsoft, Noisy Neighbor, solutions | none |
| 8 | Transactions cost two write units per item; 5,000 x 2 = 10,000; at least 10 parts with id records partitioned by request id; retries add more | Rough numbers | S | Transactions page, "Capacity management": two underlying writes per item, consumed also when cancelled. Assumes items of one unit, as stated. "At the very least" covers conflicts between transactions on one counter | none |
| 9 | Two of five keys share a partition about 42% of the time, "at least 2,000" | Rough numbers | S | Recomputed in round 1 | none |
| 10 | 3 copies at least, a fourth to survive one loss | Rough numbers | S | 3 x 20,000 = 60,000; two left give 40,000, under 50,000 | none |
| 11 | DynamoDB paper: splitting does not help a single hot item or keys accessed in sequence | How it fails | S | Paper, section 4: "accessed sequentially will not benefit from split" | none |
| 12 | Datadog: coarse schemes do not work for outliers; a smarter strategy is eventually needed | Going deeper | S | Slides: the lesson, and "You're gonna need a smart sharding strategy" | none |
| 13 | ... "and that this is acceptable for a while" | Going deeper | W | Slide: "and that's okay" | Drop "for a while" |
| 14 | Short answer, summary, decision picture and alt text: copy if old values are acceptable; combine or split what adds back; cap first | Top, figure | O | Listed in the ledger. Picture and text agree | none |
| 15 | No copies where a reader may not see an old value | Hot reads | O | Listed | none |
| 16 | Combine: add to the stored total; save total and queue position in one transaction | Hot writes | O | Listed. Holds with one consumer per queue position; with several, the transaction must also check the position has not moved | none |
| 17 | Split only what can be put back together; a current value cannot | Hot writes | O | Listed | none |
| 18 | Code records the id under the whole key; retries are recognised after N changes | Code, text | O | Ran the page's code: 1,000 ids, N from 10 to 20, all retried, total 1,000 | none |
| 19 | Partition id records by request id, one transaction, keep longer than retries | Under code | O | Listed. Holds | none |
| 20 | Combined writes can be lost or applied twice | What it costs | O | Listed | none |
| 21 | Move stock between parts in a transaction | What it costs | O | Listed. Holds | none |
| 22 | Raise: readers first. Do not lower while dropped parts hold counts; no source found | How it fails | O | Labelled. Holds | none |
| 23 | Readers first; record ids before the split | Going deeper | O | Listed. Holds | none |
| 24 | Self-check 2: combine if delay and loss are acceptable; else split by user id and keep the record | Check yourself | O | Follows nos. 16 to 19 | none |
| 25 | Self-check 3: check the id under the whole key in the transaction taking the stock | Check yourself | O | Listed. Holds | none |
| 26 | New ledger row: transactions page, partial read, two units, cancelled ones use capacity | Sources | S | I read the section named | none |
| 27 | Ledger's own-reasoning list covers the new advice | Sources | O | Checked against nos. 14 to 25 | none |

## Ledger findings

- Honest. The transactions page is not in the research log; the ledger says the
  reviewers read it, and I confirm the passage. Nothing rests on memory or a
  secondary summary. No video is implied to have been watched.

## Link findings

- The pages reopened returned 200, and the internal link targets exist.
- The Fairness article still redirects to `builder.aws.com` (not blocking).

## Not checked

- Claims unchanged since round 1 were not rechecked. Graphs, slide images and
  talk audio: nothing on the page depends on them.
