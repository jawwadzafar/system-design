**Verdict: FAIL**

# Fact check 1: degrade-gracefully (step 52)

Checked 2026-12-26 against the page as saved at 15:32, with its SVG and Mermaid. Every listed source was fetched again and the relevant text read. If the page has changed since (a staff review arrived during this check), recheck the changed lines.

Counts (52 claims): supported 24, supported with a wording fix 12, not supported 1, could not verify 0, own inference 15.

## Fixes that matter most

1. **Self-check 3 (not supported).** Testing with the cache switched off is what the Amazon article says would not have caught the 2001 fault. The test needs all servers to lose the cache together, under load.
2. **The rule does not produce its own table** (same as staff review E1, E2). A receipt is not needed to finish the order, so question 2 drops it before the queue question. Question 1 says deny, yet the table honours unexpired passes. Fix the questions, SVG, `desc`, short answer and self-check 1.
3. **Google fail-open.** The report says the failed system also does authorization. The page leaves that out and calls the protection unknown. State it, and say this is one of several planned fixes.
4. **Slack** overstates 'kept working'. **DynamoDB** needs the one-region scope.
5. **'Ours' list** misses: login and permission checks always fail closed; queue and replica as second paths; the cost-of-a-wrong-yes reading of Cloudflare and the switch rule; reading the EC2 case as static stability; reading score zero as a default.

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Deny/omit/copy/queue/fail rule | Short answer, Qs, summary, learned | own inference | Project rule; labelled in ledger. Does not hold for queued side work or held proof (see finding 2) | See finding 2 |
| 2 | Cache is a saved copy that can be stale; calls need a time limit | Before you read | supported | Matches the linked pages' subject | - |
| 3 | Card machine shop | In plain words | own inference | Labelled | - |
| 4 | Dependency; hard and soft definitions | In plain words | supported | AWS Availability, hard-dependency paragraph | - |
| 5 | Degradation turns hard into soft; page loads without the part | In plain words | supported | AWS REL05-BP01 title and first guidance | - |
| 6 | Some use the phrase for cheaper work under overload | In plain words | supported | SRE book, Load Shedding and Graceful Degradation | - |
| 7 | Mermaid: extra part shown or left out | Diagram | supported | AWS REL05-BP01 recommendations example | - |
| 8 | Endless spinner is not degraded service | In plain words | supported | Kligerman transcript, demo of a blocked request | - |
| 9 | Pick the one action; let the rest fail quietly; shared decision | First | supported | Transcript, Designing for Failure and Netflix example; AWS: business as much as technical | - |
| 10 | Failing closed and failing open definitions | Then, Q1 | supported | Usage in Cloudflare June post | - |
| 11 | Login and permission checks always fail closed | Q1 | own inference | No source says always; Cloudflare states it for Access only. Not in the 'ours' list | Add to 'ours' |
| 12 | Signed pass that expires in hours keeps checks working | After Qs | supported | Gabrielson, Push data proactively: credentials valid many hours. 'Not failing open' is ours | - |
| 13 | SVG: boxes, title, desc and alt text match the three questions | Picture | own inference | Consistent with the text; shares finding 2 | See finding 2 |
| 14 | Age limit per copy; past it treat as missing | A copy needs an age limit | own inference | Labelled. Conflicts with 'keep the previous configuration' lower down | Say: past the limit, do what you wrote down |
| 15 | Made-up shop table and one-hour revocation cost | Table | own inference | Labelled; arithmetic consistent. Permission and receipt rows do not follow from the questions | See finding 2 |
| 16 | Amazon article argues against most fallbacks; fallback definition | Prefer holding data | supported | Intro: different mechanism; almost never used | - |
| 17 | Held copy or omission asks nothing new; second path runs only on worst day; queue and replica are second paths | Prefer holding data | own inference | Gabrielson covers data already local and rarely run fallback; 'left out' and queue/replica are ours. Held-copy code is also rarely run | Say held-copy code needs testing too; list queue/replica point as ours |
| 18 | Static stability definition | Prefer holding data | supported | Furr, introduction | - |
| 19 | Oct 2025: running virtual servers stayed healthy, launches failed for hours | Prefer holding data | supported with a wording fix | AWS DynamoDB report, EC2 section. Scope is N. Virginia. AWS does not call it static stability there | Add 'in one region'; list the static-stability reading as ours |
| 20 | Costs: stale answers, more modes, design effort | What it costs | supported | Gabrielson conclusion (operational mode); AWS stale data. Design effort is judgement | - |
| 21 | Three zones, 50% over, 66% of tested load; losing one needs nothing new | What it costs | supported | Furr, active-active example | - |
| 22 | Hanging dependency exhausts connections; bulkhead pools; ship name | What it costs | supported | Microsoft Bulkhead: context, solution, tip | - |
| 23 | Availability meaning; hard dependencies multiply if independent | Rough numbers | supported | AWS Availability | - |
| 24 | 99.99% with two 99.99% gives about 99.97% | Rough numbers | supported | AWS Availability formula; redone | - |
| 25 | 0.999 cubed = 99.7%; about 26 h; soft case about 9 h; about 18 h; assumes degraded path works | Rough numbers | own inference | Redone: 26.3, 8.8, 17.5. Labelled | - |
| 26 | About 2001: caches failed, web servers hit database, site and warehouses stopped | How it fails 1 | supported with a wording fix | Gabrielson, Distributed fallback. The caches held shipping speeds, not product data | 'Caches that held shipping speeds' |
| 27 | Ask what load the fallback puts on its target | Spot it | own inference | Labelled | - |
| 28 | Rarely run code can hide a fault | Fallback never run | supported | Gabrielson; SRE book | - |
| 29 | Keep it simple; inject errors, silence, delay; a few servers; use both paths | Defence | supported with a wording fix | AWS, transcript, Gabrielson. SRE book exercises its overload mode by running a few servers near overload, not on a normal day | Do not rest 'on a normal day' on that source, or mark as ours |
| 30 | Feb 2017: file storage failed; status page could not be updated | Hidden hard dependency | supported with a wording fix | AWS S3 message: per-service status on the dashboard could not be updated until 11:37; a banner and Twitter were used. S3 is object storage | 'storage service'; 'could not update service status on its dashboard for about the first two hours' |
| 31 | Silent fallback can serve old data for weeks; count, alert, show age, off switch | You degrade and nobody notices | own inference | Alert and off switch: SRE book. 'Weeks' is an unsupported illustration | Say 'for a long time' |
| 32 | June 2025: central store failed 2h28m | Coming back hurts | supported with a wording fix | Cloudflare: the outage lasted 2h28m | 'an outage of 2 hours 28 minutes' |
| 33 | Refill added load; a listed fix was to re-enable services gradually | Coming back hurts | supported with a wording fix | Post: services repopulating caches; planned tooling re-enables namespaces | 're-enable parts of the store gradually' |
| 34 | Slack 2022: cache lost its entries, new sessions limited, loaded users kept working | Coming back hurts | supported with a wording fix | Slack post: hit rate dropped as some nodes were replaced empty; loaded users were also failing until the throttle, then saw more normal service, still not ideal | 'after much of a cache tier emptied, it limited new sessions so that people already loaded could be served again, though not perfectly' |
| 35 | Come back in steps, limited replay, idempotent, drop old | Defence | own inference | Labelled. Dropping work a user was told is pending needs telling them | Add 'and tell anyone waiting' |
| 36 | Access failed closed, identity logins failed | Going deeper | supported | Cloudflare June, Access row | - |
| 37 | Turnstile switches let users through; token reusable | Going deeper | supported | Cloudflare June, Challenges and Turnstile row | - |
| 38 | Two checks decided by cost of a wrong yes; switch deliberate, logged, reverted | Going deeper | own inference | Cloudflare does not give this reasoning; it reads as theirs and is not in 'ours' | Write 'our reading' and list both |
| 39 | 12 June 2025: policy check crashed on bad data, requests failed worldwide | Other direction | supported with a wording fix | Google report: blank fields, null pointer, increased 503s on external API requests globally | 'many API requests failed worldwide' |
| 40 | Stated fix was to isolate the check so it fails open | Other direction | supported with a wording fix | Report: one of several fixes; Service Control is to be modularised so a failed check does not stop API serving | 'One stated fix was to split up the checking service so that a failing part fails open' |
| 41 | We cannot say what each check protected | Other direction | supported with a wording fix | The report's opening says this system makes sure each request is authorized and meets policy and quota checks. It does not say which parts will fail open | Say that: it covers authorization and quota, and the report does not say how authorization is treated |
| 42 | Fail open suits a quota, not access | Other direction | own inference | Labelled; a spend-capping quota is not comfort | 'a soft quota' |
| 43 | Nov 2025: bad file; new proxy errors, old proxy scored zero and stayed up | Up but wrong | supported | Cloudflare 18 November, impact passage | - |
| 44 | Score zero was a default value; decisions rest on made-up fact | Up but wrong | own inference | Post says scores were not generated correctly and came out zero; it does not call it a designed default. Block rules would have false positives | Word as our reading |
| 45 | SRE book: keep previous configuration and alert | Keep what you have | supported | Best Practices appendix, Fail Sanely | - |
| 46 | Do not discard local state because a refresh failed | Keep what you have | supported with a wording fix | AWS REL05-BP01 anti-pattern is doing so without considering consequences | Add 'without thinking through the result' |
| 47 | Amazon prefers reliable main path or caller handling | How much to build | supported | Gabrielson, How Amazon avoids fallback | - |
| 48 | Hystrix: fallback for most reads; errors up for writes and batch | How much to build | supported | Fallback section: most commands, except writes and batch/offline | - |
| 49 | Self-check 1 and 2 answers | Check yourself | own inference | Follow the page's rule | See finding 2 |
| 50 | Self-check 3: test with the cache switched off | Check yourself | not supported | Gabrielson says simulating the cache failure would not have found the 2001 fault: it needed failures across many machines | 'test with the cache off for every server at once, under real load'; keep the request limit as ours |
| 51 | Read list: titles, what each covers, 45 minute talk, not watched, vendor | Read or watch next | supported | All pages opened; transcript header 45:08; speaker bio: Gremlin | - |
| 52 | Ledger rows: access levels, years, authors, not-seen notes | Sources | supported with a wording fix | Match the log. 'refusing in payments' overstates AWS, which says consistency might matter more | 'consistency over availability in payments' |

## Ledger findings

- No claim rests on model memory or a secondary summary. No talk is implied to have been watched.
- Access levels match the research log. This check read the whole Google incident report, including the earlier mini report, so that row may be raised to `full text read` (fact checker, round 1). The Slack and Cloudflare June posts were read in full again.
- The 'ours' list is incomplete (fix 5).

## Link findings

- All 15 external source links returned 200. The two Builders' Library links redirect to `builder.aws.com`, which carries the same articles and authors; the writer may update the addresses.
- Internal links and the SVG path point to files that exist.

## Not checked

- Diagrams and graphs inside sources, and the talk's video and slides.
- The SVG was read as source, not rendered.
