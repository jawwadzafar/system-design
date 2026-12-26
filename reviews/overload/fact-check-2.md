# Fact check: overload, round 2

**PASS**

No claim is unsupported or unverifiable. Every round 1 fix is in, and the two errors in staff review 1 (E1, E2) are answered without a new false claim. Three small wording fixes are listed below; none blocks. Date: 2026-12-26.

Scope: round 1 findings and claims added or changed since. Sources were downloaded and opened again.

Counts (30 claims): supported 24, supported with a wording fix 3, not supported 0, could not verify 0, own inference 3.

## Fixes worth making

1. #7: "We suggest a little below where goodput peaks" has no object. Say "We suggest setting the number of slots a little below ...".
2. #24: the picture and its alt text queue all work nobody waits for. The text also drops it when a late result is useless. Extend the note: "The picture leaves out backpressure, and work not worth keeping."
3. #9: add "health checks outside the limit" to "Our own reasoning". Amazon says to answer them first and keep resources for them; the placement in this design is ours.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Keep waiting-free work while useful and you can catch up | Short answer, Q1 | supported | Amazon, backlogs; Hebert |  |
| 2 | Drop old items where losing them is acceptable | First | supported | Amazon, backlogs: "Some systems can tolerate very old messages being dropped" |  |
| 3 | Queue works only if arrivals later fall; else add workers or refuse | First | supported | Hebert: a queue gives a bigger buffer, lost sooner or later |  |
| 4 | Useless late result: drop it | First | own inference | Holds |  |
| 5 | Count is a rough guard; does not measure cost; fixed number goes stale | Cap | supported | Amazon, load shedding: fixed maximums imprecise; Google, request rates |  |
| 6 | Load test past breaking point | Cap | supported | Amazon, load shedding, testing |  |
| 7 | Suggestion: a little below the goodput peak, queue on top | Cap | supported with a wording fix | Labelled ours and in ledger | See fix 1. |
| 8 | Caller's limit from a sent deadline or an assumed one | Cap | supported | Amazon, timeout hints; Google, deadline propagation; timeouts page |  |
| 9 | Health checks outside the limit, answered first | Table text | supported with a wording fix | Amazon: ping is the most important request | See fix 3. |
| 10 | 75 refuses background, critical up to 150 | Code | supported | 150 x 0.5 = 75; `present < 75` |  |
| 11 | Check and count in one step; free on every exit | Code | own inference | In ledger; holds |  |
| 12 | 503: server currently unable to handle the request | Costs | supported | RFC 9110 15.6.4; no quotation marks now |  |
| 13 | Agreed "overloaded, do not retry" signal | Costs | supported | Timeouts page, "Listen to the server" |  |
| 14 | Run assumes all critical, no retries, free refusal | Numbers | supported | Matches the arithmetic |  |
| 15 | 900 at 4.5 s; every later arrival is late | Numbers | supported | 200 x 4.5 = 900; 0.9 + 0.1 = 1.0 s |  |
| 16 | 900 still arriving; drain 120 s | Numbers | supported | 12,000 / 100 |  |
| 17 | Four measurements; quota and startup limits | How it fails | own inference | Now in the ledger |  |
| 18 | Slack: CPU fell, servers removed; busy threads scaled up; 1,200 in 15 minutes | Autoscaling | supported | Post: two scaling signals, 07:01 to 07:15 |  |
| 19 | Provisioning service hit limits; most were not serving | Autoscaling | supported | Post: open files and AWS quota; "most of them ... were not serving" |  |
| 20 | Servers added late or not at all; Amazon warns | Hides | supported | Amazon: "never receive or get a delayed signal" |  |
| 21 | Grafana bug in limit enforcement let one customer overload the cluster | Failing | supported | Post: "a bug in how limits were enforced" |  |
| 22 | Errors cost more CPU; gateway servers failed checks | Failing | supported | Post |  |
| 23 | (1 - p)^K with independent refusal | Going deeper | supported | WeChat, introduction (all K services overloaded) |  |
| 24 | Picture matches text; leaves out backpressure | Picture | supported with a wording fix | decision.svg read | See fix 2. |
| 25 | Fixed priority: similar refusals; busier server can still refuse | Going deeper | supported | WeChat: consistent priorities, own thresholds per service |  |
| 26 | Netflix full title; autoscaling takes minutes | Ledger | supported | Page title; transcript, "of the order of a few minutes" |  |
| 27 | Amazon row: finish started work, proxy limits, alarms on rejections, load test cheap refusal | Ledger | supported | All four passages found |  |
| 28 | Own list no longer claims alerting or load testing the refusal path | Ledger | supported | Read |  |
| 29 | Backlog row: watch age, drop old where safe | Ledger | supported | Amazon, backlogs |  |
| 30 | All 13 external links and the internal links resolve | Page | supported | All returned 200; the three linked pages are published |  |

## Ledger findings

Honest. Access levels are unchanged from round 1, nothing rests on memory, and no video is implied watched. One omission: fix 3.

## Link findings

No broken links. Amazon, Stripe and Grafana redirect to newer paths.

## Not checked

- Claims unchanged since round 1 were not re-graded.
- "TCP, the protocol under most connections": the flow-control part is in RFC 9293; "most" was not checked against a source (unimportant).
- goodput.svg was not re-derived (checked in round 1 and by the staff review).
- Images in sources; no video watched.
