# Comprehension review: read-replicas, round 1

**Verdict: PASS.** 0 blocking, 8 slowing, 9 minor confusions from the top through "How it fails". "Going deeper" lost me in several places (reported below; does not count).

Read from: the page file and the 14 phone screenshots (light). Nothing else.

## The short answer, restated without looking

A read replica is a second database server holding a slightly-behind copy of the main one, and it is worth adding only when the main database, with its slow queries already fixed, still cannot keep up with the questions it is asked. Send it only the requests that can live with a slightly old answer; it does nothing for too many changes, one slow query or too much data, and it is not a backup.

I believe this matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "with its slow queries already fixed" | I do not know what fixing a slow query involves or how I would know it is done. The page points to the cache page later, but here I just have to accept it. | minor |
| 2 | The short answer | "By default, everything else stays on the main database." | "By default" reads as if something sets this for me. Later I worked out it means "unless you decide otherwise". | minor |
| 3 | When to choose what, table | "Big reports slow everyone else down" | "Reports" is never said to be a long, heavy query run for the business. I guessed. | minor |
| 4 | Then: decide which reads may be old | "A read your code uses to decide a write. ... an old answer used this way does permanent damage." | No example. I had to invent one (read the stock count, then sell the item) to see what "decide a write" and "permanent damage" mean. This is the most important of the three rules and the least concrete. | slowing |
| 5 | Then: decide which reads may be old | "A read inside a group of steps that also writes. A PostgreSQL replica refuses the write." | "A group of steps" is vague. I did not see why the steps cannot be split, read to the replica and write to the primary. I guessed the group has to go to one server as a whole, but the page does not say so. | slowing |
| 6 | Then: decide which reads may be old | "The load balancer built into GitLab" | "Load balancer" is not explained. Four sections later the page says "Software that shares reads among replicas", which is what I needed here. | slowing |
| 7 | Give each replica one job | "a replica for long queries may need to pause copying while a query runs" | Why would a query stop the copying? No reason is given, so the rest of the paragraph rests on something I must take on trust. | slowing |
| 8 | Give each replica one job | "If the pause is capped, the long query is cancelled instead." | Read three times. "Capped" by whom, and "instead" of what? I think it means: you can limit how long copying may pause, and when the limit is hit the query is killed. | slowing |
| 9 | The decision in one picture | "They are headroom" | "Headroom" is not explained. From the other box ("You depend on them") I guessed it means spare capacity you could live without. | minor |
| 10 | The decision in one picture | "compare the total with what the primary can do" | The page shows how to add up reads and writes, but never how I find out what the primary can do. Question 3 is the one the page says matters most, and I cannot actually answer it. | slowing |
| 11 | What it costs | "Amazon's managed database service" / "a replica smaller than its primary" | "Managed" is not explained. "Smaller" I took to mean a less powerful machine, not less data, but two rows earlier "too much data" was about size. | minor |
| 12 | Rough numbers | "One snapshot of four groups of servers" | What a "group of servers" is here (a primary with its replicas?) is not said. The same phrase returns in the Cloudflare story. | minor |
| 13 | Rough numbers | "a database whose replicas share one set of disks with the primary" | I do not see how a replica can be a copy and also share the disks. I moved on without it. | minor |
| 14 | How it fails: one big write | "A change to very many rows at once" | "Rows" is used here for the first time and never explained. Guessable. | minor |
| 15 | How it fails: the replicas are gone | "A defect then meant every replica had to be rebuilt." | "A defect" in what? And "rebuilt" has not been explained by this point: I had to infer it means making a fresh full copy, which the next story does say ("rebuilt from a full copy"). | slowing |
| 16 | How it fails: a lagging replica breaks | "The primary then discarded records of changes the standby still needed" | I did not know the primary keeps "records of changes" for a while and then throws them away. I got the gist (the standby could no longer catch up) on the second read. | slowing |
| 17 | How it fails: the replicas are gone | "Decide in advance which reads you would turn away." | No hint of what turning a read away looks like. | minor |

