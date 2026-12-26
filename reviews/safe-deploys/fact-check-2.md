**Verdict: PASS**

# Fact check 2: safe deploys (step 57)

Scope: the unsupported claim and wording fixes from round 1, and claims added or changed since, including the answers to the staff reviews. Unchanged claims keep their round 1 verdicts.

Claims in scope: 19. Supported 8, supported with a wording fix 0, not supported 0, could not verify 0, own inference 11.

Liguori, Pokkunuri, the two Slack posts, Cloudflare 5 December 2025 and the SRE workbook chapter were fetched again on 2026-12-26.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Heading: the off switch has not been tried on this case | How it fails | supported | Cloudflare 5 Dec: "never before applied a killswitch to a rule with an action of 'execute'" |  |
| 2 | Switch used before, never on this kind of rule; untested path; about 28%, about 25 minutes | How it fails | supported | Same: used "on a number of occasions"; 08:47 to 09:12; about 28% of HTTP traffic |  |
| 3 | Waits: at least 1 h after each one-server stage, 12 h after first regional wave, 2 to 4 h after later ones, 2020 | Rough numbers | supported | Liguori, Bake time; dated 18 June 2020 |  |
| 4 | One-server stage typically takes at most 10% | Rough numbers | supported | Liguori: "Typically, the one box serves at most ten percent" |  |
| 5 | Amazon often rolls back on alarms before a person arrives | Who decides | supported | Liguori: "Often, the rollback is already in progress by the time the oncall engineer has been paged" |  |
| 6 | Two earlier 25% steps passed; the third, at peak, helped set off a database overload | Stage passes | supported | Slack 2-22-22: two previous 25% steps without incident; Consul upgrade, peak traffic, database overload |  |
| 7 | Not rolling back past the reader release, now credited in the ledger to Pokkunuri | Go back, ledger | supported | Pokkunuri: the wait is to avoid rolling back to an earlier version |  |
| 8 | Format changes are the commonest reason; reader first; wait days (text rearranged) | Go back | supported | Pokkunuri, protocol changes and two-phase deployment |  |
| 9 | Going back covers what the new version writes, removes or changes | Short answer, section, self-check 2 | own inference | Extends Pokkunuri; consistent with the removal case, listed as ours |  |
| 10 | A removal takes two releases; a rename is an addition then a removal | Go back | own inference | Listed as ours; holds |  |
| 11 | Table: rolling is the default way to replace servers, canary then waves the default | Pick how | own inference | Listed as ours; agrees with the short answer |  |
| 12 | Rolling or blue-green alone compares nothing; blue-green moves everyone | Pick how | own inference | Listed as ours |  |
| 13 | Breach with unsafe rollback: stop, page, fix forward | Stop rule | own inference | Listed as ours |  |
| 14 | A newer release can be held while an older one waits; urgent fixes need a way through | Costs | own inference | Listed as ours; Liguori has several change sets in flight |  |
| 15 | A canary with no errors may never run that code | Error handling | own inference | Now hedged and listed as ours |  |
| 16 | Long stages can push towards bundling | Smaller releases | own inference | Now "We think", "can", and listed as ours |  |
| 17 | Low traffic: larger share, else wait or send test requests, else loud failures only | Rough numbers | own inference | Listed as ours; holds |  |
| 18 | Picture: three questions, "hold", "then check limits" | Decision picture | own inference | SVG matches the text |  |
| 19 | Alt text for the picture | Decision picture | own inference | Matches the SVG's boxes and description |  |

## Round 1 findings

All closed: the unsupported heading (rows 1 and 2), the wording fixes (rows 3 to 6 and 14 to 16), the two sentences opening "Otherwise" (row 17), and the three items on the "Ours" list.

## Ledger and links

- No new source and no changed URL. The changed rows are honest. Nothing is implied to have been watched.
- Optional, as in round 1: the Tucker transcript may be raised to `transcript read` by the fact checker.
- The six pages fetched returned 200. The other links were not rechecked; round 1 found them all resolving.

## Not checked

- The SVG was read as source, not rendered.
- Unchanged claims, source figures and videos.
