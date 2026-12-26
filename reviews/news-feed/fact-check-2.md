PASS

# Fact check 2: news-feed (content/cases/news-feed.md)

Checked 2026-12-26. Scope: round 1 fixes, new or changed claims, and the staff-review-2 fixes. Unchanged claims were not re-checked. Feeding Frenzy, the Threads transcript, the X README, Jaz's post and feed_manager.rb were downloaded again. Arithmetic redone with python3.

Counts (30 items): supported 12, supported with a wording fix 4, not supported 0, could not verify 0, own inference 14.

## Claims

| # | Claim | Where | Verdict | Source and check | Fix |
|---|---|---|---|---|---|
| 1 | Per-author order: choice per reader-author pair; view rate against post rate, weighed by cost, not follower count | Alt 3 | supported | Feeding Frenzy Lemma 1, Theorem 1: push if view rate / post rate >= H/L | - |
| 2 | Newest-first: one choice per reader, total post rate of all they follow | Alt 3 | supported | Lemma 2, Theorem 2 | - |
| 3 | Why it loses: needs both rates and two costs; bounds total work, not one job | Alt 3 | own inference | Holds: a reader chosen for push gets every followed author's posts, the large one included | - |
| 4 | Threads: millions waiting to follow; the follow-creating system was redesigned across many workers | Step 4 | supported | Transcript: "backlog in the millions of people who were waiting to follow them ... horizontally scale and orchestrate a bunch of workers" | - |
| 5 | X: per post and viewer; blocks, mutes, protected, suspended, deactivated | Step 6 | supported | README request-path diagram and section 4 | - |
| 6 | Mastodon filters at write time, cleans up on unfollow or block | Step 6 | supported | As round 1 recommended | - |
| 7 | Posts per large account: one a day is an average, these about ten | Your turn | supported | 10,000 / 1,000 = 10 | - |
| 8 | Every top-group account above the threshold, others below (assumption) | The pick | own inference | Now stated | - |
| 9 | Inserts fall by about 57,900/s; 172,000 left, 516,000 peak; 57,870 lookups added | The pick | supported | 57,870; 171,875; 515,625 | - |
| 10 | Pull: 1.6 GB/day, 11.2 GB for 7 days, 3,472 posts/s, 6.9M list reads/s, about 35 cores at 1 ms | Alt 2 | supported | 11.2; 6,944,444; 34.7 | - |
| 11 | At 100x posts the index gains 160 GB a day | Alt 2 | supported | 100 x 1.6 | - |
| 12 | Hybrid preferred because "a read's cost does not grow with how many accounts you follow" | The pick | supported with a wording fix | The hybrid read still adds one list per large author followed (5 on average) | "grows only with the large accounts you follow" |
| 13 | 3.84 TB at 100 GB a machine is about 39 | Step 2 | supported | 38.4 | - |
| 14 | 39 machines: 890 missing reads/s, about 178,000 lookups; all lost 6.9M | Step 8 | supported | 890.3; 178,063 | - |
| 15 | "Even one such reader can make a shard hot", after a reader following 10,000 | Step 8 | supported with a wording fix | Jaz's case is accounts following hundreds of thousands; the post gives no hot shard at 10,000 | "Jaz reports that one account following hundreds of thousands can slow its whole shard." |
| 16 | 5 s local copies; 65 s worst case counted from load | Steps 5, 6 | own inference | Holds: delete cannot outlive 60 + 5 s | - |
| 17 | 17.4M ranked post checks, 174,000 to the store; 16 GB snapshot, 16 GB shown IDs; 6.9M scorings | Step 7 | supported | 17.36M; 173,611; 16.0; 6.94M | - |
| 18 | 10x: same spread; 38.4 TB; 128 MB; 10.4M lookups | Ten times | supported | python3 | - |
| 19 | 100x: 5.7M inserts saved; 50 follows; 58M lookups; 9.6 TB | Hundred times | supported | 5.73M; 49.9; 57.9M; 9.6 | - |
| 20 | Versions, marker, tombstone, equal-version fill (N1) | Step 6 | own inference | Fixed, walk A | - |
| 21 | Expiry and deadline counted from load (N2) | Step 6 | supported with a wording fix | Fixed, walk B. The marker's own lifetime is not said | "A marker lasts 60 seconds from when it is written." |
| 22 | Block in one place, no cross-shard transaction; follow committed on reader's side; 1.04M lookups (N3) | Step 6 | own inference | Fixed, walk C | - |
| 23 | Unfollow/refollow ordering and re-check; delete needs no timeline writes | Step 6 | own inference | Holds, walk D | - |
| 24 | Timeline states, lease, token, built only if every lookup succeeded (N4) | Step 8 | own inference | Fixed, walk E. "Outlives its lease fails the token check": the token changes only if another read takes over. An expired but untaken lease still matches. Harmless while the state stays building | "A rebuild that another has replaced fails the token check", or have the step refuse an expired lease |
| 25 | Recent lists: same states, refill from post store, absent is not empty (N4) | Step 8 | own inference | Fixed, walk F | - |
| 26 | Failover to a lagging copy can lose inserts and stay "built" | Step 8 | own inference | Holds and is labelled as open | - |
| 27 | Overlap, and discard the old list when the first page does not reach it (N5) | Step 5 | own inference | Fixed, walk G | - |
| 28 | Cursor at last examined; 22nd and 8 left; trimmed-timeline mark | Step 5 | own inference | Holds | - |
| 29 | Two thresholds; add to large set before stopping push; 30 days of pull going down | Step 4 | own inference | Holds; the gap for longer timelines is stated | - |
| 30 | rebuild.svg and write-path.svg text and alt | Steps 4, 8 | own inference | Match the text; the figure omits the failed-lookup branch, which the text gives | - |

