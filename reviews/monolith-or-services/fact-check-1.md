# Fact check, round 1: monolith-or-services

**Verdict: PASS** (nine small fixes, listed below; none blocks)

Checked 2026-12-26 against freshly downloaded copies of all fifteen linked sources.

Counts (52 claims): supported 32; supported with a wording fix 8; not supported 0;
could not verify 0; own inference 12.

## Claims

S = supported, W = wording fix, O = own inference.

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | One until you can name what it breaks; three conditions; split only that part; repair or merge lockstep services | Short answer, summary | O | Listed under own reasoning; consistent with body and diagram | |
| 2 | More copies share requests; a service owns its tables | Before you read | S | Fowler Trade-offs, data passage; linked pages are published | |
| 3 | Monolith describes deployment, not tidiness; can run many copies | In plain words | S | Trade-Offs footnote 1; Lewis and Fowler, monolith description | |
| 4 | Modular monolith: one release, enforced walls | In plain words | S | Shopify 2019, definition | |
| 5 | Microservices; independent deployment is the key property | In plain words | S | Lewis and Fowler; Trade-Offs; Newman QCon | |
| 6 | Three-shapes image, alt, caption, SVG text | In plain words | S | Matches text and sources | |
| 7 | Code and deployment are separate choices (Google, 2023) | In plain words | S | HotOS abstract: logical versus physical boundaries | |
| 8 | Table of shapes: when to choose, what you give up | Table | O | Listed | |
| 9 | Fowler 2015: most systems one application with good modules | When to choose | S | Microservice Premium | |
| 10 | Newman 2025: less autonomy, maybe enough, less cost | When to choose | S | Podcast, "is the cost worth it" answer | |
| 11 | What counts and does not count as a problem | Question 1 | O | Security role (Istio) and language (Trade-Offs) have support; "now or from a fact you have" is listed; the rest of the sorting is not | See fix 8 |
| 12 | Load: bigger machine or more copies; Newman asks | Question 2 | S | Podcast, load answer | |
| 13 | Enforce boundaries; speed up tests and pipeline | Question 2 | O | Reasonable; the pipeline fix is not listed | Fix 8 |
| 14 | Same build as two groups of processes | Question 2, self-check 1 | O | Listed | |
| 15 | Own data; one-transaction rule keeps parts together; callers cope; versions compatible | Question 3, self-check 2 | O | Data, failure and version points supported (Lewis and Fowler; Google C2). The transaction rule is own | Fix 8 |
| 16 | Fowler 2014 minimum: server in hours, pipeline a couple of hours "at most" | Question 3 | W | Prerequisites: the pipeline figure is what it "usually" involves | Fix 7 |
| 17 | Three-questions diagram, alt, SVG | Question 3 | O | Matches text | |
| 18 | Ask question 1 of existing services; merge candidates | If you already have services | O | Listed | |
| 19 | Network calls slower and fallible; transactions; on call; debugging | What it costs | S | Trade-Offs, distribution, consistency, operations | |
| 20 | Every running version of a service must work with every version of the others | Versions | W | HotOS C2 speaks of interactions between deployed versions. Only versions running together and calling each other must agree | Fix 5 |
| 21 | Hard to reverse | What it costs | S | Monolith First: refactoring between services much harder | |
| 22 | Staying as one: one schedule, one library set, shared crash, walls need tooling | What it costs | S | Trade-Offs, versioning; Shopify 2020 | |
| 23 | Demo shop, eleven parts, 10,000 requests a second, authors' prototype | Rough numbers | S | HotOS section 6.1, Table 2; ref [41] Online Boutique | |
| 24 | 28 cores / 2.66 ms; 9 cores / 0.38 ms | Table | S | Table 2 "our prototype" with no co-location, then all co-located in one process. The row labels are fair | |
| 25 | 28 / 9 = 3.1, about a third; 2.66 / 0.38 = 7 | Rough numbers | S | Recomputed: 3.11 and 7.0. Correctly compares the prototype with itself, not with the 78-core baseline | |
| 26 | 0.999^5 = 99.5% | Rough numbers | S | 0.99501; inputs labelled illustrative; listed | |
| 27 | Segment forwards data; one service per destination; three a month; passed 140; 36 a year | Rough numbers | S | Noonan; 3 x 12 = 36, listed | |
| 28 | Fowler: 60 people and 20 services to 4 people and 200 | Rough numbers | S | Microservice Premium, service-size paragraph | |
| 29 | No trustworthy threshold found | Rough numbers | O | Worded as "we found" | |
| 30 | Distributed monolith; Newman's term; full-time release coordinator as a sign | Ship together | W | QCon: the *entire* system must be released together. The page's example is three services | Fix 4 |
| 31 | Count releases needing more than one service; make versions compatible or merge | Ship together, self-check 3 | O | Newman also says merging is sometimes right; "Spot it" not listed | Fix 8 |
| 32 | Segment's split stopped one slow destination delaying others | Upkeep | S | Head-of-line blocking passage | |
| 33 | Library versions drifted; three full-time engineers keeping it alive | Upkeep | S | Noonan | |
| 34 | Merged back; a bug could crash all; cache less effective | Upkeep | S | Noonan, trade-offs | |
| 35 | Prime Video 2023: stream defect tool from managed components; hard limit at about 5% | Boundary traffic | S | Kolny, archived copy, "Distributed systems overhead" | |
| 36 | Paid per coordination step and for frames through storage | Boundary traffic | S | Step Functions state transitions; S3 calls | |
| 37 | One process, frames in memory, cost down over 90%, one tool only | Boundary traffic | S | Kolny; the post is about the monitoring tool. It also cloned the process when one instance filled, which the page need not mention | |
| 38 | Istio's "controller" split along team lines; usually one operator; released together; merged 2020 for install and debugging | Builders, not operators | W | Box: it was the *control plane* (several components), not one controller | Fix 9 |
| 39 | Defences under How it fails | How it fails | O | Listed; Istio post supports the separate release, scale, owner test | |
| 40 | Shopify 2019: unrelated test failures, too much context, chose walls | Single application tangles | S | Westeinde | |
| 41 | 2020: "mostly a people problem"; public interfaces alone did little | Single application tangles | W | Muller: making an architecture change on a live system is "in large part" a people problem; interfaces added only indirection "in large parts of the codebase" | Fix 3 |
| 42 | Fowler 2015: successful stories began as monoliths; from scratch mostly serious trouble; anecdote | Going deeper | W | Monolith First says "almost all" successful stories; closing says anecdotes are few | Fix 2 |
| 43 | Tilkov: known-large system should not start as monolith; parts "cannot later be pulled apart" | Going deeper | W | Tilkov: in most cases awfully hard if not impossible, and he says it is not always impossible | Fix 1 |
| 44 | Tilkov: know the domain well; Fowler has heard few clean-split stories | Going deeper | S | Both articles | |
| 45 | Middle line; walls with owned data are the insurance | Going deeper | O | Listed. Tilkov reports such discipline works only very rarely, so he would not accept the insurance | Fix 6 |
| 46 | Lewis and Fowler: in-process interface usually not a good network one; fewer, larger calls | Interfaces | S | Closing paragraphs ("usually not a good service interface"); remote-call passage | |
| 47 | Modules make a later split easier, not free | Interfaces | S | Monolith First, same point with its caveat | |
| 48 | Conway 1968; Fowler on larger spread-out teams; Istio contrast | Organisation | S | Conway conclusion; Trade-Offs; Box | |
| 49 | Newman: poor for early start-ups, unclear domains, customer-installed software | Where services fit badly | S | Podcast, "when not to" answer | |
| 50 | Reading list: authors, titles, descriptions, times | Read or watch next | S | All resolve; times labelled estimates | |
| 51 | Ledger rows, including "original address now redirects elsewhere" | Sources | S | Confirmed: redirects to a general aboutamazon.com page | |
| 52 | "Our own reasoning" list | Sources | W | What it lists is rightly labelled and no listed item is wrongly claimed from a source; it is incomplete | Fix 8 |

