# Fact check 1: what-is-system-design

Page: `content/foundations/what-is-system-design.md`. Date: 2026-12-24.

**Verdict: FAIL.**

One claim is `not supported` as worded (claim 17). Its fix is a one-sentence
replacement, given below, plus the matching line in the ledger. Twelve other
claims need wording fixes. Nothing else blocks.

| Verdict | Count |
|---|---|
| supported | 52 |
| supported with a wording fix | 12 |
| not supported | 1 |
| could not verify | 1 |
| own inference (labelled, reasoning holds) | 13 |
| Total | 79 |

## How the check was done

Every one of the 16 cited sources was downloaded again with a plain request
and read as extracted text (`pdftotext`, `w3m`). All 16 answered 200 with no
redirect and no refusal. The research notes were used only to find passages.
No video or audio was played. Figures inside the sources were not seen. The
two SVG files were read as text and checked against `content/topic-map.json`.

## The fixes that matter most

1. **Claim 17, blocking.** "In both accounts the code did what it was written
   to do." Meta's account says a bug in its audit tool let the command through,
   and the page itself says so two paragraphs earlier. Replace with:
   "In both accounts the part that made the failure large worked as designed."
   Change the matching ledger line (see Ledger findings).
2. **Claim 51.** The three "rules" are three tenets that Hamilton credits to
   Bill Hoffman. Replace "The first of Hamilton's three rules for large
   services is to expect failures." with: "The first of three tenets Hamilton
   credits to Bill Hoffman is to expect failures."
3. **Claim 59.** Nygard says "one of the hardest things", not the hardest.
   Replace "says the hardest thing to keep" with "says one of the hardest
   things to keep".
4. **Claim 31.** The paragraph promises three meanings of reliability and
   states two. Replace "AWS lists availability separately." with: "AWS means
   doing the intended job correctly whenever expected, and lists availability
   separately."
5. **Claims 18 and 67.** Two near-verbatim strings carry no quotation marks.
   Mark them (wording below).

## Claims

