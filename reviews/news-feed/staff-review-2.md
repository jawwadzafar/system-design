FAIL

# Staff review 2: news-feed

## Round 1 findings

E3, E5, E7, E8, G1-G3, G5, G6 and the nits are fixed. E1, E2: the old race is closed, but see N1-N3. E4: fixed, see N5. E6: fixed, see N4. G4: packed list is now stated; see N6. Arithmetic recomputes correctly, including the pull sizing (11.2 GB, 6.9 M list reads, about 35 cores) and the 10x and 100x figures.

## Errors

**N1. The version rule blocks the refill (Step 6, list items 2-4).** The marker holds "version 8". The cache "accepts only newer versions". The next reader loads version 8 and tries to store it: 8 is not newer than 8, so it is refused. The entry stays an empty marker until it expires, and every read of it goes to the primary. For a popular post that was just edited or made private, or a deleted one still in many timelines, that is a hot key on the primary for 60 seconds.
Fix: accept a fill if its version is newer than the cached one, or equal to it and the entry is a marker with no data. A delete then stores its deleted state at version 8.

## Gaps

**N2. The 65 s bound assumes a prompt fill (Step 6).** A reader loads version 7, stalls for 40 s, the marker is lost, then it stores version 7 with a fresh 60 s expiry. Stale for about 105 s, and more with a longer stall.
Fix: count the expiry from the time of the load, or drop a fill older than a set deadline (and include it in the bound).

**N3. "Both users' versions" in one transaction (Step 6).** The blocker's and the blocked user's lists may be on different shards, as may the two copies of the follow store (Step 4). One local transaction cannot raise both and write the outbox event.
Fix: commit the block on one side, update the other by the outbox, and have the read check the committed side too (or say the bound includes that delivery, which expiry does not cover).

**N4. A rebuild can be marked built while incomplete (Step 8).** One of about 200 author lookups times out, or a recent-list machine has just been replaced and is empty. The rebuild merges what it got and marks built. Those posts are never fetched again. The page also never says how a lost recent-post list is refilled.
Fix: mark built only if every lookup succeeded (otherwise serve the result and leave it to retry), and refill recent lists from the post store, treating a missing list as missing, not empty. Also, "discards its result" needs a lease token checked atomically with the final write.

**N5. The newer-posts fetch can leave a hole (Step 5).** A client returns after some hours with 100 newer posts. It asks from newest minus 60 s, gets the newest 20 and merges them above its old ones. The other 80 are never requested.
Fix: page down with the cursor until reaching the client's newest minus the window, or have the client discard its old list.

## Nits

- Step 8 uses "60 machines"; Step 2 derives about 39. Say 60 is for headroom or unpacked entries, or use 39 (890 reads a second, about 178,000 lookups).
- 100x: "each reader follows 20 of those accounts" is unanchored; at one post a day the table implies about 50, which only strengthens the conclusion.
