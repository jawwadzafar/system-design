# Fact check: capacity-headroom, round 1

**Verdict: FAIL**

One claim is wrong: the Grafana account reverses the cause of the outage
(claim 74). One author credit could not be confirmed on the page served
(claim 96). Everything else holds, with the wording fixes below.

Counts (98 claims): supported 61, supported with a wording fix 9, not
supported 1, could not verify 1, own inference 26 (of which 2 are not
labelled).

Checked 2026-12-26. Every ledger source was downloaded again and its text
searched for the passages below. Sums were redone.

## Fixes that matter most

1. **Grafana (74).** The production ingesters had *not* been given the higher
   priority. The new priority classes, with "medium" as the default, had been
   rolled out, but the existing production ingesters had not yet been marked
   high and had no priority. The new Cortex cluster, whose config set none,
   got the default, outranked them and pushed them out. Say that. The research
   note (I3) needs the same correction.
2. **Datadog (69, 70).** Only some workloads are concerned, and the post says
   they *tried* to scale past twice the normal replicas. The 15,500 limit was
   hit first (14:18 UTC, all EU1 clusters); the address shortage came later
   (18:45, three clusters). Do not join them with "then" after the doubling.
3. **RDS (55, 56).** Autoscaling is opt-in: RDS grows the disk only if you turn
   it on. It also waits for the previous change's storage optimisation to
   finish.
4. **Quota (38).** AWS's case is resources you cannot reach that are still
   running, and so still count. "Failed" is broader than the source.
5. **Unlabelled inference (20, 47).** "Days or weeks" for a database or quota
   has no source. Add it to the own-reasoning list, or cut the durations.
6. **Weiss (96).** The page served today names only Mike Furr, as does the
   published redundancy page. Credit Furr, or cite where the Weiss byline was
   read.

## Claims

S = supported, W = wording fix, N = not supported, C = could not verify,
O = own inference (labelled unless said).

