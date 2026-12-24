# Fact check: requirements-first, round 1

**Verdict: FAIL**

Two claims are `not supported`. Both are small and both have an exact
replacement below. Nothing is `could not verify`, all fifteen links resolve,
and no claim rests on memory or on a summary. Ten wording fixes and three
unlabelled inferences are also listed.

Checked on 2026-12-24. Page: `content/decisions/requirements-first.md`.
Images: `content/assets/requirements-first/wish-to-requirement.svg` and
`how-to-get-a-fact.svg` (all text inside both files was read).

## Counts

| Verdict | Count |
|---|---|
| supported | 56 |
| supported with a wording fix | 10 |
| not supported | 2 |
| could not verify | 0 |
| own inference | 12 |
| Total | 80 |

Of the 12 own inferences, 9 are labelled in the page's "Our own reasoning"
list and hold. Three hold but are not labelled (claims 4, 6 and 9).

## How sources were opened

Every source was downloaded again and converted to plain text (`w3m`,
`pdftotext`), and the passages were read in that text. The research notes
were used only to find the passages.

- **Ariane 501 report.** Read from ESA's own copy, not the university mirror.
  ESA's record page has a "Link to publication" that leads to a scanned PDF
  on `sci.esa.int`. The scan has no text layer, so its pages were read as
  images: the cover, foreword, contents, and report pages 1 to 14 (sections 1
  to 4, through R14 and "END"). Every passage the page relies on reads the
  same in the ESA scan as in the university copy. PDF pages 19 to 35 were not
  opened.
- **GAO-14-694.** `gao.gov` refused a scripted download (HTTP 403) but served
  the PDF to the fetch tool. Its text is identical to an archived copy of the
  same URL. The summary and the two requirements sections were read, and the
  whole text was searched for any account of the launch problems.
- **Discord article.** In addition to the sections the research read, the
  "Eventual Consistency" section was read in full and the whole article was
  searched for every mention of deletion and of requirements.
- **SRE Workbook ch. 12.** The conclusion was read to its last line.

## The six points the writer flagged

1. **Ariane 501 wording.** Confirmed against the ESA copy. One fix: the
   "about 40 seconds" is measured from the start of the flight sequence, not
   from lift-off (claim 46). Everything else stands (claims 47 to 52, 77).
2. **"Bulk deletion missing from Discord's list."** The reading holds, and
   the page labels it as the project's own (claim 45). The list has seven
   items and none concerns deletion. One thing the unread sections add:
   Discord already knew how the database handles deletes. It had met the
   deletion markers earlier, while fixing a different problem. What was
   missing was the case of deleting in bulk, which is what the page says.
3. **"Linear scalability heads Discord's list."** Confirmed. It is the first
   of the seven items (claim 18).
4. **Healthcare.gov.** The page labels the account as the auditor's and
   states no technical cause, which matches the report. Two sentences drop a
   condition (claims 59 and 60). It is still a breach of the first-party rule
   as written: see "Honesty rules".
5. **The "It decides" column.** Labelled as the project's own wording in the
   ledger, and each row's reasoning holds (claim 12).
