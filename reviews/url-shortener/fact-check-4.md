PASS

# Fact check, url-shortener, round 4

Checked 2026-12-26. Narrow confirming pass: the four round 3 fixes, the latest
polish and the three SVGs (read as source). Arithmetic redone in python3. No web
source was fetched again. No earlier copy of the page was available to diff, so
rewritten sentences were found by reading the whole page.

## Count by verdict (rows below)

- supported: 5
- supported with a wording fix: 0
- not supported: 0
- own inference (holds): 6
- could not verify: 0

## Claims

| # | Claim | Where | Verdict | Check | Fix |
|---|---|---|---|---|---|
| 1 | 10 characters give 1.4 million guesses per live link at 600 billion; 9 would miss | At a hundred times | supported | 62^10 = 839,299,365,868,340,224; 1,398,832 guesses; 62 found a day. 9: 22,562 guesses, 3,829 a day, over 3,000 | - |
| 2 | 8 characters give about 3,600 at 60 billion, missing the target; issue 9 | At ten times | supported | 3,639 guesses, 23,743 a day. 9: 225,618 guesses, 383 a day | - |
| 3 | Budget holds only while the primary answers | Step 6, step 7, figure | supported | unqualified sum is gone from step 6; alt, caption, figure text and desc carry the condition; 5 + 45 + 5 = 55 | - |
| 4 | No time limit until the primary is back or replaced and lost blocks reapplied | Step 7 | supported | fix applied; agrees with step 4's one-replica promotion | - |
| 5 | "Not yet" on a second region; price is that a region failure stops the service | Step 10 | own inference | follows the brief, which asks no speed for far-off users; consistent with step 4's one region, two data centres | - |
| 6 | Guess target in "Your turn" | Your turn 3 | own inference | same figures as step 3 | - |
| 7 | Prompts of steps 6 and 7 | Steps 6, 7 | own inference | inputs (5,000 a server, a quarter of peak) match the answers; no conflict | - |
| 8 | Edge key-value store loses because propagation spends the whole minute | Step 6 | own inference | follows from the "60 seconds or more" wording attributed to Cloudflare, unchanged | - |
| 9 | Rewritten compressed sentences | page | own inference | no contradiction or lost condition found | - |
| 10 | Scanner failure bullet removed | Where designs go wrong | own inference | no dangling reference; every ledger row is still used on the page or in Read or watch next | - |
| 11 | SVGs agree with the text | three figures | supported | 5, 45, 5, 55 and 5 spare; stale replica goes to the primary; three replicas; one cache per data centre | - |

## Ledger and links

No orphan row. No access level or link was reviewed again beyond that.

## Optional, does not block

Step 10: a long region outage would also break step 1's 99.9% click target. The
"price" sentence could say so.

## Not checked

Unchanged claims, links, database behaviour, rendering of the SVGs.
