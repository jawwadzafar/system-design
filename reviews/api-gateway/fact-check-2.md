# Fact check, round 2: api-gateway

**Verdict: PASS**

No claim in scope is `not supported`. The Canva account still cannot be
verified, and the page now says so. Five wording fixes are listed; none blocks
publication. Fix W1 first.

Scope: round 1's unsupported, unverified and wording-fix claims, and text added
or changed since (including the answers to staff review 1). Claims that passed
round 1 and did not change were not re-numbered. Checked 2026-12-26 against
pages fetched again today.

## Count by verdict

| Verdict | Count |
|---|---|
| supported | 24 |
| supported with a wording fix | 5 |
| not supported | 0 |
| could not verify (Canva, labelled on the page) | 1 |
| own inference (labelled or listed) | 7 |
| **Total** | **37** |

## Claims

| # | Claim (short) | Verdict | Source and passage | Fix |
|---|---|---|---|---|
| 1 | Summary: rules several services would each build, or publishing with keys and quotas | own inference | Matches the short answer and the listed rule | none |
| 2 | Library exception (short answer, text under question 2, "no" box, alt text) | own inference (listed) | Consistent in all four places | none |
| 3 | Comparison table, library row: a fix waits for every service to deploy, a drawback Azure names | supported | Offloading, "Context and problem" | none |
| 4 | A mesh usually puts a proxy beside each service | supported | Sidecar pattern: a sidecar per instance in the mesh data plane; sidecar-less data planes also exist | none |
| 5 | Mesh entry point typically weaker at attack filtering, API products, rewriting | supported | Azure gateway page, mesh ingress gateway | none |
| 6 | Limits across gateway instances need a shared store or a divided limit | own inference (listed) | Holds | none |
| 7 | Built-in entry point whenever it meets security and control needs | supported | Azure gateway page, "Prefer built-in offerings" | none |
| 8 | Managed gateway for publishing with rate limits and sign-in checks | supported | Same page, API Management | none |
| 9 | "Such a product may still need a load balancer... as Azure says of its own" | supported with a wording fix | The page says API Management "doesn't perform any load balancing". Azure's current backends page (learn.microsoft.com/en-us/azure/api-management/backends) describes load-balanced backend pools. The two disagree | W1 |
| 10 | Delete any client-sent identity header on every route | own inference (listed) | Holds | none |
| 11 | Azure says not to trust an unverified forwarded header; restrict who reaches the service | supported | Offloading, bypass prevention and identity propagation | none |
| 12 | AWS: REST API limits are best-effort targets, not guaranteed ceilings | supported | REST throttling page | none |
| 13 | A slow write may finish after the client got an error | own inference (listed) | Holds | none |
| 14 | "A load balancer alone adds nothing new to run" | own inference | Holds where one is already in place, as the short answer assumes | none |
| 15 | HTTP API: 30 seconds, cannot be raised; 10 MB | supported | HTTP API quotas | none |
| 16 | About $1.00 per million requests of up to 512 KB, first 300 million | supported | Pricing examples 1 and 2; "metered in 512 KB increments" | none |
| 17 | 99.95% uptime target per region, backed by credit | supported | SLA, service commitment | none |
| 18 | Price excludes data transfer; region not confirmed; held-connection and streaming advice | supported | Pricing page charges data out separately. The advice states no product fact | none |
| 19 | The promise covers only its own errors, repaid in service credit | supported | SLA: "Error" is an internal service error; credit is the sole remedy | none |
| 20 | Kong: one route, no plugins, HTTPS, 142,800 and 4.26 ms | supported | 3.17 table: 142846.9, 4.26; 1 route, 0 consumers | none |
| 21 | With rate limiting and key checks: 104,500 and 8.05; one dedicated AWS machine | supported | 1 route, 1 consumer: 104483.8, 8.05; single dedicated c5.4xlarge | none |
| 22 | Canva account, 12 November 2024 (all figures and the sequence) | could not verify | Refused (403) in round 1; not requested again. Labelled before the account, in the read-next entry and in the ledger | W2 |
| 23 | Thoughtworks entries of 2015 to 2018; generic concerns fine, domain logic not | supported | Entries from November 2015 to May 2018 | none |
| 24 | ESB products often came with routing, transformation, business-rule facilities | supported | Lewis and Fowler, ESB passage | none |
| 25 | Where aggregation belongs: Azure prefers considering a service behind, resource needs differ | supported | Gateway Aggregation, issues and considerations | none |
| 26 | SoundCloud wrote in 2021 that it ran dozens of backends for frontends | supported | Post of 29 July 2021 | none |
| 27 | Ledger: Azure gateway row includes a balancer beside a managed gateway | supported with a wording fix | True of that page; see 9 | W1 |
| 28 | Ledger: Offloading row (bypass, forwarded headers, updates to every service, bottleneck) | supported | All four present | none |
| 29 | Ledger: Sidecar row, partial read, by the fact check | supported | Matches round 1 | none |
| 30 | Ledger: raised access levels (Richardson, four Azure pages, SoundCloud) | supported | Round 1 read them at those levels | none |
| 31 | Ledger: Google row includes the forward plan; fail open rests on it | supported | "isolated and fails open"; "if need be fail open" | none |
| 32 | Ledger: Canva row, researcher's partial read, fact check refused | supported | Matches round 1 and the label | none |
| 33 | Ledger: own-reasoning list, revised | own inference | The two points found in Azure are gone; platform edge, cut-off and database points are now listed | none |
| 34 | Read next: Canva, "Our fact check could not open it" | supported | True | none |
| 35 | Diagram 2: three outcomes and "Whichever you chose" | supported with a wording fix | Matches the body, except "services need a copy" drops "own" | W3 |
| 36 | Diagram 2 SVG `desc` | supported with a wording fix | It never says "add a gateway". "Keep the load balancer unless... Otherwise keep the rule in one place" misstates the three outcomes. The Markdown alt text is correct | W4 |
| 37 | Canva section, "Defence" line | supported with a wording fix | Instances and load testing are in the Azure pages; load shedding and the rehearsed block rest on Canva alone, in a paragraph outside the label | W5 |

## Wording fixes

- **W1.** Drop "as Azure says of its own", or write "as one Azure page says of
  its own, though its current docs also describe load-balanced backend pools".
  If the latter, add the backends page to the ledger. Narrow row 27 to match.
- **W2.** "our fact check could not open the page" can be read as this page.
  Write "could not open Canva's report".
- **W3.** In `do-you-need-one.svg`, "services need their own copy".
- **W4.** `desc`: "Keep the load balancer if there is no rule for each outside
  caller. If only one copy of the rule is needed and you do not publish with
  keys and quotas, keep it in one place. Otherwise add a gateway. In every
  case each service decides what a caller may do."
- **W5.** Say the defences draw on Canva's report and the Azure guidance.

## Ledger findings

Honest. Both round 1 under-credits are corrected. No talk or video is implied
to have been watched, and nothing new rests on model memory or a secondary
summary.

## Link findings

The 16 external source links other than Canva returned 200 today. Canva was
not requested again, because round 1 was refused. I treat the refusal as not
showing a dead link: the research log records that it opened for the
researcher, and the page labels the gap. The unnamed "push or poll step"
reference noted in round 1 is gone.

## What I could not check

- Everything resting on Canva.
- The AWS rate table itself (not in the served HTML); the price rests on the
  two worked examples, region unconfirmed.
- Whether API Management backend pools are available in every tier.
- Rendering of the SVGs (read as source).
