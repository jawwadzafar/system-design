FAIL

The explanation itself can be followed: I found no blocking gap in the worked answer through "How it fails in production". The fail is for the drill: with every answer closed, visible text states the answer to its central question. One self-check answer also matched only in part.

## Short answer, restated

Do not copy posts into followers' feeds: keep each author's last 7 days of post IDs in a sharded, copied, in-memory index and merge them on each read, because stored feeds in memory need about ten times the machines and very large authors cause write bursts. Because the index says nothing about who may see a post, check deletes, follows, blocks and privacy at read time, with cached values protected by versions and expiry.

## What gave the answer away (all visible with everything closed)

| Where | Visible words | What it reveals | Severity |
|---|---|---|---|
| Check yourself, question 1 | "Why does this design not copy posts into followers' feeds?" | The pick in Step 3: pull. It answers the main design question before I open anything. | blocking for the drill |
| What a senior reviewer would push on | "Ask for the measured merge cost. A delete cannot clear screens already showing the post." | The design merges at read time. | slowing |
| Sources, "Used for" and "Our own reasoning" | "versions, tombstones and the time bounds; the cursor and overlap rules; the ranked snapshot; ... rebuilding index copies; hot block lists", "Aggregation at read time", "Offset against cursor paging" | The key ideas of steps 3, 5, 6, 7 and 8. It is at the bottom, so only a reader who scrolls first sees it. | minor to slowing |
| What you can do now | "choose by machines, memory and slow calls", "built from cached copies" | A hint at the deciding factors and at caching. | minor |

The step introductions and the closed summary titles did not give anything away. The Step 3 inputs (1 ms merge, 1,000,000 inserts a second) hint at which costs matter, which is fair for a drill.

## Were the prompts answerable? (attempted blind, from the closed screenshots)

| Prompt | Answerable | My blind attempt against the page |
|---|---|---|
| 1. Guarantees | Yes | Matched on blocks, deletes, late posts, order. Missed "see your own post" and "a feed may stop". |
| 2. Rates | Yes | Matched. The table and the "these post about ten" line were enough. The two store sizes were also straightforward. |
| 3. Push or pull | Yes, mostly | I could size push memory and pull cores. The hybrid needs "how many large authors does a reader follow", which the prompt never gives (the answer uses 5). |
| 4. 30 million followers | Yes | Matched: 30 million inserts against one ID. |
| 5. Paging | Partly | Cursor matched. I had no idea that "without gaps" also meant late arrivals when fetching newer posts. It is a fair thing to learn from the answer. |
| 6. Delete and block | Yes | Matched on read-time checks and stale cache. Versions and markers were new. |
| 7. Ranking | Yes | Matched on candidates then scoring. Missed the snapshot. |
| 8. Lost machine, unusual readers | Yes | Matched on other copies and rebuild. Missed "an empty copy must not serve". |

