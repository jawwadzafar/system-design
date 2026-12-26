**Verdict: PASS** (with wording fixes; no claim is unsupported)

# Fact check, round 1: redundancy (2026-12-26)

S = supported, W = supported with a wording fix, I = own inference.

## Fixes that matter most

- **A (claim 27).** The 99.78% and 99.91% figures are not like for like. Google's single-zone product omits the database (single-zone Cloud SQL has no SLA); the two-zone product includes it at 99.95%. Fix: "one zone comes to 99.78% without even counting the database, which has no agreement there; two zones, database included, to 99.91%. It is one example stack."
- **B (claim 37).** A burst is a chain of failures, each within two minutes of the one before, so a large group can last longer than two minutes. Fix: "in groups of two or more, each failing within two minutes of the last".
- **C (claim 40).** The paper's rack result is about a factor of 3, "typically", for small and medium bursts and large encodings. It is not stated for three copies or for large bursts. Fix: "Rack-aware placement typically helped about threefold against smaller bursts, for the larger encodings."
- **D (claim 13).** "A second region costs much more, above all for data" is not in Google's guide as worded (it says distributed designs cost more, move more traffic and store more data) and is not in the own-reasoning list. Cut "much" and "above all for data", or list it as our reasoning.
- **E (claim 14).** The SRE book passage is a worked example "at N + 2", not a stated rule for all planning. Fix: "Google's book works its capacity example at N + 2."

## Smaller wording fixes

