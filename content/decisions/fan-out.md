---
title: "Build the feed when you write or when you read?"
slug: fan-out
type: decision
stage: strategies
learned:
  - "Compare push and pull for a feed by working out inserts per second and lookups per second."
  - "Say what a very followed author or a rare reader changes, and when to mix the two."
  - "Keep a stored feed correct through retries, late jobs, deletes and privacy changes."
summary: "Build at read time until reads are too slow or dear. Then build ahead for readers who look often, and keep a check at read time for what they may still see."
minutes: 11
status: published
fact_check: pass          # round 1, 2026-12-26, reviews/fan-out/fact-check-1.md
comprehension: pass       # round 1, 2026-12-26, reviews/fan-out/comprehension-1.md
last_reviewed: 2026-12-26
---

# Build the feed when you write or when you read?

## The short answer

**Build it when it is read, until that is too slow or too costly.** Then build
it ahead, when something is posted, for readers who look often.

It pays when reads far outnumber posts. It stops paying for readers who seldom
return, and it struggles with authors who have huge numbers of followers: one
post becomes a huge job. Fetch those authors' posts at read time and mix them
in.

Whichever you choose, check at read time that the reader may still see each
item.

## Before you read

- [Queues and logs](../blocks/queues-and-logs.md): workers can fall behind.
- [Copying data](denormalise.md): a copy makes reads fast and needs upkeep.
- [Safe retries](idempotency.md): repeating work must do no harm.

## In plain words

A club has news. The secretary can put a copy in every member's pigeonhole, or
pin one copy to each team's noticeboard and let members walk round the boards
they care about.

A **feed** is a list made for one reader from many sources: posts from people
they follow, an inbox, a list of notifications. You can do the work at either
end.

- **Push**, or fan-out on write: when an item is posted, add its id to a
  stored list for each follower.
- **Pull**, or fan-out on read: store the item once, under its author. When a
  reader opens the feed, fetch from everyone they follow and merge.

**Fan-out** means one action turning into many. Push turns one post into many
writes. Pull turns one read into many lookups.

![Push: one post is written into the stored list of every follower, and a read takes one list. Pull: one post is stored once, and a read asks every followed author and merges the answers.](../assets/fan-out/push-and-pull.svg)

*The same feed, with the multiplying at the write or at the read.*

How a new item reaches a screen that is already open is a
[separate choice](push-or-poll.md).

## When to choose what

### Count both sides

- **Push:** posts per second × followers per post = inserts per second.
- **Pull:** reads per second × authors followed = lookups per second.

If the readers are also the authors, as among friends, and all post equally
often, average followers per post equals average authors followed, because each
follow is counted once from each end. Then inserts divided by lookups is posts
divided by reads: with twenty reads for each post across the system, pull does
twenty times as many operations.

An insert and a lookup do not cost the same, so measure both. Pulls can also be
grouped: one call to a machine can fetch many authors' lists.

### Which one

**Pull** while each read gathers few enough sources to meet your time limit. In
one database, that can be one query. It suits feeds that are rarely opened, and
rules that change often, since nothing built has to be fixed.

**Push** when readers look often, posts are comparatively rare, and merging at
read time is measurably too slow or too dear.

**Mix them** when push suits most of the traffic but not all. A 2010 paper,
*Feeding Frenzy*, chooses push or pull by comparing how often the reader looks
with how often posts arrive, allowing for the different cost of one push and one
pull. Our example, with the two costs equal: push if a reader looks twenty times
a day at an author who posts once, pull if they look twice a day at one who posts
ten times. If the feed need not mix authors in time order, say it is grouped by
author, the paper counts one author's posts and chooses for each reader and
author pair. For a strictly newest-first feed, it counts the posts of
everyone the reader follows, taken together, and chooses once per reader.

A simpler mix, sized and compared with pull in
[the news feed case](../cases/news-feed.md), is to push
everyone except authors above a follower count, and fetch those at read time.
We found no count that transfers between systems.

Pull at read time can work at large scale: Meta described in 2015 a feed
service that asks servers holding recent actions in memory when the reader
asks.

If a reader looks too seldom to push to, but pulling for them is too slow, limit
what one read gathers or cap how many accounts they can follow.

### The decision in one picture

![Start with pull. If reads meet your time and cost limits, stay. If not, and this reader looks often compared with how often posts arrive, push to them, otherwise keep pulling and limit what a read gathers. Fetch very followed authors at read time. In every case, check at read time.](../assets/fan-out/decision.svg)

### Either way, check when reading

A stored list is a copy made in the past. Since then the post may have been
deleted, the reader blocked, or the account made private.

So store ids, not text, and when the feed is read, check each item against the
current post and permissions. Jobs that remove old entries save space and
wasted checks. Do not let them be the only thing that hides a post.

The checks can use a [cache](add-a-cache.md), and then a removed item can still
show while the cache is stale. Give each entry an expiry, because a lost
invalidation (the message saying to drop the entry) could otherwise leave it
stale for good. Decide
[how long is acceptable](how-consistent.md). Text already on a screen, or in a
sent e-mail, is not recalled by any of this.

