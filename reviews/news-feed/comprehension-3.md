PASS

# Comprehension review: a news feed, round 3

No blocking confusion from the top through "How it fails". My restated answer and self-check answers match the page. Nothing visible while closed states the chosen design.

## Short answer restated

Do not build each reader's feed when a post is written. Keep each author's last 7 days of post IDs in memory, merge the followed authors' lists on every read (36 machines at ten times the users, against 384 for stored feeds with the largest authors pulled), and check deletes, blocks and privacy at read time through versioned, expiring caches.

## The drill, seen closed

I looked at the seven closed screenshots before opening the Markdown. I did not write my attempts down before reading it, so the notes on what I could attempt were recorded afterwards.

**Does anything visible state the pick?** No. No finding, not even a hint toward one side.

- Step 2 names both stores ("Built feeds", "Recent post IDs by author") and favours neither.
- Step 3 gives machine figures and worker throughput without saying which way they point.
- "Read or watch next" says "a push feed meeting skew" and "push or pull as a cost model". Both are neutral. "Push" and "pull" are not yet defined for a reader who has opened nothing (minor).
- "Check yourself" questions and "What you can do now" give nothing away.

| Prompt | Answerable from what is visible? | What I could attempt |
|---|---|---|
| 1. Guarantees | Yes | Blocks and deletes honoured, no lost posts, some delay and misordering allowed |
| 2. Estimates | Yes | Divide by 86,400, triple for peak, weight the follower table. "Copies" tripped me slightly (see below) |
| 3. Write or read time | Yes, but it is the heaviest | Inputs are enough to size both. I would have pushed with an exception for big accounts, and would not have thought of CPU headroom with a zone lost without the hint |
| 4. Write path | Yes | Save, queue, deliver |
| 5. Read and paging | Yes | Cursor on the last ID seen. I would have missed late-arriving posts |
| 6. Delete and block | Yes | Filter at read time, clear the cache |
| 7. Ranking | Yes | A scoring stage after gathering candidates |
| 8. Loss and odd readers | Yes | Replicas, rebuild from the post database |

## Confusions, in page order

| Section | Words | What I did not understand | Severity |
|---|---|---|---|
| Your turn, Q2 | "posts, feed reads and copies per second" | "Copies" here means inserts into followers' feeds. From Step 2 on, "3 copies" and "18 of each shard" mean replicas. One word, two meanings. | slowing |
| Step 3 | "Today's workers insert" | Workers are never introduced. I guessed they are the queue consumers that push. | minor |
| Step 3, alternative 2 | "those 5 lists, held on every feed server" | Asserted. I don't know how every server gets and updates them. "Feed server" is new here. | minor |
| Step 3, alternative 3 | "If order matters only within one author's posts, so authors may be mixed in any order..." | A very long sentence about a feed that is not ours. I re-read it twice. | slowing |
| Step 3, the pick | "18 of each shard, 6 in each zone" | 18 is not derived. I had to work back from "under half busy with a zone lost" (174 cores, at least 11 machines in two surviving zones, round up to 12, then 18). | slowing |
| Step 3, table | "Writes/s: 34,722 / 5.2 m" | 34,722 is never derived, and it is the same number as today's peak reads, so I took it for reads. It appears to be posts at ten times, counted once, while pull has 18 replicas and the hybrid figure is also before its 3. | slowing |
| Step 3, table | "Memory 2 TB" | Not explained. I guessed 36 machines x 56 GB. | minor |
| Step 3, when to take the hybrid | "Gathering gets about 12 times dearer." | Reads as a prediction that it will. It is a condition: "if merging cost 12 times more". | slowing |
| Step 4 | "Step 3 is queued work" | Means item 3 of the list, but the page has its own Step 3. | minor |
| Step 4 | "Stop asking a copy that lags too far" | Who stops, and how far is too far. | minor |
| Step 4 | "to a follower's screen" (prompt) | The answer and picture stop at the index. The rest is in Step 5, without saying so. | minor |
| Step 5 | "If the first page of newer posts stops before reaching that point" | "That point" is the 60-second overlap start, two sentences back. Re-read. | slowing |
| Step 5 onwards | "34,722 reads x 30 posts" | Step 3 worked at ten times, this is today's figure, not labelled here. | minor |
| Step 6 | "with one exception" | The exception arrives under a separate heading, "One key gets very hot", and is not called the exception there. | minor |
| Step 7 | "about 500 candidates reaching the heavy model" | The list just above sends 500 to the cheap model and 200 to the expensive one. Meta's figure seems to contradict "this shape". | slowing |
| Step 7 | "6.9 million a second" heavy scorings | No conclusion: is that affordable, and what would I do about it? | minor |
| Step 8 | "Cap follows." | At what number, and why, when 10,000 is "within the target". | minor |
| Where designs go wrong | "Trusting a cache with a block." | The design does check blocks from a cache. I think it means "without versions and expiry", but it does not say so. | slowing |
| How it fails | "suspected more usage together with queue priority" | I don't know what queue priority did, so I can act only on "watch lag". | minor |
| How it fails | "Many follows at once" | An anecdote with no mechanism and nothing to do about it. | slowing |
| Going deeper, 100x | "Push plus pull" | A new name for "the hybrid". | slowing |
| Going deeper, 100x | "384 machines for timelines" | The same as at ten times. I had to work out that the user count is unchanged and busier users do not enlarge an 800-entry timeline. | minor |

