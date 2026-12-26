# News feed: written sources

Researched 2026-12-26 for the case study `news-feed`.
Pages were downloaded with `curl` (default client name) and read as extracted
text, not as a tool's digest. Robots files were checked first. PDFs were read
through `pdftotext`, so figures (charts) were not seen.

Brief: design a home feed for a follow graph. In: fan-out on write, on read,
hybrid; ranking; pagination; deletes, unfollows, blocks; failure and scale.
Out: ads, model training, media storage, notifications.

## 1. Source access log

| ID | Source (author, title, year, URL) | Access | What was read |
|---|---|---|---|
| W1 | Silberstein, Terrace, Cooper, Ramakrishnan (Yahoo! Research, Princeton), *Feeding Frenzy: Selectively Materializing Users' Event Feeds*, SIGMOD 2010, https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf (copy on an author's lab site) | `partial read` | Abstract, sections 1 and 2, Lemmas 1 and 2 and the text around them, evaluation pages 8 to 10. Proofs skimmed, related work not read |
| W2 | Jaz, *When Imperfect Systems are Good, Actually: Bluesky's Lossy Timelines*, 2025-02-19, https://jazco.dev/2025/02/19/imperfection/ (personal blog of the engineer who made the change) | `full text read` | Whole post; graphs not seen |
| W3 | Yufei Zhu, *Serving Facebook Multifeed: Efficiency, performance gains through redesign*, Meta, 2015, https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/ | `full text read` | Whole post |
| W4 | Lada, Wang, Yan, *How machine learning powers Facebook's News Feed ranking algorithm*, Meta, 2021, https://engineering.fb.com/2021/01/26/core-infra/news-feed-ranking/ | `full text read` | Whole post |
| W5 | Bronson et al., *TAO: Facebook's Distributed Data Store for the Social Graph*, USENIX ATC 2013, https://files.usenix.org/s3fs-public/cdn/atc13-bronson.pdf | `partial read` | Abstract, introduction passages, association API, consistency summary, hot spots and high-degree objects (5.3, 5.4), failure passages |
| W6 | X, `xai-org/x-algorithm` README, 2026 (updates dated to 2026-10-26), https://github.com/xai-org/x-algorithm | `partial read` | Overview, request-path diagram, visibility filtering, component tables, filter table. No source code |
| W7 | Twitter, `twitter/the-algorithm` README, 2023 onwards, https://github.com/twitter/the-algorithm | `full text read` | README only |
| W8 | Mastodon, `app/lib/feed_manager.rb` and `app/models/concerns/user/activity.rb`, `main` branch, https://github.com/mastodon/mastodon | `partial read` | feed_manager: constants, push, unpush, unmerge, clear, populate, trim, filter_from_home. activity.rb: the first lines with `ACTIVE_DURATION` |
| W9 | Mastodon docs, *Scaling up your server* and *tootctl*, https://docs.joinmastodon.org/admin/scaling/ and /admin/tootctl/ | `partial read` | Redis passages; `feeds build` and `feeds clear` |
| W10 | Mastodon docs, API guidelines, https://docs.joinmastodon.org/api/guidelines/ | `partial read` | IDs and pagination |
| W11 | Slack, *Evolving API Pagination at Slack*, https://slack.engineering/evolving-api-pagination-at-slack/ (year not checked) | `partial read` | Requirements, offset and cursor sections |
| W12 | X API docs, *Pagination*, https://docs.x.com/x-api/fundamentals/pagination | `partial read` | Tokens, ordering, best practices |
| W13 | Xia et al. (Pinterest), *TransAct*, KDD 2023, https://arxiv.org/abs/2306.00248 | `partial read` | Abstract and introduction |
| W14 | Vorotilov, Shugaepov, *Scaling the Instagram Explore recommendations system*, Meta, 2023, https://engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/ | `partial read` | Funnel, retrieval, start of ranking. It is about Explore, not the follow feed |
| W15 | ScyllaDB, architecture page, https://www.scylladb.com/product/technology/ (year not checked) | `partial read` | Read by fact check 4 on 2026-12-26, with the glossary page /glossary/sstable/: writes go to a memtable in RAM, flushed to SSTables on disk, with a row cache. Added for that one point [verified: fact check 4] |

