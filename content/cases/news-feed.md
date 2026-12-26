---
title: "A news feed"
slug: news-feed
type: case-study
stage: case-studies
learned:
  - "Work out fan-out load from follower counts, and show what a skewed spread does to it."
  - "Size two feed designs at the same scale, and compare what each one costs."
  - "Keep deletes, blocks and privacy correct after the data behind a feed changes."
summary: "Design a home feed by sizing push against pull at the same scale, and keep deletes and blocks correct."
minutes: 21
status: published
fact_check: pass          # round 6, 2026-12-26, reviews/news-feed/fact-check-6.md
comprehension: pass       # round 3, 2026-12-26, reviews/news-feed/comprehension-3.md
last_reviewed: 2026-12-26
---

# A news feed

## The brief

Design the home feed of a social product: each user sees posts from the accounts they follow, newest first, with ranking added later. Users post, follow, unfollow, block, delete and scroll.

Say 100 million daily users. Each posts once a day on average, opens the feed 10 times a day and follows 200 accounts. Peak traffic is three times the average. The largest account has 30 million followers.

A new post should reach followers within about 10 seconds, and a feed should load in under half a second. Plan for ten times the users.

## Before you start

- [What must you know before you design?](../decisions/requirements-first.md)
- [How big is it? Estimating load](../decisions/estimate-load.md)
- [How do queues and logs work?](../blocks/queues-and-logs.md)
- [How is data split across machines?](../blocks/partitioning.md)
- [Should you copy data to make reads fast?](../decisions/denormalise.md)
- [Call it now or queue it for later?](../decisions/sync-or-async.md)
- [How do you make a retry safe?](../decisions/idempotency.md)

## Your turn

Take 45 minutes first. **Fan-out** means copying one post to many places, one per follower.

1. What must the feed guarantee, and what may it get wrong?
2. How many posts, feed reads and copies per second are there, on average and at peak?
3. Is the feed built when a post is written, or when it is read? Size both at ten times the users.
4. What happens when the account with 30 million followers posts?
5. How does a reader scroll to the next page without repeats or gaps?
6. A post is deleted, or an author blocks a reader. What changes?
7. Where does ranking fit?
8. A machine holding feed data is lost. What then? And what of a reader who follows 10,000 accounts, or is away for a month?

For question 2, suppose followers are spread like this, counted over posts:

| Author's followers, average | Share of all posts |
|---|---|
| 100 | 99% |
| 5,000 | 0.99% |
| 500,000 | 0.01% |

The last group is 1,000 accounts, the 30 million one included. One post a day is an average: these post about ten.

## A worked answer

One possible design.

### Step 1: requirements

Decide what the feed must get right, and what it may get wrong.

<details>
<summary>What must the feed guarantee?</summary>

**Must be right:**

- A delete, block or privacy change takes effect within seconds, and within about a minute even when something fails. Allowing seconds, not zero, means [checks can use cached copies](../decisions/how-consistent.md).
- You see your own post as soon as you have made it.
- A post the author saved is never lost.

**May be a little wrong:**

- A new post may arrive seconds late.
- Two posts made moments apart may appear in either order.
- A feed may stop after a few days, or be incomplete during a failure.

**Out:** [media](../decisions/blob-storage.md), notifications, ads, search and recommendations.

</details>

### Step 2: estimates

Turn the inputs into rates, and size two stores. Built feeds: 800 entries of 16 bytes each, in 3 copies. Recent post IDs by author: 16 bytes each, kept 7 days.

<details>
<summary>How big is it?</summary>

A day has 86,400 seconds.

**Posts:** 100,000,000 users × 1 post = 100,000,000 a day. Divided by 86,400, about 1,157 a second, and 3,472 at peak.

**Feed reads:** 100,000,000 × 10 = 1,000,000,000 a day. Divided by 86,400, about 11,574 a second, and 34,722 at peak.

