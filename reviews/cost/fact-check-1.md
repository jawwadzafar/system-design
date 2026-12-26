# Fact check: cost (step 59), round 1

**Verdict: FAIL**

Four claims are not supported: a defence drawn from the Hunt incident, the second half of the Amplitude account, the HubSpot retention sentence, and the pointer calling headroom a later decision. AWS zone pricing, the break-even rule and all sums hold. Checked 2026-12-26 against the sources.

Claims: 73. supported: 32; supported with a wording fix: 8; not supported: 4; could not verify: 0; own inference: 29.

## Fixes that matter most

1. Hunt defence: the "direct link to storage" advice does not match the incident. Traffic went through the cache.
2. Amplitude: cut reading from a same-zone copy; the cited page does not say it.
3. HubSpot: the retention cut was a separate, deliberate change. Conversion did not shorten file life.
4. Headroom is the step before this one, not a later one.
5. Complete the "ours" list (below).

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Trace to owners; track cost of one useful thing | Short answer | supported | AWS principles (attribute expenditure); FinOps (unit economics) |  |
| 2 | Order: unused, then repaying items, then commit; ask what a cut protected; a cut costing more work than it saves can wait | Short answer | own inference | Reasoning holds. Order is in the ours list | Add "a cut can wait" to the list |
| 3 | Household comparison; rent, pay for use or reservation; bill does not name the team | In plain words | own inference | Reasoning holds; AWS principles on attribution |  |
| 4 | Tags are labels on rented resources, used to attribute cost | In plain words | supported | AWS allocation tags: definition of a tag |  |
| 5 | 30,000 / 5M = 0.6 c; 40,000 / 8M = 0.5 c; bill up a third, order a sixth cheaper | In plain words | own inference | Arithmetic redone; listed |  |
| 6 | Three levers: demand, equipment held, equipment per unit of work | In plain words | supported | SRE book, Introduction: demand, capacity, software efficiency |  |
| 7 | Flowchart: bill, owner, work, cut and measure | In plain words | own inference | Consistent with the text |  |
| 8 | Tag, name owners, alert; AWS calls one Cost Anomaly Detection | First: see it | supported | AWS anomaly detection page; Junck (ownership) |  |
| 9 | Start with the large costs | First: see it | supported | Junck: prefer high impact, low complexity |  |
| 10 | Unit cost: include shared costs and amortised discounts; unit that drives load; fixed definition | First: see it | own inference | Listed. Peterson supports demand driver |  |
| 11 | Read it on a schedule, soon after spend | First: see it | supported | FinOps: share data as soon as available |  |
| 12 | Engineers should see cost; their design choices set MOST of what can be changed | First: see it | supported with a wording fix | FinOps: engineers own cost from design to operations. "Most" is not there | Say "much of" or "their design choices affect it" |
| 13 | Delete unused; risk: a forgotten user | Table | own inference | Listed (risk column) |  |
| 14 | Shorter retention; risk: investigations, recovery | Table | own inference | Listed |  |
| 15 | Colder class; risk: cheap quick reads | Table | own inference | Listed; S3 page: retrieval fees |  |
| 16 | Fewer or nearer bytes; risk: zone spread | Table | own inference | Listed |  |
| 17 | Spot for interruptible work | Table | supported | Spot user guide: fit |  |
| 18 | Commit for steady use; risk: freedom | Table | supported | Savings Plans terms; Junck (capacity sure to stay) |  |
| 19 | AWS example: dev/test, 40 of 168 hours, about 75% saving | Unused things | supported | Well-Architected design principles (page now marked for deprecation) | Optional: the page says it is historical reference |
| 20 | Retention and storage class definitions; colder costs less to hold, adds minimum time and read fee | Stored data | supported | S3 storage class page: Standard-IA minimum and retrieval fee. "Costs less to hold" is the purpose stated; price not read |  |
| 21 | Spot: spare capacity, cheaper; two-minute notice | Spare machines | supported | Spot user guide |  |
| 22 | Commit an hourly spend for 1 or 3 years for a discount | Commitments | supported | Savings Plans user guide and compute pricing |  |
| 23 | Commit after removing waste, at the level used nearly all the time | Commitments | own inference | Listed. "Nearly all the time" is stricter than the page's own break-even (any level used more than 1 - discount still pays) | Say it is a cautious choice, stricter than break-even |
| 24 | Look for cross-site copies and needless paid routes | Network | own inference | AWS data transfer blog supports the two places to look |  |
| 25 | Estimate saving, build and upkeep; big easy savings first | Weigh the work | supported | Junck: balance impact against complexity |  |
| 26 | A change that repays after the system is replaced is a loss | Weigh the work | own inference | Holds. Not listed | Add to the ours list |
| 27 | Picture: trace, stop unused, two questions per large item, commit | decision.svg, alt | supported with a wording fix | Image numbers FIVE boxes (1-5); alt says four steps. No box shows making the cut | Make alt and numbering agree |
| 28 | Costs of looking and of engineering time | What it costs | own inference | Holds. Not listed | List "What it costs" as ours |
| 29 | Less slack means less cover | What it costs | own inference | Holds | List as ours |
| 30 | "How much spare to hold is a LATER decision in this path" | What it costs | not supported | topic-map.json: capacity-headroom is immediately BEFORE cost (step 58) | Say "an earlier decision" and link capacity-headroom.md |
| 31 | Less history, less flexibility (pay to term end) | What it costs | own inference | Holds. AWS allows returns only in a narrow window (7 days, same month, small commitments) | List as ours |
| 32 | More moving parts; slower work; measure what users feel | What it costs | own inference | Holds. Not listed | List as ours |
| 33 | AWS pages read December 2026; prices vary | Rough numbers | supported | Read 2026-12-26 |  |
| 34 | Zone is a separate site in a region | Rough numbers | supported | Common AWS usage; EC2 pricing uses Availability Zones |  |
| 35 | 0.01 USD/GB each direction across zones for EC2 and several services | Rough numbers | supported | EC2 on-demand pricing, data transfer within a Region: names EC2, RDS, Redshift, DAX, ElastiCache, network interfaces |  |
| 36 | 100,000 GB x 0.02 = 2,000 USD a month, both sides charged | Rough numbers | own inference | Correct for traffic between two listed resources |  |
| 37 | RDS does not charge for replication to its standby in another zone | Rough numbers | supported | AWS data transfer blog, multi-AZ paragraph |  |
| 38 | Up to 66% flexible plan, up to 72% narrower | Rough numbers | supported | Compute pricing page; user guide |  |
| 39 | Commitment beats on-demand only above (1 - discount) use; 30% gives 70% | Rough numbers | own inference | Algebra checked; listed |  |
| 40 | 6 x 4,000 = 24,000; 1,500 net; 16 months | Rough numbers | own inference | Checked; listed |  |
| 41 | 36,000 and 72,000 GB; second year about 2.8x (month ends); 90 days gives 9,000 | Rough numbers | own inference | Checked: 666,000 / 234,000 = 2.85; listed |  |
| 42 | Chart values, label, alt | storage-growth.svg | own inference | Points recomputed; 90-day flat from month 3 |  |
| 43 | Hunt: free leaked-password service, 2022 post; file over 15 GB not cached; downloads came from storage; egress AU$0.1205/GB | Cost jumps | supported | Hunt post |  |
| 44 | Over AU$11,000 extra in about a month; found on the invoice | Cost jumps | supported | Hunt post |  |
| 45 | Spot it: daily spend view; defence: alerts on spend and egress | Cost jumps | own inference | Hunt set egress and budget alerts. "Spot it" not listed | List Spot it / Defence lines as ours unless sourced |
| 46 | Defence: "no public direct link to the storage behind a cache" | Cost jumps | not supported | Hunt: the requests came THROUGH Cloudflare, which did not cache an over-limit file. The links he removed were the site's download links (kept torrents), not links bypassing the cache to storage. Such a rule would not have prevented this | Replace: check file sizes against the cache's limit; he also changed cache rules and removed the download links |
| 47 | Standard-IA: billed at least 128 KB and 30 days; retrieval fee | Cheaper class | supported | S3 storage class page, IA section |  |
| 48 | 10 KB billed as 12.8 times; deleted after a day pays 30 | Cheaper class | own inference | 128 / 10 = 12.8; 30-day rule on the S3 page. Not listed | Add to the ours list |
| 49 | Intelligent-Tiering leaves objects under 128 KB where they are | Cheaper class | supported | S3 page: not monitored, stay in Frequent Access |  |
| 50 | Heading and advice: the cheaper class can cost more; check size, age, reads; pack small files | Cheaper class | own inference | Holds. Not listed | Add to the ours list |
| 51 | One zone ends the charge but not failure; Spot can be reclaimed together; old backup may be the only clean one | Removes cover | own inference | Listed (examples). Spot guide: interruption always possible |  |
| 52 | A clean-up is done once and waste habits remain; named owner and chart | Saving comes back | own inference | Holds. Not listed | Add to the ours list |
| 53 | A Pinterest engineer described monthly regression checks such as data transfer | Saving comes back | supported with a wording fix | Junck talk, Q&A. Bio: Technical Program Manager, not engineer | "A Pinterest programme manager" |
| 54 | Committed to the wrong thing; check coverage | Wrong thing | own inference | Holds (Spot guide: Savings Plans do not cover Spot). Only "smaller pieces" is listed | List the whole item |
| 55 | HubSpot 2023: log storage; JSON rewritten as ORC; job keeping up with about 30% | Going deeper | supported | HubSpot parts 1 and 2 |  |
| 56 | 34.7 PB to 1.47 PB, about 24x, just over 8 days | Going deeper | supported | Part 2, Execution. 34.7 / 1.47 = 23.6; 8 d 8 h 22 min |  |
| 57 | "on 140 machines" | Going deeper | supported with a wording fix | Part 2: 140 instances of the streaming worker, not said to be machines | "with 140 copies of the converter" |
| 58 | "kept raw files longer than converted ones, so conversion shortened their life" | Going deeper | not supported | Part 2: raw 730 days, ORC 460. The team cut raw retention to 460 FIRST, as a separate change with its own reported saving, then backfilled over the remaining 460 days. Conversion is not said to shorten any life; the retention cut did | Say: they also cut raw retention from 730 to 460 days, matching converted files, and counted that saving separately |
| 59 | Dropbox: over 90% of retrievals are for data uploaded in the last year | Going deeper | supported | Dropbox post (May 2019) |  |
| 60 | "For older data" no full set per region; pieces plus parity across regions; less disk, more wide-area traffic per read | Going deeper | supported with a wording fix | Design is for COLD (infrequently accessed) data; no one-year cut-off is given | "For rarely read data" |
| 61 | Amplitude sells product analytics; zone traffic became largest AWS expense | Going deeper | supported | amplitude.com post |  |
| 62 | "It sent fewer bytes" | Going deeper | supported with a wording fix | Page names data size and volume as its two targets and reports the cost fell; method not described | "It set out to cut the size and volume of what it sent" |
| 63 | "and had programs read from a copy in their own zone" | Going deeper | not supported | Not on the cited page (HTML and its .md copy), which is a two-minute summary linking to a full article on amplitude.engineering. That host did not complete a connection; the article was not read | Cut the clause |
| 64 | AWS charges per GB processed by NAT gateway, a route out for private machines | Going deeper | supported | AWS data transfer blog |  |
| 65 | "A free-standing route" to S3 (gateway endpoint) avoids in-region transfer charges | Going deeper | supported with a wording fix | Blog: gateway endpoints reach S3 and DynamoDB with no in-Region data transfer charge. "Free-standing" means nothing here | "A gateway endpoint, a private route to S3, ..." |
| 66 | Borg 2015: mixing kinds of work needs fewer machines | Going deeper | supported | Borg paper section 5.2 (splitting prod and non-prod needs 20-30% more in the median cell) |  |
| 67 | Unit cost spreads fixed cost; halving traffic will not halve bill; ask marginal cost | Going deeper | own inference | Listed. "Without anyone doing anything" assumes fixed costs and prices hold |  |
| 68 | Two a16z investors ESTIMATED own equipment costs a third to half as much at large scale | Going deeper | supported with a wording fix | Wang and Casado 2021: the ratio is what several experts they spoke to converged on; the authors report it | "report that experts they spoke to put it at ..." |
| 69 | It rests on interviews and filings, not measurement; we found no neutral one; compare with own figures | Going deeper | supported | Same article; notes record no neutral source |  |
| 70 | Check yourself 1 | Self-check | supported | Restates page |  |
| 71 | Check yourself 2: 40% needs over 60%; busy half the time, so no | Self-check | own inference | 1 - 0.4 = 0.6. Holds if every machine is busy half the time; the second sentence allows a smaller commitment |  |
| 72 | Check yourself 3: minimum size, duration, read fees | Self-check | supported | S3 page |  |
| 73 | Read next: descriptions, two parts, reading times labelled estimates | Read or watch next | supported | Pages open and match |  |

## The "ours" list

Not sourced and not listed (rows above): a cut can wait; repaying too late; the whole "What it costs" section; the "Spot it" and "Defence" lines; the small-object arithmetic and "cheaper class costs more"; "the saving comes back"; most of "committed to the wrong thing".

## Ledger

- Amplitude: "partial read: problem and results" overstates what is there to read. The cited page is a short summary (read in full by this check); the full article was not read. Say so. The research note "keeping consumers zone-aware" is not on that page; correct it too.
- HubSpot parts 1 and 2, Hunt and Dropbox: this fact check read the full page text (no figures). The level may be raised, naming the fact checker.
- Years missing: a16z (2021), Dropbox (2019), Amplitude (2018).
- No row implies a video was watched. Nothing rests on model memory or a secondary summary alone.
- The open item in the notes (HubSpot seven figures, yearly or total) does not touch the page: it quotes no money figure.

## Links

- All external links in the ledger and reading list returned 200. Internal page links resolve.
- Both product.hubspot.com links redirect to hubspot.engineering (robots file allows all). Point the links there.

## Not checked

- The full Amplitude article (connection to its host failed).
- Figures, charts and images in any source; current storage prices (the page quotes none).