Checking can also leave a page short or empty. Load more ids than one page needs,
so that dropped items do not look like the end of the feed.

## What it costs

**Push:**

- One write for each follower, plus storage and trimming of each reader's list.
- Work for readers who never look. *Feeding Frenzy* notes that newer items
  replace pushed ones before a rare visitor sees them.
- Delay: the post arrives only when the job reaches you.
- A new follow shows nothing old unless you copy past items in. A lost list
  must be rebuilt.

**Pull:**

- Each read does the gathering, while the reader waits.
- Following more accounts makes every read by that person dearer.
- Spread over many machines, a read waits for the slowest one it asks.
- Meta found the servers that gather, rank and filter heavy on processors and
  the recent-item index heavy on memory, and in 2015 moved them to different
  machines.

**A mix** carries both code paths, and you must test both. It also needs a
rule for which author or reader takes which path, and every read merges two
results without showing repeats.

## Rough numbers

Suppose 1,000,000 users. Each follows 200 accounts, posts once a day and opens
the feed 20 times a day. A day has 86,400 seconds.

- Posts: 1,000,000 ÷ 86,400 = about 11.6 a second.
- Reads: 20,000,000 ÷ 86,400 = about 231 a second.
- Push: 11.6 × 200 = about 2,300 inserts a second.
- Pull: 231 × 200 = about 46,000 lookups a second.

These are daily averages. Size for your peak.

Now add one author with 1,000,000 followers. One post is 1,000,000 inserts, as
many as 5,000 ordinary posts. Suppose your workers can do 10,000 inserts a
second. They have 10,000 − 2,300 = 7,700 spare, so that post takes about 130
seconds to reach everyone. That assumes other posts keep flowing beside it; in
one first-in, first-out queue, they would wait behind it.

The same spare capacity clears backlogs. After an hour's stop, 2,300 × 3,600 =
about 8.3 million inserts wait. At 7,700 a second, catching up takes about 18
minutes.

One measured example: Jaz, an engineer at Bluesky, a social network, wrote in
2025 that a timeline write averaged about 600 microseconds there, and the
slowest 1 in 100 could be as high as 15 ms, before the change described below.
The service did over a million such writes a
second at busy times.

## How it fails

### One author floods the queue

Jaz reports that a very followed author's post is slow to push. The job writes
to followers a page (one batch) at a time, in order, so slow writes stack up.

*Spot it:* the age of the oldest unfinished job. *Defence:* split a big post
into many jobs, give big authors their own queue and workers, or pull them.
Separate queues help only if workers and store have room.

### One reader or request hurts its neighbours

Jaz also reports that readers who follow huge numbers of accounts get so many
writes that others on the same [shard](../blocks/partitioning.md) (slice of the
store) slow down. Past a follow limit, Bluesky skips some of their writes, more
the further over, so they miss posts. After that, the slowest 1 in 100 fan-outs
for accounts with many followers fell from 5 to 10 minutes to under 10 seconds.

Meta reported the pull version: one heavy read could destabilise the index on
its server, and failures spread.

*Defence:* cap follows, and limit what one read may gather.

### A job stops halfway, or runs twice

A worker dies after 120 of 200 followers and the job runs again. If an insert
appends blindly, 120 people see the post twice.

Make each list a set keyed by post id, save progress by page of followers, and
repeat any page you are unsure of. Page by follower id, not by position, so that
an unfollow during the job skips nobody. The code below shows only the set and
the read check:

```python
feeds = {}     # reader -> set of post ids
deleted = set()
blocked = set()  # (reader, author)
# holds blocks made by either side

def deliver(post_id, followers):
    for reader in followers:
        feeds.setdefault(reader, set())
        feeds[reader].add(post_id)

def read(reader, author_of):
    return sorted(
        (p for p in feeds.get(reader, ())
         if p not in deleted
         and (reader, author_of[p])
         not in blocked),
        reverse=True)
```

It omits paging, saved progress, follows and privacy. `read` checks because a
late job can insert a removed post.

If the process dies after saving the post but before creating the delivery job,
nothing retries. An [outbox](cross-service-transactions.md) saves the post and
the note to deliver it in one transaction.

### Items arrive out of order

Parallel workers finish in no fixed order, so sort by an id or time set when the
post was made. A late item can then land below where the reader has scrolled;
see [order](ordering.md).

### A backlog you cannot clear

Orthanc, a small feed service, reported in 2025 that a long database read stopped
SQLite's checkpoints, which move changes out of its log file into the database.
The log filled the disk, and the service stopped taking in posts and serving
feeds. Once repaired it was about 8 hours behind and, with little spare
capacity, took about 6 hours to catch up.

*Defence:* [keep headroom](capacity-headroom.md), and
[decide what to drop](overload.md) before you need to.

A launch can flood you too. Zahan Malkani of Meta said copying follow lists at
the Threads launch queued, he thought, tens of millions of jobs, but that work
would end. Following a famous person before they joined meant unlimited work
when they did, so the team redesigned it.

## Going deeper

