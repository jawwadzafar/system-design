# Fact check: requirements-first, round 2

**Verdict: PASS**

No claim is `not supported`. Nothing is `could not verify`. Every link
resolves. Three ledger wording fixes are listed; none blocks the pass.

Checked on 2026-12-24. Page: `content/decisions/requirements-first.md` as it
stands after `reviews/requirements-first/changes-after-round-1.diff`.

Scope: a confirming round. Checked here are (a) every round 1 finding, (b)
every claim, number, name and ledger row that is new or changed in the diff,
and (c) the links. Claims that round 1 marked supported and the diff did not
touch were not re-checked.

## Counts

| Verdict | Count |
|---|---|
| supported | 32 |
| supported with a wording fix | 3 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 7 |
| Total | 42 |

All 7 own inferences are labelled in "Our own reasoning" and hold.

## How sources were opened

Each source was downloaded again and converted to plain text (`pdftotext`,
`w3m`). The research notes and the round 1 report were used only to find
passages.

- **GAO-14-694.** `gao.gov` returned HTTP 403 to a scripted download and
  served the PDF to the fetch tool. An archived copy of the same URL was also
  downloaded. The extracted text of the two is byte-identical. Read: the
  summary page ("What GAO Found"), the background paragraph on what the
  marketplace is, the section "Requirements for Developing the FFM System
  Were Not Well Defined When the Task Order Was Issued", the opening of
  "Changing Requirements and Oversight Gaps...", the paragraph "FFM and Data
  Hub Task Orders Experienced Significant Increases", and the labels of
  figure 4 as text. The whole text was searched for both dollar figures.
- **Dynamo paper, SRE Workbook ch. 12, SRE book ch. 3, Lampson, Discord,
  Microsoft, AWS.** The passages behind every changed sentence were found
  and read in the downloaded text.
- **Ariane 501.** The university copy was searched for the changed
  sentence. ESA's scanned PDF was downloaded and its page count and later
  pages were inspected as images (see ledger finding 1).

## Round 1 findings: were they fixed?

| Round 1 claim | Finding | Now |
|---|---|---|
| 75 (not supported) | Dynamo said to treat cost as a limit | Fixed. Replacement paragraph used. Dynamo 2.1 lists "Efficiency: The system needs to function on a commodity hardware infrastructure" and says "The tradeoffs are in performance, cost efficiency, availability, and durability guarantees". Ledger row corrected |
| 79 (not supported) | Google pages "show no date" | Fixed. Footers read "Copyright © 2018 Google, Inc." (workbook) and "Copyright © 2017 Google, Inc." (SRE book) |
| 5 | Microsoft attribution | Fixed. Source: "These requirements influence design decisions and technology choices" |
| 7 | "peak" dropped | Fixed in the SVG box, the SVG description and the alt text |
| 16 | "99.9% of the time" dropped | Fixed |
| 22 | "often" dropped | Fixed |
| 27 | Lampson and the prototype | Fixed. The project's addition is stated in the text and in "Our own reasoning" |
| 38 | "$1 million a year" | Fixed. No period is given; "over the same period" is used |
| 40 | Discord list scope | Fixed |
| 46 | "after lift-off" | Fixed: "about 40 seconds after its flight sequence began" |
| 59, 60 | Two dropped conditions in the GAO account | Fixed: "at any point in its life"; "made worse by gaps in oversight" |
| 4, 6 | Unlabelled inferences | Fixed. Both are now in "Our own reasoning" |
| 9 | "where every project starts" | Fixed by removal. The sentence is gone and the Lampson row is corrected |
| Honesty rule | Healthcare.gov not first-party | Resolved by the standard. `docs/writing-standard.md`, "Incidents and examples", now allows an account from an official inquiry or audit body when the sentence names whose account it is. The page does: "This account is a government auditor's, the United States Government Accountability Office, and not the project's own." Linked, year given, no technical cause stated |

