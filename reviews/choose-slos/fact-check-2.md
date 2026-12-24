# Fact check: choose-slos, round 2

**Verdict: PASS**

The round 1 failure is resolved, all round 1 fixes were applied as worded, and
the cut uses are gone from the ledger. No new claim is unsupported. Three
wording fixes are listed. One of them (claim 19) is a ledger label and should
be applied before publishing: the new own-reasoning bullet credits us with two
things the workbook states. I rated it a wording fix, not a failure, because
the example's figures and the quoted phrase really are ours and round 1 rated
the same kind of mixed bullet (its claims 79 and 81) the same way. It is a
judgement call; a stricter reading would fail the page on it. The fix is a
text replacement and needs no further round.

Checked on 2026-12-24. Scope: only the lines changed in
`reviews/choose-slos/changes-after-round-1.diff`. Unchanged text was not
checked again.

## Counts

| Verdict | Count |
|---|---|
| supported | 16 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference (labelled, holds) | 2 |
| Total | 21 |

## How sources were opened

Downloaded again on 2026-12-24, one plain request each, all answered 200, and
read as raw text: the workbook chapter Implementing SLOs, the workbook's
Example Error Budget Policy, the SRE book chapter Service Level Objectives,
the Amazon Compute Service Level Agreement, and Google's hosted PDF of "The
Calculus of Service Availability". I also read the published page
`content/decisions/requirements-first.md` for the "last page" claim. No site
refused. Read by passage, not cover to cover. No summarising tool was used.

## Fixes that matter most

1. **Ledger, claim 19.** Replace the bullet
   `"As near the user as you can afford", the repair rule in ceiling 3 and the budget-spent example.`
   with
   `The repair rule in ceiling 3. The figures in the budget-spent example are ours; the workbook works the same sum with 3 million requests. "As near the user as you can afford" is our wording for the workbook's advice to measure closer to the user with the least engineering work.`
   And in the workbook Implementing SLOs row, add `how much of a budget is spent` to "Used for".
2. **Load balancer, claim 13.** Replace "the load balancer in front of your
   servers sees them;" with "the load balancer in front of your servers sees
   those that reached it;".
3. **Minutes column, claim 16.** Replace "The minutes column is the same
   allowance taken as one complete outage." with "The minutes column is the
   same allowance taken as one complete outage, at steady traffic."

## Claims

