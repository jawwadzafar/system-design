# Fact check: capacity-headroom, round 2

**Verdict: PASS**

Both round 1 blockers (Grafana cause, Weiss byline) are fixed. No claim is
unsupported or unverified. Three wording fixes remain.

Scope: round 1's failed and wording-fix claims, and claims added or changed
since, including answers to the staff reviews, and both pictures. Unchanged
claims were not rechecked.

Counts (26 claims): supported 14, supported with a wording fix 2, not
supported 0, could not verify 0, own inference 10 (all labelled or plainly
the page's own sums; one has a wording fix, so three fixes in all).

Checked 2026-12-26, against sources downloaded again.

## Fixes

1. **Ledger, AWS Quota gap row (15).** It still says "Failed resources count
   against quotas". Use the page's wording: "Resources you cannot reach may
   still be running and count against quotas".
2. **Own reasoning list (26).** "the the minimum of 9" has a doubled "the".
3. **Aim near 450 (19).** "The peak then runs 21 servers" is firmer than the
   sum. With 10% tolerance the rule could settle with fewer (9,000 / 495 is
   about 19). Say "plan on 21 servers".

## Claims

S = supported, W = wording fix, O = own inference.

| # | Claim (short) | Where | V | Source and passage / fix |
|---|---|---|---|---|
| 1 | Grafana: priorities rolled out, "medium" default; existing ingesters not yet high, so no priority; new cluster got the default and pushed them out | Spare taken | S | "The Incident": not updated; "existing production Pods had no priority"; new ingesters preempted, cascading |
| 2 | 2019; to avoid a large empty space for upgrades; about 26 minutes; adding machines ended most of it | Spare taken | S | Same post; a proxy memory fix followed the scale-up |
| 3 | Datadog: first the 15,500 peering-group limit, later some clusters ran short of addresses | Recovery | S | Limit reached 14:18 UTC; subnets full 18:45 to 00:45, three clusters |
| 4 | Some workloads tried to scale past twice their usual copies | Recovery | S | "we tried to scale to more than twice the normal number of replicas" |
| 5 | Network peering group is a set of linked networks | Recovery | S | Plain gloss of the term |
| 6 | RDS, if turned on: 10% or less free for five minutes; your maximum; four changes in 24 hours; waits for optimisation | Storage | S | Autoscaling page, trigger factors and limitations |
| 7 | Unreachable resources may still be running and count | Fixed limits | S | REL01-BP06: inaccessible "but are still active"; "Unterminated active resources count" |
| 8 | Days or weeks for database or quota | In plain words, table | O | Now in the own-reasoning list |
| 9 | Forecast beyond lead time, per the SRE book; repeating on a schedule is ours | Table note | S | Introduction; the repeat is now outside the attribution and listed |
| 10 | A slow item such as a standby may need to survive a lost zone | Table note | O | Listed; holds |
| 11 | Furr, 2019, at the builder.aws.com address | Watch next, ledger | S | Page shows "Furr, Mike", published 5 December 2019 |
| 12 | Rule at 500 may wait until 550; Kubernetes tolerance 10% | Arrive in time | S | HPA algorithm: tolerance 0.1 by default, configurable |
| 13 | 750 - 550 = 200; 1,800 / 200 = 9 | Arrive in time | O | Sums redone; listed |
| 14 | 6 passed at minute 5; 9 manage 6,750, reached as new servers start | Arrive in time | O | Ask at 4,950 (minute 6.5), serving at 12.5, load 6,750 |
| 15 | Ledger row: "Failed resources count against quotas" | Sources | W | See fix 1 |
| 16 | 9 covers the climb, not a lost zone (6 left); all 18 covers it | Arrive in time | O | 12 survivors x 750 = 9,000 |
| 17 | A release and other database clients also use connections; 20 left | Fixed limits | O | 500 - 480; listed |
| 18 | 500 can settle near 550; survivor takes 825, over 750 | Autoscaler | S | Tolerance as above; 550 x 3/2 |
| 19 | Aim 450: 21 servers, 28 with replacements, 560; pools of 15 give 420 | Autoscaler | W | Arithmetic right; see fix 3 |
| 20 | Slowest requests slow sharply, often before errors | Slowness | S | Brooker: high-percentile latency is a leading indicator of overload |
| 21 | Bug or stuck dependency can scale a service without limit | Reads wrong thing | S | Workbook, Setting Constraints: "until all available quota is wasted" |
| 22 | A cell is a group of machines managed together | Going deeper | S | Borg paper: a set of machines managed as a unit |
| 23 | Size on your limit, not the example's breaking rate; release spare on top of zone step | Going deeper | O | Holds; the 19,000 example does use the breaking point |
| 24 | Chart: lines, load, cross, arrivals at 7 and 12.5, labels, description, alt, caption | climb.svg | O | Coordinates and axis labels recomputed; agree with the text |
| 25 | Decision picture and alt text: "absorb a jump or lost zone with nothing new starting?" | decision.svg | O | Arrows, description, alt and table agree |
| 26 | Own-reasoning list covers the new sums and cautions | Sources | O | Complete; doubled word, fix 2 |

## Ledger findings

- Apart from fix 1, rows match what the page uses.
- Grafana: the ledger says `full text read`, raised by the round 1 fact
  checker. The research table (I3) still says `partial read`.
- Nothing rests on `model memory` or `secondary summary`. No video is implied
  to have been watched.

## Link findings

- All external links return HTTP 200, including the new Furr address.
- Internal page links exist.

## What could not be checked

- Figures in the sources were not viewed.
- The pictures were checked from their SVG code, not rendered.
