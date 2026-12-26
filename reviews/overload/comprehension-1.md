**Verdict: PASS** (round 1). No blocking confusion from the top through "How it fails". Several points slow the reader, mostly around "slots", "places", "queue" and "the limit".

## Short answer restated

When more work arrives than a server can finish while the caller still cares, cap what it holds, keep any queue short, and refuse the least important requests first and quickly. Work nobody is waiting on is the exception: queue it for later, as long as it stays useful and you can eventually catch up.

## Confusions

| # | Section | Words | Problem | Severity |
|---|---|---|---|---|
| 1 | In plain words | "A server that is removed for being too slow" | Removed by what? Health checks and the load balancer only appear much later. | minor |
| 2 | First: is anyone waiting? | "You can also tell the sender to wait" | The third bullet does not answer the question in the heading. "Also" made me ask whether it combines with the first two or replaces them. | slowing |
| 3 | Cap the work you hold | "how many requests it can work on at once", "number of slots", "a short queue on top", "that count reaches a limit" | "Slot" is used before it is explained. The first "limit" counts everything accepted and not finished, which includes waiting requests. Then the number found by load testing is slots only, with a queue added. "Place" is defined two subsections later, after the class table has already used it. I had to re-read after the code to see that limit = places = slots + queue. | slowing |
| 4 | Cap the work you hold | "a little below where goodput peaks" | Peaks against what? I guessed I should plot goodput against requests in progress while raising load, but the page does not say how to run the test or what to vary. | slowing |
| 5 | Cap the work you hold | "a short queue" | No way to choose the length. 50 appears only as a made-up value. "Wait is a small fraction of the caller's time limit" is something I inferred from the numbers. I could not size this with confidence. | slowing |
| 6 | Decide what goes first (code) | `still_wanted(waited, work, limit)` | `work` must be an estimate of how long the request will take, and the page does not say how I would get it. `limit` here means a time, while "limit" elsewhere means a count. | minor |
| 7 | Where to shed | "acts only when the servers cannot" | Cannot what? Also "proxy" and "coarse limit" are not explained. | minor |
| 8 | Decision picture | "Queue it" | This is the long-lived queue for background work. The short in-server queue is behind "Is a place free" and "Can it still finish", and both are called "queue". The picture also sends all unwaited work to a queue. The caption corrects that only afterwards. | slowing |
| 9 | What it costs | "the agreed 'overloaded, do not retry' signal" | "Before you read" says only that callers give up and may retry. I do not know what the signal looks like (a header? a status?) unless I open the other page. | slowing |
| 10 | Rough numbers, chart | dashed line | The chart falls to zero around 6 s, while the text says 4.5 s. It took a moment to see that requests arriving at 4.5 s are answered later. The start at about 900 is not explained. The dashed line sits above the solid one at 1,000, so it first looks better. | minor |
| 11 | How it fails, Canva | "A fault in its measuring code had also lowered what each server could handle" | How does measuring code lower capacity? Asserted only. | minor |
| 12 | Shedding hides the need to grow | "refuse requests at a processor level" | The page told me to shed on a count of requests, and that processor use misleads. Now shedding and scaling are compared by processor level. I could not tell how to apply "shed higher than you scale" to a count-based limit. | slowing |
| 13 | Going deeper | "(1 − p)^K" and "servers tend to refuse the same kinds of request first" | The formula is fine. Why refusing the same kinds helps one user request succeed is left for me to work out. | minor (deeper) |

## Terms used before or without explanation

- "slots": used in "cap the work", never properly defined apart from "place".
- "places": used in the table header before the definition below it.
- "proxy": not explained.
- "load balancer": only glossed indirectly, through health checks.
- "fleet", "quota", "cluster", "gateway servers", "worker threads": not explained. I could follow them as a working engineer.
- "dependency" (Going deeper): not explained, but clear enough.

## Check yourself

1. My answer: refuse early what cannot finish in time, cap work in progress, drop the least important first, and queue only what nobody waits for. **Matched.**
2. My answer: a full queue is 10,000 / 500 = 20 s of waiting against a 2 s limit, so most of it is wasted. Make it much shorter and drop stale items. **Matched.**
3. My answer: block or cut traffic, let servers become ready, then ramp up in steps while watching errors and delay. **Matched.**

## Pictures

All are readable at phone width, in light and dark, and none is blank.

- **First flowchart:** room to finish in time, then serve or refuse. Clear.
- **Decision picture:** three yes/no checks with the exits to the right. Very clear; see confusion 8.
- **Goodput chart:** the limited server holds at 1,000 while the unlimited queue collapses. Clear and persuasive; see confusion 10.
- **Class table:** fits the screen. The third column header is long but readable.
- **Code block:** fits without sideways scrolling.

## Where I would stop

After "The decision in one picture". By then I had the decision and could act on most of it. I would be missing that refusing has its own cost, how to recover, and what to watch. What I had seemed correct as far as it went, but I could not yet have chosen a queue length.

## Layers

I followed everything down to and including "How it fails". "Going deeper" did not really lose me; the second paragraph ("Random shedding compounds") needed a re-read.

## Three changes that would help most

1. Define slot, queue, place and limit together before first use in "Cap the work you hold", and keep the same words afterwards.
2. Make sizing actionable: say what the load test varies and plots, and give a rule for how long the short queue should be relative to the caller's time limit.
3. In "Shedding hides the need to grow", connect the advice to the count-based limit the page recommends, since it switches to processor level without saying why.