"WB" is the workbook chapter Implementing SLOs, "Policy" is the workbook's
Example Error Budget Policy, "SRE-SLO" is the SRE book chapter Service Level
Objectives, "Calculus" is "The Calculus of Service Availability".

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Round 1 claim 78: the own-reasoning bullet "Others will depend on whatever you deliver" is deleted, and the SRE-SLO row now carries "users build on what you deliver, not on what you promise" | Ledger | supported | SRE-SLO, "Don't overachieve": "Users build on the reality of what you offer, rather than what you say you'll supply". Bullet gone, use added as worded | |
| 2 | Honeycomb "found one of its indicators counted users' mistakes as its own" | How to state it | supported | Applied as round 1 worded it (claim 19 there) | |
| 3 | "the 99th percentile is at most 400 ms" | How to state it | supported | Applied as worded | |
| 4 | "The book says the cost does not rise in a straight line, and gives no measurement." | What it costs | supported | Applied as worded | |
| 5 | AWS: "Falling short, but not below 99%, earns a credit of 10% of that server's bill, if you claim it." | Rough numbers | supported | AWS page ("Last Updated: May 25, 2022"), Instance-Level table: "Less than 99.5% but equal to or greater than 99.0%  10%"; credits are a percentage of the monthly bill "for the Single EC2 Instance"; "To receive a Service Credit, you must submit a claim". Applied as worded | |
| 6 | "The page says these terms are your sole remedy." | Rough numbers | supported | AWS page: "this SLA sets forth your sole and exclusive remedies". Applied as worded | |
| 7 | Example policy "makes reliability work mandatory when the team's own fault caused the miss, or a dependency could be made less critical" | Going deeper | supported | Policy, "The team must work on reliability if": "A code bug or procedural error caused the service itself to exceed the error budget"; "A postmortem reveals an opportunity to soften a hard dependency". A third case (miscategorized errors) is not mentioned; the sentence no longer says "only", so it is not wrong. Applied as worded | |
| 8 | Round 1 ledger fixes: the defences bullet, the 19-in-20 bullet, "freshness and correctness for bulk data" on the workbook row, the Availability Table row, Gregg 2014, "InfoQ Live, published 2021" | Ledger | supported | All six present, each as round 1 worded it | |
| 9 | Budget spent is bad events so far over bad events allowed; 1,000,000 requests at 99.9% allow 1,000 bad; 600 bad is 60% spent | In plain words | supported | Arithmetic redone: 1,000,000 x 0.001 = 1,000; 600 / 1,000 = 0.6. WB works the same sum: "3 million requests ... a budget of 3,000 (0.1%) errors ... a single outage is responsible for 1,500 errors, that error costs 50% of the error budget". The ledger label is claim 19 | |
| 10 | "The last page counted availability in time. Here it is the share of requests that succeed." | What to measure | supported | `requirements-first.md`: "**Availability** is the share of time a system is working"; this page's "Before you read" says the same. Request share is WB Table 2-1, as round 1 found | |
| 11 | The example puts success and speed in one target; two targets work as well | How to state it | own inference | Labelled on the page ("This example is ours"). Holds: WB keeps availability and latency as separate objectives | |
| 12 | Measure as near the user as you can afford | How to state it | supported | WB: "move the measurement closer to the user to improve the quality of the metric"; "For your first SLIs, choose something that requires a minimum of engineering work". The ledger label is claim 19 | |
| 13 | Server logs miss requests that never arrived; the load balancer sees them; client code sees most and costs most | How to state it | supported with a wording fix | WB: server-log measurement "will miss requests that fail to reach the backend"; load balancer SLIs "are closer to the user's experience than those from the application server's logs"; client instrumentation "will more accurately capture the user experience, although we now need to modify the code ... and build the infrastructure to record it". A load balancer sees only what reaches it; WB notes requests can fail to "reach our network" | "the load balancer in front of your servers sees those that reached it;" |
| 14 | Our rule: one full outage, detection to repair, must fit inside the window's budget | How high, ceiling 3 | own inference | Labelled on the page ("Our rule") and in the ledger. Holds: a full outage longer than the allowance breaks the target on its own. Calculus does not state it; it trades time to recover against scope and frequency | |
| 15 | In 30 days that is 43.2 minutes at 99.9% and 4.32 at 99.99% | How high, ceiling 3 | supported | Arithmetic redone: 43,200 x 0.001 = 43.2; 43,200 x 0.0001 = 4.32. Matches the table under "Rough numbers" | |
| 16 | The minutes column is the same allowance taken as one complete outage | Rough numbers | supported with a wording fix | Our arithmetic, labelled. True only if requests arrive at an even rate: an outage at the busiest hour fails more than its share of requests. The condition is missing | "The minutes column is the same allowance taken as one complete outage, at steady traffic." |
| 17 | 2 minutes to detect and 5 to start: 7 minutes, more than 99.99% allows | Rough numbers | supported | 7 > 4.32. "In a month" was dropped, but the sentence sits under the 30-day table and the ledger keeps "over 30 days" | |
| 18 | 99.5% allows 0.005 x 43,200 = 216 minutes | Rough numbers | supported | Arithmetic redone: 216. "In 30 days" was dropped; 43,200 is defined above as the minutes in 30 days | |
| 19 | "As near the user as you can afford", the repair rule and the budget-spent example are our own reasoning, not taken from a source | Ledger, own reasoning | supported with a wording fix | The repair rule is ours (claim 14). The phrase and the example's figures are ours, but WB states both ideas (claims 9 and 12). The bullet claims too much | See "Fixes that matter most", item 1 |
| 20 | The ledger no longer lists a cut use: The Home Depot, AdSense, the 20% review rule, three outages a year, the Tail at Scale read-next entry | Ledger, read next | supported | The case studies row is deleted; "AdSense", "the 20% review rule" and "three 20-minute outages" are gone from their rows; the read-next entry is gone. A search of the page and its three images finds none of them. The only "20 minutes" left is the Honeycomb incident | |
| 21 | Rows that stay still match the body | Ledger | supported | The Tail at Scale row is kept for the 100-server example, which is still in the body. The Policy row's two uses and the Calculus row's four uses are all still on the page. "The arithmetic is ours; the contract figures are dated" matches the paragraph below it | |

## Ledger findings

- The failed line from round 1 is resolved (claim 1).
- No access level changed, and no row was added except the Availability
  Table, which round 1 read in full and asked for.
- No use rests on a source that was cut. No cut use is still listed.
- One label to correct (claim 19). I did not read any source more fully than
  the log records.

## Link findings

The five addresses I opened answered 200 and show what the page says. No link
was added by the revision except the Availability Table, which round 1
opened. The other links are unchanged and were not opened again.

## What I could not check

- Nothing in scope. Figures and formula images in the sources were not seen,
  as the page already says.
- Unchanged text, images and links were out of scope for this round.
