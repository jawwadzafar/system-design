PASS

Round 1. No blocking confusion from the top through "How it fails". There are many slowing ones, and the drill gives away several answers. All 33 light-mode phone screenshots (8 closed, 25 open) were viewed. No dark-mode screenshots were given.

## Short answer, restated

Copy each new post's ID into followers' stored feeds, except for very large authors, whose recent posts are fetched and merged when the feed is read, so one post never becomes a huge job. Treat the stored feed only as a list of candidates: check deletes, blocks and privacy on every read, with versioned and expiring caches, and page with a cursor (or a saved snapshot once ranked).

## The drill: each prompt

Attempted before opening. "Leak" means visible while the step is closed.

| Prompt | Answerable from what was given? | Leaks |
|---|---|---|
| 1. Guarantees | Mostly. The brief gives only 10 s and half a second; that delete and block need their own bound I had to think of myself. Fair for a drill. | None serious. Step 1's intro only restates the prompt. |
| 2. Rates | Yes. The table is enough and my figures matched. Step 2 also answers storage and machine count, which nobody asked and which need 800 entries, 16 bytes and 100 GB, none in the prompt. | "198.5" and "30 million job" under "Mistakes in the exercise"; "172,000" under "At ten times". |
| 3. Push or pull | Yes. | Strong. The Step 3 title says "push, pull or both", and its closed box says "the hybrid, and why this answer picks it". That is the answer. |
| 4. 30 million posts | Partly. I could say "30 million inserts", but not whether that is too slow: the 1,000,000 inserts a second that decides it appears only inside Step 3. | Same Step 3 box. |
| 5. Scrolling | Yes for the basic cursor. Late-arriving posts are a good surprise. | The closed box "Merge, filter, hydrate, and a cursor" names the answer. "Hydrate" is undefined there. |
| 6. Delete or block | Yes. | Strongest leak. The box "The check at read time, and the cleanup behind it" is the whole answer. The intro "what can be checked when reading" already hints. |
| 7. Ranking | Roughly. Nothing about ranking has been taught, so I could only say "score after gathering". The intro "what it does to paging" adds that half, which the prompt does not ask. | "A funnel over the candidates, and a snapshot to page through" gives both halves. |
| 8. Lost machine | Partly. The prompt does not say whether the feeds are in memory, copied or rebuildable; I assumed. | "Caps, skipping the inactive, and rebuilding" says rebuild. The prompt also does not ask about heavy or absent readers, which the step covers. |

In the closed screenshots, the whole worked answer is about two screens of step titles and boxes, and "Where designs go wrong" starts right after the Step 8 box, fully open. So a reader scrolling the closed page reaches the average-follower trap, "timeline as truth", "the index of IDs is small" and "the switch" before opening anything. "Going deeper" and Check yourself question 1 (which states the hybrid) follow. "Forgetting the switch" also makes no sense until Step 4 has been opened.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| Step 1 | "lets facts be cached" | Which facts? Nothing about checks or caches has come up. | minor |
| Step 1 | "A heavy follower" | Read it as a devoted fan. It means someone who follows many accounts, said only in Step 8. | slowing |
| Step 2 | "19.85 billion daily inserts" | Appears from nowhere. Only per-second figures were shown. | slowing |
| Step 2 | "Reads outnumber posts 10 to 1, so work at write time can pay off" | The lines above show about 20 inserts for every feed read. I could not see why 10 to 1 settles it. | slowing |
| Step 2 | "A general sorted set" | A structure from some product, never introduced. | minor |
| Step 2 | "at 100 GB a machine" | Stated as fact; it is an assumption with no "say". | minor |
| Step 3, pick | "We prefer this to pure pull because..." | Just before, pure pull costs about 35 cores and holds everything in memory. The hybrid needs about 39 machines of timelines. The two costs are never put side by side, so the pick reads as asserted. I could not defend it. | slowing (close to blocking) |
| Step 3, pick | "The average barely moved; the burst did" | Inserts fell from 230,000 to 172,000, a quarter. That is not "barely". Which average? | slowing |
| Step 3, pick | "The threshold is a chosen number" | Why 100,000 and not 10,000 or 1 million? I could not choose one for my own system. | slowing |
| Step 3, alt. 3 | "If order only matters per author... For a strictly newest-first feed... one choice per reader" | Could not follow. "Order only matters per author" is not explained, and why newest-first forces one choice per reader is only asserted. I got "complex, and does not cap job size", not the rule. | slowing |
| Step 4 | "add the author to the large-account set and fill the feed servers' copy" | The set was never introduced, and how you learn that every server has it is not said. | slowing |
| Step 4 | "keep pulling for 30 days. A reader whose timeline reaches back further may then miss their older posts" | Why 30? Whose older posts? Read twice. | slowing |
| Step 4 | "A new follow adds... A Meta engineer's talk..." | The Threads sentence is long and tangled; I could not tell what broke (creating follows or filling feeds). | slowing |
| Step 5 | "newest ID minus, say, 60 seconds" | Subtracting seconds from an ID works only because IDs carry time. Needed a second look. | slowing |
| Step 5 | "If the first page of results does not reach down to that point..." | Understood on the third reading. | slowing |
| Step 5 | "Rebuild a marked one that clean-up leaves very short" | "Clean-up" is not introduced until Step 6. | minor |
| Step 6 | "The price is up to 1.04 million cached lookups a second" | Price of which choice, and why that figure? I had to work out it is one per loaded post. | slowing |
| Step 6 | "within about 5 seconds... gone within 65 seconds" | Neither is added up. With markers working, why 5 and not at once? Is 65 the 60 plus the 5? Do block lists have local copies, or only posts? | slowing |
| Step 6 | "Unfollow then refollow can go wrong... Put both jobs on a queue" | "Both" which? The removal and the follow's add, I guessed. | slowing |
| Step 7 | "8 bytes" per ID | Entries were 16 bytes earlier; dropping the author ID is unsaid. | minor |
| Step 8 | "with a 30 second lease and a token" | Neither is taught. I guessed a timeout and a random ID. | slowing |
| Step 8 | "lose one of 39 machines with all copies of its timelines... 34,722 ÷ 39" | The 39 machines already included 3 copies, so I could not tell what "all copies of its timelines" removes, or why one thirty-ninth of reads miss. | slowing |
| Step 8 | "about 178,000 lookups" | Per second, presumably. "Lose everything, and it is 6.9 million" also has no unit. | minor |
| How it fails | "It gave more usage and queue priority as the suspected cause, and fixed the priority with separate service units" | Garbled. More usage of what? What are "service units"? The lesson did not arrive. | slowing |