"Where" gives the section. Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | System design is deciding how a system is put together; a design is the decisions with reasons | Short version, summary, `learned` | own inference | Labelled in the ledger ("The handbook's definition of system design"). No source read defines the term; holds | None |
| 2 | "Each choice buys one quality and pays with another" | Short version, line 26 | supported with a wording fix | Matsudaira 1.1: the principles "can be at odds with one another". AWS Definitions: security and operational excellence are "generally not traded-off against the other pillars". Neither says every choice trades | "Most choices buy one quality and pay with another" |
| 3 | Code signals its own errors, a structural decision does not; three places consequences show | Why this matters, lines 35 to 38 | own inference | Labelled in the ledger. Holds as a contrast. "Code tells you when it is wrong" is stated without limit | Optional: "Code often tells you when it is wrong" |
| 4 | *Software Engineering at Google* names the differences as time, scale and the trade-offs at play | Lines 38 to 40 | supported | Ch. 1 opening: "three critical differences between programming and software engineering: time, scale, and the trade-offs at play" | None |
| 5 | AWS published an account of a 2020 Kinesis failure | Line 44 | supported | AWS summary, headed "November, 25th 2020" | None |
| 6 | Each server in the fleet that receives requests kept OS threads for every other server in that fleet | Lines 45 to 46 | supported | "each front-end server creates operating system threads for each of the other servers in the front-end fleet". The front-end "handles authentication, throttling, and request-routing" | None |
| 7 | Threads one server needed grew in step with the number of servers | Lines 46 to 47 | supported | "the total threads each server must maintain is directly proportional to the number of servers in the fleet" | None |
| 8 | A relatively small addition took every server over the thread limit in the OS configuration | Lines 49 to 50 | supported | "a relatively small addition of capacity"; "caused all of the servers in the fleet to exceed the maximum number of threads allowed by an operating system configuration" | None |
| 9 | They could no longer build the data they use to route requests | Lines 50 to 51 | supported | "cache construction was failing to complete and front-end servers were ending up with useless shard-maps that left them unable to route requests" | None |
| 10 | AWS calls the added servers the trigger and not the root cause | Lines 51 to 52 | supported | "The trigger, though not root cause, for the event was a relatively small addition of capacity" | None |
| 11 | Meta published an account of Facebook's 2021 outage | Line 56 | supported | Engineering at Meta, posted 5 October 2021, by Santosh Janardhan | None |
| 12 | A maintenance command cut every connection between data centres; a bug in a checking tool let it through | Lines 56 to 58 | supported | "unintentionally took down all the connections in our backbone network"; "a bug in that audit tool prevented it from properly stopping the command" | None |
| 13 | The servers that turn names into addresses were designed to stop announcing themselves when they could not reach the data centres | Lines 60 to 62 | supported | "To ensure reliable operation, our DNS servers disable those BGP advertisements if they themselves can not speak to our data centers". The advertisements are of the name servers' own addresses, so "announcing themselves" is fair | None |
| 14 | "That normally means one site has a bad connection" | Line 62 | supported with a wording fix | The post says only "since this is an indication of an unhealthy network connection". "Normally" and "one site" are the page's reading | "That is taken as a sign of an unhealthy connection." |
| 15 | With every connection gone all withdrew at once; running but unreachable | Lines 62 to 64 | supported | "making these locations declare themselves unhealthy and withdraw those BGP advertisements"; "unreachable even though they were still operational" | None |
| 16 | Repair slow; data centres hard to get into, for security; the author judges the slower recovery worth it | Lines 66 to 68 | supported | "They're hard to get into"; "I believe a tradeoff like this is worth it — greatly increased day-to-day security vs. a slower recovery from a hopefully rare event" | None |
| 17 | "In both accounts the code did what it was written to do." | Line 70 | **not supported** | Meta's post reports "a bug in that audit tool". That code did not do what it was written to do. True of Kinesis; true of Meta only for the withdrawal rule and the access hardening | "In both accounts the part that made the failure large worked as designed." |
| 18 | Hamilton, 2007: "his teams had long believed that 80% of operations issues originate in design and development" | Lines 70 to 73 | supported with a wording fix | "We have long believed that 80% of operations issues originate in design and development" (opening of "Overall Application Design"). The paper has one author and says "we"; "his teams" is the page's gloss. The words after "believed" are verbatim and unmarked | "wrote: 'We have long believed that 80% of operations issues originate in design and development.'" |
| 19 | He offers it as a belief, not a measurement | Line 73 | supported | The sentence is "We have long believed"; the paper gives no data for it | None |
| 20 | Fowler: "architecture" is overloaded; reviewers of his book were uncomfortable defining it | Lines 79 to 81 | supported | "'architect' and 'architecture' are terribly overloaded words"; "everyone who reviewed it agreed ... Yet we all felt uncomfortable defining the word" | None |
| 21 | The standard on describing architecture, as quoted on its website: elements, relationships, principles of design and evolution | Lines 84 to 86 | supported | iso-architecture.org, definition 3.2: "embodied in its elements, relationships, and in the principles of its design and evolution" | None |
| 22 | Johnson, quoted by Fowler: the understanding a system's expert developers share; "Architecture is about the important stuff. Whatever that is." | Lines 87 to 89 | supported | "the expert developers working on that project have a shared understanding of the system design"; the quotation matches word for word and sits inside Johnson's quoted message | None |
| 23 | "What is hard to change. Johnson again, through Fowler: the decisions you wish you could get right early." | Lines 90 to 91 | supported with a wording fix | Johnson's words are the decisions "you wish you could get right early in a project". "Hard to change" is Fowler's step from it: "things that people perceive as hard to change" | Append: "Fowler adds: because people see them as hard to change." |
| 24 | The handbook's use of system design, requirement, constraint, architecture | Lines 93 to 98 | own inference | Labelled on the page ("That is our choice of words") and in the ledger | None |
| 25 | Lampson, 1983: "There probably isn't a 'best' way to build the system, or even any major part of it" | Lines 102 to 104 | supported | Section 1, word for word. Footnote 1: SOSP, Operating Systems Review, October 1983 | None |
| 26 | Avoiding a terrible way matters more | Line 104 | supported | "much more important is to avoid choosing a terrible way" | None |
| 27 | Matsudaira: adding servers buys capacity and costs manageability | Lines 107 to 109 | supported | 1.1: adding servers "can come at the price of manageability (you have to operate an additional server) and cost" | None |
| 28 | Conflicting qualities are one reason there is no best design | Lines 106 to 107 | own inference | Labelled in the ledger. Holds | None |
| 29 | Three lists were read and they do not agree | Lines 113 to 115 | supported | Compare claims 30 to 32 | None |
| 30 | In the standard, reliability is specified functions under specified conditions for a specified time, with availability as a part | Lines 116 to 118 | supported | Portal: "performs specified functions under specified conditions for a specified period of time"; Availability is listed as a sub-characteristic. The page says this is a portal's rendering | None |
| 31 | "Reliability has three meanings ... AWS lists availability separately." | Lines 115 to 118 | supported with a wording fix | True: AWS has a reliability pillar and a separate term "Availability". But the paragraph never states AWS's meaning, so only two of the three meanings appear. AWS: "perform its intended function correctly and consistently when it's expected to" | "AWS means doing the intended job correctly whenever expected, and lists availability separately." |
| 32 | Matsudaira: the same data comes back and what is written persists | Lines 118 to 119 | supported | "a request for data will consistently return the same data ... if something is written to the system, or stored, it will persist" | None |
| 33 | Load is the work arriving | Lines 121 to 122 | own inference | Labelled in the ledger | None |
| 34 | Table, reliability | Line 126 | supported | Paraphrases AWS (claim 31). Ledger says so | None |
| 35 | Table, availability: "The share of time it is working and reachable" | Line 127 | own inference | "Share of time" is step 2's wording (`requirements-first`, "Availability is the share of time a system is working"). "Working and reachable" follows the portal's "operational and accessible". Labelled in the ledger | None |
| 36 | Table, durability: "Data, once stored, is not lost" | Line 128 | own inference | AWS's definition is wider: "remain functional over time, even when unexpected events occur", with storage "without data loss" as the example. The ledger says it is narrowed. Labelled | None |
| 37 | Table, performance | Line 129 | supported | Portal: "within specified time and throughput parameters and is efficient in the use of resources" | None |
| 38 | Table, scalability | Line 130 | supported | AWS: "ability to grow to accommodate an increase in demand". Matsudaira: "the effort required to increase capacity" | None |
| 39 | Table, maintainability | Line 131 | supported | Portal: "modified to improve it, correct it or adapt it", with "effectiveness and efficiency" | None |
| 40 | Table, operability | Line 132 | supported | Matsudaira, manageability: "ease of diagnosing and understanding problems", "ease of making updates", "how simple the system is to operate". The ledger says the name is ours. Note: the portal uses "Operability" for something else (ease of use of an interface); no conflict on the page | None |
| 41 | Table, security: "Only those entitled to can read or change it" | Line 133 | own inference | Labelled in the ledger as our wording. Consistent with the portal's confidentiality and integrity | None |
| 42 | Table, cost | Line 134 | supported | Matsudaira: "Cost is the total cost of ownership", including developer time and operational effort | None |
| 43 | SRE book: 100% is the wrong reliability target for nearly everything, since users cannot tell the difference | Lines 136 to 138 | supported | "100% is the wrong reliability target for basically everything"; "no user can tell the difference between ... 100% available and 99.999% available" | None |
| 44 | No source read maps the field; the order is ours | Line 142 | own inference | Labelled on the page | None |
| 45 | Five stages and step ranges: 1 to 8, 9 to 20, 21 to 47, 48 to 64, 65 to 72 | Alt text, `five-stages.svg` (visible text, title, desc) | supported | `content/topic-map.json` has 8, 12, 27, 17 and 8 pages in that order, which gives exactly these ranges. Alt text, SVG text and SVG description agree | None |
| 46 | Step numbers named in the text: 2, 3, 4, 5, 6, 7, 8, blocks 9 to 20, strategies 48 to 64 | How to do it | supported | Topic map order: requirements-first 2, choose-slos 3, estimate-load 4, reversible-or-not 5, design-method 6, write-it-down 7, draw-a-system 8 | None |
| 47 | "Step 2 covers these too" (money, people, time, law, existing systems) | Line 169 | supported with a wording fix | Step 2's "Limits" fact covers "money, people, skills and other systems". It does not treat time or law; its ledger says no legal case was found | "Step 2 covers limits too." |
| 48 | The Google engineering book: such decisions are often based on imprecise estimates of time and growth | Lines 170 to 171 | supported | "often based on imprecise estimates of time and growth" | None |
| 49 | Hohpe: a choice you can put off is worth more the more uncertain things are | Lines 172 to 174 | supported | Transcript, "Architects Sell Options": "if you can defer a decision, that has value"; "The more uncertainty there is, the more volatility there is, the more valuable these options become" | None |
| 50 | Bezos, letter for 2015: nearly irreversible decisions deserve slow care; the reversible majority should be made quickly | Lines 175 to 178 | supported | "irreversible or nearly irreversible ... made methodically, carefully, slowly"; "most decisions aren't like that"; "should be made quickly" | None |
| 51 | "The first of Hamilton's three rules for large services is to expect failures." | Lines 181 to 182 | supported with a wording fix | "Bill Hoffman [6] contributed ... a set of three simple tenets"; "1. Expect failures." The source calls them tenets and credits Hoffman | "The first of three tenets Hamilton credits to Bill Hoffman is to expect failures." |
| 52 | Fowler's schema example | Lines 188 to 191 | supported | "you must get the database schema right early on because it's hard to change"; Pramod Sadalage "devised a system that let us change the database schema (and migrate the data) easily"; "no longer architectural" | None |
| 53 | Johnson's warning: make everything changeable and the system becomes very complex | Lines 192 to 193 | supported | "making everything easy to change makes the entire system very complex" | None |
| 54 | Making a decision cheaper to undo is one answer to question 5 | Lines 191 to 192 | own inference | Labelled in the ledger. Holds; Fowler says the architect's task is to "eliminate irreversibility" | None |
| 55 | The standard keeps architecture (abstract) apart from its description (artefact) | Lines 198 to 199 | supported | "an architecture is abstract — not an artifact. The Standard uses another term, architecture description, to refer to artifacts" | None |
| 56 | Ubl: informal documents written before coding, recording the high-level approach and key decisions with emphasis on trade-offs | Lines 202 to 205 | supported | "relatively informal documents ... before they embark on the coding project"; "high level implementation strategy and key design decisions with emphasis on the trade-offs" | None |
| 57 | The first function he lists is finding design problems while change is cheap | Lines 205 to 206 | supported | First bullet: "Early identification of design issues when making changes is still cheap." | None |
| 58 | No trustworthy figure found for how much cheaper | Lines 206 to 207 | supported | None of the sources opened gives one | None |
| 59 | Nygard, 2011: "the hardest thing to keep over a project's life is the motivation behind a decision" | Lines 209 to 210 | supported with a wording fix | "One of the hardest things to track during the life of a project is the motivation behind certain decisions." Dated November 15, 2011. The research notes also dropped "one of" | "says one of the hardest things to keep over a project's life is the motivation behind a decision" |
| 60 | Without it a newcomer can only accept or change the decision blindly | Lines 211 to 212 | supported | "only two choices: 1. Blindly accept the decision. 2. Blindly change it." | None |
| 61 | Parcel arithmetic: 1,000,000 × 10 = 10,000,000; 24 × 60 × 60 = 86,400; 10,000,000 ÷ 86,400 ≈ 116; 20,000,000 ÷ 86,400 ≈ 231 | Lines 230 to 233 | supported | Redone: 115.74 and 231.48. Both round as stated. 1,000,000 × 20 = 20,000,000 | None |
| 62 | Every parcel-tracker figure, limit and design question is assumed | Lines 219 to 262 | own inference | Labelled on the page, in both captions and in the ledger | None |
| 63 | `parcel-tracker.svg`: about 10 million scans and 20 million lookups a day, figures assumed | SVG text, alt text | supported | Matches claim 61 and the alt text | None |
| 64 | Link titles "How fresh do reads need to be?" and "How do you make a retry safe?"; step 4 gives a method for peaks | Lines 238 to 258 | supported | Titles match the target files. `estimate-load` has "Average and peak are two numbers" | None |
| 65 | "The later foundation pages design, write down and draw this tracker." | Lines 261 to 262 | could not verify | Steps 6, 7 and 8 are not written. This is a promise, not a fact. Unimportant to the page's argument | Keep only if `docs/status.md` records that steps 6 to 8 must use the parcel tracker; otherwise cut the sentence |
| 66 | Bezos: large organisations apply the heavy process to reversible decisions too, and become slow | Lines 270 to 272 | supported with a wording fix | "there seems to be a tendency to use the heavy-weight Type 1 decision-making process on most decisions ... The end result of this is slowness". A tendency, not a flat fact | "Bezos warns that large organisations tend to apply the heavy process to reversible decisions too, and become slow." |
| 67 | Fowler's rule of thumb on an architect's value | Lines 272 to 273 | supported with a wording fix | "an architect's value is inversely proportional to the number of decisions he or she makes". The page has these 15 words verbatim with no quotation marks | "Fowler's rule of thumb: 'an architect's value is inversely proportional to the number of decisions he or she makes'." |
| 68 | Ubl: a document with no alternatives is an implementation manual, and you should write the code instead | Lines 274 to 276 | supported with a wording fix | "without going into trade-offs, alternatives, and explaining decision making ... it would probably have been a better idea to write the actual program right away". Trade-offs come first, and it is "probably", not "should" | "Ubl says a document with no trade-offs or alternatives is an implementation manual, and writing the code would probably have been better." |
| 69 | Matsudaira: investing in scaling ahead of need is generally not a smart business proposition, though some forethought saves substantial time later | Lines 279 to 281 | supported | 1.2: "Investing in scaling before it is needed is generally not a smart business proposition; however, some forethought into the design can save substantial time and resources" | None |
| 70 | Brooks, 1986 report: software has no natural picture; a diagram is several graphs laid over one another | Lines 282 to 284 | supported | TR86-020, September 1986, 2.4: "no ready geometric representation"; "not one, but several, general directed graphs, superimposed one upon another" | None |
| 71 | Self-check 1 | Lines 292 to 296 | own inference | Restates claims 1 and 24. Consistent with the page | None |
| 72 | Self-check 2: reversible decisions "made quickly by one or two people" | Lines 303 to 304 | supported with a wording fix | Bezos: "by high judgment individuals or small groups". "One or two people" is narrower than the source | "Reversible ones are made quickly by one person or a small group." |
| 73 | Self-check 3: look for a per-server cost that grows with the fleet and a fixed limit | Lines 313 to 316 | own inference | Labelled in the ledger as generalised from Kinesis. Consistent with claims 6 to 10 | None |
| 74 | Fowler, "Who Needs an Architect?": 3 pages, IEEE Software, 2003 | Read next, ledger | supported | The PDF has 3 pages; footer "July/August 2003 IEEE SOFTWARE" | None |
| 75 | Meta post: short, read in full | Read next | supported | About 1,000 words of body text; the research log records a full read | None |
| 76 | Ubl: the page says 11 minutes | Read next | supported | "11 minute read" on the page; "Published 06 Jul 2020" | None |
| 77 | Lampson: 27 pages; differs from designing an algorithm | Read next | supported | The PDF has 27 pages; section 1 opens "Designing a computer system is very different from designing an algorithm" | None |
| 78 | Hohpe, "Thinking Like an Architect": 49:33, with a transcript | Read next | supported | The InfoQ page shows the title, "49:33" and a "Transcript" section | None |
| 79 | Ledger dates and venues: LISA 2007; Nygard 2011; Kinesis 2020; Janardhan 2021; Brooks 1986; Lampson 1983 | Sources | supported | Each confirmed on the source as cited in the rows above. The Hamilton PDF sits under the LISA '07 path on the USENIX site | None |

