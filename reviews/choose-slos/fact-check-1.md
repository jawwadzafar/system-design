# Fact check: choose-slos, round 1

**Verdict: FAIL**

The page body holds up: no number, name, date, quotation or incident detail
in the body is wrong. It fails on one ledger line. The ledger lists "Others
will depend on whatever you deliver" as our own reasoning, not taken from a
source, and the SRE book chapter the page cites says the same thing in almost
the same words (claim 78). Seven wording fixes and four smaller ledger fixes
are listed as well. Every fix below is a text replacement. None needs a
source to be opened again, so a confirming round only has to read the changed
lines.

Checked on 2026-12-24. Page: `content/decisions/choose-slos.md` as it stands,
with the three images under `content/assets/choose-slos/`.

## Counts

| Verdict | Count |
|---|---|
| supported | 68 |
| supported with a wording fix | 9 |
| not supported | 1 |
| could not verify | 0 |
| own inference | 6 rows, covering the ledger's own-reasoning items that hold (all labelled) |
| Total | 84 |

## How sources were opened

All 15 ledger sources were downloaded again on 2026-12-24, one plain request
each, and read as raw text (`w3m -dump` for pages, `pdftotext` for the two
PDFs). No summarising tool was used. I also opened the SRE book's
availability table, which the ledger mentions without a row. The research
notes were used only to find passages.

Two addresses refused: the ACM Queue page for "The Calculus of Service
Availability" and the CACM page for "The Tail at Scale" both answered 403
with a block page. I made one request to each and did not retry. That
confirms what the ledger says. Both papers were read from the copies the
ledger names (Google's hosted PDF, 19 pages; the PDF on Barroso's site, 7
pages).

I read by passage, not cover to cover. I did not see figures, charts or
formula images in any source, and I watched no video. The two cloud
agreements were read on 2026-12-24; the AWS page shows "Last Updated: May 25,
2022" and the Google Cloud page shows "Last modified December 20, 2026".

## Fixes that matter most

1. **Ledger, claim 78 (blocks the pass).** Delete the own-reasoning bullet
   `"Others will depend on whatever you deliver", as the lesson of Chubby.`
   and add to the "Used for" cell of the SRE book Service Level Objectives
   row: `users build on what you deliver, not on what you promise`.
2. **AWS credit, claim 52.** Replace "Falling a little short earns a credit
   of 10% of the bill." with "Falling short, but not below 99%, earns a
   credit of 10% of that server's bill, if you claim it."
3. **AWS remedy, claim 53.** Replace "The page calls credits the sole
   remedy." with "The page says these terms are your sole remedy."
4. **Example policy, claim 72.** Replace "and makes reliability work
   mandatory only when the team's own fault caused the miss." with "and makes
   reliability work mandatory when the team's own fault caused the miss, or a
   dependency could be made less critical."
5. **Cost of a nine, claim 41.** Replace "The book says only that the cost
   does not rise in a straight line." with "The book says the cost does not
   rise in a straight line, and gives no measurement."
6. **Percentile, claim 20.** Replace "the **99th percentile** is 400 ms" with
   "the **99th percentile** is at most 400 ms".
7. **Honeycomb indicator, claim 19.** Replace "found its first indicator
   counted users' mistakes as its own" with "found one of its indicators
   counted users' mistakes as its own".
8. **Ledger, claims 79 to 82.** Four replacements, given in "Ledger
   findings".

## Claims

