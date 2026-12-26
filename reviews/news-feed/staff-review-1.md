FAIL

# Staff review 1: news-feed

## Errors

**E1. Delete promise is broken (Steps 1, 5, 6).** "A deleted post is not shown after the delete is accepted", yet feed servers keep their own short-lived copy of popular posts, and the post cache is cache-aside. Reader misses and reads the live row; author deletes and the cache entry is removed; reader then fills the old post. It stays visible until expiry, and local copies are never cleared at all.
Fix: on delete, write a tombstone (not just remove); fill only if absent or newer version; either check tombstones for local copies too or restate the promise as "within N seconds".

**E2. Block-list cache has the same race (Step 6).** Reader loads the old block list from the store; block commits and clears the entry; reader writes the old list back. The blocked reader sees posts indefinitely. A crash between commit and clear does the same. "Clear the entry as part of the write" cannot be atomic across two systems.
Fix: version the entry and reject older fills, clear from the change stream with retries, add a short expiry, and say what bound this gives. Check-yourself 3 should name this race.

**E3. Cursor skips posts (Step 5).** Fetch 30, 2 are blocked, show 20. If all 30 were "examined", the cursor is ID 30 and 8 visible posts are never shown.
Fix: the cursor is the last candidate consumed when the 20th post passed; unused fetched candidates are not examined.

**E4. "Newer than the newest" loses posts routinely (Step 5).** Large authors' posts appear in about 1 s, pushed ones in up to 10 s or more. The client sees a large author's ID 105, then ID 103 lands in the timeline. Asking for IDs above 105 never returns it. "Waits for the next refresh" is true only for a full reload from the top. Clock skew between ID makers does the same.
Fix: newer-fetch from (newest minus an overlap window) and let the client drop duplicates.

**E5. "End the feed at the oldest timeline entry" empties some feeds (Step 5).** A new user, or one following only large authors, has an empty or tiny timeline, so their pulled posts are cut off.
Fix: apply the cut only when the timeline is full (has been trimmed at 800).

**E6. A lost timeline is not detected as lost (Steps 4, 8).** Machine dies, the replacement is empty, fan-out workers add new IDs, so the key now exists with 3 entries. The next read sees a timeline and never rebuilds (and with E5 the feed ends after 3). Also a post fanned out while a rebuild runs can be overwritten by the rebuild's save. Returning inactive readers hit both.
Fix: keep a "built" marker; workers skip timelines without it; a rebuild sets "building" first so inserts accumulate, then merges (union, never replace) and marks built.

**E7. The case against pull does not survive the page's own numbers (Step 3).** The page puts 1,000 authors' lists on every feed server because they are small. All authors are small too: 100 M posts a day x 16 bytes = 1.6 GB of IDs a day, against 3.84 TB of timelines. A replicated in-memory recent-posts index makes the 200 lookups local, so "waits for the slowest machine it asks" does not apply. This is the strongest alternative (the page itself cites X doing something like it) and it is missing.
Fix: add it and argue honestly: the cost is merging 200 lists per read (6.9 M list reads/s at peak) against 516 k inserts/s, plus a full index on every server or a partitioned one. Say it is viable at this size.

**E8. 100x plan does nothing (Going deeper).** The scenario is 1 billion daily users, all active, so "push only to readers active in the last day" removes nothing. "Lower the threshold" trades inserts for lookups with no figure.
Fix: drop or restate the activity rule (for example, active in the last hour) and give one number for the threshold trade.

## Gaps

**G1. Threshold switching (Step 3, mistakes).** "Until those posts have aged out" is undefined: timelines are bounded by count, not age. Upward crossing: the splitter skips the push before readers' copy of the large set includes the author, or before the recent list is filled. An author hovering at 100 k flaps. How a read finds "large authors I follow" is not said.
Fix: hysteresis (pull above 100 k, push again below, say, 50 k); publish the author as pulled before the first skipped push; keep pulling for a stated time or backfill on the way down.

**G2. Own posts (Step 5).** The write path fills recent lists only for large authors. Say where a small author's own list comes from (post store primary, about 34,700 extra reads/s at peak, or a list written by the post service). A lagging replica breaks "see your own post".

**G3. Ranking cost omitted (Step 7).** Candidates are 800 pushed plus 5 x up to 800 pulled, up to 4,800. Filtering 800 alone is 34,722 x 800 = 28 M post checks/s, about 27 times the 1.04 M in Step 5.
Fix: cap candidates per source and state the filtering load.

**G4. "Few dozen machines" (Step 2).** A sorted set costs several times 16 bytes per entry (needs a source if quantified). Either say a packed list is assumed, or say overhead may multiply the machine count. Step 8 "lose one with no replica" should note this contradicts the 3 copies and is the bad case.

**G5. 10x section.** "Follower counts grow with the audience" contradicts "hybrid inserts are ten times 172,000" (that assumes unchanged counts), and 10,000 large accounts x 500 k followers over 1 B users is 5 follows each, not 10. Post lookups reach about 10 M/s and are not mentioned. Re-reading 128 MB every second on every server is about 1 Gbit/s each: say updates are deltas. Say what breaks first.

**G6. Follow churn (Steps 4, 6).** Unfollow then refollow: the late cleanup removes the freshly backfilled posts, and nothing restores them. Repeated follow/unfollow also creates unlimited jobs.
Fix: cleanup rechecks the follow before removing; rate-limit follows.

## Nits

- Frontmatter summary gives away Step 3 before the reader tries.
- Re-ranking after a snapshot expires needs a stored "already shown" set; none is described.
- A retried lossy job re-rolls the dice; hash (reader, post) instead.
- The threshold assumes no middle-group author exceeds 100 k and no top-group author is below it; say so.

## Checked and correct

198.5, 230 k and 689 k inserts/s, skew shares, 96 s, 172 k and 516 k, 5 large follows, 12.8 MB, 3.84 TB, 1.04 M lookups, 16 GB snapshots, rebuild loads, 10x and 100x rates. Check-yourself 1 and 2 are right.
