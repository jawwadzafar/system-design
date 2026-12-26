FAIL

# Fact check 1: news-feed (content/cases/news-feed.md)

Checked 2026-12-26. Sources downloaded again with curl (default client) and read as text; arithmetic redone with python3.

Counts (69 claims): supported 37, supported with a wording fix 7, not supported 3, could not verify 0, own inference 22. One own inference (delete and local copies) does not hold.

## Fixes that block a pass

1. Threads: 'that job' turns a follow-creation backlog into a post-backfill job.
2. X: 'deleted accounts' is not in the source; it says suspended or deactivated.
3. Feeding Frenzy: the reason Alternative 3 loses is wrong for a newest-first feed (the paper then chooses per reader). State the ordering condition and fix the 'busy author' sentence.

## Should also fix

- Delete versus feed servers' local post copies (claim on Step 6).
- The wording fixes in the table.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Brief inputs: 100M daily users, 1 post, 10 opens, follows 200, peak x3, 30M account, 10 s, 0.5 s | The brief | own inference | Phrased as 'Say' | - |
| 2 | Follower table: 100/99%, 5,000/0.99%, 500,000/0.01%; last group 1,000 accounts incl. the 30M one | Your turn | supported with a wording fix | Phrased as 'Suppose'. 10,000 posts a day from 1,000 accounts is 10 each, against 'Each posts once' | Say 'one post a day on average; the largest post about ten' |
| 3 | Requirements: must be right / may be wrong / out of scope | Step 1 | own inference | Labelled 'one reasonable design' | - |
| 4 | 86,400 s; 100M posts; 1,157/s; 3,472/s peak | Step 2 | supported | python3: 1157.4, 3472.2 | - |
| 5 | 1e9 reads; 11,574/s; 34,722/s | Step 2 | supported | python3 | - |
| 6 | 99 + 49.5 + 50 = 198.5 followers per post | Step 2 | supported | python3: 198.5 | - |
| 7 | 230,000 inserts/s; 689,000 peak | Step 2 | supported | 229,664; 689,192 | - |
| 8 | Top group 0.01% of posts, 25% of inserts; 5,000 group 0.99% and 25% (text, alt) | Step 2, skew | supported | 25.2%, 24.9% | - |
| 9 | 10,000 posts a day; 5 billion of 19.85 billion inserts | Step 2 | supported | python3 | - |
| 10 | skew.svg: title, desc, legends 99/0.99/0.01 and 50/25/25, bar widths | skew.svg | supported | Widths 171.6/84.8/85.7 match 49.9/24.9/25.2%. The two tiny post bars are drawn at a 2-unit minimum, not to scale | - |
| 11 | Mastodon home feed keeps newest 800, late 2026 | Step 2 | supported | feed_manager.rb main: MAX_ITEMS = 800; trim removes past it | - |
| 12 | 16 B entry; 1.28 TB; 3.84 TB with 3 copies | Step 2 | supported | python3 | - |
| 13 | 1 KB a post; 100 GB a day; 36.5 TB a year | Step 2 | supported | python3 | - |
| 14 | Reads 10:1; 3.84 TB fits in a few dozen machines; bursts are the problem | Step 2 | own inference | 3.84 TB / 48 = 80 GB; reasonable | - |
| 15 | Push/pull definitions | Step 3 | supported | Feeding Frenzy s.1 | - |
| 16 | Jaz, 2025: a reference to each post inserted into every follower's timeline | Alt 1 | supported | 'a reference to your post is fanned out ... inserting a new row into each of their Timeline tables'. Lossy drops are explained at Step 8 | - |
| 17 | Push wins with a follower ceiling; pull wins when posts rarely read, follow lists short, or ranking needs a wide set | Alt 1, Alt 2 | own inference | Unlabelled; missing from the 'Our own reasoning' list | Add 'when each design wins' to that list |
| 18 | 1M inserts/s: 311,000 spare; 30M takes about 96 s; 3M/s for 10 s | Alt 1 | supported | 96.46; 3,000,000 | - |
| 19 | Meta 2015: Facebook feed service works at read time; aggregator asks many leaf machines holding recent actions, ranks and filters | Alt 2 | supported | Multifeed post: 'looks up the user's friends, finds all their recent actions'; 'each aggregator fanned out the request to all the leaves' | - |
| 20 | 2.3M author lookups/s; 6.9M peak; read waits for slowest machine | Alt 2 | supported | 2,314,815; 6,944,444 (second part own reasoning) | - |
| 21 | Threshold 100,000; largest push 100,000 inserts = 0.1 s | The pick | own inference | Arithmetic right. Assumes every account in the 500,000-average group is over 100,000; not stated | State it |
| 22 | '1,157 x 0.0001 x 500,000 = 57,870' | The pick | supported with a wording fix | As written it is 57,850; 57,870 comes from the unrounded 1,157.4 | Write 'about 57,900' |
| 23 | 172,000 left, 516,000 peak; 500M follows; 5 per user; 57,870 extra lookups; one saved per one added | The pick | supported | 171,875; 515,625; 5; 57,870 | - |
| 24 | 12.8 MB of recent posts, held on each feed server, refreshed each second | The pick | supported | 12.8 MB; design is own reasoning, listed | - |
| 25 | 2010 paper, Yahoo! Research and Princeton, chooses push or pull for each reader-author pair; rule compares view rate with post rate, not follower count | Alt 3 | supported with a wording fix | Abstract and Lemma 1: per pair ONLY under per-producer ordering. Under global time order (this page's 'newest first' feed) Lemma 2 divides the reader's view rate by the SUM of post rates of everyone followed, and Theorem 2 chooses 'separately ... for each consumer'. Both also use the cost ratio H/L | Say: per pair when order is kept only per author; for a strictly newest-first feed, one choice per reader, using the total rate of all they follow |
| 26 | 'A frequent reader of a busy author can be worth pushing to' | Alt 3 | supported with a wording fix | Push if view rate / post rate >= H/L. A busier author pushes the pair towards pull | 'A reader who looks often, compared with how often the author posts, is worth pushing to, however many followers the author has' |
| 27 | It loses because it asks you to track and revisit a choice across 20 billion follows | Alt 3 | not supported | For a newest-first feed the paper's Theorem 2 makes the choice per consumer (100M readers here), not per follow. 3.2.3 also says only changed edges need re-optimising. 100M x 200 = 20 billion is right arithmetic for the wrong count | Give a reason that holds, e.g. it needs per-reader view rates and per-author post rates and costs H and L, and bounds total cost, not the size of one job |
| 28 | Wins when you must squeeze total cost and reading habits differ | Alt 3 | own inference | Matches the paper's aim of minimising total cost | - |
| 29 | write-path.svg and alt: save post and event, queue, splitter, batches of 1,000, large authors to recent-posts list only | Step 4 | own inference | Matches text | - |
| 30 | Stores, idempotency key, outbox, splitter, trim to 800, set semantics make retries safe, separate queues | Step 4 | own inference | Reasoning holds; write path is listed as own | - |
| 31 | 99,000 followers = 99 jobs | Step 4 | supported | 99,000/1,000 | - |
| 32 | A new follow should add recent posts to your timeline; a popular newcomer brings millions of follows | Step 4 | own inference | Mastodon merge_into_home does the first | - |
| 33 | Meta's Threads account: millions waiting to follow very famous people; first design of 'that job' could not cope; redesigned across many workers | Step 4 | not supported | Transcript: the job was copying the follow graph (creating the follows) when the awaited account signed up: 'backlog in the millions of people who were waiting to follow them ... redesign that system to horizontally scale'. It says nothing about adding posts to timelines, which is what 'that job' refers to here. Also a talk by one Meta engineer (Malkani, InfoQ), launch July 2023 | 'A Meta engineer's talk on launching Threads in 2023 says millions were waiting to follow some famous people, and the system that created those follows when they signed up could not cope until it was redesigned ...' |
| 34 | Mermaid read path; own posts join the merge; fetch 30 for 20 | Step 5 | own inference | Holds | - |
| 35 | 1.04M post lookups/s; 99% cache leaves 10,400 | Step 5 | supported | 1,041,667; 10,417 | - |
| 36 | Offset paging: 3 new posts move items 18-20 to 21-23; a delete skips one | Step 5 | supported | Slack post: page window 'potentially skipping or returning duplicate results' | - |
| 37 | Cursor, opaque token, examined-ID rule, newer-than query, late jobs, stop at oldest entry | Step 5 | own inference | Slack and X docs ('opaque strings') support cursor and opacity; rest listed as own | - |
| 38 | Read-time check list; follow and block lists fresh | Step 6 | own inference | Holds | - |
| 39 | Delete is one write to post store plus removal from post cache; hydration finds it gone | Step 6 | own inference | DOES NOT HOLD as written: Step 5 has feed servers keep their own short-lived copy of popular posts, which this removal does not reach, against the Step 1 'must be right' rule | Invalidate the local copies too, check a fresh deleted flag, or soften the requirement |
| 40 | Mastodon filters when adding to a feed; on unfollow or block removes matching IDs | Step 6 | supported with a wording fix | push/merge use filter_from_home; UnfollowService queues UnmergeWorker; AfterBlockService calls clear_from_home. 'Does both' follows a paragraph on read-time checks, but Mastodon's filter here is at write time | 'Mastodon filters at write time and cleans up on unfollow or block' |
| 41 | X's 2026 description checks visibility per post and viewer on the request path: blocks, mutes, protected and DELETED accounts | Step 6 | not supported | README: 'whether the viewer blocks, mutes or follows the author, whether that account is protected, suspended or deactivated'. The string 'delet' occurs nowhere in the README | 'protected, suspended and deactivated accounts' |
| 42 | Ranking funnel of five steps over up to 800 plus large authors' IDs | Step 7 | own inference | Holds | - |
| 43 | Meta 2021: light pass cut to about 500 before the heavy model | Step 7 | supported | 'in pass 0, a lightweight model is run to select approximately 500' | - |
| 44 | 'Unseen older posts became candidates again' | Step 7 | supported with a wording fix | 'Fresh posts that Juan has not yet seen but that were ranked for him in his previous sessions are eligible again' | 'Unseen posts ranked in earlier sessions became candidates again' |
| 45 | 6.9M heavy scorings/s; halving 200 halves it; snapshot 16 GB | Step 7 | supported | 6,944,444; 16.0 GB | - |
| 46 | Snapshot cursor; rerank when exhausted; visibility on every page | Step 7 | own inference | Listed as own | - |
| 47 | 10,000 inserts a day against 200; 800 entries under 2 hours | Step 8 | supported | 1.92 h | - |
| 48 | 'Many such readers on one machine make it hot' | Step 8 | supported with a wording fix | Jaz: one very active timeline is enough to slow those sharing its shard | 'Even one such reader can make a shard hot' |
| 49 | Lossy timelines: keep with probability min(limit/follows, 1); limit 2,000, 10,000 follows keeps 20% | Step 8 | supported | Jaz: loss_factor = min(reasonable_limit/num_follows, 1), 'for example ... 2,000'; 0.2 | - |
| 50 | Mastodon pushes only to accounts signed in within N days, 7 by default; rebuild on return | Step 8 | supported | activity.rb ACTIVE_DURATION 7; push_to_home returns unless signed_in_recently?; user.rb prepare_returning_user! regenerates | - |
| 51 | Rebuild steps; 60 machines: 579 reads/s, 116,000 lookups/s; all lost 6.9M | Step 8 | supported | 578.7; 115,741; 6,944,444 | - |
| 52 | rebuild.svg and alt; rebuild limits | Step 8 | own inference | Matches text; listed as own | - |
| 53 | Mistakes list, including threshold switch | Mistakes | own inference | Holds; 198.5 and 30M match | - |
| 54 | Fan-out lag: late posts, reply before original | Failures | own inference | Reasonable | - |
| 55 | Hachyderm Dec 2022: queue slowed in growth surge; suspected usage and queue priority; fix by priority through separate service units | Failures | supported | Postmortem: 'suspected to be the increase in usage ... as well as the queue priority'; 'Identifies queue priority fix using systemd units' | - |
| 56 | Jaz: hot shard from accounts following hundreds of thousands | Failures | supported | 'Hot Shards in Your Area' | - |
| 57 | Jaz: large-account fan-out 5-10 min (p99), under 10 s a few weeks after; fan-out not load time | Failures | supported | 'P99 duration for a full post Fanout ... 5-10 minutes ... <10 seconds' | - |
| 58 | mastodon.social: about eight days early 2025, some apps saw no timeline updates after Redis software change; invalid data; developer fix | Failures | supported | Jan 28 to Feb 5, 193 h 44 m. 'Redis-compatible' is a fair gloss | - |
| 59 | Stale large-author copy; slow dependency; fail closed on block check | Failures | own inference | Holds | - |
| 60 | 10x: 11,574 posts; 115,741 reads; 1.7M/5.2M inserts; 38.4 TB | Ten times | supported | 1.72M; 5.16M; 38.4 | - |
| 61 | 10x: large accounts become 10,000, 128 MB, 10 followed, 1.16M lookups; inserts still 10 x 172,000 | Ten times | own inference | Arithmetic right. If the spread of followers shifts, the 'ten times 172,000' insert figure, which keeps the old spread, no longer follows | Say the insert figure assumes the same spread |
| 62 | Regions fan out locally; 'the later step on a second region' | Ten times | own inference | topic-map has multi-region; unlinked | - |
| 63 | 100x: 116,000 posts; 17M/52M inserts; 1.16M/3.5M reads | Hundred times | supported | 115,741; 17.2M; 51.6M; 1.16M; 3.47M | - |
| 64 | 3.5M x 200 = about 690M scorings/s | Hundred times | supported | 694M (3.47M x 200) | - |
| 65 | Ten billion is more than there are people | Hundred times | supported | World population is about 8 billion (general knowledge; not load-bearing) | - |
| 66 | Feeding Frenzy uses reader frequency; follower count bounds a job | Reviewer | supported | Lemmas 1, 2 | - |
| 67 | X 2026 holds recent posts in memory and collects them per request | Reviewer | supported | 'assembled per request'; Thunder 'keeps recent posts ... in memory' | - |
| 68 | Self-check answers 1-3 | Check yourself | own inference | Holds; 5,000 inserts | - |
| 69 | Read or watch: Jaz 8 min; Meta funnel; Feeding Frenzy cost model; Threads talk with transcript incl. follow backlog | Read or watch | supported | Pages opened; Jaz shows '8 min read'; other times are estimates | - |

## Ledger findings

- Access levels match the research log. Nothing rests on model memory or a secondary summary. No talk is implied to have been watched.
- Mastodon row: removal on unfollow or block and rebuild on return also rest on `user.rb`, `services/unfollow_service.rb` and `services/after_block_service.rb` (main). The fact checker read the relevant passages on 2026-12-26; add them to the row (still `partial read`).
- Feeding Frenzy row: the fact checker read Lemmas 1-2, Theorems 1-2 and section 3.3. Level stays `partial read`.
- 'Our own reasoning' omits the 'wins when' conditions for the three alternatives.
- No copied text or figures; incidents are first-party.

## Link findings

- All 11 external links returned 200 and are the pages described.
- All 16 internal page links point to pages with `status: published`. The three images exist.

## What could not be checked

- Rendering on a phone (not a fact-check item; SVGs were read as source only).
- Figures in the Feeding Frenzy PDF and graphs in Jaz's post.
