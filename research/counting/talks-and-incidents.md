# Counting (step 64): talks and incidents

Researched 2026-12-26. No video was watched or heard. Robots files checked by
script; pages fetched with curl (default client name). No talk transcript on
counting was found and read.

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Krishnan Chandra, view counting and probabilistic algorithms at Reddit, QCon.ai, recorded 2018, https://www.infoq.com/presentations/algorithms-counting-reddit | abstract only | Summary and bio |
| T2 | Chun-Ho Hung, Nikhil Garg, Quora's counting system, recorded 2017, https://www.infoq.com/presentations/quora-analytics | abstract only | Summary and bio |
| T3 | Gabriel Gonzalez, TSAR event aggregation at Twitter, https://www.infoq.com/presentations/tsar/ | abstract only | Summary and bio |
| I1 | TikTok, *Hashtag view count display issue post-mortem*, 2020, https://newsroom.tiktok.com/en-us/hashtag-view-count-display-issue-post-mortem | full text read | Whole post |
| I2 | GitLab, *Stale caches for issue and MR counts*, 2020, https://gitlab.com/gitlab-com/gl-infra/production/-/issues/2263 | partial read | Title, summary and start of timeline; the review did not show |
| I3 | Canva usage counting post (written notes, C12) | partial read | Incident categories |

## What the sources teach
- T1 to T3 confirm the talks exist. No claim rests on them.

## Real incidents
- I1: the stream that carried view counts fell behind by millions of items, and
  the composing screen showed 0 views for popular hashtags. 225,611 hashtags
  were affected. A cause was writing every attribute about 150 times, once per
  country; when lag grew very large the stream dropped the backlog and started
  again. Fixes: fall back to a slower search, normalise letter case, stop
  redundant writes, monitor lag. Lesson: a missing count shown as zero looks
  like a fact. [verified; the lesson is ours]
- I2: cached sidebar counts in Redis stayed stale after a change. Only that much
  was read. [verified, thin]
- I3: overcounting, undercounting and misclassification in a payment count;
  moving to recomputation made most repairable by rerunning. [verified]

## Numbers
- I1: 225,611 hashtags; about 150 writes per attribute (May 2020).

## Watch or read next (none watched; lengths not read)
- Beginner: T1, matches the Reddit post in the written notes.
- Senior: T2, a counting system built for many uses.
- Senior: I1, a short first-party postmortem.

## Open items for the fact checker
- T1 to T3 are recommendations on their abstracts only.
- Re-check the I1 figures and whether I2 supports more than staleness.
