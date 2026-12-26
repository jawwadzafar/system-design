**Verdict: PASS**

Round 1, step 53, `content/decisions/hot-keys.md`. No blocking confusion from the top through "How it fails". Several slowing points, mostly sentences that report a source without saying what it means.

## Short answer, restated

First find which key or tenant is causing the load: for stale-tolerant reads keep copies, and for writes merge the ones that add up or spread the key over several parts that can be summed back. For one greedy customer, set a quota first and isolate further only if needed, unless the traffic is wanted, in which case you pay for more capacity or separation.

## Confusions

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| In plain words | "the one assistant who can sell a sold-out concert ticket" | If it is sold out, how can anyone sell it? I re-read to find the point (only one person can serve it). | minor |
| In plain words | first diagram | "All requests" has three equal arrows, so it looks like an even split. Only the box text says one machine takes most. | minor |
| Find it | "heavy-hitter algorithms", "counting Bloom filters" | Named and given half a line each. I could not use either from this. | minor |
| Hot reads | "does this for a group of keys fetched together that fits in one or two servers" | Why does the group matter, and why "one or two servers"? I cannot tell what condition this puts on my case. | slowing |
| Hot reads | "adds replicas only where different servers may handle one key at once" | I do not know what would stop two servers handling one key, or what "replicas" are here (copies?). I guessed. | slowing |
| Hot reads | "A write must now reach every copy" | Who sends it, and how, is not said. Expiry is offered for the missed one, so I guessed the writer updates each. | slowing |
| Hot writes | "save the total together with the queue position it covers ... so a redelivered view is not added again" | A whole mechanism in one sentence. I had to work out that the saved position tells the consumer what to skip. | slowing |
| Hot writes | "when every write must be stored at once" | "At once" reads as "simultaneously" before it reads as "immediately". | minor |
| Hot writes | "Calculated from an id in the item. One item can be found directly." | "Item" appears without introduction. I took it as one record in the list. | minor |
| Split picture caption | "writes cheaper to place" | "Cheaper to place" is odd. The point is that writes are spread. | minor |
| Hot tenant, step 2 | "Work that cannot wait can only be limited, as in step 1" | Steps 3, 4 and 5 then isolate the tenant, and nothing says they apply only to work that can wait. It reads as a contradiction. I re-read twice. | slowing |
| Hot tenant, step 3 | "Shuffle sharding gives each tenant a few workers" | The line does not say why this limits harm (that tenants get different sets, so few share all of a bad tenant's). The link is not in "Before you read". | slowing |
| Hot tenant, step 3 | "depends on clients getting round a failed worker" | Retry to another of the tenant's workers? Not said. | slowing |
| Hot tenant, step 5 | "a more isolated tier or its own deployment" | "Tier" is not explained, and I cannot tell how this differs from step 4 or what triggers it. | slowing |
| Rough numbers | "read units", "write units" | Never defined. "Each costing one unit" lets me do the sum, but not apply it to my own writes. | slowing |
| Rough numbers | "That assumes id records partitioned by request id." | Why the sum depends on this is not said. I had to infer that the id records also cost units, but land on other partitions, so they are left out of the parts' 10,000. | slowing |
| Rough numbers | "watch for refusals while the table has room" | "Table" has not appeared. It is clearer later under "Spot it". | minor |
| Rough numbers | "refilling one request at a time" | I guessed: when the local copy expires, each server lets only one request fetch it again while the others wait. | slowing |
| How it fails | "or keys accessed in sequence" | I do not know why a sequence defeats splitting. Asserted only. | slowing |
| How it fails | "ask of every new part, what happens to it under the same key?" | "Part" has meant a split key's part all page. Here it seems to mean a new component. | slowing |
| How it fails | "returning senders caused further waves" | Which senders, returning from what? | minor |
| Going deeper | "record request ids before the split" | Before in time, or before in the code? | minor |
| Going deeper | Datadog sentence ("state that ... and that ... and that this is acceptable for a while") | Long chain of reported claims; "this" is unclear. | minor |

## Terms used before or without explanation

- shard, sharding ("sharding system", "own shard"): never tied to "partition"
- shuffle sharding: one line, relies on a link
- replicas
- heavy-hitter, counting Bloom filters: named with a gloss only
- item (DynamoDB sense), table
- read units, write units
- tier, fleet
- redelivered (queue behaviour, not listed in "Before you read")
- hash (Going deeper)

## Check yourself

1. Mine: reads can be served from copies; writes cannot, since each copy must change, so combine or split. **Matched.**
2. Mine: batch per server each second if some loss and delay are fine; otherwise split and de-duplicate, and cache the total. **Matched.** The answer goes further by hashing on user id so a second tap is not counted twice; the body only shows request id.
3. Mine: each part has its own share, so one can be empty while others are not; move stock or try another part. **Matched.** The retry warning in the answer I did not think of.

## Pictures

- **Three machines (Mermaid):** one key's machine is full, the others quiet. Readable in light and dark. See the arrow point above.
- **Split key:** a write goes to one of ten parts; reading the total adds all of them. Clear and readable at phone width.
- **Decision:** find it, then one of three cases. Clear and readable. It repeats the short answer almost word for word.

No blank or unreadable picture in the screenshots I read. The code block fits the phone width without cutting.

## Where I would stop

After "The decision in one picture". By then I had a complete and usable rule. What I would miss is the effects of a split (totals, order, rules about the whole), which matter before acting on "split"; they follow immediately in "What it costs".

## Layers

I could follow everything down to and including "How it fails". "Rough numbers" was the hardest stretch. "Going deeper" did not lose me; the Datadog paragraph added little.

## Three changes that would help most

1. In the tenant list, say what can be done for work that cannot wait, so step 2 does not seem to rule out steps 3 to 5; say in a line why shuffle sharding limits harm and what a "tier" is.
2. In "Hot reads", replace the Facebook and Slicer sentences with the condition the reader should apply to their own case, in plain words.
3. In "Rough numbers", define a write unit, say why id records are left out of the 10,000, and explain "refilling one request at a time".
