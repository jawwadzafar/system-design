# Fan-out (step 62): written sources

Question: build the feed when you write or when you read? In scope: push, pull
and hybrid as a strategy for any feed, inbox or notification list; what decides
it; costs and failure modes. Out of scope: how updates reach an open screen
(push-or-poll), one hot key in general (hot-keys), the full worked feed design
(news-feed case, which the page should link to rather than repeat).

Researched 2026-12-26. Robots files checked by script; pages fetched with curl
(default client name) and converted to text. "Partial" rows were read by search
and the passages around hits. Figures were not seen.

## Source access log

| ID | Source | Access | What was read |
|---|---|---|---|
| W1 | Silberstein, Terrace, Cooper, Ramakrishnan, *Feeding Frenzy*, SIGMOD 2010, https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf | partial read | Introduction, push/pull decision rule, parts of the evaluation |
| W2 | Jaz, *When Imperfect Systems are Good, Actually*, 2025, https://jazco.dev/2025/02/19/imperfection/ (engineer's personal blog) | full text read | Whole post |
| W3 | Yufei Zhu, *Serving Facebook Multifeed*, 2015, https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/ | full text read | Whole post |
| W4 | Mastodon documentation, *Scaling up your server*, https://docs.joinmastodon.org/admin/scaling/ | partial read | Queues and Redis passages |
| X1 | LinkedIn Engineering, FollowFeed | could not access | Robots file refuses AI clients; not fetched |
| X2 | Stream (getstream.io) activity feed article | could not access | HTTP 404 on the address tried |

## Findings

### What it is
- Two basic strategies: push each event into a stored feed per reader, or pull
  from per-author stores when the reader asks (W1). [verified: read in source]
- Events fan out, multiplying load, and both fan-out and event rate are very
  uneven across authors, so one strategy for everyone fits badly (W1).
  [verified: read in source]

### Choosing
- The paper's rule: push for a reader and author pair when the reader looks
  often relative to how often the author posts, allowing for the relative cost
  of a push and a pull; otherwise pull (W1). [verified: read in source]
- Deciding pair by pair minimises total cost under the paper's assumptions,
  which include constant cost per push and per pull as load grows (W1).
  [verified: read in source]
- A reader who rarely returns makes pushing wasteful, because newer events
  replace pushed ones before anyone sees them (W1). [verified: read in source]
- A feed can also be pulled from an in-memory index: Meta described aggregators
  that query leaf servers holding recent actions at request time (W3).
  [verified: read in source]

### Costs
- Push: one write per follower, plus trimming and storage per reader (W2).
  [verified: read in source]
- Pull: each request queries many stores; aggregator work is CPU heavy and the
  index memory heavy, so Meta split them onto different machines (W3).
  [verified: read in source]

### Failure modes and defences
- A very followed author's post takes a long time to push, and slow writes
  stack up because follower pages are processed in order (W2).
  [verified: read in source]
- A reader who follows enormous numbers of accounts makes their own stored feed
  very hot and slows others on the same shard. Bluesky drops some of those
  writes on purpose, more the further past a follow limit (W2).
  [verified: read in source]
- A heavy read request in a shared pull server could destabilise the
  co-located index and cascade (W3). [verified: read in source]
- Delivery work competes in queues: a full higher-priority queue delays others;
  separate processes per queue help. Home feeds live in Redis (W4).
  [verified: read in source]

## Numbers

| Number | Conditions | Source |
|---|---|---|
| Mean timeline write about 600 microseconds, P99 up to 15 ms | Bluesky, ScyllaDB, 2025 | W2 |
| 2,000,000 followers: about 1.2 s ideal at 1,000 concurrent writes, worst case up to 5 minutes | Author's estimate, same system | W2 |
| P99 full fan-out for large accounts from 5-10 minutes to under 10 s | After lossy timelines | W2 |
| Over 1 million timeline writes a second at busy times; about 32 million users | Bluesky, 2025 | W2 |
| Push-all 47% more load than hybrid; pull-all 23% more than push-all | One experiment in the paper; recheck which setting | W1 |
| CPU to memory server ratio 20:20 down to 20:5 or 20:4; 40% efficiency gain | Meta Multifeed, 2015 | W3 |

Derived: cost of push per second is about posts per second times mean followers;
cost of pull is about feed loads per second times accounts followed. Compare the
two for the product before choosing. [derived]

## Disagreements and open questions
- W1 recommends a per-pair hybrid; W3 describes pulling at read time. They
  measure different systems and years; neither disproves the other.
- The news-feed case picks pull from an in-memory index. The strategy page
  should state the same deciding quantities so the two agree.
- Nothing read gives a follower-count threshold that transfers between systems.

## Further reading picks
- W2, short (about 8 minutes, as the page states): one concrete failure and fix.
- W1, a research paper: the decision rule.
- W3, short: pull at read time at large scale.
