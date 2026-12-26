# Fact check: cost (step 59), round 2

**Verdict: PASS**

The four unsupported claims from round 1 are fixed, and no claim in scope is `not supported`. One changed sentence lost its comparison (a16z) and should be fixed. Checked 2026-12-26 against the sources, opened again.

Scope: round 1's unsupported claims and wording fixes, and claims added or changed since. Other round 1 verdicts were not rechecked.

Claims: 33. supported: 18; supported with a wording fix: 1; not supported: 0; could not verify: 0; own inference: 14.

## Fixes that matter most

1. Leaving the cloud: "at a third to a half as much" does not say as much as what. The source says one third to one half **of the cost of running equivalent workloads in the cloud**.
2. Same paragraph: the ratio comes from conversations with experts. Company filings feed the article's wider totals, not this ratio.
3. Point both HubSpot links at `hubspot.engineering` (asked in round 1, not done).

## Claims

| # | Claim | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Protection question covers failure, recovery and records duty; the risk owner decides | Short answer, self-check 1 | own inference | Holds; listed |  |
| 2 | A cut that takes more work than it saves can wait | Short answer | own inference | Holds; now listed |  |
| 3 | Engineers' design choices affect much of what can be changed | First: see it | supported | FinOps: engineers own costs "from architecture design to ongoing operations" |  |
| 4 | Keep data for less time only if never read and nothing obliges keeping it | Table | own inference | Holds |  |
| 5 | Idle spare or backup may be needed; stop or detach, wait, then delete | Unused things | own inference | Holds; listed |  |
| 6 | Commit below the peak, as a cautious start | Commitments | own inference | Now agrees with the break-even rule; listed |  |
| 7 | An existing commitment: a cut saves only on usage above it; below, you pay it until the term ends | Commitments | own inference | Direction correct. Compute pricing: plan price applies to usage up to the commitment, on-demand beyond it. Listed |  |
| 8 | Picture and alt: five steps; records duty; risk owner decides; cut only if agreed | decision.svg | own inference | SVG source matches alt and desc: five numbered boxes. The three reasons are in the alt, not drawn |  |
| 9 | Headroom is an earlier decision, with link | What it costs | supported | topic-map.json: capacity-headroom comes just before cost; file exists |  |
| 10 | The list of what cutting costs | What it costs | own inference | Holds; now listed |  |
| 11 | Break-even: pay on demand for more than (1 − discount) of the term | Rough numbers, self-check 2 | own inference | 30% gives 70%; 40% gives 60%; needed half the hours is below it |  |
| 12 | Hunt: check files against the cache limit; alerts on spend and egress | Cost jumps | supported | Hunt: 15 GB cache limit; egress alert and budget alert. The size check as advice is ours, listed |  |
| 13 | Hunt changed cache rules and removed the download links | Cost jumps | supported | "I tweaked the Cloudflare rules"; "I removed the direct download links from the HIBP website" |  |
| 14 | Small-file sum and advice on the cheaper class | Cheaper class | own inference | S3 page: 128 KB and 30-day minimums; 128/10 = 12.8. Listed |  |
| 15 | Keep ordinary machines for work that cannot wait | Removes cover | own inference | Holds; listed |  |
| 16 | A Pinterest programme manager described monthly checks for regressions such as data transfer | Saving comes back | supported | Junck talk: "check in on about a monthly basis"; bio: Technical Program Manager |  |
| 17 | Named owner reads unit cost and largest items; unit cost can fall while waste rises | Saving comes back | own inference | Holds; listed |  |
| 18 | Job kept up with only about 30% of files | Going deeper | supported | HubSpot part 1: "only about 30% of the files end up getting compacted" |  |
| 19 | 140 copies of the converter; 34.7 PB to 1.47 PB in just over 8 days | Going deeper | supported | Part 2: "140 instances"; 8 days 8 hours 22 minutes |  |
| 20 | Raw retention cut from 730 to 460 days, matching converted files, counted separately | Going deeper | supported | Part 2: 460 and 730 days; separate 6-figure saving |  |
| 21 | Over 90% of retrievals are for data uploaded in the last year | Going deeper | supported | Dropbox post |  |
| 22 | For rarely read data: pieces and parity across regions, less disk, more wide-area traffic per read | Going deeper | supported | Dropbox: cold tier, fragments and parity; a read needs more than one region |  |
| 23 | Amplitude: zone traffic became largest AWS expense | Going deeper | supported | amplitude.com post |  |
| 24 | Amplitude set out to cut size and volume of what it sent | Going deeper | supported | "two solution priorities: data size and data volume" |  |
| 25 | NAT gateway charges per GB processed | Going deeper | supported | AWS data transfer blog |  |
| 26 | Gateway endpoint to S3: private route, no in-region data transfer charge | Going deeper | supported | Blog, tips list |  |
| 27 | Its traffic can skip the NAT gateway and that fee | Going deeper | supported | AWS VPC guide, gateway endpoints: S3 access "without requiring an internet gateway or a NAT device". The page lists this as ours, which is cautious |  |
| 28 | Two a16z authors reported in 2021 that experts put own equipment at a third to a half, at large scale | Leaving the cloud | supported with a wording fix | a16z, 2021-05-27: "several experts we spoke to converged": repatriation results in "one-third to one-half the cost of running equivalent workloads in the cloud". The page drops the comparison and adds filings to the basis | "... put the cost of running your own equipment, at large scale, at a third to a half of the cost of doing the same work in the cloud. It is an estimate from expert interviews, not a measurement" |
| 29 | Ledger: S3, data transfer and Hunt rows still match their use | Sources | supported | Levels match the research logs |  |
| 30 | Ledger: years for a16z (2021), Dropbox (2019), Amplitude (2018) | Sources | supported | a16z page metadata; Amplitude dated Jul 16, 2018; Dropbox year as checked in round 1 |  |
| 31 | Ledger: Amplitude short summary read in full; linked article not read | Sources | supported | I read the summary page text in full |  |
| 32 | The "ours" list | Sources | own inference | Covers every item round 1 found missing |  |
| 33 | Keep enough history: deleted logs and backups cannot be read later | What it costs | own inference | Holds; listed with the section |  |

## Ledger findings

- Honest. No row implies a video was watched, and nothing rests on model memory or a secondary summary alone.
- Amplitude: the page says `full text read`, the research log still says `partial read`. The page level is correct, confirmed by this fact checker.
- HubSpot, Hunt and Dropbox remain `partial read`, which is cautious.
- `research/cost/talks-and-incidents.md` still says Amplitude kept "consumers zone-aware". The cited page does not say it. The page no longer does either; correct the note.

## Link findings

- All external links returned 200. Internal page and image links resolve.
- Both `product.hubspot.com` links redirect to `hubspot.engineering`. They work.

## Not checked

- The longer Amplitude article (not read; the ledger says so).
- The pictures as rendered images (SVG source only). Figures in any source.
- Round 1 rows that did not change.