"SRE-SLO" is the SRE book chapter Service Level Objectives, "SRE-Risk" is
Embracing Risk, "WB" is the workbook chapter Implementing SLOs, "Policy" is
the workbook's Example Error Budget Policy, "Calculus" is "The Calculus of
Service Availability".

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Short answer: least that keeps users content; share of good requests over about four weeks; never 100% | Short answer, summary | supported | Fong-Jones transcript: "A good SLO barely keeps your users happy"; WB: good events over total, four-week rolling window, "100% reliability is the wrong target" | |
| 2 | When in doubt start slightly below today's level, tighten later | Short answer | supported | WB: current performance "can be a good place to start if you don't have any other information", "round down these SLIs"; SRE-SLO "Perfection can wait" | |
| 3 | Go lower when users cannot notice more, or dependencies cannot deliver more; promise less in a contract | Short answer | supported | Calculus pp. 3 to 5; SRE-SLO "Keep a safety margin" | |
| 4 | Availability is the share of time a system is working | Before you read | supported | SRE-SLO: "the fraction of the time that a service is usable"; same wording as the published requirements-first page | |
| 5 | Indicator: a number describing the service users got | In plain words | supported | SRE-SLO "Service Level Terminology" | |
| 6 | Objective: a target value for an indicator | In plain words | supported | SRE-SLO, same section | |
| 7 | Agreement: a contract saying what customers receive if you fall short | In plain words | supported | SRE-SLO: "an explicit or implicit contract with your users that includes consequences" | |
| 8 | The SRE book's test: ask what happens when the target is missed; no written consequence means an objective | In plain words | supported | SRE-SLO: "if there is no explicit consequence, then you are almost certainly looking at an SLO" | |
| 9 | Error budget is the gap between the objective and 100%; at 99.9% one request in 1,000 may fail | In plain words | supported | WB: "the error budget is 100% minus the SLO"; arithmetic redone | |
| 10 | Two reasons from the SRE book: without a target you cannot tell whether to act; users told nothing form their own beliefs | In plain words | supported | SRE-SLO: "Without the SLO, you wouldn't know whether (or when) to take action"; "users often develop their own beliefs" | |
| 11 | A handful of indicators is enough, chosen from what users care about, not what is easy to collect | What to measure | supported | SRE-SLO: "a handful of representative indicators are enough"; "what your users care about, not what you can measure" | |
| 12 | Request-serving service: availability as share of successful requests, and latency | What to measure | supported | SRE-SLO serving systems bullet; WB Table 2-1 | |
| 13 | Bulk data system: how fresh and how correct its output is | What to measure | supported | WB Table 2-1, Pipeline rows Freshness and Correctness. The SRE book lists throughput and end-to-end latency for pipelines, so this is the workbook's list; see ledger finding for claim 80 | |
| 14 | The Home Depot, a retail chain | What to measure | supported | Workbook case studies: "the world's largest home improvement retailer ... more than 2,200 stores" | |
| 15 | It decided against a target for how busy its machines were | What to measure | supported | Case studies, "Infrastructure utilization": "We decided against setting utilization SLOs" | |
| 16 | The workbook recommends good events divided by all events | How to state it | supported | WB: "the number of good events divided by the total number of events" | |
| 17 | The checkout example and the five parts are ours | How to state it | own inference | Labelled on the page ("This example is ours") and in the ledger. The parts follow SRE-SLO "Defining Objectives", WB and the Fong-Jones example. Holds | |
| 18 | Honeycomb sells a monitoring service | How to state it | supported | Both Honeycomb posts: customers send it telemetry, it sells trials, it alerts. Honeycomb's own word is "observability"; "monitoring" is a fair plain-word descriptor | |
| 19 | Honeycomb found its first indicator counted users' mistakes as its own | How to state it | supported with a wording fix | Fisher: "some of our internal SLOs were often off by a bit ... 'status code >= 400' gets user errors (400s) as well as failures in our own system". The post does not say it was the first | "found one of its indicators counted users' mistakes as its own" |
| 20 | "99% within 400 ms" is the same as the 99th percentile being 400 ms | How to state it | supported with a wording fix | Definition. 99% under 400 ms means the 99th percentile is 400 ms or less, not equal to it | "the **99th percentile** is at most 400 ms" |
| 21 | Do not use an average for speed; count requests under a threshold | How to state it | supported | WB Table 2-1: "The proportion of requests that were faster than some threshold"; SRE-SLO on averages | |
| 22 | The workbook suggests the most recent four weeks, so every window holds the same number of weekends | How to state it | supported | WB: "an integral number of weeks so it always contains the same number of weekends"; "a four-week rolling window" | |
| 23 | Server logs miss requests that never arrived | How to state it | supported | WB: "This measurement will miss requests that fail to reach the backend" | |
| 24 | A nine: 99.9% is three nines, 99.99% is four | How high | supported | SRE-SLO: 99% and 99.999% are "2 nines" and "5 nines" | |
| 25 | Never 100%: a service that may never fail may never be changed; the path to users is less reliable than you | How high | supported | WB: "you can never update or improve your service"; "The chain of systems between you and your customers is often long and complex, and any of these components can fail" | |
| 26 | Liz Fong-Jones, an engineer at Honeycomb | How high | supported | Transcript: "I'm a Developer Advocate and Site Reliability Engineer at Honeycomb" | |
| 27 | Quotation: "A good SLO barely keeps your users happy." | How high | supported | Transcript, exact words, under "Why not 100%?" | |
| 28 | More costs money and delivery speed | How high | supported | Transcript: "you're wasting money and you're wasting execution velocity" | |
| 29 | Ask the people who study your users, or slow the system for colleagues and note when it feels sluggish | How high | supported | Transcript: "ask our product managers ... or ask our user experience researchers ... artificially slow down the system and see, when does it feel sluggish to us" | |
| 30 | A critical dependency is anything your service cannot work without | How high | supported | Calculus p. 3: "one that, if it malfunctions, causes a corresponding malfunction in the service" | |
| 31 | A 2017 article from Google, "The Calculus of Service Availability" | How high | supported | PDF: byline Treynor, Dahlin, Rau, Beyer; footer "acmqueue, march-april 2017" | |
| 32 | A service cannot be more available than its critical dependencies together | How high | supported | Calculus p. 4: "cannot be more available than the intersection of all its critical dependencies" | |
| 33 | Google's rule of thumb: each should offer one more nine | How high | supported | Calculus p. 4: "Internally at Google ... one additional 9 relative to your service" | |
| 34 | If one does not, lower your target or work without it | How high | supported | Calculus pp. 4 to 5: "employ mitigation"; "Reducing expectations ... is also an option, and often it is the correct choice" | |
| 35 | Three full outages a year of 20 minutes each already exceed what 99.99% allows | How high | supported | Calculus p. 4: "three complete outages per year that last 20 minutes each result in a total of 60 minutes"; "no more than 53 minutes" | |
| 36 | The workbook accepts starting from today's level, rounded down, and revising | How high | supported | WB, as claim 2 | |
| 37 | The SRE book advises starting loose; a strict target later relaxed is worse | How high | supported | SRE-SLO: "better to start with a loose target that you tighten than to choose an overly strict target that has to be relaxed" | |
| 38 | Example policy: budget exceeded over four weeks halts all changes except urgent and security fixes | Budget spent | supported | Policy: "halt all changes and releases other than P0 issues or security fixes" | |
| 39 | One incident using more than 20% of the budget gets a written review | Budget spent | supported | Policy: "more than 20% of error budget over four weeks ... must conduct a postmortem" | |
| 40 | Agree before the first miss with people who can stop releases; otherwise one more number on a chart; loosening is legitimate | Budget spent | supported | WB preconditions and "simply be another KPI ... or reporting metric"; SRE-Risk: "authority to actually stop launches"; "they may elect to loosen the SLO" | |
| 41 | The SRE book names two costs; "says only" that cost does not rise in a straight line; no measured figure | What it costs | supported with a wording fix | SRE-Risk: redundant resources and opportunity cost; "cost does not increase linearly ... an incremental improvement in reliability may cost 100x more than the previous increment". The book says more than "only" that, though the 100x is not a measurement | "The book says the cost does not rise in a straight line, and gives no measurement." |
| 42 | A contract is set by business and legal staff; your part is difficulty and measurability | Contract | supported | SRE-SLO: "requires business and legal teams"; "help them understand the likelihood and difficulty"; "an objective way to measure" | |
| 43 | Users become unhappy well before a contract is broken | Contract | supported | Calculus p. 3, same words | |
| 44 | Measuring can mean new code in the client and a service to receive reports | What it costs | supported | WB: "modify the code to capture this information and build the infrastructure to record it" | |
| 45 | Product, developers and operators must each accept the target and policy | What it costs | supported | WB: "the product manager, the development team, and the SREs" | |
| 46 | Honeycomb, 2020: a 99.9% target needs a few tens of thousands of events a day; with far fewer, an ordinary alert is better | What it costs | supported | Fisher (page "Updated: March 26, 2020"): "if two or three failures can do it ... a standard alert"; "a few tens of thousands of events a day" | |
| 47 | AdSense, a Google advertising service; adverts may arrive hundreds of milliseconds later than those on search pages; served from fewer locations | What it costs | supported | SRE-Risk: "hundreds of milliseconds slower than AdWords ads"; "fewer geographical locations". AdWords is described there as adverts next to search results | |
| 48 | 30 days hold 43,200 minutes; table rows 432, 43.2, 4.32 and 0.432 minutes; 7.2 hours; 26 seconds; 10,000, 1,000, 100, 10 in a million | Rough numbers | supported | Arithmetic redone: all correct (0.432 min is 25.9 s). Agrees with the "per month" column of the SRE book's availability table | |
| 49 | The article's example allows 2 minutes to detect and 5 for a person to start; 7 minutes exceeds 4.32 | Rough numbers | supported | Calculus pp. 6 to 7: "detect and alert for an outage: 2 minutes"; "start investigating an alert: 5 minutes". Sum and comparison correct | |
| 50 | So at four nines recovery must be automatic, or failure partial | Rough numbers | own inference | Labelled in the ledger. Holds; the article makes the same trade ("reducing the scope of the average outage") | |
| 51 | Five dependencies at 99.999%: 0.99995, fail 0.005%, half of a 99.99% budget | Rough numbers | own inference | Labelled. Arithmetic redone: 0.99999 to the fifth is 0.99995. Calculus p. 6 reaches 26 of 53 yearly minutes | |
| 52 | AWS: 99.5% a month for a single server; page last updated May 2022; 216 minutes; a credit of 10% of the bill for falling a little short | Rough numbers | supported with a wording fix | AWS page, read 2026-12-24: "Instance-Level Uptime Percentage of at least 99.5% ... during any monthly billing cycle"; "Last Updated: May 25, 2022"; 0.005 x 43,200 = 216. The 10% applies from below 99.5% down to 99.0%, to the bill "for the Single EC2 Instance", and "you must submit a claim" | "Falling short, but not below 99%, earns a credit of 10% of that server's bill, if you claim it." |
| 53 | The page calls credits the sole remedy | Rough numbers | supported with a wording fix | AWS page: "Unless otherwise provided in the Agreement, this SLA sets forth your sole and exclusive remedies". It says the agreement's terms are the sole remedies; it does not say "credits" | "The page says these terms are your sole remedy." |
| 54 | The figure says when you get money back, not how the service behaves | Rough numbers | own inference | Labelled. Holds: the page promises "commercially reasonable efforts" and a credit | |
| 55 | 19 in 20 at 50 ms, 1 in 20 at 1,000 ms; average 97.5 ms; no request took that long | How it fails, image | supported | Arithmetic redone: 47.5 + 50 = 97.5. The two input figures are the SRE book's; see claim 81 | |
| 56 | The SRE book warns of this shape | How it fails | supported | SRE-SLO: "most of the requests to be fast, but for a long tail of requests to be much, much slower" | |
| 57 | Honeycomb's account of 6 November 2019; four periods of about 20 minutes; 1% to 3% of customers' data rejected | How it fails | supported | Incident report: "On November 6, 2019, we intermittently rejected 1-3% of customer telemetry data at ingest for four periods of 20 minutes each" | |
| 58 | An up-or-down probe barely registered it | How it fails | supported | "traditional end-to-end blackbox monitoring failed to detect the brownout"; it fired once and "recovered" immediately | |
| 59 | The objective's measurement showed it within minutes | How it fails | supported | "resulted in detection within minutes" | |
| 60 | The alert was not yet set to call the engineer on duty | How it fails | supported | "The SLO burn alert wasn't set to paging status (our SLO feature is not yet out of beta)" | |
| 61 | Someone off duty noticed; finding the cause took several hours | How it fails | supported | "picked up by an engineer ... who was not oncall at the time"; "it took us several hours to identify the issue and resolve it" | |
| 62 | Chubby is a locking service inside Google; failed so rarely others assumed it never would; their services then failed in front of users | How it fails | supported | SRE-SLO sidebar: "Google's lock service"; "assuming that it would never go down"; outages "visible to end users" | |
| 63 | In a quarter with too little real failure, the team takes it down on purpose | How it fails | supported | Sidebar: "a controlled outage will be synthesized by intentionally taking down the system" | |
| 64 | 100 servers, each slower than a second once in 100; 0.37; 63% of pages over a second | How it fails | supported | Tail at Scale: "99th-percentile latency of one second ... 100 such servers in parallel, then 63% of user requests will take more than one second". 0.99 to the 100th is 0.366 | |
| 65 | "The Tail at Scale", a 2013 paper by Jeffrey Dean and Luiz André Barroso of Google | How it fails | supported | PDF byline; author notes give both as Google Fellows; "© 2013 ACM 0001-0782/13/02" | |
| 66 | Brendan Gregg studied latency from hundreds of production servers and holds that the average hides what matters | Going deeper | supported | Gregg: "you need much more information than an average provides"; "a survey of hundreds of production servers" | |
| 67 | Marc Brooker, an engineer at Amazon Web Services, shows how the slow tail comes to dominate | Going deeper | supported | Brooker: "I'm currently an engineer at Amazon Web Services"; "The tail mode ... starts to dominate as N increases" | |
| 68 | Quotation: "if you're going to measure just one thing, make it the mean." He adds you probably want more than one | Going deeper | supported | Brooker, exact: "I continue to believe that if you're going to measure just one thing, make it the mean. However, you probably want to measure more than one thing." | |
| 69 | Gil Tene of Azul Systems, 2015 talk "How NOT to Measure Latency"; percentiles cannot be averaged; an hour's figure cannot be rebuilt from shorter periods | Going deeper | supported | Slide text: "Gil Tene, CTO & co-Founder, Azul Systems"; "©2015"; "Presented at QCon San Francisco"; "You can't average percentiles. Period."; "can't get an hour's 99.999%'lie out of lots of 10 second interval 99%'lie reports" | |
| 70 | A test tool that waits for each reply stops measuring while the system is stalled; slides only | Going deeper | supported | Slides "The coordinated omission problem": "implicit 'automatic back off' coordination"; the stall example, where 100 seconds of stall yield one measurement. The page says only the slides were read | |
| 71 | The SRE book: Google prefers the share of successful requests, because a large service is rarely wholly down. Cloud server contracts count minutes. Google Cloud's, read 24 December 2026, counts only periods of a minute or more | Going deeper | supported | SRE-Risk: "we are at least partially 'up' at all times ... we define availability in terms of the request success rate". AWS: "percentage of minutes". Google Cloud, read 2026-12-24: "'Downtime Period' means a period of one or more consecutive minutes of Downtime. Partial minutes or intermittent Downtime for a period of less than one minute will not count" | |
| 72 | Two schools of thought; the example policy halts releases either way and makes reliability work mandatory only for the team's own fault | Going deeper | supported with a wording fix | WB: "There are two schools of thought". Policy: halt applies whatever the cause. But "The team must work on reliability if" lists three cases, one of them "A postmortem reveals an opportunity to soften a hard dependency". "Only" drops that | "and makes reliability work mandatory when the team's own fault caused the miss, or a dependency could be made less critical." |
| 73 | Two zones at 99.9% look like 99.9999%; the workbook calls such sums deceptive unless shared parts are listed | Going deeper | supported | WB: "two zones should provide 99.9999% availability ... Unless each of these dependencies and failure patterns is carefully enumerated ... any such calculations will be deceptive". 0.001 x 0.001 = 0.000001 | |
| 74 | Self-check answers 1 to 3 | Check yourself | supported | Each restates claims checked above (17, 33, 34, 54, 21, 23). Answer 2's "about one more nine than you" matches claim 33 | |
| 75 | Image one: 100% never the target; indicator 99.95%, objective 99.9%, agreement 99.5%; error budget; safety margin, "users complain before this breaks" | Image and alt text | supported | Labelled "Illustrative numbers. Not drawn to scale." Order and labels match claims 5 to 9 and 43. Alt text matches the image text | |
| 76 | Image two: start from the level that barely keeps users content; three questions; publish; promise less in a contract | Image and alt text | own inference | Labelled in the ledger ("the three questions in the picture"). Each question follows a checked claim (33, 49 and 50, 40). Alt text matches the image text | |
| 77 | Read next: talk 23 minutes with a transcript; paper 7 pages; reading times are our estimates | Read next | supported | InfoQ page shows 22:50 and a transcript; the PDF has 7 pages; estimates are labelled | |
| 78 | "Others will depend on whatever you deliver" is our own reasoning, not taken from a source | Ledger, own reasoning | not supported | SRE-SLO, "Don't overachieve": "Users build on the reality of what you offer, rather than what you say you'll supply". The page's sentence restates it | Delete the bullet. Add to the SRE-SLO row's "Used for": `users build on what you deliver, not on what you promise` |
| 79 | The defences under "How it fails" are our own reasoning | Ledger, own reasoning | supported with a wording fix | Two defences restate sources: counting requests under a threshold (WB Table 2-1) and treating the target as a ceiling (SRE-Risk: "we view the availability target as both a minimum and a maximum"). The others are ours | Replace the bullet with: `The defences under "How it fails" are our wording. Two restate sources: count requests under a threshold (the workbook) and treat a target as a ceiling (the SRE book). "It will be unpopular the first time" is ours.` |
| 80 | SRE-SLO row is used for "kinds of system" | Ledger | supported with a wording fix | Freshness and correctness for bulk data come from WB Table 2-1, not from the SRE book chapter (claim 13) | In the workbook Implementing SLOs row, add `freshness and correctness for bulk data` to "Used for" |
| 81 | "The 19-in-20 example. The SRE book's own example has the same shape." | Ledger, own reasoning | supported with a wording fix | SRE-SLO, prose on Figure 4-1: "a typical request is served in about 50 ms, 5% of requests are 20 times slower". That is the page's 50 ms, 1 in 20 and 1,000 ms. The figures are borrowed, not merely the shape | Replace with: `The 19-in-20 example. Its figures (about 50 ms, and 5% of requests 20 times slower) are the SRE book's; the average is our arithmetic.` |
| 82 | The 30-day column agrees with the availability table in the SRE book's appendix | Ledger, own reasoning | supported | Availability table, "per month" column: 7.2 hours, 43.2 minutes, 4.32 minutes, 25.9 seconds. The appendix has no ledger row; see ledger findings | |
| 83 | Remaining own-reasoning bullets: five parts; lowest of three ceilings; all arithmetic; four nines rules out repair by a person; half the budget; contract figure | Ledger, own reasoning | own inference | Each is labelled and each holds; several are also checked singly at claims 17, 50, 51, 54 and 76 | |
| 84 | Two papers were read from author- or employer-hosted copies because the journal pages refused; each row names the copy | Ledger | supported | Both ACM addresses answered 403 today. The Calculus row names "the copy Google hosts"; the Tail at Scale row names "the copy on co-author Barroso's site". Both links go to those copies | |

## Ledger findings

Access levels. Every row's level matches the research log, and none is
overstated.

- Tene is `slides read`, and the page says "We read the slides only". The
  slide text is InfoQ's own upload and carries "Presented at QCon San
  Francisco" and "©2015 Azul Systems". Correct.
- Fong-Jones is `partial read` of the official transcript with "video not
  watched", and the read-next entry says the same. Correct. No talk is implied
  to have been watched.
- The Calculus row and the Tail at Scale row each name the copy read and say
  the journal page refused. Correct, and in line with `docs/sources.md`.
- No claim rests on `model memory` or `secondary summary`. The three short
  descriptors written from general knowledge are each borne out by a source
  already in the ledger (claims 14, 18, 65).
- The cloud agreement rows carry the page's own date, and the body carries
  the date read, in both places where a contract is described.
- I did not read any source more fully than the log records. No level needs
  raising.

Fixes, in addition to claims 78 to 81 above:

1. **Missing row.** The own-reasoning list cites "the availability table in
   the SRE book's appendix" but the table has no row. Add:
   `| Google, *Site Reliability Engineering*, [Availability Table](https://sre.google/sre-book/availability-table/), copyright 2017 | full text read | Cross-check of our 30-day column |`.
   The research log has it at full text read (row W8) and I read the whole
   page today.
2. **Optional.** The Gregg row has no year. The page shows "Last updated:
   02-Feb-2014"; add `2014`.
3. **Optional.** The Fong-Jones row says "InfoQ, 2021". The InfoQ page is
   dated 2 January 2021 and is tagged "InfoQ Live 2020". The row is not wrong;
   "InfoQ Live, published 2021" would be exact.

## Honesty rules

- Quotations: two, both short, both marked, both exact (claims 27, 68).
- No copied figures. The first image's numbers are labelled illustrative.
  The third image's numbers come from the SRE book's prose (claim 81); the
  image labels them "Illustrative numbers, not measured", which stays true
  once the ledger says where they came from.
- No invented numbers. Every number is sourced, or is arithmetic shown on the
  page.
- Numbers carry their conditions: the windows, "failing independently", the
  dates on the contract figures. The exception is the 10% credit (claim 52).
- Incidents are first-party: Honeycomb's own report, and Google's own account
  of Chubby.

## Link findings

All 15 ledger links and all 5 read-next links answered 200 on 2026-12-24 and
show what the page says they show. The internal link to
`requirements-first.md` and the three image paths resolve. The "last page"
is `requirements-first`, step 2 in `docs/topic-map.md`, which matches.

## What I could not check

- Figures, charts and formula images in every source, and all charts in the
  Tene slides. The page says so.
- Anything said in either talk beyond the transcript sections and slide text
  read. No claim on the page depends on it.
- The journal-hosted versions of the two papers, which refused. The page
  already says this and names the copies read, so nothing needs a label.
- Whether the people named still hold the posts given. The descriptors match
  the sources as published.