## Race walks

- **A (N1).** Load v7; block commits v8; marker v8; storing v7 is refused; next load v8 is accepted as equal to a data-less marker. If v7 is stored before the marker arrives, the marker replaces it. A delete works the same way.
- **B (N2).** Marker lost: any old value was loaded before the commit, so its deadline is at most commit + 60 s. A stalled reader past its deadline is refused. A local post copy adds at most 5 s: 65 s.
- **C (N3).** Each check reads the side that was committed. A stale followee-side follow entry only causes an insert that the read check drops.
- **D.** Jobs for one reader stay in order, and clean-up re-checks the follow, so a late unfollow job cannot remove a refollow.
- **E (N4).** A worker job run before "building" is skipped, but its post was listed before the job was cut, so the rebuild reads it. A job run after is added and merged. A failed lookup leaves the timeline unbuilt.
- **F.** A post saved while a list is absent is in the post store when the refill reads it. A lookup on an absent list fails, so the timeline is not marked built.
- **G (N5).** A newest page that stops above (newest held minus 60 s) replaces the old list, so no hole remains.

## Round 1 fixes

All applied: Threads, X, the Feeding Frenzy rejection and "busy author" sentence, local copies against delete, follower table wording, "about 57,900", threshold assumption, "when each design wins" in the reasoning list, the Mastodon sentence and ledger files, and the 10x same-spread condition. The "Unseen older posts" sentence is gone. The hot-shard wording was applied but see item 15. Staff-review-2 nits (39 machines, 50 follows) are fixed.

## Wording fixes (do not block)

Items 12, 15, 21 and 24. Also, editorial: in Step 1 the "Seconds, not zero, lets facts be cached" sentence sits in the bullet about missed posts, but it refers to the delete and block bound.

## Ledger findings

Mastodon row now names the extra files; level `partial read` is right. The research log (W8) still lists only feed_manager.rb and activity.rb; the other files rest on the round 1 fact check. Feeding Frenzy row matches what was read. Nothing rests on model memory or a secondary summary, and no talk is implied to have been watched.

## Link findings

All 11 external links returned 200. Internal links checked point to published pages.

## What could not be checked

Phone rendering, and figures in the PDF and Jaz's graphs.
