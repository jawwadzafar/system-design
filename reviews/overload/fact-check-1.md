# Fact check: overload, round 1

**FAIL**

One claim is not supported (a quotation that is not in RFC 9110) and the ledger misattributes two points. Date: 2026-12-26.

Counts (66 claims): supported 47, supported with a wording fix 11, not supported 1, could not verify 0, own inference 7.

## Fixes that matter most

1. #25: the 503 quotation.
2. #51: the bug was Grafana's, not the customer's.
3. Ledger: move alerting on refusals and load testing the refusal path to the Amazon row.
4. #14: say a request count is a rough guard.
5. #58, #46, #47: WeChat overstatement and Slack retelling.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Refuse early what cannot finish in time; cap work; short queue; shed least important first | Short answer, summary, Q1 | supported | Amazon, load shedding; SRE ch.22 |  |
| 2 | A quick refusal beats a late answer | Short answer | supported | Amazon, load shedding |  |
| 3 | Adding servers takes minutes | Short answer | supported | Netflix talk: autoscaling takes minutes | Add to the ledger's Netflix row. |
| 4 | Work nobody waits on can be kept while still useful | Short answer | supported | Amazon, backlogs |  |
| 5 | Callers give up and may retry; load is requests a second | Before you read | supported | Published timeouts and estimate pages (links resolve) |  |
| 6 | Kitchen: 20 meals, 30 orders | In plain words | own inference | Labelled in ledger; holds |  |
| 7 | Overload; goodput is correct and in time | In plain words | supported | Amazon, load shedding: goodput excludes errors and late replies |  |
| 8 | Goodput can fall towards zero with server busy | In plain words | supported | Amazon, load shedding, testing section |  |
| 9 | Retries, memory, switching, removed servers feed the collapse | In plain words | supported | Amazon, load shedding; SRE ch.22 |  |
| 10 | Load shedding and backpressure definitions | After mermaid; mermaid | supported | Hebert names both |  |
| 11 | Shed when someone waits; late work wasted | First | supported | Amazon, load shedding |  |
| 12 | Queue if nobody waits; watch oldest age; drop when too old | First; diagram | supported | Amazon, backlogs (drop only where the system tolerates it) | Optional: 'where losing them is acceptable'. As written, 'drop' reads as safe for any email. |
| 13 | Backpressure; TCP says how much room is left | First | supported | RFC 9293, window and zero-window passages. 'Under most connections' is unchecked |  |
| 14 | Count in progress, not rate: costs differ; count rises when slow | Cap | supported with a wording fix | SRE ch.21 on request rates; SRE ch.22 suggests an in-flight limit; Amazon, backlogs (Little's Law). Google's remedy for differing cost is CPU or threads, not a count. Amazon, load shedding found fixed connection maximums too imprecise on their own | Say a count is a rough guard: it does not measure how costly each request is, and a fixed number goes stale. |
| 15 | Find the limit by load testing past breaking point | Cap; learned | supported | Amazon, load shedding testing; SRE ch.22 |  |
| 16 | Set it a little below where goodput peaks | Cap | own inference | Labelled in ledger only. Reasonable as a start | Say on the page it is our suggestion. |
| 17 | Short queue with age limit; check before starting | Cap | supported | Amazon, load shedding, queues; SRE ch.22 |  |
| 18 | Three classes, examples | Table | own inference | Labelled made up and in ledger |  |
| 19 | 50 / 80 / 100 per cent | Table, code | own inference | Page says made up. Netflix's 50/60/80 are CPU thresholds, correctly not reused |  |
| 20 | Health checks outside the limit, answered first | Table text | supported | Amazon, load shedding: the most important request. 'Outside the limit' is our design (Amazon keeps resources free for them) |  |
| 21 | Mark class at entry, pass along; no self-raising | Table text | supported | SRE ch.21 criticality; Netflix: services may lower, not raise |  |
| 22 | Code: refusal at 75 places, critical up to 150; still_wanted | Code and after | supported | Recomputed: 150x0.5=75, 74<75 admits, 75 refused |  |
| 23 | Shed at the bottleneck; coarse, high limit further out | Where | supported | Amazon, load shedding: high proxy limits, server sheds; Hebert on the bottleneck |  |
| 24 | Diagram and alt text match the text | One picture | supported with a wording fix | decision.svg read. It shows queue and shed, not backpressure, the third branch in the text | Add the backpressure case or say the picture omits it. |
| 25 | 503 means "temporarily unable" (in quotation marks) | Costs | not supported | RFC 9110 15.6.4: the words are not there. It says the server is currently unable to handle the request owing to temporary overload or maintenance | Remove the quotation marks or quote 'currently unable'. |
| 26 | Callers must not hammer; covered in timeouts page | Costs | supported | timeouts-and-retries summary |  |
| 27 | Reserved places idle; refusing costs; excess can still sink | Costs | supported | Amazon, load shedding; SRE ch.21 |  |
| 28 | Rarely run fallback may not work | Costs | supported | SRE ch.22 |  |
| 29 | Limits go stale; keep settings in the repository | Costs | supported | Amazon, load shedding; Netflix |  |
| 30 | Each class needs its own counts | Costs | supported | SRE ch.21 keeps per-criticality stats |  |
| 31 | 100 slots, 0.1 s, 1,000/s; 200/s excess | Numbers | supported | Recomputed |  |
| 32 | 900 waiting at 4.5 s; 'from then on every answer is too late' | Numbers | supported with a wording fix | Recomputed: requests arriving after 4.5 s are late, but earlier ones still finish well until about 5.5 s | 'Every request arriving after that is answered too late.' |
| 33 | 150 places: wait 0.05 s, 1,000 good, 200 refused | Numbers | supported | Recomputed (assumes all critical, no retries) |  |
| 34 | Chart values, alt, desc: hold about 5 s then zero; limit holds 1,000 | goodput.svg | supported | Recomputed analytically; the simulation script was not available. First point is 900 (start-up), lines offset 3 px for legibility |  |
| 35 | 12,000 / 100 = 120 s | Numbers | supported | Recomputed |  |
| 36 | Watch goodput, refusals by class, queue time, in progress | How you know | own inference | Not in the ledger's own-reasoning list | Add to the ledger. |
| 37 | CPU alone misleads | How you know | supported | WeChat (busy but coping); Slack and Netflix (waiting on others) |  |
| 38 | Canva, design company, 12 Nov 2024 | Canva | supported | Report |  |
| 39 | Slow download, many waiting, simultaneous calls, about 3x peak | Canva | supported | Report: one asset fetch took 20 minutes; 270,000+ waiting; 3x typical peak |  |
| 40 | Measuring code bug lowered capacity | Canva | supported | Report, telemetry bug |  |
| 41 | Out of memory faster than autoscaling; new ones failed once healthy | Canva | supported | Report: OOM kills; replacements overwhelmed when marked healthy |  |
| 42 | Blocked all, let start, restored gradually | Canva | supported | Report (block at CDN) |  |
| 43 | Adding may not be enough; cut, wait, ramp in steps watching errors and delay | Recovery, Q3 | supported | SRE ch.22 drop traffic; watching errors and delay is ours, labelled |  |
| 44 | Slack Jan 2021: network fault left web servers waiting | Autoscaling | supported | Post: saturated AWS transit gateway |  |
| 45 | CPU fell, autoscaler removed servers | Autoscaling | supported | Post |  |
| 46 | 'Then it tried to add 1,200 in a quarter of an hour' | Autoscaling | supported with a wording fix | Post: the rise came from worker-thread use, the second scaling signal, 07:01-07:15 | Say why: busy worker threads then triggered the scale-up. Without it the reader cannot see why it reversed. |
| 47 | Provisioning service hit limits; 'most never served' | Autoscaling | supported with a wording fix | Post: open-files limit and an AWS quota; most were not serving while it was broken. It does not say they never did | 'most were not serving.' |
| 48 | Defence: no low-CPU-only shrink; know limits; check shared database | Autoscaling | own inference | 'Know the quota and startup limits' is missing from the ledger's list | Add it. |
| 49 | Shedding near the scaling level: never rises, no servers added | Hides | supported with a wording fix | Amazon, load shedding: scaling gets no signal or a delayed one | 'added late or not at all'. |
| 50 | Scale below shed level; alert on refusals | Hides | supported | Netflix example (scale 50, shed 60); Amazon, load shedding says it alarms on rejections | Ledger wrongly calls alerting ours; see below. |
| 51 | Grafana, March 2021: 'one customer exceeded its limits because of a bug' | Failing | supported with a wording fix | Post: the tenant sent more than expected, and a bug in Grafana's limit enforcement let it overwhelm the cluster, through no fault of the customer | Must fix, the current text reads as the customer's bug: 'a bug in Grafana's limit enforcement let one customer overload the cluster'. |
| 52 | Errors cost more CPU; 'servers failed their health checks' | Failing | supported with a wording fix | Post: the internal authentication gateways failed checks and were removed | 'its gateway servers'. |
| 53 | Defence: cheapest refusal path, load test it | Failing | supported | Amazon, load shedding, cost of dropping requests | Ledger wrongly calls this ours. |
| 54 | Google: processor use or active threads | Going deeper | supported | SRE ch.21 utilization signals |  |
| 55 | WeChat 2018: queue time, over response time and CPU, reasons | Going deeper | supported | Paper, overload detection |  |
| 56 | Netflix: CPU for itself, delay for a slow dependency | Going deeper | supported | Transcript: CPU; latency or concurrency |  |
| 57 | (1-p)^K | Going deeper | supported with a wording fix | Paper introduction: each rejects independently | Add 'independently'. |
| 58 | Entry priority: same request accepted or refused everywhere | Going deeper | supported with a wording fix | Paper: admission is consistent with respect to the priority, but each service keeps its own threshold | 'is judged by the same rank everywhere, so services tend to agree.' |
| 59 | Newest first can save requests | Going deeper | supported | SRE ch.22; Amazon, load shedding |  |
| 60 | A per-dependency limit contains a slow one | Going deeper | own inference | Labelled; Amazon, backlogs limits concurrency per workload |  |
| 61 | Google client-side refusal; weak for rare callers | Going deeper | supported | SRE ch.21 |  |
| 62 | Favour later pages over first | Going deeper | supported | Amazon, load shedding, finishing what was started |  |
| 63 | Q2: 10,000 / 500 = 20 s | Check yourself | supported | Recomputed |  |
| 64 | Further reading: descriptions, times, 51 minutes, transcript only | Read next | supported | Pages opened; 50:41 |  |
| 65 | Ledger titles, authors, years, access levels | Sources | supported with a wording fix | Netflix title is shortened (official one begins 'Enhancing Reliability Using'); Canva, Slack, Grafana, others match | Give the full Netflix title. |
| 66 | Ledger statements: charts not seen, no video watched; ideas of priority and reserve from four sources | Sources | supported | Matches research logs; Stripe reserves capacity |  |

## Ledger findings

- 'Our own reasoning' lists alerting on refusals and load testing the refusal path. Amazon's article states both (alarms on rejected traffic; load test so that dropping is cheap). Correct the list and the Amazon row.
- Own items missing from the list: the four measurements, knowing quota and startup limits.
- Netflix row: add that autoscaling takes minutes; give the talk's full title.
- Access levels match the research logs. Nothing rests on memory or a secondary summary. No talk is implied watched.

## Links

All 13 external links returned 200. The two Amazon addresses redirect to builder.aws.com, where the articles are (author shown as 'David', account dyanacek). Stripe redirects to a regional path; Grafana to an undated path. The three internal links point to existing pages.

## Honesty rules

No copied passages or figures seen. Numbers carry conditions and are labelled derived or made up. Incidents are first-party.

## Not checked

- The chart's simulation script (not found with the page); values checked by hand.
- Images and figures in the sources; no video watched.
- TCP being under 'most' connections.