**Copies, if every post goes to every follower.** First the average followers per post, weighted by the table:

- 0.99 × 100 = 99
- 0.0099 × 5,000 = 49.5
- 0.0001 × 500,000 = 50
- Total = 198.5 followers per post.

So 1,157 × 198.5 = about 230,000 inserts a second, and 689,000 at peak. An insert is one post ID added to one reader's stored feed.

![The largest authors make 0.01% of posts but 25% of all the inserts, and authors averaging 5,000 followers make 0.99% of posts and another 25%.](../assets/news-feed/skew.svg)

*Derived from the illustrative follower table above.*

The top group writes 100,000,000 × 0.0001 = 10,000 posts a day. Each costs 500,000 inserts, so together they cost 5 billion a day. All posts cost 100,000,000 × 198.5 = 19.85 billion. One post in ten thousand causes a quarter of the work.

**Storage for stored feeds.** Say each feed keeps its newest 800 entries, as the home feed of Mastodon, an open-source social server, did in late 2026. The 16 bytes are a post ID and an author ID.

- 100,000,000 × 800 × 16 bytes = 1.28 TB.
- With 3 copies = 3.84 TB.

That assumes a packed array; other structures use more.

**Recent IDs by author.** 100,000,000 posts × 16 bytes = 1.6 GB a day, so 11.2 GB for 7 days, one copy, before overhead.

**What the numbers decide:**

- One copy of each: built feeds are 1.28 TB, recent IDs 11.2 GB.
- Building at write time costs 230,000 ÷ 11,574 = about 20 inserts per feed read. Gathering at read time costs 200 list lookups per read.
- With built feeds, a few very large authors cause much of the writing.

</details>

### Step 3: when is the feed built?

Choose by sizing both at ten times the users. Say a machine has 32 cores and 100 GB of memory, merging 200 lists takes 1 ms of one core, and 1 call in 100 to a machine is slow. Today's workers insert 1,000,000 IDs a second into built feeds. Copies are spread over three **zones** (groups of machines that can fail together), and processors should stay under half busy with a zone lost.

<details>
<summary>When should a feed be built?</summary>

**Push** (fan-out on write) inserts a new post's ID into each follower's stored feed, its **timeline**. **Pull** (fan-out on read) stores it once under the author, and merges at read time.

#### Alternative 1: push everything

Bluesky, a social network, pushes. Its engineer Jaz described in 2025 inserting a reference to each post into every follower's timeline. If a product capped followers, no single post could flood the workers, and this would be safe.

Here one post can flood the workers, even today. At peak they carry 689,000 of their 1,000,000 inserts a second, so a 30 million account's post takes 30,000,000 ÷ 311,000 spare = about 96 seconds. Delivering it in 10 needs about 3.7 million a second in all. You could buy that, mostly to sit idle.

#### Alternative 2: push, except for the largest authors

This **hybrid** removes the flood. Accounts over, say, 100,000 followers are not pushed. Their recent posts are fetched at read time and merged with the timeline.

At ten times the users, same spread of followers:

- Inserts: the pushed followers per post are 198.5 − 50 = 148.5. 11,574 posts × 148.5 = 1,718,750 a second, 5.2 million at peak.
- Timelines: 1,000,000,000 × 800 × 16 bytes × 3 copies (one per zone) = 38.4 TB, which is 384 machines.
- Reads: 10,000 large accounts × 500,000 followers = 5 billion follows, or 5 per user. A read merges those 5 lists, held on every feed server, with its timeline.
- Merging 6 lists takes 6 ÷ 200 × 1 ms = 0.03 ms, about 10 cores.

#### Alternative 3: choose by how often people look

A 2010 paper from Yahoo! Research and Princeton, *Feeding Frenzy*, chooses push or pull by comparing how often the reader looks with how often posts arrive, weighed by the cost of each. If order matters only within one author's posts, so authors may be mixed in any order, it chooses for each reader-author pair, and a reader who looks often, compared with how often the author posts, is worth pushing to, however many followers the author has.

