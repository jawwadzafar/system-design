# News feed: talks and incidents

Researched 2026-12-26. Nothing was watched. Pages were downloaded with `curl`
(default client name) and read as extracted text.

## 1. Source access log

| ID | Source | Access | How read, and what |
|---|---|---|---|
| T1 | Zahan Malkani, *0 -> 1, Shipping Threads in 5 Months*, InfoQ, posted 2024-10-10, https://www.infoq.com/presentations/threads-meta/ (length of about 48 min came from a search result, not checked on the page) | `partial read` | Official transcript on the page: opening, architecture, launch night, graph backlog and ranking passages found by keyword. Not read end to end |
| T2 | InfoQ news, *Async Ops and Scalable Keyspaces Make Threads Go Viral*, 2024-01-22, https://www.infoq.com/news/2024/01/meta-threads-infrastructure/ | `secondary summary` | InfoQ's summary of Meta's own account; the Meta original was not opened |
| T3 | Raffi Krikorian, *Timelines at Scale*, QCon SF 2012, https://www.infoq.com/presentations/Twitter-Timeline-Scalability/ | `abstract only` | Page text: summary and bio. No transcript found on it |
| T4 | High Scalability, *The Architecture Twitter Uses to Deal with 150M Active Users...*, 2013, https://highscalability.com/the-architecture-twitter-uses-to-deal-with-150m-active-users/ | `secondary summary` (of T3) | Passages on fan-out, Redis timelines, numbers, celebrities |
| T5 | Arya Asemanfar, *Timelines @ Twitter*, QCon London 2012, https://www.infoq.com/presentations/Timelines-Twitter/ and Krikorian, *Real-Time Delivery Architecture at Twitter*, https://www.infoq.com/presentations/Real-Time-Delivery-Twitter/ | `abstract only` | Summaries. No transcript found |
| I1 | mastodon.social status, *Timelines are not updating with some clients*, 2025, https://status.mastodon.social/cm6pd181500253mteulhfvsbu | `full text read` | Whole incident page |
| I2 | Kris Nova, *Degraded Service: Media Caching and Queue Latency*, Hachyderm, 2022-12-18, https://community.hachyderm.io/blog/2022/12/18/degraded-service-media-caching-and-queue-latency/ | `partial read` | Summary, timeline, root cause, lessons and actions |
| I3 | Jaz, Bluesky lossy timelines, 2025 (W2 in the written file) | `full text read` | A production problem and fix, not an outage report |

Refused or discarded:
- Bluesky April 2026 outage write-up on pckt.blog: robots file disallows `/b/`,
  where it lives. Not fetched: `could not access`. It was described in search
  results as a cache and port exhaustion problem, not fan-out; do not use.
- status.bsky.app and status.mastodon.social `/history/` pages are disallowed
  and were not opened. Later Bluesky notices were not opened.
- blog.x.com: HTTP 403 (see written file).
- Third-party incident analyses and tutorials from search: discarded.
- Slides of T3 on a third-party slide host: not used.

## 2. What each source teaches

- **T1** [verified]: Threads reused the Instagram backend, including its feed
  and ranking. A ZippyDB cache "essential for feed to function" had to be
  resharded for 100x its provisioned capacity on launch night. Copying the
  follow graph was bounded (a user can follow only single-digit thousands), but
  following people who had not joined yet was unbounded: when a very famous
  account signed up, millions were waiting and the original design could not
  cope; it was redesigned to split the work across many workers. A text news
  feed needs posts eligible for ranking within near real time, a tighter window
  than a photo feed.
  Lesson for the page: fan-out exists on the follow path too, not only on post.
- **T2** [unverified: summary]: ZippyDB resharding with no downtime during a
  100x spike; an async function platform took social graph work off the
  request path and moved non-urgent work off peak.
- **T4** [unverified against the talk: secondary]: home timeline in Redis,
  replicated 3 times, capped at 800 entries, kept only for users active within
  30 days, rebuilt from disk otherwise; fan-out looks up followers in a graph
  service; high-follower accounts were moving to merge-at-read; replies could
  appear before the original during slow fan-out (an ordering failure).
- **T3, T5**: titles and abstracts only. They support nothing but their
  existence and topic.

## 3. Real incidents

- **mastodon.social, 28 January to 5 February 2025** [verified]. A week before,
  they replaced their Redis database with other software. Some client apps
  stopped seeing timeline updates because it returned invalid data for certain
  API calls. A fixed version from its developer resolved it. Lesson: the feed
  store is part of correctness; replacing a "compatible" store needs testing
  against real client query shapes. The page says "Background queues
  experiencing partial outage" as well; the text does not explain that line.
- **Hachyderm, 17 to 18 December 2022** [verified]. During a growth surge,
  Sidekiq (background job) queue latency rose. Cause stated as **suspected**:
  more usage plus queue priority. Fix: queue priority through separate service
  units. A media fault happened at the same time and is separate.
  Lesson: give feed delivery its own priority.
- **Bluesky, early 2025** [verified]: hot shards from accounts following
  hundreds of thousands; large-account fan-out taking 5 to 10 minutes; fixed
  with lossy timelines.
- **Threads, July 2023** [verified, T1]: follow backlog for celebrity accounts.

## 4. Numbers

| Number | Context | Source, check |
|---|---|---|
| 100x capacity reshard of a feed cache | Threads launch, July 2023 | T1 transcript |
| Job queue backlog "in the tens of millions" | Threads graph copying, at one point | T1 transcript |
| 150 M active users; 300k timeline reads/s; 6,000 writes/s | Twitter, late 2012 | T4 only: recheck or label secondary |
| 800 entries; active = logged in within 30 days; 3 replicas | Twitter home timeline, 2012 | T4 only |
| Up to 5 minutes to reach 31 M followers; 30 billion deliveries a day; 3.5 s at p50 to deliver to 1 M | Twitter, 2012 | T4 only |

T4 is internally loose: 30 billion a day is about 347,000/s (the text says
300k), and it quotes both 4,000 and 6,000 writes a second. [derived]

## 5. Watch or read next

None of the videos were watched.

Beginner friendly:
- Malkani, *Shipping Threads in 5 Months* (T1): a launch story with a readable
  transcript. About 48 minutes (length not verified).
- Jaz's post (I3), about 8 minutes: skew made concrete.

Senior:
- Krikorian, *Timelines at Scale* (T3): the classic hybrid talk. Recommend only
  with "abstract only" stated; length not checked.
- *Feeding Frenzy* (written file), for the cost model.

## 6. Open items for the fact checker

1. Every T4 number is secondary; blog.x.com refused. Cut or label.
2. T1 was read by passages; recheck the launch-night and backlog wording.
3. Do not say Twitter/X uses the 2012 hybrid today. The 2026 X README
   describes a per-request pipeline (W6).
4. Bluesky's 96% is fan-out job P99, not timeline read latency.
5. Hachyderm's cause is "suspected".