## Claims new or changed in the diff

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Short answer: most facts are numbers; write each with its conditions; assume and mark by default; throwaway version if all new | Short answer | own inference | Labelled. Matches the table (5 of 8 are numbers) | None |
| 2 | Microsoft's guidance says requirements of this kind influence design decisions and technology choices | In plain words | supported | "Define functional and nonfunctional requirements... These requirements influence design decisions and technology choices" | None |
| 3 | Load means how many requests arrive each second | In plain words | own inference | The project's plain definition; the three parts are labelled as read off the Dynamo example | None |
| 4 | 300 ms, 99.9% of requests, at a peak of 500 requests a second | SVG 1 box and description; alt text | supported | Dynamo 2.2: "within 300ms for 99.9% of its requests for a peak client load of 500 requests per second" | None |
| 5 | A 2007 paper on Dynamo, a data store Amazon built for its own services | Caption | supported | Dynamo 2.1: "Dynamo is used only by Amazon's internal services"; SOSP 2007 | None |
| 6 | 99.9% and not every request because the last few cost far more; Amazon chose it after weighing cost against benefit | In plain words | supported | Dynamo 2.2: the choice "has been made based on a cost-benefit analysis which demonstrated a significant increase in cost to improve performance that much" | None |
| 7 | Google's worked example designs a screen showing advertisers how often their adverts are clicked | First: how much | supported | Ch. 12, AdWords example: a dashboard for advertisers showing the click-through rate, clicks divided by impressions | None |
| 8 | Table rewordings: "Which rows below matter", "reading data or changing it", "What kind of database fits", "work can wait and be done in bulk", "What would be worse?" | The eight facts | own inference | Labelled ("It decides" column). Meaning unchanged from round 1 | None |
| 9 | Users, shape of use and limits are answered in words; the rest are numbers | The eight facts | own inference | Labelled | None |
| 10 | Showing one user's private data to another is usually worse than being out of service | The eight facts | supported | SRE book ch. 3, "Types of failures": a failure that shows "a user's private contacts" to another user; "taking down the service entirely would be appropriate". The passage is inside the section the ledger says was read. "Usually" is the page's generalisation from one illustration and is modest | None |
| 11 | Many of Amazon's services read and write one item at a time by name; a simpler database than a general-purpose one | Two examples | supported | Dynamo 2.1, Query Model. The second half is labelled own reasoning | None |
| 12 | The bulk design copes with the size but its results arrive too late; data must be under 5 minutes old, 99.9% of the time | Two examples | supported | Ch. 12, MapReduce, Evaluation: "will scale horizontally"; "can't meet our SLO of joined log availability within 5 minutes". SLO: "99.9% of the time, the CTR data displayed is less than 5 minutes old" | None |
| 13 | "If not, and it is someone's job to decide this, ask them" | SVG 2 box and description; alt text | own inference | Labelled (the order measure, ask, assume). SVG and alt text agree | None |
| 14 | Discord, a chat service, looked at its running database; reads and writes about equal | Measure | supported | "our read/write ratio was about 50/50" | None |
| 15 | Reliability is a question for those who decide what the product does; where no product team exists, engineers often decide, knowingly or not | Ask | supported | Ch. 3: "In the absence of a dedicated product team, the engineers building the system often play this role either knowingly or unknowingly" | None |
| 16 | Lampson, 1983: plan for it and build a prototype, because planning for it costs much less | When to do more first | supported | 2.4: "It costs a lot less if you plan to have a prototype" | None |
| 17 | AWS: a higher target also means more thorough testing, recovery that needs no person, the same care every time software or data is changed | What it costs | supported | "stricter requirements for testing and validation"; "automation for recovery from all manner of failures"; deployment, rollback and "migration of system data must be conducted to the desired availability goal" | None |
| 18 | Suppose a few users want answers ten times faster: everyone pays for the bigger machines | What it costs | own inference | Introduced with "Suppose" and labelled | None |
| 19 | A service earns $1 million; 0.0009 × $1,000,000 = $900 | Rough numbers | supported | Ch. 3: "Service revenue: $1M"; "$1M * 0.0009 = $900". Redone: 900 | None |
| 20 | One public group deleted millions of messages from a conversation, leaving one; 20 seconds to load; 10-second stalls | A fact nobody listed | supported | "The Big Surprise": "deleted millions of messages using our API, leaving only 1 message in the channel"; "taking 20 seconds to load"; "10 second 'stop-the-world' GC". "Group" and "conversation" stand for server and channel | None |
| 21 | Bulk deletion missing from the list "is our conclusion, not the article's" | A fact nobody listed | own inference | Labelled on the page and in the ledger. The list of seven has no item on deletion | None |
| 22 | Lost in 1996, about 40 seconds after its flight sequence began | An old requirement | supported | Foreword: "Only about 40 seconds after initiation of the flight sequence" | None |
| 23 | Flight path left out of the requirements "for that part" | An old requirement | supported | Wording change only; round 1 claim 52 | None |
| 24 | The account is the GAO's, a government auditor; 2014; Healthcare.gov is a government website where people enrol for health insurance | A wish in place of a number | supported | GAO-14-694, July 2014. Background: marketplaces let individuals "compare health plans and enroll in the plan of their choice"; the FFM "is accessed through Healthcare.gov" | None |
| 25 | Work was ordered while key facts were unknown, including how many people might enrol and how many states the site would serve | A wish in place of a number | supported | Summary: task orders issued "when key technical requirements were unknown, including the number and composition of states to be supported and, importantly, the number of potential enrollees" | None |
| 26 | In place of numbers, the order asked for a system able to support the states' needs at any point in its life | A wish in place of a number | supported | The statement of work said requirements for state support were not fully known and the system "must be sufficiently robust to provide support of state exchange requirements at any point in the life cycle" | None |
| 27 | The auditor attributes later cost rises and delays mainly to changing requirements, made worse by gaps in oversight | A wish in place of a number | supported | "due primarily to changing requirements that were exacerbated by oversight gaps" | None |
| 28 | Money committed to the main system rose from $56 million to more than $209 million between 2011 and 2014 | A wish in place of a number | supported | Summary: "From September 2011 to February 2014, FFM obligations increased from $56 million to more than $209 million." Body: "from $55.7 million obligated when issued in late 2011 to more than $209 million obligated by February 2014". Figure 4 labels: $55.7 million (09/2011), $209.6 million (02/2014). "Money committed" is a fair plain rendering of "obligations". "The main system" is the federally facilitated marketplace system, the one the report says is reached through Healthcare.gov; the separate data hub rose from $30 million to nearly $85 million and is not counted. "More than" is kept | None |
| 29 | Dynamo's targets are stated for 99.9% because an average hides customers with the longest histories | Going deeper | supported | Dynamo 2.2: "customers with longer histories require more processing"; a mean or median "will not address the performance of this important customer segment" | None |
| 30 | Vogels: cost is a requirement. Google's example treats it as a limit. Dynamo lists ordinary hardware among its requirements and names cost among the things its users trade against speed and availability | Going deeper | supported | See round 1 claim 75 above. The source also names durability in the trade-off; the page's "one of the things" covers that | None |
| 31 | Self-check answers 1 to 3 as reworded | Check yourself | supported | Consistent with the page. R10 for flight path data stands | None |
| 32 | Dynamo section 2: "Requirements and assumptions written before the design" | Read or watch next | supported | Section 2.1, "System Assumptions and Requirements" | None |
| 33 | Nothing was watched or listened to; a BBC talk was read in part and is not used on the page | Sources intro | supported | No sentence on the page rests on the BBC talk. The quotation from Lampson and the BBC paragraph are both gone | None |
| 34 | Google rows: no publication date; footers carry 2018 and 2017 copyright lines | Ledger rows 1, 2 | supported | Footers read as stated | None |
| 35 | Workbook row: "full text read; the figures were not seen"; used for "what the example designs" | Ledger row 1 | supported | Round 1 records the closing lines as read. The conclusion was read again here to its end | None |
| 36 | SRE book row: adds "private data shown to another user as worse than an outage" | Ledger row 2 | supported | See claim 10 | None |
| 37 | Dynamo row: "ordinary hardware as a listed requirement; cost as something traded off" | Ledger row 3 | supported | See claim 30 | None |
| 38 | Lampson row: requirement less exactly defined and more likely to change than for an algorithm; quotation and "revisiting decisions" removed | Ledger row 4 | supported | Introduction: "less precisely defined, more complex, and more subject to change" | None |
| 39 | GAO row: a government auditor's account; figures are contract obligations, September 2011 to February 2014; partial read of the summary and the two requirements sections | Ledger row 12 | supported | The figures and dates are in the summary and in the second requirements section | None |
| 40 | Ariane row: "full text read by the fact checker from ESA's scanned copy" | Ledger row 10 | supported with a wording fix | ESA's file has 60 pages, not 35. The board's report ends at "- END -" on report page 14. The 42 pages after it are presentation slides by ESA and CNES (post-accident analysis, corrective measures, plan of action). Round 1 read the report, not the slides | See ledger finding 1 |
| 41 | Discord row lists "keeping history forever" under "Used for" | Ledger row 9 | supported with a wording fix | True of the source, but the retention example was removed. The page no longer says it | See ledger finding 2 |
| 42 | "'Fetching data' and 'changing it' for reads and writes" | Our own reasoning | supported with a wording fix | The page says "reading data or changing it". "Fetching data" appears nowhere on the page | See ledger finding 3 |