**Threshold by author, or choice by pair?** In the paper's rule, follower count
does not appear: it is about how often one reader looks against how often posts
arrive, from one author or from everyone followed, as above. A follower threshold aims at something else, the size of a single
job. You may want both.

**Moving an author across the threshold.** Followers' lists still hold old
pushed posts, so merge by post id to avoid repeats. Going the other way, posts
made while pulled were never pushed. Keep pulling them until they age out, or
copy them in. Use a higher count to start pulling than to stop, so an author
near the line does not flip daily.

**Readers who went away.** Stop pushing to those not seen for a while. On
return, build their feed by pull, then resume. The switch has a gap: start
pushing first, then pull the past, and merge by id.

**Is a feed allowed to be incomplete?** Bluesky's dropped writes are a product
decision as much as an engineering one. A social timeline may lose a post. An
inbox of bills or security alerts should not, so give it its own path, and
[record what was delivered](delivery-guarantees.md).

**Ids or whole posts in the list?** Whole posts save a second lookup. But
each edit or delete must then rewrite every copy, and a missed one shows old
text. Ids keep one copy to change.

**Is the list the truth?** Keep posts and follows as the truth, and treat lists
as derived. Then a bug in delivery is repaired by rebuilding. State such as
"read" or "dismissed" is different: nothing else holds it, so store it where a
rebuild cannot erase it.

## Check yourself

<details>
<summary>1. What two sums decide push against pull, and what do they miss?</summary>

Posts × followers per post, against reads × authors followed. They miss the
different cost of each operation, and how large one job can get.

</details>

<details>
<summary>2. 10,000 users each follow 20 of 500 projects. Each project has 50 events a day, and each user looks once a week. Push or pull?</summary>

Pull. On average each project has 200,000 ÷ 500 = 400 followers, so push is
25,000 × 400 = 10,000,000 inserts a day. Pull is about 1,430 reads × 20 = 29,000
lookups a day.

</details>

<details>
<summary>3. A deleted post shows up again in some feeds an hour later. Why?</summary>

The read is not checking the post's current state, or is checking a stale copy.
A delayed or retried delivery job can insert it after the removal job has run,
so check at read time, and have delivery skip deleted posts to save work.

</details>

## Read or watch next

- **Jaz, "When Imperfect Systems are Good, Actually"** (about 8 minutes, as the
  page states). One concrete failure and fix.
  [Read](https://jazco.dev/2025/02/19/imperfection/)
- **Silberstein and others, "Feeding Frenzy"** (45 minutes or more). The decision
  rule.
  [Read](https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf)
- **Meta, "Serving Facebook Multifeed"** (about 8 minutes). Gathering at read
  time.
  [Read](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/)

The last two reading times are our estimates.

## Sources

What each source was used for, and how much of it we read. We did not watch any
video.

| Source | Access | Used for |
|---|---|---|
| Silberstein, Terrace, Cooper and Ramakrishnan, [Feeding Frenzy](https://sns.cs.princeton.edu/assets/papers/2010-sigmod-silberstein.pdf), SIGMOD 2010 | partial read: introduction, decision rule, parts of the evaluation | Push and pull; the decision rule; rare visitors. The ordering condition as checked for our news feed page |
| Jaz, [When Imperfect Systems are Good, Actually](https://jazco.dev/2025/02/19/imperfection/), 2025, an engineer's personal blog | full text read | Cost of push; write times and rate; large authors; heavy followers; dropped writes and the result |
| Yufei Zhu, [Serving Facebook Multifeed](https://engineering.fb.com/2015/03/10/production-engineering/serving-facebook-multifeed-efficiency-performance-gains-through-redesign/), 2015 | full text read | Pull at read time; processor and memory split; cascade risk |
| Mastodon, [Scaling up your server](https://docs.joinmastodon.org/admin/scaling/) | partial read: queues and Redis | Separate queue processes; a full queue delaying others |
| Zahan Malkani, [Shipping Threads in 5 Months](https://www.infoq.com/presentations/threads-meta/), QCon, InfoQ, 2024 | partial read: transcript passages | The launch backlog and the redesign |
| Orthanc, [Feedgenerator Outage](https://whtwnd.com/orthanc.nz/3ljhdxwcl432k), 2025 | full text read | The outage and the catch-up |

**Our own reasoning, not taken from a source.** Anything in "When to choose
what", "What it costs" and "How it fails" that is not credited to a source is
ours, including:

- Starting with pull, and the order of questions in the decision picture.
- Grouping lookups, when to pull or push, delay, new follows, lost lists, the
  costs of pull and of a mix, headroom and dropping, short pages, the outbox
  step, and posts and follows as the truth.
- The equal-posting identity, and all arithmetic in "Rough numbers" and "Check
  yourself", with their made-up inputs.
- Storing ids and checking at read time (the news feed case cites X's account
  of checking visibility on each request), and cache delay.
- Sets keyed by post id, saved progress, the code, and sorting by creation.
- The queue defences beyond separate processes, caps and limits on a read.
- Moving authors across a threshold, returning readers, inboxes that must not
  lose items, and state that a rebuild must not erase.

The research notes and review reports for this page are kept in the project
repository.