6. **Missing years for the two Google chapters.** The ledger's statement that
   the pages show no date is wrong. Each page carries a copyright year in its
   footer: 2018 and 2017 (claim 79).

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Eight facts on one page; if no number, assume one and mark it | Short answer | own inference | Labelled in "Our own reasoning". Matches the table | None |
| 2 | If all new, build a throwaway version first | Short answer | supported | Lampson 2.4, "Plan to throw one away" | See 27 for the attribution |
| 3 | Two kinds of requirement; the second called quality or non-functional requirements | In plain words | supported | SEI report, Motivation; Microsoft, "Define functional and nonfunctional requirements" | None |
| 4 | Many designs can send a message; far fewer to a million people in under a second | In plain words | own inference | An illustration. Reasonable, but not in the own-reasoning list | Add to the list: see "Ledger findings" |
| 5 | It is mostly the second kind that chooses between designs, "a point Microsoft's architecture guidance also makes" | In plain words | supported with a wording fix | Microsoft says nonfunctional requirements "influence design decisions and technology choices". It does not compare them with functional ones | "So it is mostly the second kind that chooses between designs. Microsoft's architecture guidance says requirements of this kind influence design decisions and technology choices." |
| 6 | "Fast" becomes a requirement with three parts: a measure, how often, under what load | In plain words; SVG 1 | own inference | Read off the Dynamo example, which has these three parts. Holds. Not in the own-reasoning list | Add to the list: see "Ledger findings" |
| 7 | 300 ms, for 99.9% of requests, at 500 requests a second | SVG 1 text, title and description; alt text | supported with a wording fix | Dynamo 2.2: within 300ms for 99.9% of requests "for a peak client load of 500 requests per second". "Peak" is dropped | In the SVG box, its description, and the alt text: "at a peak of 500 requests a second" |
| 8 | The numbers are the Dynamo paper's example of a simple target (2007); ms is thousandths of a second | Caption | supported | Dynamo 2.2, "example of a simple SLA"; SOSP 2007 | None |
| 9 | A requirement without a number is not a sign of a bad project; it is where every project starts | In plain words | own inference | Lampson's introduction says only that a system's requirement is less precisely defined, more complex and more subject to change than an algorithm's. The ledger credits the stronger statement to Lampson | See "Ledger findings" |
| 10 | Enough to rule designs out; a fact belongs if a different answer gives a different design; spend longer where a wrong guess is costly | When to choose what; short answer | own inference | Labelled. Holds | None |
| 11 | Google's worked example: every round of design revealed new requirements | First: how much | supported | Workbook ch. 12, Conclusion: "each iteration revealed new requirements" | None |
| 12 | The eight-facts table and its "It decides" column | The eight facts | own inference | Labelled. Each row follows from a source on the page (Dynamo for shape, ch. 12 for size and freshness, AWS for failure, Discord for retention) | None |
| 13 | Non-goals are things it could reasonably do and you chose to leave out | The eight facts | supported | Ubl, "Goals and non-goals" | None |
| 14 | Dynamo starts from the observation that many services only read and write one item at a time, by its name | Three examples | supported | Dynamo 2.1, Query Model: "a significant portion of Amazon's services can work with this simple query model" | None |
| 15 | That allowed a much simpler data store than a general database | Three examples | own inference | Labelled. Consistent with Dynamo section 2 ("simple primary-key only interface") | None |
| 16 | The batch design copes with the size; ruled out by "the data shown must be under 5 minutes old" | Three examples | supported with a wording fix | Ch. 12, MapReduce, Evaluation. The target is "99.9% of the time, the CTR data displayed is less than 5 minutes old". The share is dropped, on a page that says a number needs its conditions | "It is ruled out by one line: the data shown must be under 5 minutes old, 99.9% of the time." |
| 17 | Discord decided early to keep all chat history forever | Three examples | supported | Discord, opening paragraph | None |
| 18 | Its requirement list opens with storage that grows by adding machines | Three examples | supported | First item: "Linear scalability". The article adds "We can just add nodes to scale it" | None |
| 19 | The order measure, ask, assume; all wording in the second SVG | How to get each fact; SVG 2; alt text | own inference | Labelled. The SVG text matches the page and adds no claim | None |
| 20 | Discord looked at its running database; reads and writes about equal | Measure | supported | "our read/write ratio was about 50/50" | None |
| 21 | The level of reliability is a product decision before an engineering one | Ask | supported | SRE book ch. 3: the product team "is usually the best resource to discuss the reliability requirements" | None |
| 22 | Where nobody owns the product, the engineers make this decision whether they know it or not | Ask | supported with a wording fix | Ch. 3: "the engineers building the system often play this role either knowingly or unknowingly". "Often" is dropped | "Google's reliability book says that where no product team exists, the engineers building the system often make this decision, whether they know it or not." |
| 23 | Google's example takes 500,000 searches a second as a stated assumption | Assume | supported | Ch. 12: "let's assume 500,000 search queries per second" | None |
| 24 | Sound reasoning from stated assumptions matters more than exact inputs | Assume | supported | Ch. 12, "Why Non-Abstract?": sound reasoning and assumption making "are more important than any final values"; "making perfect assumptions isn't a requirement" | None |
| 25 | It rounds up on purpose, to avoid hitting a limit early | Assume | supported | Ch. 12, Calculations: "To make sure we don't prematurely hit a limit, we aggressively round up" | None |
| 26 | Check the finished design against each number | Then check the design | supported | Ch. 12 ends by checking the design against its four stated numbers | None |
| 27 | Lampson's advice: build a small version meant to be thrown away, "and take the requirements from what it teaches you" | When to do more first | supported with a wording fix | Lampson 2.4: if anything about a system's function is new, the first implementation will be redone; "It costs a lot less if you plan to have a prototype". He does not say "small", and does not say to take the requirements from the prototype | "Butler Lampson's advice from 1983 is to plan for that and build a prototype, because planning for it costs much less. Taking your requirements from what the prototype teaches you is our addition." |
| 28 | For a small change with no real trade-off, a page of requirements is overhead | What it costs | supported | Ubl: "Writing design docs is overhead"; a doc with no trade-offs should have been code | None |
| 29 | False confidence; upkeep | What it costs | own inference | Labelled. Holds | None |
| 30 | Each step up in reliability can cost many times more than the one before | What it costs | supported | Ch. 3: "may cost 100x more than the previous increment" | None |
| 31 | A user on a 99% phone cannot tell 99.99% from 99.999% | What it costs | supported | Ch. 3, introduction | None |
| 32 | AWS: a higher target means wider testing, automated recovery, the same care for every release and data move | What it costs | supported | AWS, "Costs for availability" | None |
| 33 | Lampson warns against promising what only a few users need, unless others pay no penalty | What it costs | supported | Lampson 2.1 | None |
| 34 | Availability is the share of time a system works; 365 × 24 = 8,760 | Rough numbers | supported | Redone: 8,760 | None |
| 35 | Downtime table: 3.65 days, 8.76 hours, 53 minutes, 5 minutes | Rough numbers | supported | Redone: 3.65 days; 8.76 h; 52.56 min; 5.26 min. AWS's table agrees to rounding | None |
| 36 | At 99.9% a person can repair it; at 99.99% recovery has to be automatic | Rough numbers | own inference | Labelled. Holds. AWS supports the direction | None |
| 37 | Three services at 99.99%, independent: 99.97% together; you cannot promise 99.99% on top | Rough numbers | supported | Redone: 0.9999 cubed = 0.99970. AWS states the same product rule for hard dependencies | None |
| 38 | Google's illustration: a service earns $1 million "a year"; $900 "a year" | Rough numbers | supported with a wording fix | Ch. 3, Cost: "Service revenue: $1M", value $900, each request of equal value. The source gives no period. Arithmetic redone: $900 | "A service earns $1 million. Raising its target from 99.9% to 99.99% saves 0.09% of requests: 0.0009 × $1,000,000 = $900, if every request is worth the same. If the extra reliability costs more than $900 over the same period, leave it out." |
| 39 | Discord described this in 2017 | A fact nobody listed | supported | Article dated January 13, 2017 | None |
| 40 | "Its list covered reads, writes and growth" | A fact nobody listed | supported with a wording fix | The seven listed requirements are linear scalability, automatic failover, low maintenance, proven to work, predictable performance, not a blob store, open source. Reads and the read/write ratio are in the study of the running system that comes before the list | "Its study of the running system and its list of requirements covered reads, writes and growth." |
| 41 | One public community deleted millions of messages, leaving one | A fact nobody listed | supported | "The Big Surprise" | None |
| 42 | The database kept a marker per deleted message; loading the channel meant reading past millions | A fact nobody listed | supported | Same section; "Eventual Consistency" | None |
| 43 | The channel took 20 seconds to load; the database stalled for 10 seconds at a time | A fact nobody listed | supported | "10 second 'stop-the-world' GC constantly"; "taking 20 seconds to load" | None |
| 44 | Discord presents it as a surprise | A fact nobody listed | supported | Section title and text | None |
| 45 | Bulk deletion was missing from the list | A fact nobody listed | own inference | Labelled on the page and in the ledger. Holds after reading the list and the eventual consistency section | Update the ledger note: see "Ledger findings" |
| 46 | The first Ariane 5 was lost "about 40 seconds after lift-off" in 1996 | An old requirement | supported with a wording fix | ESA copy, foreword: "about 40 seconds after initiation of the flight sequence". Findings e and i: the units failed 36.7 seconds after H0, "approx. 30 seconds after lift-off", and the launcher broke up at H0 + 39 seconds. That is about 32 seconds after lift-off | "The first Ariane 5 rocket was lost in 1996, about 40 seconds after its flight sequence began." |
| 47 | The board was appointed by the European and French space agencies | An old requirement | supported | Foreword: set up by the Director General of ESA and the Chairman of CNES | None |
| 48 | Software useful only before lift-off was still running in flight | An old requirement | supported | 2.1: "computes meaningful results only before lift-off" | None |
| 49 | A requirement written more than ten years earlier, for older rockets, kept it running | An old requirement | supported | 2.2: "brought forward more than 10 years ago for the earlier models of Ariane" | None |
| 50 | Ariane 5 gained sideways speed five times faster | An old requirement | supported | Finding p: horizontal velocity build-up "five times more rapid than for Ariane 4" | None |
| 51 | A number grew too large for the space the software gave it | An old requirement | supported | 2.1: conversion from 64-bit floating point to 16-bit signed integer | None |
| 52 | The flight path was left out of the unit's requirements, so no test covered it | An old requirement | supported | 2.2 ("jointly agreed not to include the Ariane 5 trajectory data"), 2.3, finding r | None |
| 53 | NASA lost the Mars Climate Orbiter in 1999; its own investigation board reported | A requirement never checked | supported | Phase I Report, 10 November 1999 | None |
| 54 | The agreed specification required metric units | A requirement never checked | supported | Root cause: the Software Interface Specification required Newton-seconds | None |
| 55 | One program supplied English units, too small by a factor of 4.45 | A requirement never checked | supported | "low by a factor of 4.45 (1 pound force=4.45 Newtons)" | None |
| 56 | The specification had not been properly used in building and testing that program | A requirement never checked | supported | "was developed but not properly used in the small forces ground software development and testing" | None |
| 57 | GAO is an outside auditor; the report is from 2014 | A wish in place of a number | supported | GAO-14-694, July 2014 | None |
| 58 | Work was ordered while key facts were unknown, including how many people might enrol | A wish in place of a number | supported | "What GAO Found" | None |
| 59 | The order asked for a system able to support the states' needs "at any point" | A wish in place of a number | supported with a wording fix | Statement of work: "at any point in the life cycle". Without the last words the phrase reads as "at any size" | "The order asked for a system able to support the states' needs at any point in its life." |
| 60 | The auditor attributes later cost rises and delays mainly to changing requirements | A wish in place of a number | supported with a wording fix | "due primarily to changing requirements that were exacerbated by oversight gaps". The second half is dropped | "The auditor attributes later cost rises and delays mainly to changing requirements, made worse by gaps in oversight." |
| 61 | The report does not explain the site's technical problems at launch | A wish in place of a number | supported | The report names the problems (failures, errors, slow response) and says the site launched without verification that it met performance requirements. It gives no technical cause | None |
| 62 | The five defences, and the framing of each case under its heading | How it fails | own inference | Labelled. Each follows from the report's own recommendations (Ariane R5 and R10; the NASA board's verification matrix) | None |
| 63 | Google's example and Lampson both expect requirements to keep appearing | Going deeper | supported | Ch. 12 conclusion; Lampson's introduction ("more subject to change") and 2.4 | None |
| 64 | The SEI workshop is held before any architecture exists; it refines only the top four or five scenarios | Going deeper | supported | SEI abstract; Step 8 | None |
| 65 | Quality goals alone are too vague; "modifiable" depends on which changes you expect | Going deeper | supported | SEI, Motivation | None |
| 66 | The fuller form names six things | Going deeper | supported | Step 8: stimulus, response, source, environment, artifact, response measure | None |
| 67 | A response cheap at normal load can be hard at peak | Going deeper | supported | SEI, Motivation, on the environment | None |
| 68 | Dynamo's targets are at 99.9% because an average hides customers with the longest histories | Going deeper | supported | Dynamo 2.2 | None |
| 69 | Amazon stopped at 99.9% after a cost-benefit analysis | Going deeper | supported | Dynamo 2.2 | None |
| 70 | Exceed a target only slightly | Going deeper | supported | Ch. 3: "we want to exceed it, but not by much" | None |
| 71 | Separate fast and bulk-processing clusters of one storage system | Going deeper | supported | Ch. 3, Bigtable: low-latency and throughput clusters | None |
| 72 | Quotation: "The normal case must be fast. The worst case must make some progress." | Going deeper | supported | Lampson, exact | None |
| 73 | BBC architects told a 2025 conference they chose "elasticity" over "scalability" because load arrives in short, very large spikes | Going deeper | supported | InfoQ transcript, QCon London 2025 | None |
| 74 | Werner Vogels of Amazon argues cost is a requirement, and often overlooked | Going deeper | supported | The Frugal Architect, Law I | None |
| 75 | "The Dynamo paper and Google's example treat it as a limit" | Going deeper; ledger, Dynamo row | not supported | True for Google's example ("given constraints on money, hardware"). Not true for Dynamo. Section 2.1 lists "Efficiency: The system needs to function on a commodity hardware infrastructure" under "the following requirements", and names cost efficiency among the things services trade off. Vogels is one of the paper's authors | "**Is cost a requirement?** Werner Vogels of Amazon argues it is one, and often overlooked. Google's example treats it as a limit. The Dynamo paper lists running on ordinary hardware among its requirements, and names cost as one of the things its users trade against speed and availability. Either way it belongs on the page." Ledger: see below |
| 76 | Self-check answers 1 and 2 | Check yourself | supported | Consistent with the page | None |
| 77 | Self-check 3: the Ariane inquiry recommended this for flight path data | Check yourself | supported | R10: "Include trajectory data in specifications and test requirements" | None |
| 78 | Descriptions and reading times of the four picks | Read or watch next | supported | Descriptions match the sources. Times are labelled as estimates and fit the word counts | None |
| 79 | Both Google pages "show no date" | Ledger, rows 1 and 2 | not supported | Each page has a footer line: "Copyright © 2018 Google, Inc. Published by O'Reilly Media, Inc." (workbook) and "Copyright © 2017 Google, Inc." (SRE book) | Row 1: "(no publication date on the page; its footer carries a 2018 copyright line)". Row 2: "(no publication date on the page; its footer carries a 2017 copyright line)" |
| 80 | Titles, authors, years and descriptions in the other twelve ledger rows | Ledger | supported | Confirmed on each source: SOSP 2007; Lampson 1983; SEI, August 2003, Barbacci first author; AWS historical-reference notice; Microsoft metadata 2023-07-25, updated 2026-02-25; Ubl, 6 July 2020; Discord, 13 January 2017; Ariane report dated 19 July 1996; NASA, 10 November 1999; GAO, July 2014; InfoQ, QCon London 2025; Frugal Architect laws | None |

