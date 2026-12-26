# Fact check: what-to-measure, round 2

**Verdict: PASS**

No claim in scope is unsupported. Three small wording fixes remain and do not
block. Scope: round 1's failed claim and wording fixes, and claims added or
changed since (including those answering the staff reviews). Other claims were
not rechecked. Checked 2026-12-26 against pages fetched again.

Counts over 24 claims: 16 supported, 3 supported with a wording fix, 0 not
supported, 0 could not verify, 5 own inference.

## Fixes that matter most

1. **No. 13.** "A latency histogram keeps a series for each time range" is true
   of Prometheus classic histograms. The same source says a native histogram is
   one series. Write "A classic latency histogram", and add this use to the
   Histograms row of the ledger.
2. **No. 23.** "Reworking the sum for each target" is listed as our own, but the
   Workbook says you may need to tune the parameters. Credit it, or drop it
   from the list.
3. **No. 24.** The ledger row for Amazon's instrumenting article says "alarms
   on resources". The article says to monitor resource use, not to alarm on it.
   Write "watching resource limits". The dashboards article carries the alarm
   claim.

## Claims

S = supported, W = supported with a wording fix, O = own inference.

| No. | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Resources: busy, waiting and errors | Short answer | S | Gregg: utilisation, saturation, errors | |
| 2 | Also page when the outside test keeps failing or traffic drops far below normal for the time of day | Short answer, burn section, self-check 1 | O | Listed. SRE book mentions rules for unexpected changes in request rates | |
| 3 | First question: will users be hurt if nobody acts | Picture, alt, desc | O | Listed; alt, desc and SVG agree | |
| 4 | Automate, and page until it works | Picture, alt, desc | O | Listed. SRE book supports automating routine responses | |
| 5 | Metrics are quick to graph and alert on | Explain | S | Workbook Monitoring: near real time; alerts and dashboards use metrics | |
| 6 | A sudden jump in caller errors can be your fault | Honest numbers | S | Amazon instrumenting: invalid-request errors are most likely bugs to fix; example listed as own | |
| 7 | If requests stop arriving the rules may stay silent; 52 s applies where requests arrive and fail | Burn, rough numbers | O | A ratio needs requests; reasoning holds | |
| 8 | Sums assume steady traffic and no earlier failures | Rough numbers | S | The condition under which the figures hold | |
| 9 | A few named customers or features get own counts; a small one has the low-traffic problem | Rough numbers | O | Listed; reasoning holds | |
| 10 | SRE book mentions rules for unexpected changes in request rates | Sources note | S | SRE book: rules that detect unexpected changes in end-user request rates | |
| 11 | 5,000 is for one counter; the counter can reach 50 million | Series | S | 100 x 50; 5,000 x 10,000, if every combination occurs ("can reach") | |
| 12 | A tempting rule: fire only after an hour | Too late | S | Workbook: "You may be tempted to use this parameter" | |
| 13 | A histogram keeps a series per time range | Series | W | Prometheus histograms: classic ones do; a native histogram is one series | "A classic latency histogram" |
| 14 | The Workbook prints 1,000; taken to be a slip | Too few | S | Workbook says 1,000x and 13.9% of budget; 13.9% of 720 hours in one hour is a burn rate of 100 | |
| 15 | The Workbook offers several options, among them synthetic requests, grouping, lower target | Too few | S | Workbook lists artificial traffic, combining, product changes, lower SLO or longer window | |
| 16 | These lose something: successful tests hide real failures; a group can hide one broken service | Too few | S | Workbook, both downsides | |
| 17 | An Amazon article also alarms on limits being approached | Going deeper | S | Amazon dashboards: metrics showing the system is approaching a limit | |
| 18 | At 90%, 144% failing; the Workbook notes such a rule never fires | Thresholds | S | Workbook, Extreme Availability Goals | |
| 19 | They predict behaviour under load, apply the load, add missing graphs | Dashboards | S | InfoQ transcript: predict, prove with real load, then build the observability to show it | |
| 20 | Cloudflare post about 12 minutes; errors that come and go mislead | Read next | S | Post shows "12 minute read"; says the fluctuation made the cause unclear | |
| 21 | Workbook access: body read, formulas as alternative text, figures not seen | Ledger | S | Formulas are in the HTML as alternative text | |
| 22 | The Workbook works out some sums itself, such as 7 failures and the 90% case | Sources note | S | Workbook, low traffic and extreme goals | |
| 23 | Reworking the sum for each target is our own | Sources note | W | Workbook: "you may need to tune your alerting parameters" | Credit the Workbook |
| 24 | Instrumenting article used for "alarms on resources" | Ledger | W | It says "Monitor resource utilization"; no alarm there | "watching resource limits" |

## Round 1 items

- No. 47 (the unsupported claim): fixed.
- "A grouped total can hide one broken service" and the 90% point: no longer
  claimed as ours.
- Wording fixes for errors in USE, "cheap", "often your fault", "a common
  rule", the Amazon alarm, Lambert and the reading time: all made.

## Ledger and link findings

- Access levels in the changed rows are honest. The research log still says the
  Workbook formulas were garbled; round 1 and this round read them as
  alternative text, so the ledger's level and note stand.
- No video is implied watched. Nothing rests on model memory.
- The 18 external links fetched today answered 200. No link was added.

## What could not be checked

- Figures and plots in the sources, and the Lambert video.
- The pictures were read as SVG source, not rendered again in this round.