## Confusions, in page order

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Step 3 prompt | "Today's workers insert 1,000,000 IDs a second" | I built my attempt around this number, and the answer never uses it. "You could buy those workers" does not compare with it, so I cannot tell whether today's fleet fails the 10 second target or what the number was for. | slowing |
| Alternative 1 | "A cap on followers makes it safe: the burst is gone." | I first read it as "Bluesky caps followers". It seems to mean "if a product capped followers". "Burst" is used here before anything says what it is. | slowing |
| Alternative 2 | "Inserts: 1,718,750 a second" | Not shown. I had to work out that the whole 500,000 group drops out of the 198.5, leaving 148.5. | slowing |
| Alternative 2 | "plus 5 large authors' lists" | Where does 5 come from? It is neither an input nor derived. | slowing |
| Alternative 3 | "If order matters only within each author's posts" | I could not picture a feed like that, and then the page says ours is not one. | slowing |
| Alternative 3 | "It loses here because it needs measured rates and costs for everyone." | One line of reasoning. Every other alternative loses on numbers. The page also asks me to measure merge cost for its own pick, so why is measuring decisive here? | slowing |
| Side by side | "480 bytes", "0.4 GB/s" | 480 is not broken down, and the 0.4 total is left for me to add up. | minor |
| So we pull | "At 200 entries, push plus pull still needs 96." | 200 entries of what? I worked out: shorter timelines, 200 instead of 800. | slowing |
| When to take the hybrid | "384 machines can carry 4,096 merge cores" | 384 times 32 is 12,288. I had to reconstruct "two zones left, half busy". | slowing |
| When to take the hybrid | "26 shards of 56 GB, 3 copies" | The pick needed 18 copies per shard. Why are 3 enough now? (I guessed: merge work is spread over more shards.) | slowing |
| Step 4 | "the post store's primary" | "Primary" is explained only later, in Step 6. | minor |
| Step 5 | "Below that line a shard may hold posts it did not send" | Needed two reads. Which line? | slowing |
| Step 5 | "Send it as an opaque token." | "Opaque" is not explained. | minor |
| Step 5 | "A post later than that shows only on a full reload." | Later than what? I think it means a post that reaches the index more than 60 seconds late. I am not sure. | slowing |
| Step 6 | "the cache refuses" | The page does not say that a cache can do this compare-before-store, or what it takes. I would not know how to build it. | slowing |
| Step 7 | "Cap them." | Cap what? The paragraph before is about bytes and merge time. I guessed candidates. | slowing |
| Step 7 | "Block checks add one list per author, up to 200. At 99% cache hits, 174,000 lookups a second still reach the store." | 174,000 is 1% of the post checks, but it sits after the block sentence and reads as if it came from block lists. | slowing |
| Check yourself 2 | "Which design would you start with?" | The answer names no design. | slowing |
| Going deeper (does not fail) | "A delete cannot clear screens already showing the post." | A stray remark. What would the reviewer want me to do about it? "At ten times the scale" also confused me at first, since the whole design was already sized at ten times. | minor |

## Terms used before explained, or never explained

- "burst" (Alternative 1): never defined.
- "primary" (Step 4): defined in Step 6.
- "opaque token" (Step 5): never explained.
- "outbox pattern", "relay" (Step 4): linked and given one line, not in "Before you start". Enough to continue.
- "funnel", "model", "heavy model" (Step 7): understandable from the list.

"Fan-out", "zones", "push", "pull", "timeline", "shards", "hydration", "candidates", "tombstone" and "snapshot" are all explained where first used.

## Self-check

1. My answer: the largest authors turn one post into millions of writes, and stored feeds cost far more memory than merging. Matched.
2. My answer: push, because a 5,000 cap limits the burst. Partly matched. The page says push becomes safe but to size both first. Alternative 1's "A cap on followers makes it safe" led me to push.
3. My answer: the read-time block check, a path that skips it, then a stale cached block list. Matched.

## Pictures

- Share of posts and inserts (skew.svg): two bars showing that tiny groups of posts cause half the inserts. Readable on the phone. The two slivers in the top bar are drawn equally wide, which is harmless because the legend gives the figures.
- Write path: author, post service, log, every index copy. Readable. It omits the relay that the text says moves the event to the log.
- Read path (mermaid): six steps from request to reply. Readable, though very tall for six short labels.
- Rebuild: empty copy, donor, load, replay, serve. Readable and clear.
- Side-by-side table: readable, but in the open screenshots 06 and 07 it runs past the right edge of the answer box, and "0.9 GB/s" wraps onto two lines.
- No picture was blank.

## Where I would have stopped

After Step 6. By then I had the choice, its costs, both paths and the block guarantee, which is complete enough to act on. On a phone with interruptions, the Step 3 answer is very long and is where I was most likely to lose my place.

## Layers

I could follow everything down to and including "How it fails in production". "Going deeper" did not lose me.

## The three changes that would help most

1. Make nothing visible state the pick: reword or hide Check yourself question 1, and hide or neutralise the senior reviewer paragraph and the design-revealing source notes.
2. Show the missing steps in Step 3: where 1,718,750, 5 large authors, 4,096 cores, 3 copies and "200 entries" come from, and either use the 1,000,000 inserts figure or remove it.
3. Rewrite the unclear sentences: "A cap on followers makes it safe", "A post later than that", "Cap them", and give Check yourself 2 an answer that names where to start.