## Ledger findings

Access levels match the research logs in every row. No claim rests on
`model memory` or `secondary summary`. No talk is implied to have been
watched: the BBC row says "video not watched" and the page says so twice.

Changes needed:

1. **Google rows (claim 79).** Replace "the page shows no date" as given
   above. Do not write 2016 for the SRE book: the page says 2017.
2. **Dynamo row (claim 75).** Replace "cost and hardware as limits" with
   "ordinary hardware as a listed requirement; cost as something traded off".
3. **Lampson row (claim 9).** Replace "Unclear requirements as the normal
   start" with "the requirement being less exactly defined, and more likely
   to change, than for an algorithm". Add to "Our own reasoning": "That a
   requirement without a number is where every project starts. Lampson says
   only that a system's requirement is less exactly defined than an
   algorithm's."
4. **Unlabelled inferences (claims 4 and 6).** Add to "Our own reasoning":
   "The three parts of a requirement (a measure, how often, under what
   load), which we read off the Dynamo example, and the illustration of a
   message sent to a million people."
5. **Lampson (claim 27).** If the page keeps the idea of taking requirements
   from the prototype, add it to "Our own reasoning".

Levels that can be raised or notes that can be updated, on the fact
checker's reading of 2026-12-24:

- **Ariane row.** The fact checker read the whole English report (foreword,
  sections 1 to 4) from ESA's scanned PDF, reached through "Link to
  publication" on the ESA record. The row can read: "full text read by the
  fact checker from ESA's scanned copy; first read in part from a
  university-hosted copy". The passages agree between the two copies.
