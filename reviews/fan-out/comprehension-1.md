**Verdict: PASS** (round 1, step 62). No blocking confusion from the top through "How it fails".

## Short answer, restated

Gather the feed when someone opens it until that is too slow or costly, then build stored lists at posting time for readers who look often, fetching hugely followed authors at read time. Either way, check on every read that the reader may still see each item.

## Confusions

| # | Section | Words | What I did not understand | How bad |
|---|---|---|---|---|
| 1 | Which one | "When authors need not be interleaved by time, it counts one author's posts and chooses for each reader and author pair" | What kind of feed does not interleave authors by time? Grouped by author? I read it three times, and only the "newest-first" half made sense. | slowing |
| 2 | Which one | "comparing how often the reader looks with how often posts arrive, weighted by the cost of each" | Cost of each what (a look and a post, or a pull and an insert)? With no ratio or tiny example I could not apply it. | slowing |
| 3 | Either way, check | "a lost invalidation could otherwise leave it stale for good" | "Invalidation" is not explained here, and caching is not in "Before you read". I guessed it is the message that says "drop this entry". | minor |
| 4 | One author floods the queue | "slow writes stack up because pages of followers go in order" | What is a page of followers here (it is only used properly two sections later), and why does order make writes pile up? I guessed one slow write holds up the next page. | slowing |
| 5 | One reader hurts its neighbours | "In the same account" | The page uses "account" for user accounts, so I first read this as one user's account. It seems to mean Jaz's write-up. | slowing |
| 6 | Same | "Bluesky drops some of those writes, more the further past a follow limit" | The sentence is compressed. I worked out that the more a reader is over the limit, the more of the inserts into their list are skipped, so that reader silently misses posts. | slowing |
| 7 | Same | "full fan-outs for large accounts fell from 5 to 10 minutes to under 10 seconds" | "Large accounts" here means many followers, while the paragraph is about accounts that follow many. The link from dropping the latter's writes to speeding the former's jobs is left to me. | slowing |
| 8 | Same | "destabilise the index on its server" | Which index, and what destabilising looks like (slow, crash, out of memory), is not said. | minor |
| 9 | A job stops halfway | "Page by follower id, not by position, so that an unfollow during the job skips nobody:" then code | The colon promises code showing paging. The code has no paging at all. The next line says it omits saved progress, after I had already hunted for it. The code shows only the set and the read check. | slowing |
| 10 | Same, code block (phone) | `# (reader, author), either` | The comment is cut off at the right edge in both light and dark. "way" is off screen. Even in full, "either way" took a moment (a block in either direction). | minor |
| 11 | A backlog you cannot clear | "a long database read let a log fill the disk" | Which log, and why would a read make it grow? Asserted, not explained. | slowing |
| 12 | Same | "a backlog ... of jobs from a limited operation. The trouble was another path" | I do not know what "a limited operation" is. "The trouble was another path" reads as if it cancels the previous sentence, so I could not tell whether the backlog was the problem. | slowing |

## Terms used before or without explanation

- "invalidation" (not explained).
- "shard" (linked only, not in "Before you read").
- "index", "recent-item index" (not explained in this sense).
- "outbox" (linked and explained in one line, enough).
- "interleaved", "rank" (guessable).

"Push", "pull", "fan-out" and "feed" are all defined before they carry weight.

## Check yourself

1. Mine: posts times followers against reads times authors followed; they ignore that the two operations cost different amounts and that one job can be huge. **Matched.**
2. Mine: pull. 25,000 events a day times 400 followers is 10 million inserts a day, against about 1,430 reads times 20, or 29,000 lookups. **Matched.**
3. Mine: a late or repeated delivery job put it back and the read does not check deletion, or checks a stale cache. **Matched.**

## Pictures

- **Push and pull:** one post copied into three stored lists, against one read collecting from three authors. Clear, and readable at phone width in light and dark.
- **Decision flow:** start with pull, stay if it is good enough, otherwise push to frequent readers, keep very followed authors on pull, and always check. Readable in both themes. The "yes" and "no" branches written inside the boxes are a little less obvious than the labelled arrows, but I followed them.

Screenshots looked at: 01 to 10 light in part or whole, plus dark 02, 03, 04 and 07. No blank picture.

## Where I would stop

After "Rough numbers", or after "A job stops halfway". By then I have the choice, the two sums, the read-time check and the retry fix, and as far as I can tell that is complete enough to act on. What I would miss is mainly the backlog advice. "Going deeper" did not lose me; "Threshold by author, or choice by pair?" leans on confusion 1.

## Layers

I could follow everything down to and including "How it fails". The incident stories there (confusions 4 to 7, 11 and 12) are the thinnest part: the headings and defences are clear, the causes less so.

## Three changes that would help most

1. Tell the incident stories with their cause spelled out, above all "One reader or request hurts its neighbours": who follows whom, what is dropped, and why other jobs then get faster. Also clear up "In the same account" and "a limited operation".
2. Rework the *Feeding Frenzy* paragraph: give one small example of the comparison, and say plainly what sort of feed leads to a per-pair choice.
3. Make the code match the sentence that introduces it (say up front that it shows only the set and the read check), and shorten the comment so it fits on a phone.