Going deeper (does not fail the page): "fan out in each region" is asserted briefly. "Is a delete gone from devices too? Who agreed that some readers may miss posts?" raises two questions with no answer or hint, and reads like a leftover note.

## Terms used before or without explanation

lease; rebuild token; hydrate (in the closed box, defined inside); large-account set; sorted set; heavy follower (explained late); primary store (guessed); flap (guessed); shard (assumed from the partitioning step); Mastodon (only "a Mastodon server", late), Bluesky, Redis.

## Check yourself

1. Mine: a push for a 30 million author is one job that eats the spare capacity and delays everyone; pulling it costs a few extra lookups per read. **Matches.** The answer's "keep a read's cost independent of how many accounts you follow" jarred, because Step 3 says read cost grows with the large accounts you follow, and it sends me back to why pure pull lost.
2. Mine: push everything; the largest job is small. **Matches.**
3. Mine: the read path, not the timeline; a path that skips the block check, or a stale cached block list. **Matches.**

## Pictures (from the screenshots)

- **Skew bars:** shows the tiny top group causing a quarter of inserts. Clear and readable. The two thin slivers in the top bar are visible as two colours, and the legend carries the numbers.
- **Write path:** save, queue, split, then copy for small authors or leave for large ones. Readable. It omits the follow and post stores listed below it, and the right-hand box suggests only large authors have a recent-post list, though every author does.
- **Read path (Mermaid):** readable, but a seven-box single chain with long arrows runs well over one screen and is split across two, so it is never seen whole. It also shows only "Check each one", with no hint of what is checked until Step 6.
- **Rebuild:** missing timeline, limit, rebuild or short feed. Readable. The dashed red arrow has a larger black head that looks like a rendering slip. "one per reader, few at once" only makes sense after the sentence below it.

No picture is blank or unreadable. The table, lists and source entries also fit the phone width.

## Where I would stop

After Step 6. By then I have requirements, load, push or pull, the write and read paths, and deletes and blocks, which is a complete design. It seemed coherent, apart from the unargued cost comparison with pure pull. The versions and expiry part is where an interrupted phone reader is most likely to give up. Fully opened, the page is about 25 screenshots long, and Step 3 alone is several screens inside one box.

## Layers

Followable down to and including "How it fails". "Going deeper" did not lose me.

## Three changes that would help most

1. Make closed boxes and step titles name the question, not the answer (Steps 3, 5, 6, 7, 8), put the insert capacity that question 4 needs into the prompt, and stop "Mistakes in the exercise" being readable before the steps are opened.
2. In Step 3, compare hybrid and pure pull side by side (cores, machines, moving parts) so the pick follows from numbers, fix "the average barely moved", and say how to choose the threshold.
3. In Step 6, add up the 5 and 65 second bounds, say what has local copies, and name the two jobs. In Step 8, explain lease and token and the one-of-39 failure.