- **Discord note in "Our own reasoning".** Replace "We did not read the
  article's sections on data modelling and eventual consistency" with "The
  fact checker read the eventual consistency section and searched the whole
  article: deletion appears there as a known behaviour of the database, and
  nowhere as a requirement."
- **Workbook row.** The last sentences of the conclusion were read by the
  fact checker. The caveat about them can go. The figures were still not
  seen.

## Link findings

All fifteen distinct links resolve and point to what the page says.

- `gao.gov` returns HTTP 403 to a plain scripted request and serves the PDF
  to a normal fetch. Readers in a browser should not be affected. Worth one
  manual click before release.
- The ESA link is a record page, not the report. The report is one click
  further, under "Link to publication", and is a scan with no searchable
  text. The university copy linked beside it is the readable one. The row
  already says which was read.
- The four "Read or watch next" links repeat ledger links and resolve.

## Honesty rules

- **Copied text.** One marked quotation, from Lampson, two short sentences.
  Nothing else is copied.
- **Figures.** Both diagrams are the project's own. No source figure is
  reproduced.
- **Numbers.** No invented numbers. The rough numbers are computed on the
  page. Conditions are dropped in claims 7, 16 and 38.
- **First-party incidents.** Three of four cases are first-party (Discord,
  the board appointed by ESA and CNES, NASA's own board). The Healthcare.gov
  case is not, and the write-page rule says "Only first-party accounts". The
  page labels the source honestly in the text and in the ledger, and states
  no technical cause. That is a disclosed breach of the rule as written, not
  a hidden one. It needs a decision: remove the case, or record an exception
  for official audits in `docs/`. This report does not decide it.

## What could not be checked

- The figures and charts in every source. None was seen, as the page says.
- The BBC video. Only the transcript text was read.
- PDF pages 19 to 35 of ESA's Ariane file were not opened.
- The parts of the GAO, NASA, SEI, Lampson and Dynamo documents outside the
  passages named above were searched by keyword, not read through.
- Whether `gao.gov` serves the PDF to every reader's browser.

## Fixes that matter most

1. Claim 75: the Dynamo paper lists hardware among its requirements. Use the
   replacement paragraph and correct the ledger row.
2. Claim 79: give the copyright years the two Google pages carry.
3. Claim 46: "after its flight sequence began", not "after lift-off".
4. Claims 59 and 60: restore the two dropped conditions in the GAO account.
5. Claim 27: separate Lampson's advice from the project's addition.