## Ledger findings

- **Access levels match the research log** for all 16 rows. No claim rests on
  a source at `model memory` or `secondary summary`. No talk is implied to
  have been watched: the page says "not watched" in both places and "Nothing
  was watched or listened to".
- **Fix the own-reasoning line that mirrors claim 17.** Replace "That in both
  incidents the code did what it was written to do." with "That in both
  incidents the part that made the failure large worked as designed. Meta's
  account also reports a bug in an audit tool." Keep the rest of that bullet.
- **Hamilton row.** "Used for" should read: "The 80% belief, as a belief;
  expect failures, the first of three tenets he credits to Bill Hoffman".
- **Hohpe row: the event and year can now be stated.** The InfoQ page itself
  carries the topic tag "QCon London 2024" and the date "Aug 15, 2024" under
  "Recorded at". Replace "(event and year not confirmed)" with "(InfoQ page
  tagged QCon London 2024, dated 15 August 2024; confirmed by the fact
  checker)". The access level stays `partial read`: I read only the options
  passage and the page header.
- **42010 row.** The page read says the wording changed "between the 2000 and
  2011 editions", so the definition quoted is from the 2011 edition or later.
  "Its edition is not confirmed" may stay, or become "the page refers to a
  2011 edition".
- **SRE row.** The chapter page footer reads "Copyright © 2017 Google, Inc.";
  the text says "as of this writing (early 2016)". "Year not confirmed" is
  honest; either date may be added.
