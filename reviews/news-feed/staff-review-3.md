FAIL

# Staff review 3: news-feed (pull from an in-memory index)

Recomputed: the rates, 112 GB, 347 cores, 384 and 96 machines, 2,560 bytes a read,
0.4 and 0.9 GB/s, 2%, 14%, 11%, 35 ms and 1 hour all follow from their inputs.
Problems are in headroom, one protocol and the comparison.

## Errors

**E1. Step 8, loading a new copy loses posts.** "Either in the copied lists or
after the noted position" is false. Post P is at log position 90; you note 100;
the donor has applied only 80 when its lists are copied. P is in neither, and the
new copy serves with a silent hole.
Fix: note the **donor's applied position** for the snapshot (per log partition) and
replay from there. Change step 1 and `rebuild.svg`.

**E2. "At a hundred times": 10 copies do not survive one lost machine.** 3,472,222
reads x 1 ms / 12 shards = 289 cores a shard. 9 remaining copies x 32 = 288.
Fix: 12 copies or more (see G1), and give the machine total.

## Gaps

**G1. Sizing has no real headroom.** 14 machines run at 347/448 = 77%, and 90% of a
shard after one loss. Two losses in one shard give 160 cores for 174. Losing one of
three zones leaves some shard with at most 4 copies (128 cores) at best. A deploy
or a donor copying 56 GB during a failure does the same. The 1% slow-call rate will
not hold at these loads, and the 1 ms covers merging only, not request handling.
Fix: size for about 50% busy with one zone lost (roughly 2 x 11 = 22 machines or
more), say the copies are spread over zones, and update the table, 0.8 TB, "At ten
times" and Check 1. Pull still wins by far.

**G2. Hybrid is priced only in RAM.** 384 machines comes wholly from holding 38.4 TB
in 100 GB of memory. Bluesky, which the page cites, keeps timelines in ScyllaDB, a
disk-backed database (research W2). On SSD the count is far smaller, and "saves
hundreds of machines" may not hold. Fix: say the comparison assumes in-memory
timelines, give the disk alternative and why it loses or could win (write rate
5.2 million x 3, another store to run). Naming ScyllaDB on the page needs the W2
source; a capacity figure for SSD nodes would need a new assumption.

**G3. Push everything loses against a fixed, unexplained fleet.** "1,000,000 inserts
a second" is never said to be a fleet you cannot grow. Three million a second more
of workers delivers 30 million in 10 s. Fix: state the capacity needed (about 3.7
million a second today at peak, far more at 10x, idle between bursts) and argue
from that cost.

**G4. Step 2 compares unlike things.** "3.84 TB against 11.2 GB" is 3 copies against
1, at today's scale. The pick as designed uses 7 copies per shard; at 10x it is
38.4 TB against 0.8 TB (about 49x, not 343x). The page lists this very mistake.
Looks left over from the old design. Fix: compare equal copies or say "before
copies".

**G5. Deletes stay in the index.** Nothing removes a deleted ID. An author who
bulk-deletes thousands of recent posts makes every follower's read fetch 30, drop
30 and ask again, repeatedly, with no limit. Rebuild from the post store does not
say it skips deleted posts. Fix: delete events remove the ID (read check stays the
guarantee), rebuild skips deleted, and cap the refill loops per request.

**G6. "You see your own post" is not met.** The client's local copy does not survive
a reload or a second device, and the index may lag by seconds. Fix: also read your
own newest posts from the post store (split by author, so one shard) and merge.

**G7. Hot keys under the block check.** Block lists and account settings have no
local copy, and each loaded post reads its author's. For the 30 million account
this is one shared-cache key hit by a large share of all reads. Fix: replicate that
key, or give it a short local copy and widen the stated block bound.

**G8. Cold start.** Restarts and deploys reload 56 GB per machine from a busy donor;
no on-disk snapshot or restart time is given. The "every copy lost" case covers one
shard only; a bad log event can crash every copy of both. Fix: say each copy
snapshots to disk with its log position, and one sentence on a poison event.

**G9. Ranking is not costed for pull.** 500 IDs from each of 2 shards is about
17.6 KB a read, 6 GB/s at 10x against 0.9, and 1 ms was measured (assumed) for 30.
Fix: state both.

**G10. "At a hundred times" omits network.** Pull reaches about 3.5 million x
(1,600 + 12 x 480) = 26 GB/s; push plus pull about 4 GB/s (1.7 reads, 2.5 writes).
Fix: add the line to the hybrid argument.

## Nits

- Check 1 gives the "one enormous job" as a reason, but the hybrid removes it. Say
  that reason rejects push everything; machines reject the hybrid.
- "Keep 90 days, 15 shards" leaves 4 GB per machine for overhead and gives no
  machine count.
- "Store swap" incident concerns stored timelines, which the pick no longer has;
  say "any feed store, our index included".
- A reader who blocked a prolific author they still follow refills every page; drop
  blocked authors before asking the shards.
- The other visible text does not give answers away; Check 2 and 3 agree with the
  design.
