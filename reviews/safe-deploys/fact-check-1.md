**Verdict: FAIL**

# Fact check 1: safe deploys (step 57)

One claim is not supported: the off-switch heading. The fix is one heading and one clause. Everything else holds or needs only wording.

Claims: 61. Supported 36, supported with a wording fix 7, not supported 1, could not verify 0, own inference 17.

Sources were fetched afresh on 2026-12-26 after a robots.txt check, with curl's default client name.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Short answer: staged, compared, rule written first, off switch | Short answer | own inference | Advice; consistent with SRE workbook and Liguori |  |
| 2 | Ask whether old version copes with what new one leaves; else two releases | Short answer | own inference | Generalises Pokkunuri; removal case listed as ours |  |
| 3 | Rollout, canary, rollback definitions; restaurant | In plain words | supported | SRE workbook, canary definition; sauce is listed as ours |  |
| 4 | Tests cannot reproduce production; deploy everywhere spreads defects everywhere | In plain words | supported | SRE workbook, Release Engineering and Canarying |  |
| 5 | Three conditions for staging to work; mermaid flow | In plain words | own inference | Listed as ours; holds |  |
| 6 | Feature flag definition | Count every change | supported | Hodgson, introduction |  |
| 7 | Pushes of programs or configuration trigger most incidents (Google) | Count every change | supported | SRE workbook: majority from binary or configuration pushes |  |
| 8 | Method table: rolling, blue-green, canary, flag; default | Pick how | own inference | Definitions match Kubernetes, Fowler, SRE; choices listed as ours |  |
| 9 | Rolling or blue-green alone judges nothing; blue-green moves everyone | Pick how | own inference | Listed as ours. Holds for a plain cutover |  |
| 10 | Database is shared or needs its own plan | Pick how | supported | Fowler, database passages |  |
| 11 | Amazon: one server, one zone or cell, more regions in growing waves with waits | Waves | supported | Liguori, Staggered deployments; One-box |  |
| 12 | Slack: internal, about 2%, then 10/25/50/75/100% | Waves | supported | Slack, Deploys at Slack, steps 3 and 4 |  |
| 13 | Netflix engineer watched playback starts per second | Stop rule | supported | Tucker transcript, opening section (dialling traffic on a migration) |  |
| 14 | Control runs at same time; before/after confounded by time | Stop rule | supported | SRE workbook, Before/After Evaluation |  |
| 15 | Absolute limit because shared services | Stop rule | supported | SRE workbook, Dependencies and Isolation |  |
| 16 | Minimum requests and wait | Stop rule | supported | Liguori, Bake time |  |
| 17 | Breach rolls back; else fix forward; little data holds | Stop rule | own inference | Listed as ours |  |
| 18 | Format changes are Amazon's commonest reason rollback was impossible | Go back | supported | Pokkunuri: change of protocol, which covers stored data and messages |  |
| 19 | Reader first; confirm every server; wait days; then writer | Go back | supported | Pokkunuri, two-phase precautions (bake usually a few days) |  |
| 20 | Test going up and coming back down | Go back | supported | Pokkunuri, upgrade-downgrade testing |  |
| 21 | Roll back no further than first release | Go back | supported | Pokkunuri: the two phases cannot both be rolled back |  |
| 22 | Removals and renames split too | Go back | own inference | Listed as ours; Fowler database passage agrees |  |
| 23 | Picture and alt text: three questions | Decision picture | own inference | Matches the text; SVG read as source, not rendered |  |
| 24 | Typical pipeline four or five business days; urgent changes, senior review, same stages | Costs | supported | Liguori, Bake time and the paragraph after |  |
| 25 | Two versions at once; capacity; measurement; some users get bad version | Costs | own inference | Capacity and measurement listed as ours; rest follows from sources |  |
| 26 | Flags add test combinations; remove release flags soon | Costs | supported | Hodgson, testing and Release Toggles |  |
| 27 | Queued releases: next version waits behind the current one | Costs | supported with a wording fix | Not in the Ours list. Liguori has several change sets in flight at different stages | Say a release can wait at a stage (not the whole pipeline) and label it ours |
| 28 | 20% failures on 5% = 1% overall | Rough numbers | supported | SRE workbook, error budget example |  |
| 29 | 10 minutes on everyone vs 0.5 on 5% | Rough numbers | own inference | Recomputed: 0.05 x 10 = 0.5; labelled |  |
| 30 | 1 in 1,000 at 1/s: one per 1,000 s, about 17 min; 5 min usually sees none | Rough numbers | own inference | Recomputed: 16.7 min; P(none in 300) = 0.74 |  |
| 31 | 3,000 requests = 50 min; about 5% chance of none | Rough numbers | own inference | Recomputed: 0.999^3000 = 0.0497; independence stated |  |
| 32 | Telling close rates apart needs far more; statistics not researched | Rough numbers | own inference | Honestly labelled |  |
| 33 | Amazon 2020 waits: 1 h, 12 h, 2 to 4 h | Rough numbers | supported with a wording fix | Liguori: all are minimums, and the 1 h follows each one-box stage (every wave), not only the first server; year confirmed in page data | 'at least 1 hour after each one-server stage, at least 12 hours after the first regional wave, at least 2 to 4 after later ones' |
| 34 | First server takes at most 10% of a zone or region | Rough numbers | supported with a wording fix | Liguori says typically | Add 'typically' |
| 35 | At 1/min, 3,000 take 50 h; options | Rough numbers | own inference | Recomputed; listed as ours. 'Otherwise' opens two sentences running | Editorial: merge |
| 36 | Old code returns; written data and sent mail remain; defences | How it fails | own inference | Listed as ours |  |
| 37 | Cloudflare July 2019: firewall rule, 27 min global outage; software staged, rules everywhere in seconds by design | Side door | supported | Cloudflare 2019, introduction and deploy-process sections |  |
| 38 | CrowdStrike: content passed checker, sensor could not handle it, crash; staged rollout among answers | Side door | supported | RCA 2024: 21 fields validated, 20 supplied (findings 1, 2, 4); crash; finding 6 staged deployment |  |
| 39 | Check own generated files like user input; keep last good version | Side door | supported | Cloudflare 18 Nov 2025: hardening list; restore of last-known-good file |  |
| 40 | Google June 2025: staged code, path needed policy data, data global at once, crash loop, no flag | Stage passes | supported | Google Cloud report, root cause |  |
| 41 | Slack 2022: a 25% step had passed twice, then at peak helped cause database overload | Stage passes | supported with a wording fix | Slack 2-22-22: two earlier 25% steps passed; the third failed at peak | 'two earlier 25% steps had passed; the third, at peak, ...' |
| 42 | Ask whether canary ran new path; off by default; data in steps; busy period | Stage passes | supported | Google report remediation; SRE Time of day; busy-period advice listed as ours |  |
| 43 | Small share may not move service-wide alarm; alarm on new servers | Alarm | supported | Liguori, one-box rollback alarms |  |
| 44 | Kill switch = setting that disables a feature quickly | Off switch | supported | Cloudflare 5 Dec, killswitch subsystem |  |
| 45 | Heading: 'The off switch has never been used' | Off switch heading | not supported | Cloudflare 5 Dec says this killswitch had been used a number of times before, with a standard procedure. What was new was using it on a rule of one action type ('execute') | Retitle, e.g. 'The off switch has not been tried on this case', and add to the Cloudflare sentence that the switch had been used before, never on this kind of rule |
| 46 | Dec 2025: change via non-gradual config system used switch; untested path; about 28% of traffic, about 25 min | Off switch | supported | Cloudflare 5 Dec: 08:47-09:12; about 28% of HTTP traffic served by Cloudflare. See row above for the missing context |  |
| 47 | Exercise switch both positions; stage switch changes unless emergency worse | Off switch | own inference | Listed as ours; Hodgson tests both states |  |
| 48 | Google: CPU noisy, prefer user harm, perhaps no more than a dozen | Going deeper | supported | SRE workbook, Metrics Should Indicate Problems |  |
| 49 | Amazon also rolls back on CPU, memory, disk | Going deeper | supported | Liguori, example alarms |  |
| 50 | Amazon rolls back on alarms before a person arrives | Who decides | supported with a wording fix | Liguori says this is often the case | Add 'often' |
| 51 | Pinterest: failed canary pauses and pages; person rolls back or overrides | Who decides | supported | Mukherji, canary section |  |
| 52 | Ordinary canary: retry may land on old server | Sticky | supported | Tucker: in Netflix's non-sticky canaries retries are likely to reach production and succeed |  |
| 53 | Netflix kept chosen users on the canary to see what they experience; harm not diluted | Sticky | supported | Tucker: users allocated for the whole test; error signals amplified; higher user risk |  |
| 54 | Facebook: 3 months; 16% configuration; 42/36/22 | Valid is not safe | supported | Tang, section 6.4 (high-impact incidents) |  |
| 55 | Automated canary compared 20 servers' error logs and stopped a bad config | Valid is not safe | supported | Tang, incident account |  |
| 56 | 2014: 198 failures, five systems; 92% of catastrophic from mishandled signalled non-fatal errors | Error handling | supported | Yuan, abstract and introduction |  |
| 57 | A canary with no errors never runs that code | Error handling | supported with a wording fix | Our inference, unlabelled and absolute; missing from the Ours list | 'may never run', and add to Ours |
| 58 | Google and DORA: small frequent changes, fewer suspects, less to undo | Smaller releases | supported | SRE workbook, CI/CD passage; DORA batch size |  |
| 59 | Long stages push towards bundling; advice to queue changes, one canary judgement per group | Smaller releases | supported with a wording fix | 'Our advice' is marked; the bundling effect is unmarked. Liguori keeps several change sets in flight to avoid bundling; SRE advises one canary at a time | Write 'can push' and label it ours, or note Amazon's in-flight changes |
| 60 | Self-check answers 1-3 | Check yourself | own inference | Follow from the text |  |
| 61 | Reading list: authors, titles, links; times are estimates | Read or watch | supported | All resolve; Liguori and Pokkunuri names on their pages |  |

## The 'Ours' list

- Nothing listed as ours rests on a source that says otherwise.
- Missing from it: queued releases, 'a canary with no errors never runs that code', and the bundling effect of long stages (rows 27, 57, 59).
- Listed as ours but stated by a source: not rolling back past the reader release (Pokkunuri). The ledger may move it to that row.

## Ledger findings

- Access levels match the research notes. No claim rests on model memory or a secondary summary. No video is implied to have been watched.
- Tucker, Sticky canaries: this check read the whole transcript on the page. It may be raised to `transcript read`, by the fact checker.
- 'Figures were not seen' is consistent with this check, which read text only.

## Link findings

- All 18 ledger links returned 200. The two Amazon links redirect to builder.aws.com, whose robots file allows the path. The USENIX link redirects to files.usenix.org.
- The internal links `schema-changes.md` and `choose-slos.md` exist.

## Honesty rules

- No copied passage found: a seven-word overlap scan against the fetched sources matched only the phrase about the wait after the first regional wave.
- Incidents are all first-party. Numbers carry conditions, apart from the wording fixes above.

## Not checked

- Figures in the sources, and the video of either talk.
- The diagrams were not rendered; their source was read.
- Reading-time estimates.