- **Ubl row.** The page shows "Published 06 Jul 2020"; the year may be added.
- **Fuller reads by the fact checker**, none of which changes a level: the
  whole Meta post; the whole AWS Definitions page; both parts of the ISO 25000
  portal page; the whole of the 42010 "Defining architecture" page; Fowler's
  column apart from the opening anecdote; the Kinesis summary's first six
  paragraphs.

## Honesty rules

- **Unmarked verbatim strings.** Two are long enough to need quotation marks:
  Fowler's rule of thumb (claim 67) and Hamilton's 80% sentence (claim 18).
  Three shorter ones are borderline and may stay: "often based on imprecise
  estimates of time and growth" (9 words), "generally not a smart business
  proposition" (6 words), "the trade-offs at play" (4 words).
- **No copied figures.** Both diagrams are the project's own.
- **No invented numbers.** The only numbers are the parcel figures, labelled
  as assumed in the text, both captions and the ledger; the 80%, attributed
  and qualified; 100%, attributed; and the step ranges, which match the topic
  map.
- **Incidents are first-party.** Both accounts are the operator's own.

## Link findings

- All 16 external links answered 200 at the address given, with no redirect,
  and each points to what the page says it does. The five "Read or watch
  next" links repeat ledger links.
- Internal links resolve: `../decisions/requirements-first.md`,
  `../decisions/estimate-load.md`, `../decisions/how-consistent.md`,
  `../decisions/idempotency.md`, and both image files.
- Steps 3 and 5 are mentioned in words without a link. That is correct: those
  files do not exist yet.

## What I could not check, and why

- **Claim 65.** Steps 6, 7 and 8 are unwritten, so the promise that they use
  the parcel tracker cannot be checked.
- **The texts of ISO/IEC/IEEE 42010 and ISO/IEC 25010.** Paid standards, not
  opened. The page says so and cites the website and the portal as such.
- **Whether the "Whatever that is" quotation is Johnson's exact mailing-list
  wording.** Checked only as Fowler reproduces it, which is what the page
  claims.
- **The Hohpe talk as spoken.** Only the transcript text on the InfoQ page was
  read. The video was not played.
- **`minutes: 12` in the front matter.** Not measured.
