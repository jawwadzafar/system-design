# Fact check: multi-region, round 2

**Verdict: PASS**

Checked 2026-12-26 against freshly downloaded pages. No claim is unsupported.
Two wording fixes remain; neither blocks.

Scope: the round 1 unsupported claims and wording fixes, and claims added or
changed since (including the staff review answers). There is no saved copy of
the round 1 draft, so "changed" was judged from the round 1 table and the staff
reviews. Unchanged claims keep their round 1 verdicts and were not re-read.

Counts (30 claims): supported 13, supported with a wording fix 2, not supported
0, could not verify 0, own inference 15.

## Fixes that matter most

1. N1: "three regions confirming together" reads as all three having to confirm.
2. N9: "takes at least 15 minutes" should be "can take at least 15 minutes".

## Round 1 findings

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| R9 | Writes on the way are missing in B | lag.svg, alt, desc | supported | AWS fundamentals 2 | - |
| R18 | Most customers with a full environment find it makes sense to use it | Which design | supported | AWS DR options page | - |
| R28 | InfoQ 40% figure | What it costs, ledger | removed | - | - |
| R32 | Rehearsal risk to users, "in our view" | What it costs | own inference | Labelled and in the ledger list | - |
| R35 | At least 15 minutes; not unusual to take 30 to 45 | Rough numbers | see N9 | AWS fundamentals 1 | - |
| R36 | About 86% of the year's downtime allowance | Rough numbers | supported | 45 / 52.6 = 0.856 | - |
| R39 | 6 hours, net of failover time, ignoring lost writes | Rough numbers | own inference | 1,200,000 / 200,000 = 6; assumptions stated | - |
| R50 | Some mostly newer products had no fully tested recovery | How it fails | supported | Cloudflare, disaster recovery section | - |
| R57 | Form3 standby on a different cloud provider | Going deeper | supported | Transcript: AWS East primary, GCP West standby | - |
| R58 | Could easily have broken delay targets; customers accepted loss | Going deeper | supported | Transcript | - |
| R60 | Planned, in work still in progress: copy records, not outbox | Going deeper | supported | Transcript, work in progress passages | - |
| R61 | A design Rippling was building | Going deeper | supported | Strachan: "actively producing this exact work" | - |
| R62 | "Exercised every day" | Going deeper | removed | - | - |

R28 and R62 were removed, and R35 is counted under N9, so these three are not
in the counts.

## New or changed claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| N1 | Losing no confirmed write typically needs three regions confirming together, slower writes | Short answer | supported with a wording fix | AWS fundamentals 2: three Regions, a quorum of two out of three | "typically needs three regions, with two confirming each write" |
| N2 | Zones cover a lost zone; default suits tens of minutes or more, can lose recent writes; summary | Short answer, summary | own inference | Labelled; holds | - |
| N3 | Rules: where data is kept, or recovery from a lost region | Whether | supported | AWS DR options page, regulatory requirements | - |
| N4 | A standby answers only region loss; give each customer a home region for place rules or distant writers | Whether | own inference | Holds. The ledger list has the first half only | Add the home region advice to the list |
| N5 | Table: backups also lose writes since the last backup; warm standby for tens of minutes or more | Table | own inference | Labelled | - |
| N6 | Short limits are outside the default | Default | own inference | Labelled | - |
| N7 | Set up the lease beforehand, or accept the risk | Default step 5 | own inference | Labelled; holds | - |
| N8 | Growing B needs its control plane and spare machines; hot standby is already full size | Default | supported | AWS DR options page: Auto Scaling is a control plane activity; hot standby is full size. Competing demand is a fair inference | - |
| N9 | AWS: noticing, deciding and acting takes at least 15 minutes; 30 to 45 not unusual | Rough numbers | supported with a wording fix | Fundamentals 1: "can take at least 5 minutes to detect" plus another 10 | "can take at least 15 minutes" |
| N10 | 15 minutes spent leaves under 38; do not count on a person-run warm standby for 99.99% | Rough numbers | own inference | 52.6 - 15 = 37.6. Reasoning is cautious and reasonable. Not named in the ledger list | Add to the list |
| N11 | The sum is for a full second region; a small warm standby should need fewer hours | Rough numbers | own inference | Holds; hedged with "should" | - |
| N12 | Lease: majority of three places in three regions; refuse A, wait a lease time, promote | How it fails | own inference | Labelled; two of three refusing leaves A without a majority | - |
| N13 | Stalls can overrun; number check does not help across two databases; margin; price | How it fails | own inference | Agrees with the locks page, where one resource checks the number | - |
| N14 | Jobs and senders obey the same lease | How it fails | own inference | Labelled; holds | - |
| N15 | AWS says automate the action, leave the trigger to people | How it fails | supported | Fundamentals 4, 4.d | - |
| N16 | Form3 test: much longer than rehearsed failover, counting failback; did not fail over | How it fails | supported | Transcript: predicted time from measured rehearsals; "We probably made the right decision" | - |
| N17 | Move back: save stranded writes, rebuild A, stop B before A starts | How it fails | own inference | Labelled; holds | - |
| N18 | Check answers 1 to 3, including the estimate from the last lag reading | Check yourself | own inference | 50 x 120 = 6,000; holds | - |
| N19 | Decision picture, desc and alt text | decision.svg | own inference | Read as SVG source; all three agree with each other and with the text | - |
| N20 | Ledger: Strachan's full title; InfoQ row without the 40% figure | Sources | supported | InfoQ pages | - |

## Ledger

- No access level overstates. No claim rests on memory or a secondary summary.
  No talk is implied watched.
- The level for AWS fundamentals still reads "the opening of each". The fact
  checker read parts 1 to 4 as text (figures not seen), including 4.d, so it can
  be raised. Optional.
- Add to the own-reasoning list: the home region advice (N4) and the 99.99%
  conclusion (N10).

## Links

All external addresses returned 200. Internal page links point to existing
files.

## Not checked

- Pictures were not rendered.
- No video was watched.
- Sources that carry only unchanged claims were checked for a 200 response, not
  re-read.