## Fixes, most important first

1. Tilkov (Going deeper): replace "cannot later be pulled apart" with "usually
   cannot, without great difficulty, be pulled apart later".
2. Fowler (Going deeper): "almost all the successful microservice stories".
3. Shopify 2020: say changing the architecture was "in large part" a people
   problem, and that in much of the codebase the interfaces only added a layer.
4. Distributed monolith: Newman's definition is that the whole system must be
   deployed together. Say so, and mark the three-service case as the same
   problem in smaller form.
5. Versions bullet: "Versions that run at the same time must work with each
   other."
6. Middle line: add that Tilkov has rarely seen the discipline hold, so the
   walls are insurance only if enforced, and may not be enough.
7. Fowler 2014: "usually a couple of hours at most".
8. Own-reasoning list: add the counts / does-not-count sorting for question 1,
   the fixes in question 2 other than Newman's, the one-transaction rule, the
   "Spot it" check and the self-check answers.
9. Istio: "control plane", not "controller".

## Ledger

Access levels match the research logs. All are partial or full reads; no talk
or video is implied to have been watched. Nothing rests on model memory or a
secondary summary. No source was read more fully than logged in a way that needs
the level raised.

The Prime Video archive: the original address answered 200 and redirected to a
general company page, so no refusal was bypassed. The archived copy is dated
22 March 2023 and contains every figure used.

## Links

All fifteen external links returned 200. The Segment address redirects to the
same post on twilio.com. Internal links point to published pages. The archive
link is plain http; https would be better.

## Honesty rules

No copied passages, no copied figures, numbers carry their conditions, both
incidents are first-party.

## Not checked

Video or audio (none cited as watched). Images inside the sources. Rendering of
the SVGs (text content only was checked).
