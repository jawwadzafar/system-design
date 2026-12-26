**Verdict: PASS** (no blocking confusion; several slowing ones)

# Comprehension review, round 1: capacity-headroom

## Short answer, restated

Keep enough servers to take the forecast peak within your response-time target even with one zone lost, and by default keep them running. Only shrink if new capacity can serve before the spare is used up, and size slow or fixed things ahead from a forecast.

## Confusions

| # | Section | Words | Problem | Severity |
|---|---|---|---|---|
| 1 | Short answer | "Set the minimum" | Minimum of what? Autoscaling is not introduced until much later. | minor |
| 2 | In plain words | "three tills and three customers ... a till that was already staffed" | All three tills are in use when the bus arrives, so the story has no spare staffed till. The closing line does not follow from it. | slowing |
| 3 | First | "that is 6 per zone, so 18" followed later by "Plan on 21 servers" | I left the sizing steps believing 18 was the answer. "How it fails" then says 21, because the autoscaler tolerance breaks it. I had to work out that 18 holds only if the count is fixed, and 21 is for when a target rule picks it. The page does not say this plainly, and nothing in the four steps points ahead. | slowing |
| 4 | Can it arrive | "That leaves 200 spare on each server" | 200 is 750 minus 550, but the 750 is not restated here. I had to go back for it. | minor |
| 5 | Can it arrive | "If you cannot accept that" | The consequence of "6 would be left" is not said (they manage 4,500, under the climbing load). I had to compute what I was accepting. | slowing |
| 6 | Table | "Sudden jump, lost zone / Lead time: None" | Lead time was defined as the wait between needing and having capacity, so "None" reads as "arrives instantly". The meaning is the opposite: there is no time to wait. | slowing |
| 7 | After table | "A slow item such as a standby database may also need to survive a lost zone" | "Standby database" is not explained, and I don't see what to do with this sentence. | minor |
| 8 | What does not scale | "you let autoscaling go to 30" | 30 comes from nowhere. | minor |
| 9 | What does not scale | "A lost zone is when autoscaling starts replacements: 18 plus 6 is 24" | Reads like a definition of "lost zone". I re-read it. It is also unclear why replacements start at all when 18 was chosen so the 12 survivors carry the peak. | slowing |
| 10 | What does not scale | "resources you cannot reach may still be running and count against a quota. So allow at least 24" | The reason for 24 (dead-zone servers still counted) comes after the sum, and is about quota while the sentence before is about the maximum. I had to join them myself. | slowing |
| 11 | Rough numbers | "2 times the work" | I guessed "the work" means the time the request takes with no waiting. | slowing |
| 12 | Rough numbers | "Autoscaler delays" | These are mostly scale-down delays. The page does not say what I should do with them or how they affect headroom. "60 seconds to initialise" sits oddly beside the 6 minute lead time. | minor |
| 13 | Rough numbers | "finish optimising" | Optimising what? | minor |
| 14 | Slowness before errors | "alert ... on the share of the limit in use" | No level is given to alert at, so I could not set this alert. | minor |
| 15 | Autoscaler above your limit | heading | At 550 the server is well under its limit of 750. It goes over only after a zone is lost. The heading says otherwise at first reading. | minor |
| 16 | Autoscaler reads the wrong thing | "unhealthy servers can count in the average, so it may not act" | The page never said the rule acts on an average, or why counting unhealthy servers would stop it acting. | slowing |
| 17 | Spare taken by something else | Grafana story | Dense. Priority levels, eviction and "a large space empty for upgrades" arrive together. The things pushed out were production programs, not "spare", so I had to re-read to connect it to the heading. | slowing |
| 18 | Going deeper | "clusters that each break at 5,000 ... about six with N + 2" | Followed on a second read. | minor |

## Terms used before or without explanation

- "minimum" (of an autoscaler), in the short answer before autoscaling is introduced.
- "scale down" (guessable), "scaling in" (never explained).
- "standby database" (not explained, and not in "Before you read" as stated).
- "the work" in the queueing sentence.
- "optimising" (storage).
- "evicted" (guessable).
- "N" in "N + 2" is never said to be the number needed.

## Check yourself

1. Mine: enough to meet the latency target at the forecast peak with a zone gone, plus enough to last until new capacity serves. **Matched.**
2. Mine: 20 servers for the peak, 30 across three zones, 450 connections, which fits. With 10 replacements, 40 servers and 600 connections, which does not. **Matched.** I hesitated over whether to apply the tolerance correction from "How it fails". The answer does not.
3. Mine: the night-time fleet is too small for the morning climb and new servers arrive late. Raise the minimum or cut the lead time. **Matched.**

## Pictures

- **Lead time flow (Mermaid):** five steps from load rising to serving. Readable in light and dark. It takes a lot of scrolling for little content.
- **Decision diagram:** two questions lead to forecast, run or shed, or autoscale, and all paths end at checking limits. Readable in light and dark. The second question ("absorb a jump or lost zone with nothing new starting") is hard to parse.
- **Climb chart:** load passes 6 servers' capacity before help arrives, while 9 servers just hold. Readable in size, with these faults:
  - The dashed line at minute 7 runs through the word "passed" (both themes).
  - The moment each rule asks for servers (minute 1 and 6.5) is not marked, so the 6 minute lead time, the point of the chart, is invisible. The caption mentions 550 but nothing on the chart shows it.
  - "6 get more" first read as "6 more servers are added".
  - It sits under "Rough numbers", far from the paragraph about minute 5 that it illustrates.

Screenshots viewed: light 01 to 10; dark 02, 04, 05 and 06. No picture was blank. The others were not opened.

## Where I would stop

After "The decision in one picture". By then I had the sizing method, the minimum and the connection check, and could act. It would not be fully safe: if I autoscaled on a target of 500 I would not know that the 10% tolerance means a lost zone puts survivors over their limit. That is only in "How it fails".

## Layers

I could follow everything from the top through "How it fails", with re-reads at items 3, 9, 10 and 17. "Going deeper" did not lose me. "Lend the headroom" is the densest part.

## The three changes that would help most

1. Settle 18 against 21: at the sizing steps, say when the tolerance correction applies and point to it (item 3).
2. Untangle the lost-zone paragraph under "What does not scale": why replacements start, why the dead servers still count, then the sum (items 9 and 10).
3. Fix the climb chart: mark when each rule asks, clear the line from "passed", and put it beside the text it illustrates.