For a strictly newest-first feed, it chooses once per reader, using the total post rate of everyone they follow. It loses here because it tracks a rate for every reader and author, and does not limit one job: a huge post is still written to every reader chosen for push.

#### The pick: pull, from an index in memory

Keep each author's last 7 days of IDs in memory, split by author.

- Index: 1,000,000,000 posts × 16 bytes × 7 = 112 GB before overhead. That is more than one machine, so 2 **shards** (parts) of 56 GB.
- Merging: 347,222 reads a second at peak × 1 ms = about 347 cores, or 174 a shard.
- Copies: 18 of each shard, 6 in each zone, so 36 machines. They run 30% busy, and 45% with a zone lost. Lose one more machine and its shard is still under half busy, at 49%.

The 30 million account's post is one ID per copy of its shard.

#### Side by side, at ten times the users

| At peak | Pull | Hybrid |
|---|---|---|
| Copies | 18 | 3 |
| Machines | 36 | 384 + workers |
| Memory | 2 TB | 38.4 TB |
| Merge cores | 347 | 10 |
| Writes/s | 34,722 | 5.2 m |
| Traffic, GB/s | 0.9 | 0.4 |
| Shards/read | 2 | 1 |
| Slow reads | 2% | 1% |

Pull sends 200 author IDs of 8 bytes and gets 30 entries of 16 bytes from each of 2 shards: 2,560 bytes a read. The hybrid reads 30 × 16 = 480 bytes (0.17 GB/s) and writes 5.2 million × 3 × 16 bytes (0.25 GB/s). Slow calls assume independent shards: 1 − 0.99 × 0.99 = 2%.

**So we pull.** It needs about a tenth of the machines, and has no fan-out jobs to fall behind. With 200 entries a timeline instead of 800, the hybrid still needs 96 machines. Meta described a feed service gathering at read time in 2015.

#### What this comparison does not settle

- **It assumes timelines live in memory.** Jaz's account puts Bluesky's timelines in ScyllaDB, a database that stores on disk. That may need far fewer machines and might close the gap; we have not sized it.
- **1 ms and 1 in 100 are assumptions,** and the 1 ms covers merging, not handling requests. Measure both.

#### When to take the hybrid instead

- **Gathering gets about 12 times dearer.** 384 machines × 32 cores = 12,288. Two thirds survive a lost zone, and half busy leaves 4,096 merge cores: ÷ 347,222 reads = 12 ms each. Longer follow lists, more opens or ranking could get there.
- **The index needs many shards.** Keep 90 days and it is 1.44 TB: 26 shards of 56 GB. Each does only 347 ÷ 26 = 13 cores of work, so 3 copies, one per zone, suffice: 78 machines. Then 1 − 0.99²⁶ = 23% of reads hit a slow call. Ask a second copy after a short wait. If reads still miss half a second, stored timelines earn their memory.

</details>

### Step 4: the write path

Trace one post from the author's phone to a follower's screen.

<details>
<summary>What happens to a new post?</summary>