| # | Claim (short) | Where | V | Source and passage / fix |
|---|---|---|---|---|
| 1 | Carry peak with a zone gone, within latency target; run them by default | Short answer, summary | O | Listed. Consistent with AWS static stability |
| 2 | Scale down only if new servers beat the spare; minimum from climb rate | Short answer | O | Listed |
| 3 | Slow-to-grow things sized from forecast; sudden jump needs spare or shedding | Short answer | O | Listed (table); SRE Intro supports forecasting |
| 4 | Busier means slower; peak is not average; redundancy covers zones | Before you read | S | Linked pages exist and say so |
| 5 | Shop with three tills | In plain words | O | Listed |
| 6 | Definitions of headroom, lead time | In plain words | O | Definitions; lead time matches Smith |
| 7 | Lead time: notice, request, start, warm, serve | Mermaid | O | Listed as the sizing reasoning; holds |
| 8 | A quota is the provider's cap; a zone is a separate site | In plain words | S | AWS Well-Architected; redundancy page |
| 9 | Load test rising traffic; limit is highest rate still on target, below breaking rate | When to choose | S | SRE Intro, service best practices; one-machine page |
| 10 | 9,000 / 750 = 12; three zones: 6 each, 18 | Steps | S | Arithmetic redone |
| 11 | Each of 18 takes 500, two thirds of limit | Steps | S | 9,000/18; 500/750 |
| 12 | 2 spare single servers is N + 2 | Steps | S | Service best practices; Google's form is the two largest instances out |
| 13 | Autoscaling suits growth slower than its lead time | Arrive in time | O | Workbook: needs time to react |
| 14 | 6 min x 300 = 1,800; need that much spare | same | S | Arithmetic |
| 15 | 3,000 at 500 gives 6; 4,500 passed in 5 min | same | S | Arithmetic |
| 16 | Minimum 9 manages 6,750 and covers the climb | same | S | Load is 4,800 at minute 6 |
| 17 | A percentage spare is small in requests at low load | same | O | Listed |
| 18 | Minimum 9 does not cover a lost zone; six left | same | S | 4,500 < 4,800 |
| 19 | Amazon calls spare in advance static stability; nothing new must start | same | S | Builders' Library, Well-Architected REL11-BP05 |
| 20 | Larger database or higher quota may take days or weeks | In plain words | O | **Not labelled.** No listed source gives a duration. REL01-BP06 says only to expect a wait. Label or cut |
| 21 | Table: gradual rise, minutes, autoscale above minimum | Table | O | Listed |
| 22 | Table: sudden jump or lost zone, no lead time, run or shed | Table | O | Listed |
| 23 | To shed is to refuse some work | Table note | S | Overload page |
| 24 | Forecast further ahead than lead time, as the SRE book advises | same | S | Introduction: forecast extends beyond the lead time |
| 25 | Repeat the forecast on a schedule | same | W | That passage asks for regular load tests, not a forecast schedule. Move outside the attribution ("we would also repeat it"); Smith supports revisiting the plan |
| 26 | Cut what a new server does before serving | Shorten | O | Listed |
| 27 | Kubernetes runs programs across machines; low-priority placeholders hold room, evicted | same | S | Overprovision node capacity: negative priority, preempted first |
| 28 | AWS warm pool holds prepared servers | same | S | Warm pools |
| 29 | AWS advises it where startup is very slow, since it adds cost | same | S | Exceptionally long boot times; unneeded pools cost money |
| 30 | Lost zone is when replacements start; 18 + 6 = 24 | Fixed limits | S | Arithmetic; reasoning holds |
| 31 | 18 x 20 = 360; 30 x 20 = 600 > 500 | same | S | Arithmetic |
| 32 | Max 24 gives 480 | same | S | Arithmetic |
| 33 | Same check for throughput, caches, addresses, rate limits, quotas | same | O | Listed |
| 34 | Decision picture and alt text | decision.svg | O | Matches table; arrows and labels agree |
| 35 | 6 of 18 are beyond the forecast peak's need | Costs | S | 18 - 12 |
| 36 | Scaling down relies on the system creating servers; zone failure may disturb it; other zones may lack machines | Costs | S | REL11-BP05 cost paragraph; Builders' Library control plane |
| 37 | Limit changes with code and traffic, re-measure | Costs | S | Service best practices: load test again after changes |
| 38 | AWS warns failed resources can still count against a quota | Fixed limits | W | REL01-BP06: inaccessible but still active resources count. Fix: "resources you cannot reach may still be running and count" |
| 39 | Forecasting needs an owner; limits must be reworked together | Costs | O | Reasoning holds; owner matches SRE Intro |
| 40 | At 600 limit: 15 servers, 24 across three zones | Costs | S | 9,000/600; ceil(15/2) x 3 |
| 41 | Four zones: 12 becomes 16 | Costs | S | 4 x 4; REL11-BP05 more zones, less spare |
| 42 | Single-server model: 2x, 5x, 10x at 50, 80, 90% | Rough numbers | S | 1/(1-u); one-machine page |
| 43 | Real multi-core servers wait less; measure | Rough numbers | S | One-machine page (Adan and Resing), reached by the link |
| 44 | No trustworthy general percentage | Rough numbers | O | A statement about our research; research notes agree |
| 45 | Google engineers: target per resource (processor, memory, storage) | Rough numbers | S | Torres and Colish, provisioning |
| 46 | Kubernetes waits 5 minutes before scaling down | Delays | S | HPA stabilisation window, default 5 minutes |
| 47 | "Database size, quota: can be weeks" | Table | O | **Not labelled** as to the duration; see 20 |
| 48 | Compute Engine: 60 s initialisation default | Delays | S | Autoscaler overview, initialisation period |
| 49 | Compute Engine: 10 minute window holds back scale in | Delays | S | Stabilisation period, default 10 minutes, scale in only |
| 50 | Defaults read December 2026 | Delays | S | Re-read today |
| 51 | Chart: 6 passed at minute 5, arrival at 6, 9 not passed | climb.svg, alt | S | Coordinates recomputed: capacity lines, load line, cross and arrival are correct |
| 52 | Chart title, description, labels | climb.svg | S | Agree with the text |
| 53 | Chart is illustrative, from inputs above | caption | S | |
| 54 | RDS is Amazon's managed database service | Storage | S | |
| 55 | RDS grows a disk by itself at 10% or less free for five minutes | Storage | W | Both figures right (10% of allocated). Add "if you turn storage autoscaling on" |
| 56 | Stops at your maximum; at most four changes in 24 hours | Storage | W | Right. Also no new change until storage optimisation finishes; the four are storage modifications of any kind |
| 57 | A fast load can outrun it | Storage | S | Limitations: large data loads can still fill storage |
| 58 | Slowest requests slow first | Slowness | W | Brooker says utilisation hits high percentiles hard, not that they move "first" in every system. Fix: "slow sharply, often before errors" |
| 59 | Brooker: poor efficiency measure, early warning of overload | Slowness | S | Closing paragraph |
| 60 | Alert on it and on share of limit | Defence | O | Listed |
| 61 | Kubernetes ignores differences within 10% by default | Autoscaler | S | HPA algorithm: tolerance 0.1, configurable |
| 62 | 500 can settle near 550; survivor takes 825 > 750 | Autoscaler | S | 550 x 3/2; assumes even spread |
| 63 | Subtract tolerance, aim near 450, redo connections | Defence | O | Listed. 450 gives 21 servers across zones; 21 + 7 replacements = 560 connections, so the redo is needed |
| 64 | Workbook: unhealthy servers count in average, may not act | Reads wrong thing | S | Handling Unhealthy Machines |
| 65 | Bug or stuck dependency can scale until quota is gone | same | W | Quota exhaustion is the bug example; the dependency example says it scales up and adds stuck traffic. Minor: "scale a service up without limit" |
| 66 | Defence: minimum, maximum, quota, stop switch | same | S | Setting Constraints; Kill Switches |
| 67 | Datadog is a monitoring company; March 2023 outage | Recovery | S | Post on 8 March 2023 |
| 68 | Headroom did not cause it | Recovery | S | Same post: systemd-networkd restart cut connectivity |
| 69 | Needed more than twice usual copies | Recovery | W | "tried to scale" some workloads past twice normal replicas |
| 70 | Scaling then hit 15,500 peering-group limit and address shortage | Recovery | W | Both real. Order: peering 14:18-18:00, subnets 18:45-00:45, EU1. 15,500 is instances in a network peering group |
| 71 | Defence: check hard limits at recovery size | Defence | O | Listed |
| 72 | Cache-reliant services restarted cold carry far less | New servers | S | Cascading Failures, Slow Startup and Cold Caching |
| 73 | Borrowed spare CPU can vanish | New servers | S | Same chapter, slack CPU |
| 74 | Grafana ingesters "had been given priority"; new cluster without priorities; push-out spread | Spare taken | **N** | Post, "The Incident": existing production ingesters had not been updated with the high priority. They had none; the new cluster's default "medium" outranked them. The page says the opposite. Also the addition was a new Cortex cluster on a Kubernetes cluster short of room |
| 75 | Purpose: avoid keeping a large space empty for upgrades | Spare taken | S | Background: 25% of a machine |
| 76 | 2019; about 26 minutes; adding machines fixed it | Spare taken | W | Dated 19 July 2019 outage, post 25 July; 26 minutes total. Scale-up restored the clusters; a further proxy memory fix followed. "Adding machines ended most of it" |
| 77 | Defence: cold cache test, reserved capacity, know what gets evicted | Defences | O | Listed |
| 78 | 19,000 peak, 5,000 break: four, about six at N + 2 | Going deeper | S | Cascading Failures |
| 79 | N + 2 covers one planned and one unplanned loss | Going deeper | S | Service best practices |
| 80 | Release at peak needs its own spare | Going deeper | O | Listed |
| 81 | AWS wants spare in advance; Google and AWS autoscaling guidance keep a buffer | Going deeper | S | Builders' Library; Workbook Configuring Conservatively; target tracking "reasonable buffer" |
| 82 | They answer different events | Going deeper | O | Listed |
| 83 | Uneven zone or hot key hits limit early | Going deeper | O | Listed |
| 84 | Borg 2015: deliberate spare; unused reservations lent to killable batch | Going deeper | S | Sections 5 and 5.5 |
| 85 | About 20% of work on reclaimed resources, median cell | Going deeper | S | Section 5.5 |
| 86 | Separating would need 20-30% more machines | Going deeper | S | Section 5.2 |
| 87 | Small fleets should not expect the same | Going deeper | O | Listed |
| 88 | Panwar, Microsoft, 2026 slides: reserve above forecast, zone or region gone, decide what to shed | Going deeper | S | Power grids, N-1 and reserve margin slide |
| 89 | Smith, Hosted Graphite, 2018: buffer covers lead time; review every 1-3 months at first | Going deeper | S | Final tips slide |
| 90 | Self-check 1 | Check yourself | S | Restates the answer |
| 91 | Self-check 2: 20, 30, 450; 40 and 600; pools of 12 give 480 | Check yourself | S | Arithmetic |
| 92 | Self-check 3 | Check yourself | O | Follows from the night example |
| 93 | Brooker about 5 minutes, why the last stretch hurts | Watch next | S | Short post |
| 94 | Static stability about 15 minutes, why spare runs in advance | Watch next | S | |
| 95 | Workbook Managing Load, autoscaling, about 10 minutes | Watch next | S | |
| 96 | Authors "Weiss and Furr", 2019 | Watch next, ledger | **C** | Date 5 December 2019 confirmed. The page now served (builder.aws.com) lists only Mike Furr; no "Weiss" in its source. Only a third-party summary seen in search names Becky Weiss |
| 97 | Figures not seen; no video watched | Sources | S | Matches both research logs |
| 98 | Torres and Colish 2020; Verma and others 2015; other titles and years | Sources | S | Matched to the documents |

## Ledger findings

- Access levels match the research logs for every row. Nothing rests on
  `model memory` or `secondary summary`. No talk is implied to have been
  watched.
- Levels that may be raised, by the fact checker, 2026-12-26: none needed.
  Brooker (full text) and Smith (slide text) confirmed. The Grafana post was
  read in full today, so its row may say `full text read`.
- The research note's H-list includes "Software Engineering in SRE" and the
  talk notes include Canva; neither is used on the page, so the ledger rightly
  omits them.
- Add to own reasoning: the durations for database and quota changes (20, 47)
  and, if kept outside the attribution, repeating the forecast (25).
- No copied text beyond a few words, no copied figures, no invented numbers.
  Made-up inputs are marked. The incidents are first-party.

## Link findings

- All external links resolve (HTTP 200).
- The Builders' Library link redirects to `builder.aws.com`. It reaches the
  article; the redundancy page already uses the new address, so use it here
  too.
- Internal links and both image paths exist.

## What could not be checked

- The Weiss byline (96).
- Figures in the sources were not viewed.
- Sources were read by searching for passages, not end to end, except Brooker,
  Smith's slide text and the Grafana post.
