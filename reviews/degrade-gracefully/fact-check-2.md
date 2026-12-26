**Verdict: PASS**

# Fact check 2: degrade-gracefully (step 52)

Checked 2026-12-26. Scope: the round 1 unsupported claim and wording fixes, and claims added or changed since (including the answers to staff review 1), with the SVG, `desc`, alt text and Mermaid. All 15 external links were fetched again. Unchanged claims keep their round 1 verdict.

Counts (32 claims): supported 17, supported with a wording fix 4, not supported 0, could not verify 0, own inference 11 (two of them need a wording fix, claims 6 and 13).

## Fixes to make (none block the pass)

1. **Card payment row.** Under "stop at the first one that settles it", question 1 already settles it: skipping payment would hand out goods unpaid, which "In plain words" calls unacceptable. Number it 1 ("deny: no goods without payment; say so at once"), or make clear in question 1 that a missing action step such as payment is not "skipping". The outcome for the reader (refuse) is the same either way.
2. **Self-check 2.** "If downtime is too costly, issue signed proof" cannot be done while the service that issues it is down. Say "Before the next outage, issue...".
3. **Google, authorization.** The report attributes authorization and quota checks to the API management and control planes, of which the crashed binary is part of the policy check system. Write "The report says the wider system this check belongs to makes sure...".
4. **Ledger, AWS row.** AWS says "it might be consistency". Write "when consistency may matter more, as in payments".

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Three reworded questions; held proof; queue work still owed | Short answer, Then, summary, learned | own inference | Consistent with each other; queued side work and held proof now reachable | - |
| 2 | Login and permission checks always fail closed | Q1 | own inference | Now in the 'ours' list | - |
| 3 | SVG boxes, title, `desc`, alt text match the questions | Picture | own inference | Read as source; they match | - |
| 4 | Past the age limit, do what you wrote down; refuse or keep and alert | A copy needs an age limit | own inference | Labelled; agrees with the SRE passage on previous configuration | - |
| 5 | Rows: permission, recommendations, descriptions, stock, receipt | Table | own inference | Follow from the questions; labelled made-up | - |
| 6 | Card payment is settled by question 3 | Table | own inference | Does not follow from the stated order | Fix 1 |
| 7 | One-hour pass: revocation delay; longer outage denies everyone | After table | own inference | Holds where the down service issues the passes | - |
| 8 | No reply to a change: outcome unknown, check before retrying | After table | own inference | Matches the linked idempotency page; in 'ours' | - |
| 9 | Held copy or omission asks nothing new; queue, replica, held-copy code need testing; restarts lose copies | Prefer holding data | own inference | Gabrielson covers data already present; rest is ours and labelled | - |
| 10 | October 2025, one region: running servers healthy, launches failed for hours | Prefer holding data | supported | AWS DynamoDB report: N. Virginia; existing instances "remained healthy"; launch failures | - |
| 11 | Dependency pools, bulkhead | What it costs | supported | Microsoft Bulkhead: connection pool per service, exhaustion, ship's hull | - |
| 12 | Degraded path must last the outage; old copy may make it hard again | Rough numbers | own inference | Holds | - |
| 13 | If downtime is too costly, issue signed proof | Self-check 2 | own inference | Timing wrong as worded | Fix 2 |
| 14 | 2001: caches holding shipping speeds failed, database locked, site and warehouses stopped | How it fails | supported | Gabrielson, Distributed fallback | - |
| 15 | February 2017: status not updated for about two hours, dashboard depended on storage | Hidden dependency | supported | AWS S3 message: until 11:37 AM, dependency on S3 | - |
| 16 | Old data served "for a long time" | Nobody notices | own inference | Unsupported 'weeks' removed | - |
| 17 | Outage of 2 hours 28 minutes; central store failed | Coming back hurts | supported | Cloudflare June: "lasted 2 hours and 28 minutes"; Workers KV storage | - |
| 18 | Refill load; re-enable parts gradually | Coming back hurts | supported | "services repopulating caches"; "progressively re-enable namespaces" | - |
| 19 | Slack limited new sessions; loaded users served better, not perfectly | Coming back hurts | supported | Slack: boot throttle; "still not an ideal situation" | - |
| 20 | Replay at a limited rate; expire old work and tell people | Coming back hurts | own inference | Labelled | - |
| 21 | Access failed closed; Turnstile switches, token reuse | Going deeper | supported | Cloudflare June: Access, and Challenges and Turnstile | - |
| 22 | Two checks, two answers, by cost of a wrong yes | Going deeper | own inference | Now marked 'Our reading' and listed | - |
| 23 | Crash on bad data; many API requests failed worldwide | Going deeper | supported | Google report: blank fields, null pointer, 503s | - |
| 24 | One stated fix: split the service so a failing part fails open | Going deeper | supported | "modularize ... isolated and fails open" | - |
| 25 | "This system" makes sure requests are authorized; treatment not stated | Going deeper | supported with a wording fix | Report's opening names the management and control planes | Fix 3 |
| 26 | Soft quota against access check | Going deeper | own inference | Labelled | - |
| 27 | Score zero; 'Our reading' as a default value | Up but wrong | supported | Cloudflare 18 November: all traffic scored zero; reading is marked | - |
| 28 | Do not discard local state without thinking through the result | Keep what you have | supported | AWS REL05-BP01 anti-pattern | - |
| 29 | Self-check 3: cache off for every server at once, under real load | Check yourself | supported | Gabrielson: needed failures across many machines. Round 1 failure fixed; request limit is in 'ours' | - |
| 30 | 'Ours' list now covers the items round 1 named | Sources | supported | Compared with round 1 fix 5 | - |
| 31 | Ledger: consistency over availability in payments | Sources | supported with a wording fix | AWS: "it might be consistency" | Fix 4 |
| 32 | All external and internal links resolve and match | Whole page | supported with a wording fix | See link findings | Optional address update |

## Ledger findings

- No claim rests on model memory or a secondary summary. No talk or video is implied to have been watched.
- Access levels still match the research log.

## Link findings

- All 15 external links returned 200. The two Builders' Library links redirect to `builder.aws.com`, which carries the same articles; updating them is optional.
- The five internal pages linked exist.

## Not checked

- Diagrams and graphs inside sources, the talk's video and slides.
- The SVG was read as source, not rendered.