![A post is saved with an event, a relay moves the event to a log, and every copy of the author's index shard adds the post ID.](../assets/news-feed/write-path.svg)

*Our design.*

**Stores:**

- **Post store:** the truth for posts, [split by author ID](../decisions/shard-a-database.md).
- **Recent-post index:** each author's post IDs for 7 days, in memory, split by author, in several copies.
- **Follow store:** whom each user follows, split by follower.

**The path:**

1. The client sends the post with an [idempotency key](../decisions/idempotency.md), so a retry does not post twice.
2. The service saves the post and a "new post" event in one transaction. This is the [outbox pattern](../decisions/cross-service-transactions.md): a relay later moves the event to a log, so a saved post cannot be forgotten.
3. Each index copy reads the log in order, adding a new post's ID or removing a deleted one. Lists are sets, so repeats are harmless. Stop asking a copy that lags too far.

Step 3 is [queued work](../decisions/sync-or-async.md).

**Your own posts do not wait.** Each feed read also asks the post store's primary (the copy that takes writes) for your newest posts, which sit on one shard, so a reload or a second device shows them while the index lags.

</details>

### Step 5: the read path and paging

Say what happens on one feed open, and how "next page" works while new posts arrive.

<details>
<summary>What happens on a feed open, and on the next page?</summary>

```mermaid
flowchart TD
    A["Feed request<br/>with a cursor"] --> B["Read follows,<br/>blocks, my posts"]
    B --> C["Ask each shard<br/>for 30 IDs"]
    C --> D["Merge, keep<br/>newest 30"]
    D --> E["Load posts, check<br/>until 20 pass"]
    E --> F["Return 20 posts<br/>and next cursor"]
```

Leave out authors you have blocked before asking. Each shard merges the lists of the authors it holds, and returns its newest 30 older than the cursor. A shard may hold more posts, older than the 30 it sent. So only the newest 30 of the combined answers are sure to be complete. To go further, ask again.

Loading posts from IDs is **hydration**. Load more than you need, say 30 for a page of 20, because some will be dropped. Ask the shards at most three times for one page, then return what passed with a cursor.

**The post cache.** At peak, 34,722 reads × 30 posts = about 1.04 million post lookups a second. With a [cache](../decisions/add-a-cache.md) that answers 99% of them, about 10,400 a second reach the post store. A very popular post is one very busy key, so feed servers also keep their own copy of it, for at most 5 seconds.

**Use a cursor, not page numbers.** The top moves, so page 2 by number repeats items. A cursor names where you stopped: "posts older than ID X". Make post IDs [sort by creation time](../decisions/choose-ids.md), and the same cursor works on every shard. Send it as an **opaque** token, one the client stores but never reads.

**Set the cursor at the last post you examined.** Say you loaded 30, two were blocked, so the 20th good one was 22nd in line. The cursor is that ID, and the other 8 start the next page. If all 30 run out first, the cursor is the 30th and you load more.

**Newer posts need an overlap.** A post stamped 10:00:05 can reach the index before one stamped 10:00:03. "Newer than 10:00:05" would never return it. IDs begin with the time, so the client can ask for everything from, say, 60 seconds before its newest post, and drop repeats.

If the first page of newer posts stops before reaching that point, posts may be missing in between. The client then throws away its old list and scrolls down from the new page. A post that reaches the index more than 60 seconds late shows only on a full reload.

**The feed ends at 7 days**, where the index ends. Older posts are still on each author's page.

</details>

### Step 6: delete, unfollow, block and privacy

Say what happens when a post is deleted, someone is unfollowed or blocked, or an account goes private.

<details>
<summary>What changes after a delete or a block?</summary>

A post ID in the index says nothing about who may see it. So **the check at read time is the guarantee**.

For each candidate, ask: is it deleted? Do I still follow the author? Has either of us blocked the other? May I still see it, if the account is now private? If it reshares or quotes a post, may I see that one too?

The follow list is read on every request, so an unfollow needs no other work.

**Keep each block in one place.** A block changes only the blocker's list. "Have I blocked them?" reads your list. "Have they blocked me?" reads the author's, so no transaction spans two users' shards. The price is one cached lookup per post loaded: 34,722 × 30 = 1.04 million a second at today's peak.

Cached facts have a race. A reader loads the old value, the change commits and clears the cache, and the reader then writes the old value back.

**Close it with versions.** Every post, account setting, follow list and block list carries a version, raised in the same transaction as the change.

1. A reader misses, and loads version 7 from the primary.
2. A block commits as version 8. The service replaces the cache entry with a marker: "version 8, no data". A delete's marker is a **tombstone**. It lasts 60 seconds from when it is written.
3. The reader tries to store version 7. It is older than the marker, so the cache refuses. This needs a cache that compares versions and stores in one atomic step.
4. The next reader loads version 8. The cache accepts a newer version, or an equal one when the entry is only a marker.

After a crash, the outbox redelivers markers.

**Bound it with expiry.** An entry expires 60 seconds after its value was **loaded**, not stored. The reader stamps that deadline when it starts the load, and the cache refuses one already past. Only posts, with their deleted state, also have local copies on feed servers. Those last 5 seconds, from when the server asks the cache for its copy. Blocks, follows and account settings come from the shared cache, with one exception.

**One key gets very hot.** Followers of the 30 million account are 3 in 10 users, so up to 0.3 × 34,722 = about 10,000 reads a second load its block list today, ten times that later. Feed servers keep 5 second copies of the block lists and settings of the largest authors.

**Add it up.** Normally the marker lands at once, and a change applies on the next read, or within 5 seconds where a local copy exists.

With markers lost or undelivered, an old value loaded just before the change can stay in the shared cache for 60 seconds. A server can copy it just before then and keep it 5 more: 60 + 5 = 65 seconds, or 60 without a local copy, give or take differences between server clocks. 

X's 2026 ranking code description checks visibility per post and viewer on the request path, including blocks, mutes, and protected, suspended and deactivated accounts.

</details>

### Step 7: ranking

Say where ranking sits, and what else it changes.

<details>
<summary>Where does ranking fit?</summary>

With ranking, the index only supplies **candidates** to a per-request funnel:

1. Ask each shard for its newest 500, and keep the newest 500 overall.
2. Filter what may not be shown.
3. Score them with a cheap rule or small model, keeping, say, 200.
4. Score those with the expensive model.
5. Apply rules, such as limiting one author's run.

Meta described this shape in 2021, about 500 candidates reaching the heavy model.

**Gathering gets dearer.** 500 entries of 16 bytes from each of 2 shards, plus the IDs sent, is 17,600 bytes a read: 6.1 GB/s at ten times the users, against 0.9. The 1 ms was assumed for 30 entries, so merging 500 will cost more. We have not sized that.

**Cap the candidates.** At peak, 34,722 × 500 = about 17.4 million post checks a second, against 1.04 million unranked. At 99% cache hits, 174,000 post lookups a second still reach the store. Block checks add one list per author, up to 200 a read.

Heavy scoring is 34,722 × 200 = about 6.9 million a second.

**Paging changes,** because a rerun reorders. So rank once, save 200 IDs as a **snapshot**, and let the cursor be "snapshot S, position 20". Say 10 million snapshots are live: 10,000,000 × 200 post IDs × 8 bytes each = 16 GB.

When a snapshot runs out or expires, rank again. Keep the shown IDs to avoid repeats, another 16 GB. Visibility checks run on every page.

</details>

### Step 8: lost data and unusual readers

A machine holding feed data is lost. Also consider a reader who follows 10,000 accounts, and one away for a month.

<details>
<summary>What if stored data is lost, or a reader is unusual?</summary>

At ten times the users, a shard is 56 GB.

**One copy lost.** The shard's other copies serve. The danger is the replacement: an empty copy that answers would silently hide half the authors. So it serves only when loaded:

![A new index copy takes a donor's lists together with the log position the donor has applied, replays the log from there, and only then serves reads.](../assets/news-feed/rebuild.svg)

1. A donor copy snapshots its lists **and the log position it has applied**, taken together, for each part of the log.
2. The new copy loads them.
3. It replays the log from that position, then keeps following it.
4. When it has caught up, it serves.

So a post at position 90 that a donor at 80 lacks still arrives.

**Restarts.** Each copy also saves such a snapshot to its own disk, so a restart needs no donor. Say the disk reads 1 GB a second: 56 GB takes about a minute, plus replay. Keep log events longer than the oldest snapshot's age, or use a donor. Restart a shard's copies one at a time.

**Every copy of a shard lost.** Note the end of the log, rebuild from the post store's primary, skipping deleted posts, then replay from the noted place. That is 1,000,000,000 × 7 ÷ 2 = 3.5 billion IDs. At 1,000,000 a second, say, that is an hour. Meanwhile feeds show one shard's authors, and should say so.

**A bad log event** can crash every copy of both shards at once. Check events before they enter the log, and set aside one that crashes a copy twice. 

**The heavy follower:** 10,000 follows cost 10,000 ÷ 200 × 1 ms = 50 ms of processor time a read, within the target. Cap follows.

**The absent reader** costs nothing. Push makes both harder: Bluesky, in Jaz's account, drops some writes to heavy followers' timelines, and Mastodon, an open-source social server, pushes only to accounts seen within 7 days by default.

</details>

## Where designs go wrong

<details>
<summary>Which mistakes and failures should you look for?</summary>

### Mistakes in the exercise

- **Choosing push before sizing pull.** The familiar answer costs far more here.
- **Using only the average follower count.** 198.5 hides a 30 million job.
- **Comparing designs at different scales.**
- **Trusting a cache with a block.**
- **Letting an empty copy serve.**
- **Sizing for a normal day,** not a lost zone.

### How it fails in production

**Index updates fall behind.** Watch every copy's lag. Queues can lag too: Hachyderm, a Mastodon server, reported in December 2022 that its post-delivery jobs ran late, and suspected more usage together with queue priority.

**One slow copy drags reads.** [Set a time limit](../decisions/timeouts-and-retries.md), ask a second copy, and if a shard still fails, say the feed is partial. If the block check fails, show less.

**A store swap changes behaviour.** The mastodon.social status page reports that for about eight days in early 2025, some apps saw no timeline updates after a switch from Redis, an in-memory data store, to compatible software. Test replacements with real queries.

**Many follows at once.** A Meta engineer's talk on launching Threads in 2023 says the system creating follows for some famous accounts could not cope until redesigned.

**If you push.** Jaz reports that at Bluesky the slowest 1 in 100 full fan-outs for large accounts took 5 to 10 minutes, and under 10 seconds a few weeks after dropping some writes. 

</details>

## Going deeper

### At ten times the scale

<details>
<summary>What grows first with ten times the users?</summary>

Step 3 sized this. Today one shard is enough: 11.2 GB and about 35 cores. By the same rule that is 6 copies, on 6 machines. At ten times it is 36.

Post lookups reach 347,222 × 30 = about 10.4 million a second at peak, so the post cache likely hurts first. Primaries also take one own-post query per read, 347,222 a second, about 3 times the 104,000 cache misses, still unsized. Other continents need index copies, which stretches the 65 second worst case.

</details>

### At a hundred times

<details>
<summary>What changes at a hundred times the load?</summary>

A hundred times the users exceeds the world, so read this as 1 billion users, each ten times as busy.

- Posts: 10 billion a day, so the index is 1.12 TB, or 20 shards of 56 GB.
- Reads: 3.5 million a second at peak, about 3,472 cores, or 174 a shard as before. 18 copies of each is 360 machines.
- A read asks 20 shards, and 1 − 0.99²⁰ = 18% of reads hit a slow call.
- ID traffic: 1,600 + 20 × 480 = 11,200 bytes a read, about 39 GB/s. Push plus pull moves about 4: 1.7 for reads and 2.5 for inserts.

Push plus pull needs 384 machines for timelines, and takes 52 million inserts a second at peak, in 3 copies. **The machine argument for pull is gone,** and slow calls and traffic count against it. At this load we would move to the hybrid, unless measured merges are far cheaper than 1 ms.

With ranking, 3.5 million × 200 is about 690 million heavy scorings a second.

</details>

### What a senior reviewer would push on

<details>
<summary>Which questions should you expect?</summary>

"What does a merge cost when measured?" The choice rests on it. "Does a delete clear screens already showing the post?" It cannot, so agree that with the product owner.

</details>

## Check yourself

**1. Which costs would you compare before choosing how a feed is built?**

<details>
<summary>Answer</summary>

The largest job a single post makes, and at the planned scale, memory for stored feeds against processor time and waiting per read. Here copying every post makes one enormous job. Skipping the largest authors removes it, but needs about 384 machines in memory against 36 for gathering. Much larger loads, or timelines on disk, reopen the question.

</details>

**2. A group product caps every group at 5,000 members. Which design would you start with?**

<details>
<summary>Answer</summary>

Start with gathering at read time, which stores each post once and has no fan-out jobs. The cap removes the flood that rules out pushing everything, so switch if measured merge work costs more than the copies.

</details>

**3. A reader reports seeing a post from someone who blocked them an hour ago. Where do you look?**

<details>
<summary>Answer</summary>

At the read path: an hour is far past the bound. Check that every path applies the block check, including ranked pages and reshares. Then look for the race: an old list written back after the block, with no version check or expiry to remove it.

</details>

## Read or watch next

- [When Imperfect Systems are Good, Actually](https://jazco.dev/2025/02/19/imperfection/), about 8 minutes: a push feed meeting skew.
- [How machine learning powers Facebook's News Feed ranking](https://engineering.fb.com/2021/01/26/core-infra/news-feed-ranking/), about 12 minutes: a ranking funnel.
- [Feeding Frenzy](https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf), 45 minutes or more: push or pull as a cost model.
- [Shipping Threads in 5 Months](https://www.infoq.com/presentations/threads-meta/), a talk with a transcript: a launch, follow backlog included. We read parts of it.

## Sources

| Source | Access | Used for |
|---|---|---|
| [Silberstein, Terrace, Cooper, Ramakrishnan, *Feeding Frenzy*, SIGMOD 2010](https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf) | partial read | Ways to build a feed |
| [Jaz, *When Imperfect Systems are Good, Actually*, 2025](https://jazco.dev/2025/02/19/imperfection/), the engineer's personal blog | full text read | A real feed, its database and timings |
| [ScyllaDB, architecture page](https://www.scylladb.com/product/technology/) | partial read | How it stores data |
| [Meta, *Serving Facebook Multifeed*, 2015](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/) | full text read | A real feed service |
| [Meta, *How machine learning powers Facebook's News Feed ranking algorithm*, 2021](https://engineering.fb.com/2021/01/26/core-infra/news-feed-ranking/) | full text read | Ranking |
| [X, x-algorithm README, 2026](https://github.com/xai-org/x-algorithm) | partial read | Checks in a real feed |
| [Mastodon, feed_manager.rb and activity.rb, main branch, 2026](https://github.com/mastodon/mastodon) | partial read | Limits in a real feed |
| [Slack, *Evolving API Pagination*](https://slack.engineering/evolving-api-pagination-at-slack/) | partial read | Paging |
| [X API documentation, *Pagination*](https://docs.x.com/x-api/fundamentals/pagination) | partial read | Paging |
| [Zahan Malkani, *Shipping Threads in 5 Months*, InfoQ, 2024](https://www.infoq.com/presentations/threads-meta/) | partial read | A launch problem |
| [mastodon.social status, *Timelines are not updating with some clients*, 2025](https://status.mastodon.social/cm6pd181500253mteulhfvsbu) | full text read | An incident |
| [Hachyderm, *Degraded Service: Media Caching and Queue Latency*, 2022](https://community.hachyderm.io/blog/2022/12/18/degraded-service-media-caching-and-queue-latency/) | partial read | An incident |

**Our own reasoning:** all inputs and the arithmetic from them; the comparison of designs, its conclusion and limits; every mechanism here that is not credited above; and the changes at larger scales.