## Ledger findings

Access levels match what was read. No claim rests on `model memory` or on a
`secondary summary`. No talk or video is implied to have been watched. The
BBC row was removed along with the only claim that used it, and the page
says so. The ledger is honest. Three rows need tidying.

1. **Ariane row (claim 40).** Replace the access cell with:
   "the board's report (foreword and sections 1 to 4) read in full by the
   fact checker from ESA's scanned copy; the presentation slides that follow
   it in the same file were not read; first read in part from
   [a university-hosted copy](https://csapp.cs.cmu.edu/2e/docs/ariane5rep.html)".
   Nothing on the page relies on the slides.
2. **Discord row (claim 41).** Replace "Used for" with: "Measuring the
   running system; the requirement list; the deletion incident".
3. **Our own reasoning (claim 42).** Replace the last bullet's opening with:
   "'Reading data' and 'changing it' for reads and writes, and the plain
   descriptions of Dynamo, Discord and Healthcare.gov."

Smaller, optional: the second bullet of "Our own reasoning" quotes "would be
costly to undo"; the page now says "is costly to undo".

Reading that goes beyond the log, on this checker's reading of 2026-12-24:
the GAO row could add "the background paragraph on the marketplace and the
paragraph on task order increases with figure 4's labels". The level stays
`partial read`.

## Link findings

All fourteen distinct links on the page resolve and point to what the page
says.

- `gao.gov` again returned HTTP 403 to a plain scripted request and served
  the PDF to a normal fetch. One manual click in a browser before release is
  still worth doing.
- The ESA link is a record page. The report is one click further, under
  "Link to publication", and is a 60-page scan with no text layer.
- No link was added by the diff. The InfoQ link was removed with its row.

## Honesty rules

- **Copied text.** No quotation remains on the page. Nothing is copied.
- **Figures.** Both diagrams are the project's own.
- **Numbers.** No invented numbers. The new figures carry their conditions:
  "more than", the system they refer to, and the years. The ledger gives the
  exact months and says they are contract obligations.
- **Incidents.** Discord is first-party. Ariane and Mars Climate Orbiter are
  official inquiry boards. Healthcare.gov is an audit body, named in the
  sentence. All four meet the standard as now written.
- **A process note, not a page finding.** `.claude/skills/write-page/SKILL.md`
  ("Only first-party accounts") and step 6 of the fact-check skill
  ("incidents are first-party") still carry the old rule. They should be
  brought into line with `docs/writing-standard.md`.

## What could not be checked

- The figures and charts in every source. Figure 4 of the GAO report was
  read only as extracted text labels.
- Pages 19 to 60 of ESA's Ariane file were looked at in a contact sheet to
  identify them as slides. They were not read.
- The report pages of the ESA scan were not read again here. The changed
  Ariane sentence was checked against the university copy, which round 1
  found to agree with the scan.
- Whether `gao.gov` serves the PDF to every reader's browser.
- Claims that round 1 marked supported and the diff left unchanged.

## Fixes that matter most

1. Ariane ledger row: say the report was read in full and the attached
   slides were not.
2. Discord ledger row: drop "keeping history forever".
3. "Our own reasoning": "Reading data", not "Fetching data".
