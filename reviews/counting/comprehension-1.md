**PASS.** No blocking confusion from the top through "How it fails". The restated answer and all three self-check answers match.

# Comprehension review, round 1: How do you count things at scale?

## Short answer, restated

Keep each thing you count as a record, and treat any total as a copy you can rebuild: count on demand, store a total updated with the record when that is slow, batch or split it when writers queue, and estimate only when exactness costs too much. Numbers you charge or pay by are never estimated and are worked out from the records.

## Confusions

| Section | Words | Problem | Severity |
|---|---|---|---|
| In plain words | diagram: event, stored total, screen | It shows a stored total as the normal path, but the short answer says to count when asked first. | minor |
| In plain words | "has to visit the rows ... because different transactions can see different rows" | I accept it, but the link between the two is only asserted. | minor |
| First: what is the number for? | "One event stream" | "Stream" is not taught here or listed under "Before you read". | minor |
| First: what is the number for? | "after a stated cut-off ... enforce a limit on how long a writing transaction can last" | I had to re-read this to see that an open write with an earlier time could land after the run. The reason is not said. I also do not know how to enforce the limit. | slowing |
| First: what is the number for? | "check and subtract in one conditional update, or lock the row first" | I can guess both. Neither is shown. | minor |
| How to count | "Total later, from events" ... "rules that may need fixing" | "Rules" has not been introduced. I only understood it at Canva, much further down. | slowing |
| A total that a retry cannot raise twice | "atomic counter" | Not explained. "Atomic" sounds safe, so "can count twice" surprised me. | minor |
| A total that a retry cannot raise twice | "Batches need more care ... the position skips a redelivery, not an id sent twice" | The densest paragraph on the page. It packs in a lost memory batch, a retried flush, a queue position, storing events and counting only new ones. "Flush", "queue position" and "redelivery" are not explained. I re-read it twice and could not write the code from it. | slowing |
| Decision picture | "2. Distinct or per-item counts, even a stored exact total or list costs too much, and an estimate will do?" | The box is not a grammatical question and holds three conditions. "Distinct" is called "different" everywhere else. | slowing |
| Decision picture | the whole picture | "Total later" for display numbers whose rules may need fixing, which the table offers, has no place in it. | minor |
| What it costs | "A cached total is older still. A cache spares the database ..." | The heading names a cost, the sentence gives a benefit, and nothing says what to do. | minor |
| Rough numbers | "puts each part of a split counter at once a second" | I read "at once" as "immediately" and had to start again. | slowing |
| Rough numbers | "number of small slots it keeps"; "with high probability" | I do not know what a slot holds, so the formula is something to take on trust. | minor |
| The repair loses counts | "The count can be taken, then the statement can wait" | It does not say why one statement can count first and write later, especially just after being told that one statement reads both "from the same moment" when checking. I had to work out that the wait is for the row lock. | slowing |
| The repair loses counts | "On a total batched after its events are stored, the check and repair count waiting events ... On a split one, the repair writes the full count into every part." | These say the repair breaks but give no repair that works. The short answer recommends batching or splitting, so a reader who did that has nothing to act on. The first sentence also misreads easily ("repair count"), and "waiting events" is unclear. | slowing |
| A missing count looks like zero | "redundant writing: each attribute"; "slower fallback search" | I do not know which attributes these are, or how a search fixes a count. | minor |
| Check yourself 2 | "per article per day and merge the month's. Do not add daily numbers." | Why daily numbers cannot be added is explained only under "Going deeper", which a reader may skip. Why keep them per day at all, for a month's figure, is not said. | slowing |

## Terms used before being explained, or never explained

- Never explained: event stream, atomic counter, conditional update, flush, queue position, redelivery, isolation level and Read Committed, document store, slot.
- Used before explained: "estimate" for HyperLogLog is fine; "sketch" appears in the table just above its definition, which is close enough.
- Leaning on earlier steps and fine: transaction, retry, batch or split a counter, index, lock.

## Check yourself

1. Mine: estimate only display numbers, and only when exact storage is too costly; never bills or payouts. **Matched.**
2. Mine: HyperLogLog per article, merged if kept by period, and exact records if money depends on it. **Matched.** I did not think of per-day sketches as necessary for a single monthly figure.
3. Mine: the job counts, a writer adds, the job overwrites with the old count; lock the total row first. **Matched.**

## Pictures

- **Flow diagram (view, event, total, screen):** shows that the screen reads a copy made from events. Readable in light and dark.
- **Decision picture:** three questions in order, each with an exit. Text is large and clear at phone width in light and dark. Only box 2 is hard to parse.
- **Table:** three columns fit the phone without cutting off. Readable.
- **SQL blocks:** fit without horizontal cut-off in the screenshots.

I looked at light screenshots 01 to 12 and dark screenshots 02 and 05.

## Where I would stop

After the decision picture, if interrupted. By then I would have the choice and the retry-safe write, complete and consistent as far as I can tell. I would be missing that the repair depends on a single unbatched, unsplit total.

## Layers

I could follow everything through "How it fails", with the slow spots above in the batching paragraph and the repair. "Going deeper" did not lose me.

## Three changes that would help most

1. In "The repair loses counts", say what to do for a batched or split total, or say plainly that this page gives no repair for them, and say why the unlocked statement uses an old count.
2. Unpack the batching paragraph into ordered steps, with "queue position" and "redelivery" in plain words.
3. Rewrite box 2 of the decision picture as short, readable questions using "different" rather than "distinct".