- **F (claim 12).** The targets are for Google's infrastructure, not your application: "for its infrastructure".
- **G (claim 42).** Nath and others say "many schemes": "extra copies or fragments often bought less and less".
- **H (claim 44).** Amazon states "with some simplifying assumptions", and compares regional with zonal services. Add "under simplifying assumptions".

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Default: several zones, spare running, copy in second zone, three for majority | Short answer | I | Listed as own reasoning; rests on 16-20 | |
| 2 | Single point of failure; redundancy removes it | Plain words | S | Google design guide, "Avoid single points of failure" | |
| 3 | Failure domain; VM small, zone and region large | Plain words | S | Google building blocks | |
| 4 | Zone has own power, cooling, network; region holds zones | Plain words | S | Microsoft zones overview | |
| 5 | zones.svg, alt and desc; rack and software sharing | Plain words | I | Holds | |
| 6 | 99.9% is 43.2 min, 99.99% 4.3 min in 30 days | How long | S | Redone; same figures in Google building blocks | |
| 7 | Request walk and list of parts | How long | I | Listed | |
| 8 | Survives / does not survive table | Which failure | S | Google design guide; Microsoft: zones do not cover region loss | |
| 9 | Google guide reviewed 2026 | Which failure | S | "Last reviewed 2026-09-23" | |
| 10 | 99.9 / 99.99 / 99.999% targets | Which failure | S | Guide intro and building blocks table | |
| 11 | Targets, not promises | Which failure | S | Building blocks note: SLAs may differ | |
| 12 | They apply to "one zone, several zones, several regions" | Which failure | W | "Infrastructure is designed to support" | F |
| 13 | Second region costs much more, above all data | Which failure | W | Design guide, cost passage | D |
| 14 | SRE book plans capacity as N + 2 | How many | W | Cascading Failures, capacity planning example | E |
| 15 | N+1, N+2; z/(z-1); zone table 24, 18, 16 | How many | S | AWS redundancy whitepaper (unit of failure); arithmetic redone | |
| 16 | Stateless definition and "divide N by zones minus one, round up" | How many | I | Holds | |
| 17 | Starting servers depends on control plane just when impaired | Spare running | S | Furr, static stability | |
| 18 | Furr calls it static stability; data plane carries on | Spare running | S | Furr; AWS fault isolation "static stability" | |
| 19 | Standby in another zone; loss of writes depends on replication | Data | S | Furr, active-standby | |
| 20 | Standby stall and two-writer warnings | Data | I | Holds; matches the replication page | |
| 21 | 2f + 1 survive f | Data | S | Managing Critical State | |
| 22 | Placement table and both-zones argument | Data | I | Listed; arithmetic holds | |
| 23 | Planned restart plus a failure stops three; book advises five | Data | S | Same chapter | |
| 24 | decision.svg, alt, desc | Picture | I | Matches text | |
| 25 | 50% more servers, about two thirds of load-tested level | Costs | S | Furr: 50 percent, 66 percent | |
| 26 | Slower writes, lag, more machinery; transfer prices not researched | Costs | S / I | AWS redundancy (complexity); write wait listed as own | |
| 27 | One zone 99.78%, two zones 99.91%, 95 and 39 min, own code excluded | Rough numbers | W | Design guide, both aggregate tables | A |
| 28 | Slack practised drains, a little more each week | Costs | S | Bethea talk transcript: weekly Friday drains, 10% then 20% | |
| 29 | One more step may cost 100x; users may not notice | Costs | S | Embracing Risk | |
| 30 | 0.9999 cubed about 99.97% | Rough numbers | S | Well-Architected; redone | |
| 31 | Two at 99.9% give 99.9999% if independent | Rough numbers | S | Well-Architected | |
| 32 | 99.95% shared part, about 21.6 min | Rough numbers | I | Redone | |
| 33 | Shared cause 4.4 min against under 3 s; chart, desc, bar widths | Rough numbers | I | Redone: 4.36 min, 2.6 s; widths to scale | |
| 34 | One 5 minute failover exceeds 4.3 min | Rough numbers | I | Redone | |
| 35 | Brooker: second copy helps only against threats not hitting both | How it fails | S | Transcript, second-house passage | |
| 36 | S3 2017 mistyped command; Cloudflare Nov 2025 file to all machines | How it fails | S | AWS 41926: input entered incorrectly; Cloudflare: "propagated to all the machines" | |
| 37 | 37% of node failures in groups within two minutes | Going deeper | W | Ford 4.1: each within 120 s of the next | B |
| 38 | Large groups track racks | Going deeper | S | Ford introduction: rack or multi-rack events | |
| 39 | Three copies: about 200 times shorter with bursts | Going deeper | S | Ford Table 3, R=3: 6.82E6 with correlation, 1.35E9 without (ratio 198). Column order confirmed on the rendered page; "same total failure rate" in 8.3 | |
| 40 | Spreading over racks helped | Going deeper | W | Ford 5.2 and Figure 10 | C |
| 41 | Nath 2006 replayed real failure traces; winner on paper could lose | Going deeper | S | Introduction and section 8 | |
| 42 | Extra copies bought less and less | Going deeper | W | "for many schemes" | G |
| 43 | Huang 2017: more switches, higher chance of a gray one | Going deeper | S | Section 2.1, high fan-out. "Touches many switches" keeps the condition | |
| 44 | (2/3)^N, about 30% for three; zone-local holds 2/3 | Going deeper | W | Furr, Availability Zone independence; 8/27 | H |
| 45 | Shuffle sharding: 8 servers, 2 each, 28 pairs, 1 in 28 against 1 in 4; retries | Going deeper | S | MacCarthaigh. Surname confirmed by search result listing his AWS author page; the article page shows "Colm" | |
| 46 | Works alongside rate limiting, previous step | Going deeper | S | topic-map.json order | |
| 47 | Cloudflare Nov 2023: one of three lost power; dependencies only there; whole loss untested | How it fails | S | Post mortem: Kafka and ClickHouse only in PDX-04; never tested taking it fully offline | |
| 48 | Slack 30 June 2021 link fault, disagreement, errors; gray failure; manual stepwise drain independent of zone, built | How it fails | S | Slack post, incident excerpt and design goals | |
| 49 | AWS April 2011: re-copying storm, space exhausted, long timeouts, regional control plane | How it fails | S | AWS 65648 | |
| 50 | GitHub Oct 2018: 43 s, primaries moved coast, divergent writes, latency, over 24 h | How it fails | S | Post-incident analysis (24 h 11 min) | |
| 51 | Defences | How it fails | I | Ledger labels them | |
| 52 | Gray failure: checks see health, users see failure | How it fails | S | Huang, differential observability | |
| 53 | Check-yourself answers (15 servers; 2, 2, 1) | Check yourself | I | Arithmetic holds | |
| 54 | Reading list details: 6 pages, talk about 20 min, transcript read | Read next | S | PDF has 6 pages; InfoQ shows 19:56 | |
| 55 | Ledger titles, years, levels | Sources | S | Furr and shuffle pages dated 2019; see below | |

Counts: S 35, W 8, I 12, not supported 0, could not verify 0. (Row 26 is counted as S.)

## Ledger

Levels match the research logs. Nothing rests on memory or a secondary summary. The talks are not presented as watched. I read the same passages the ledger names, plus Ford Table 3 as a rendered page image (the other figures on that page were not used), so "Figures were not seen" still describes the research. No level needs raising.

## Links

All 22 source and reading links fetched with HTTP 200. The Ford link redirects to static.googleusercontent.com and the GitHub one to blog.github.com; both serve the cited text. Internal links were not tested by build.

## Honesty rules

No long copied text, no copied figures. Examples are labelled illustrative or listed as own reasoning. Incidents are first-party.

## Not checked

No video watched. Reading times other than the talk's length are estimates.