## Terms used before they were explained, or never explained

- "slow queries ... fixed" (short answer): never explained on this page.
- "report" (table): never explained.
- "load balancer": used in "Then: decide which reads may be old", described only later and without the name.
- "headroom" (picture): never explained.
- "managed" database service: never explained.
- "rows": never explained.
- "rebuild" a replica: used in "What it costs" and the picture text, explained only in passing in the last failure story.
- "group of servers": never explained.
- "dashboard", "degraded": never explained (the second is guessable).
- Explained well where first used: read, write, primary, replica, read replica, replication, replication lag, load, standby, stale, authentication, API.
- In "Going deeper" only: "commit", "network round trip", "benchmark", "baseline", "log position", "replayed", "region", "fork". "Synchronous" is half explained; "asynchronous", "latency" and "failover" are explained.

## Check yourself: my answers, before opening

1. When your main database, with its slow queries already fixed, still cannot keep up with its reads, and plenty of those reads can be a little out of date. **Matches.**
2. All 200 writes and half the reads stay: 200 + 1,000 = 1,200 a second on the primary, down from 2,200. The replicas take 1,000 reads a second. **Matches.**
3. The clean-up job is one big write. The replicas fall far behind, so reads from them show data from before the users' changes; when the replicas catch up the changes reappear. Fix: small batches, pausing while lag is high. **Matches.**

One snag on question 3: "changes they saved hours ago" made me hesitate. Everywhere else the page talks of lag in moments or seconds, and says GitLab's software skips a replica more than 60 seconds behind. Nothing on the page told me lag can reach hours, so I answered by elimination, not with confidence.

## Pictures

- **Primary and replicas** (screenshot 02). Shows the application sending writes to the primary and reads to a stack of replicas, with a blue "changes" arrow between them. Readable at phone width. The "changes" label is squeezed between the two boxes but legible. The caption does the work of naming the lag.
- **Three questions** (screenshot 04). A top-to-bottom flow with yes/no branches. Readable, and the best thing on the page: I could decide from it alone. Only "headroom" needed a guess.
- **Change seems to vanish** (screenshot 06). A timeline with user, primary and replica, four numbered arrows matching the four numbered steps above it. Readable. The numbering match made it immediate.
- No picture was blank or unreadable.
- Tables: the "name the problem" table fits, with the header "Do replicas help?" wrapping to three lines. The Sources table is cramped at phone width and breaks a link mid-word ("Semisynchrono / us Replication").

## Where I would have stopped

After the decision picture and the two paragraphs under it (screenshot 04). By then I had the answer, the definition, the three reads to keep on the primary, and the warning about depending on replicas. As far as I can tell that is complete and true to the rest of the page. The one thing I would have missed is "a replica is not a backup" as a story, though the short answer and the table both state it.

## The layers

I could follow everything from the top through "How it fails". The failure stories are the strongest part: each is a short sequence with a defence. The weakest stretch is "Give each replica one job", which I followed only in outline.

"Going deeper" lost me at "hold each commit" (first sentence), again at "network round trip" and "unless other standbys are listed", and at "note the log position of your commit ... replayed that far". "Time going backwards" and the GitHub 2018 story I could follow, apart from the word "fork" in the heading.

## The three changes that would help most

1. **Make the first two "keep these on the primary" rules concrete.** Give one small example of a read used to decide a write and what the permanent damage is, and say plainly why a group of steps that includes a write has to go to the primary as a whole.
2. **Say why a long query pauses copying on a replica, and what "capped" means**, in "Give each replica one job". As written the advice is clear but the reason is missing.
3. **Tell me how to find "what the primary can do"** for question 3, or say honestly that I must measure it and where to look. While there, explain "headroom" and name "load balancer" in plain words at its first use.