## Terms used before or without explanation

- "Workers" (Step 3): never explained.
- "Feed server" (Step 3): never explained.
- "Push" and "pull": visible in "Read or watch next" while everything is closed; defined only inside Step 3.
- "Heavy model", "funnel" (Step 7): guessable from the numbered list.

"Zones", "shards", "primary", "hydration", "opaque", "tombstone", "candidates", "snapshot" and "timeline" are explained where they appear or clear from the sentence.

## Self-check

1. **Costs to compare.** Mine: the biggest single post's fan-out, memory for stored feeds, merge CPU per read, and slow calls, all at the planned scale. Matches.
2. **Groups capped at 5,000.** Mine: the cap removes the flood, so push is safe, but still start with read-time gathering unless measured merges cost too much. Matches. From the closed view alone I would have said "push", and the answer explains why that is only a fallback.
3. **Block seen an hour later.** Mine: far past the 65-second bound, so a read path is skipping the check, or a stale list was written back with no version or expiry. Matches.

## Pictures

- **Skew bars (`skew.svg`):** 0.01% of posts make 25% of inserts. Readable on the phone. The two small slivers in the top bar are nearly invisible, but the legend carries them.
- **Write path (`write-path.svg`):** author, post service, relay, log, every index copy. Clear and large.
- **Read path (mermaid):** request with cursor through to 20 posts and next cursor. Readable. It is tall, more than a screen.
- **Rebuild (`rebuild.svg`):** empty copy, donor lists and position, load, replay, serve. Clear.
- **Side-by-side table (screenshot open/08):** all values are readable, but the row rules run past the right edge of the answer box.

No picture is blank.

## Where I would stop

After Step 6, on a phone. By then I have the pick, why, the paths and the safety rule. It is complete for the design and it states what it has not settled (timelines on disk, the assumed 1 ms). I would be missing ranking, rebuilding an empty replica and the failure list.

## Layers

I could follow everything through "How it fails". "Going deeper" slowed me only at "At a hundred times", at "push plus pull" and the reused 384, but did not lose me.

## Three changes that would help most

1. In Step 3, show how 18 replicas follows from the zone rule, and derive or label the "Writes/s" row (what 34,722 counts, and whether replicas are included).
2. Keep "copies" for replicas only; call fan-out work "inserts", including in "Your turn" question 2.
3. In Step 7, reconcile Meta's "500 reaching the heavy model" with the list's 200; and say what "Trusting a cache with a block" means, given that the design does use a cache.
