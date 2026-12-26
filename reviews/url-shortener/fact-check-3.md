FAIL

# Fact check, url-shortener, round 3

Checked 2026-12-26. Narrow scope: round 2 fixes, wording and numbers moved or
added since, the git.io cut, and contradictions the moves introduced. The three
SVGs were read as source. Arithmetic was redone in python3. No web source was
fetched again: no changed line rests on a new one.

## Count by verdict (rows below)

- supported: 2
- supported with a wording fix: 3
- not supported: 1
- own inference (holds): 9
- could not verify: 0

## Fixes that matter most

1. Blocks the pass (row 1, "At a hundred times"). The new step 3 target is at
   most about 3,000 live links found a day at 1,000 guesses a second. With the
   page's 9 characters at 600 billion links: 86,400,000 / 22,562 = about 3,800 a
   day, which misses it. Use 10 characters at 100x: 62^10 is about 839
   quadrillion, about 1.4 million guesses per live link, about 62 found a day.
   Or say that 9 misses the target and why that is accepted.
2. Row 2 ("At ten times"): say that 8 characters now gives about 23,700 a day,
   which breaks the target, and that this is why 9 are issued. With 9 characters
   at 60 billion it is about 380 a day.
3. Row 3 (step 6, "Budget the minute"): "That is 55 seconds" is unqualified, and
   the exception is only in step 7. Add "while a fresh replica or the primary
   answers; step 7 covers the rest".
4. Row 4 (step 7): "until the primary is back or replaced" is too strong for one
   case in step 4. If only one B replica can be reached and it is promoted, a
   confirmed block may be gone until it is reapplied. Add "and any lost block is
   reapplied".

## Claims

| # | Claim | Where | Verdict | Check | Fix |
|---|---|---|---|---|---|
| 1 | 9 characters give 22,600 guesses per live link at 600 billion, offered as the 100x design | Going deeper | not supported (as meeting the step 3 target; the figure is right) | 22,562; 3,829 a day against 3,000 | fix 1 |
| 2 | 3,600 guesses per live link at 60 billion, then start issuing 9 | Going deeper | supported with a wording fix | 3,639; 23,743 a day | fix 2 |
| 3 | 5 + 45 + 5 = 55 keeps the minute | Step 6 | supported with a wording fix | sum holds; condition missing here | fix 3 |
| 4 | No time limit until the primary is back or replaced; lag unbounded | Step 7 | supported with a wording fix | round 2 blocker applied; see step 4 one-replica promotion | fix 4 |
| 5 | No unconditional promise in the budget figure, its desc, check yourself 1 and 2 | figure, Check yourself | own inference | figure says "Holds while the primary answers"; desc and answer 1 say no time limit otherwise; other two SVGs make no promise | - |
| 6 | Target 3,000 a day: 147,000 at 7, 2,400 at 8 | Step 3 | own inference | 147,205; 2,374; 8 meets it, 7 does not | - |
| 7 | Custom-name retry: success only for an active, unexpired, matching row that B holds; else try later; primary enough once the wait is dropped; no cache write | Step 7 | own inference | consistent with steps 4 and 6; "version" is now defined before use | - |
| 8 | Round 2 fixes: try again later, writes only in A, A has no usable copy | Steps 4, 7 | supported | all three applied | - |
| 9 | 20 million clicked links a day, moved into the brief | Brief, steps 6, 8, 9 | own inference | 16.7 clicks each; 86.4 min; 42 GB; 800 GB; 231 a second | - |
| 10 | Data centres A and B, 5,000 a server, quarter of peak, set in prompts | Steps 4, 6 | own inference | 8 servers; 4,825; 1.6 reads a second; 6,433 and 9,650 | - |
| 11 | 200 and 100 bytes, 3 hours, 7 and 400 days, set in step 8 | Step 8 | own inference | 2 TB; 3.86 MB a second; 42; 800 | - |
| 12 | Users far away and a region can fail | Step 10 | own inference | no conflict | - |
| 13 | Ledger lines reworded neutrally; own-reasoning paragraph | Sources | own inference | each line matches the use on the page; no access level changed from the round 2 pass of these rows | - |
| 14 | git.io cut leaves no dangling claim | page | own inference | no mention or ledger row left | - |
| 15 | goo.gl item, now the only design mistake | Pitfalls | supported | unchanged wording, checked in round 2 | - |

## Contradictions from the moves

Only the 100x one (fix 1) is material. The retry rules sit under "End a link"
while custom names are chosen in step 3; this reads oddly but contradicts
nothing.

## Not checked

Unchanged claims, links, and database behaviour.
