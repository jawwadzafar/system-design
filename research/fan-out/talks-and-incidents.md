# Fan-out (step 62): talks and incidents

Researched 2026-12-26. No video was watched or heard. Robots files checked by
script; pages fetched with curl (default client name).

## Source access log

| ID | Source | Access | How read |
|---|---|---|---|
| T1 | Zahan Malkani, *Shipping Threads in 5 Months*, QCon, InfoQ, 2024, https://www.infoq.com/presentations/threads-meta/ | partial read | Official transcript text, passages on reuse, launch queues and follower copying |
| T2 | Raffi Krikorian, *Timelines at Scale* (QCon, recorded April 2013), https://www.infoq.com/presentations/Twitter-Timeline-Scalability/ | abstract only | Summary and bio |
| T3 | High Scalability, write-up of T2, https://highscalability.com/the-architecture-twitter-uses-to-deal-with-150m-active-users/ | secondary summary | Passages on fan-out, Redis timelines and large accounts |
| T4 | Arya Asemanfar, *Timelines @ Twitter*, InfoQ, https://www.infoq.com/presentations/Timelines-Twitter | abstract only | Page without transcript |
| I1 | Orthanc, *Feedgenerator Outage*, 2025, https://whtwnd.com/orthanc.nz/3ljhdxwcl432k | full text read | Whole postmortem, a hobby feed service |

## What each source teaches
- T1: a launch created a job backlog in the tens of millions from follow-graph
  copying; follows of not-yet-joined celebrities were unbounded work, and the
  team redesigned that path under pressure. [verified: read in transcript]
- T3 (someone else's account of the talk): Twitter pushed tweet IDs into capped
  Redis lists per reader; large accounts were slow to fan out, replies could
  arrive before the original, and the company was moving those accounts toward
  read-time merging. [secondary; do not state as verified]
- T2, T4: confirm the talks exist. No claim rests on them.

## Real incidents
- I1: a feed generator's long-running database read stopped SQLite checkpoints,
  the log filled the disk, and it stopped consuming posts and serving feeds.
  After repair it was about 8 hours behind and took about 6 hours to catch up.
  Fix: revert the change, then restore the other optimisations. The author notes
  the machine had too little spare capacity to catch up. The cause is a database
  one, so use it only for the point that a feed builder needs headroom to drain
  a backlog. [verified]
- W2 in the written notes is a first-party account of hot shards from fan-out.

## Numbers
- 800 entries per home timeline, 300K timeline requests a second against 6,000
  writes a second, up to 5 minutes to reach 31 million followers: T3 only,
  2013, secondary. Re-check or omit.
- Job backlog in the tens of millions at Threads launch (T1, speaker's own "I
  think"; give it as approximate).

## Watch or read next (none watched)
- Beginner: T2, Krikorian on timelines (length not read); widely cited.
- Senior: T1, Threads launch (length not read); transcript shows the queue fight.
- Senior: the Jaz post in the written notes; concrete numbers.

## Open items for the fact checker
- Anything from T3 needs the talk itself or must be labelled secondary.
- Check the T1 passage on follower copying word by word.