### Failed or refused

| Source | Result |
|---|---|
| blog.x.com: 2023 recommendation algorithm post, 2017 *Infrastructure behind Twitter*, 2013 *New Tweets per second record* | `could not access`: HTTP 403. Not retried, no archive used |
| LinkedIn, *FollowFeed: LinkedIn's Feed Made Faster and Smarter*, 2016 | `could not access`: the address redirects to www.linkedin.com, whose robots file forbids automated access. Redirect not followed |
| Pinterest engineering posts (smart feed), Instagram posts on Medium | Not fetched: medium.com robots refuses ClaudeBot |
| transparency.meta.com (feed ranking system cards) | Not fetched: robots refuses ClaudeBot |
| instagram-engineering.com | No connection |

A search tool returned summaries of some refused pages. Nothing from them is used.

## 2. Findings

### The problem
- A feed is a "latest or best items across everything I follow" query. Two ways
  to answer: **push** (write each event into each follower's stored feed) and
  **pull** (read the followed authors' own lists at request time). Fan-out and
  posting rates are very skewed, which is what makes one fixed choice poor.
  W1 [verified: read in source]
- Push versus pull is decided per **pair** of consumer and producer. Under the
  paper's per-producer ordering, push if (consumer's view rate / producer's
  event rate) >= H / L, where H is the cost to push one event and L the cost to
  pull from one producer. Under global time order the denominator is the sum of
  event rates of everyone that consumer follows. W1 [verified]
  This is stronger than the usual "celebrity threshold on follower count": the
  paper's rule does not use follower count. A frequent reader of a fast author
  can still be worth pushing to. [derived]
- The rule assumes H and L stay constant as load grows, and minimises total
  cost; a latency target may force extra pushes (NP-hard in general, the paper
  gives a greedy adaptive method). W1 [verified]
- Readers expect properties beyond order: no gaps per author, no duplicates,
  stable repeat views, and possibly diversity (one noisy author must not push
  out the rest). W1 [verified]

### Designs and when each fits
- **Push (materialised timelines)**: cheap reads, write cost proportional to
  followers. Bluesky does this: a post reference is inserted into each
  follower's timeline table, sharded by the reader; the page is then hydrated
  at read time. W2 [verified]. Mastodon keeps home feeds as sorted sets of
  status IDs in Redis. W8, W9 [verified]
- **Pull / aggregate at read**: Facebook's Multifeed (2015) indexes recent
  actions by author side in memory across leaf servers; an aggregator queries
  all leaves of a replica, then ranks and filters. About 20 leaves make one full
  copy of everyone's data. W3 [verified]. The 2021 post shows the same
  aggregator-leaf shape feeding ranking. W4 [verified]
- **In-memory recent posts by author, merged per request**: X's current For You
  uses "Thunder", which holds recent posts and returns those from followed
  accounts, beside out-of-network retrieval. W6 [verified]
- **Hybrid**: W1 (paper). Twitter's 2013 hybrid is in the talks file, from a
  secondary account only.
- **Do not fan out to the inactive**: Mastodon pushes only to accounts signed
  in within `USER_ACTIVE_DAYS`, default 7, and rebuilds the feed from the
  database for others. W8 [verified]
- **Bounded feeds**: Mastodon trims each home feed to 800 items (`MAX_ITEMS`)
  and rebuilds up to half that. W8 [verified]
- **Lossy push**: Bluesky drops a random share of writes to the timelines of
  accounts that follow very many: keep probability =
  min(limit / follows, 1), example limit 2,000. The set of heavy followers is
  cached and refreshed every 30 s. This limits the **reader** side hot spot,
  a different problem from the celebrity **author**. W2 [verified]

### Ranked versus chronological
- A chronological feed needs only order by time or ID. A ranked feed is a
  pipeline run per request: gather candidates, filter, fetch features, score,
  apply rules. Meta (2021): collect eligible inventory, light model cuts to
  about 500, heavy model scores them, a final pass adds diversity. Unseen and
  newly active older posts become candidates again, so "new since last visit"
  is not enough. W4 [verified]
- X (2026): assembled per request; in-network plus out-of-network candidates;
  filter; model predicts action probabilities; weighted sum with repeated-author
  decay; visibility filtering after ordering; blend ads. Posts older than 48
  hours are filtered. W6 [verified]
- X (2023 code): in-network search index supplied about 50% of For You posts.
  W7 [verified]. Do not present W7 as current; W6 replaced the design.
- Pinterest Homefeed (2023): three stages: retrieve thousands from billions,
  rank, blend. W13 [verified]
- Consequence for design: with ranking, a stored timeline is a **candidate
  cache**, not the final feed. [derived from W4, W6]

### Hot keys and celebrities
- Celebrity author under push: Bluesky's example of 2,000,000 followers, at
  about 600 µs per write, is about 20 minutes sequentially. Pages of 10,000
  followers with 1,000 concurrent writes: ideal 1.2 s, but the next page waits
  for the slowest write, so tail latency stacks and a job could take 5 minutes.
  W2 [verified]
- Hot shard from heavy followers: thousands of readers share a shard, so one
  very active timeline slows its neighbours. W2 [verified]
- Hot reads: a popular object can be read orders of magnitude more than others;
  TAO clones shards across followers, caches very hot items at the client with
  a version number, and can throttle. TAO stops caching complete edge lists
  above 6,000 edges of one type. W5 [verified]

### Pagination
- Offset paging on a list that grows at the head repeats or skips items, and
  cost grows with depth. A cursor naming the last item seen avoids both, at the
  price of no jump-to-page. W11 [verified]
- Tokens should be opaque and may expire. W12 [verified]
- Mastodon: `max_id`, `since_id` (newest ones after X), `min_id` (the page
  just after X, walking forward). W10 [verified]
- Ranked feeds: order is not a stable key, so an ID cursor alone does not
  work. X filters posts "already served earlier in the session" and posts
  already seen. W6 [verified]. That a design can keep the served set, or a
  snapshot of ranked IDs, per session and point the cursor at it is [derived].

### Deletes, unfollows, blocks, privacy
- Store IDs in the feed and hydrate at read; a deleted or hidden post then
  drops out at hydration. Bluesky stores references and hydrates. W2 [verified]
  for the mechanism; the delete benefit is [derived].
- Mastodon does both. On write it filters blocks, mutes, language and reply
  rules before adding. On unfollow or block, it scans that one home feed and
  removes the matching IDs; it has a remove-from-feed function that also
  streams a delete event (that deletes call it is inferred). W8 [verified: functions read; the callers that run
  them asynchronously were not read, so do not claim they are background jobs]
- X decides visibility per post and viewer on the request path, after ranking,
  from blocks, mutes, protected, suspended or deactivated accounts, country and
  labels; replies and quotes of a dropped post are dropped too. W6 [verified]
- Filtering after selection can leave a page short, so over-fetch. [derived]

### Failure modes to teach (mechanism; defences)
1. Fan-out queue lag after a big author or a spike: stale feeds. Watch age of
   oldest job; separate queues; hybrid. (W2; incidents file)
2. Hot shard from one heavy reader. Cap, lossy writes. (W2)
3. Feed cache lost or cold: rebuild from the post store, which is the source of
   truth; rebuilding all at once is itself a load spike. (W8, W9; spike is
   [derived])
4. Read-time scatter-gather: one slow leaf or a heavy user's request. Meta
   split aggregators from leaves so a heavy aggregation cannot destabilise a
   leaf. (W3)
5. Stale privacy: a copy made before a block. Check at read. (W6, W8)
6. Cursor drift: duplicates and gaps. (W11)

## 3. Numbers

Sourced (keep the conditions):

| Number | Conditions | Source |
|---|---|---|
| About 32 million users; timelines in hundreds of shards | Bluesky, Feb 2025 | W2 |
| More than 1 million timeline writes a second in busy periods | Bluesky, Feb 2025 | W2 |
| Timeline write about 600 µs average, p99 up to 15 ms | Bluesky ScyllaDB timelines cluster, before the change | W2 |
| P99 full post fan-out down over 96%: 5 to 10 minutes to under 10 s for large accounts; page fan-out p99 down over 90% | A few weeks after lossy timelines, Feb 2025. The fan-out figures, not feed read latency | W2 |
| 40% efficiency gain; 10% lower aggregator latency; aggregator:leaf hardware ratio 20:20 to 20:5 or 20:4 | Meta Multifeed, 2015; the ratio result is from internal experiments | W3 |
| Over 2 billion people; over 1,000 candidate posts per user per day; about 500 after the light pass | Facebook, Jan 2021 | W4 |
| Home feed cap 800 items; fan-out to users active in last 7 days (default) | Mastodon `main`, Dec 2026 | W8 |
| Hybrid improvement over the better-of pure policies from 14% to 30% as skew rises; push-all 47% more load than pull-all in an event-heavy case, pull-all 23% more than push-all in a query-heavy case | 2010 prototype on 6 PNUTS storage servers, 200,000 consumers, 67,921 producers, traces partly from Twitter and Yahoo!; CPU load | W1 |
| TAO: a billion reads and millions of writes a second | Facebook, 2013 | W5 |

Note on W1 row: the text says hybrid's improvement "over Push All or Push
None" rises from 14% to 30% with skew; it does not say "the better of". Quote it
as the source words it.

Derived (labelled; inputs on the page):
- 2,000,000 followers x 600 µs = 1,200 s = 20 minutes.
- 10,000-follower page x 1% slow = 100 writes; 100 x 15 ms = 1.5 s if they
  land on one routine; 200 pages x 1.5 s = 300 s. Worst case, not typical.
- Suggested illustrative inputs for the page (say "suppose"): 100 M daily
  users, 1 post and 10 feed reads per user per day, mean 200 followers.
  Posts 100e6/86,400 = 1,157/s. Feed reads 11,574/s. Push inserts
  1,157 x 200 = 231,000/s. Pull with 200 followees: 11,574 x 200 = 2.3 M
  author lookups/s before batching. Timeline store: 100e6 x 800 entries x
  16 bytes = 1.28 TB raw, before replicas and overhead. Entry size is assumed.
  Note: "mean followers" must be weighted by posting, since the accounts with
  many followers may post more.

## 4. Disagreements and open questions

- Where to push: per pair by rates (W1), by author size (Twitter, secondary),
  by activity of the reader (W8), or push always and drop for heavy readers
  (W2). These solve different skews and combine.
- Meta reads at request time; Bluesky and Mastodon push. Scale alone does not
  decide; ranking depth and candidate sources do. [derived]
- No first-party, currently accessible account of Twitter/X home timeline
  fan-out was found. No first-party LinkedIn or Pinterest smart feed text was
  reachable. Whether W2's design is unchanged since Feb 2025 is not checked.
- No source read gives a number for cursor or delete handling.

## 5. Further reading picks

1. W2, about 8 minutes: the clearest account of a push feed meeting skew.
2. W1, 45 to 60 minutes (12 pages or more): the push or pull rule and why it is per pair.
3. W4, about 12 minutes: a ranking funnel in plain words.
4. W3, about 6 minutes: aggregator and leaf.
5. W11, about 10 minutes: offsets against cursors.
(Reading times are estimates.)
