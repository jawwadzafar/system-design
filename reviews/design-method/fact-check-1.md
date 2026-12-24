# Fact check 1: design-method

Page: `content/foundations/design-method.md`. Date: 2026-12-24.

**Verdict: PASS.**

No claim is `not supported`. The one `could not verify` is a job title that
can be cut with no loss. Every link resolves. The ledger is honest, with five
small corrections. Twelve wording fixes and one gap in the worked example
(claim 60) should be applied before the page is published; each has
replacement text below.

| Verdict | Count |
|---|---|
| supported | 55 |
| supported with a wording fix | 12 |
| not supported | 0 |
| could not verify | 1 |
| own inference (labelled; reasoning holds, except the gap in claim 60) | 15 |
| Total | 83 |

## How the check was done

All 13 ledger sources were downloaded again today with a plain request and
read as extracted text (`w3m`, `pdftotext`). No site refused. The passages
were found in the source text, not in the research notes. The SVG files were
read as text. All arithmetic was redone. The tracker's starting figures were
compared with the published `content/foundations/what-is-system-design.md`,
and the step 4 references with the published
`content/decisions/estimate-load.md`. Nothing was watched or listened to;
figures in the sources were not seen.

## Claims

"Where" names the section. Fixes give exact replacement text.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Designers argue for this; nobody we read measured it | Short version | own inference | Labelled in the ledger ("we cannot show that none exists"). Holds | none |
| 2 | Segment forwards customers' event data; account published 2018 | Why this matters | supported | Post dated July 10, 2018, by Alexandra Noonan | none |
| 3 | First design: a program that took events and put them in a queue | same | supported | "the architecture was simple. There was an API that ingested events and forwarded them to a distributed message queue" | none |
| 4 | Split into one service per destination to isolate faults; worked for a time | same | supported | "the team created a separate service and queue for each destination"; "worked for a time" | none |
| 5 | Services passed 140; shared code drifted between versions | same | supported | "the now over 140 services"; "versions of these shared libraries began to diverge" | none |
| 6 | Three full-time engineers spent most of their time keeping it alive | same | supported | "3 full-time engineers spending most of their time just keeping the system alive" | none |
| 7 | Merged back into one service; listed costs, weaker fault isolation among them | same | supported | "Trade Offs", item 1: "Fault isolation is difficult" | none |
| 8 | Heading: "A part whose running cost nobody re-examined" | same | supported with a wording fix | The post says the cost grew. It does not say nobody re-examined it. The heading states as fact about Segment something the post does not say | `### A part whose running cost kept growing` |
| 9 | Notion's account, 2021; one database had served for five years | same | supported | Published October 6, 2021; "through five years and four orders of magnitude of growth" | none |
| 10 | A clean-up process stalled; the database would stop accepting writes | same | supported | "VACUUM process began to stall consistently"; wraparound, "in which Postgres would stop processing all writes" | none |
| 11 | They split the data across many databases before that happened | same | supported | "480 logical shards evenly distributed across 32 physical databases"; wraparound is described only as a prospect | none |
| 12 | Lesson: split sooner; heavy strain left little freedom in migrating | same | supported | "Shard earlier ... we had to be very frugal with migrations" | none |
| 13 | Footnote: splitting too early can constrain a product before it is well defined | same | supported | Footnote 1: "can constrain the product model before it has been well-defined" | none |
| 14 | "The other waited and nearly ran out of time" | same | supported with a wording fix | The post calls the risk "an existential threat" but gives no measure of how close it came. "Nearly ran out of time" overstates | `The other waited until the change was urgent.` |
| 15 | A method must say when a change is due; a number tells you | same | own inference | Labelled in the ledger. Holds | none |
| 16 | Brooks, 1986 report, argues systems should be grown, not built | The idea | supported | Report dated September 1986; section 5.3: "it is grown, not built. So it must be with our software systems" | none |
| 17 | "Crediting a colleague, Harlan Mills" | same | supported with a wording fix | "Some years ago Harlan Mills proposed". Brooks does not call him a colleague in the sections read | `Crediting Harlan Mills, he says` |
| 18 | Made to run first, even doing nothing useful, then filled in bit by bit | same | supported | "should first be made to run, even though it does nothing useful ... Then, bit by bit it is fleshed out" | none |
| 19 | Going back is cheap; quotation "One always has, at every stage in the process, a working system." | same | supported | "It allows easy backtracking." Quotation is exact | none |
| 20 | Workbook chapter teaches a method named Non-Abstract Large System Design | same | supported | Chapter 12 title and opening | none |
| 21 | Problem statement, requirements, then designs of increasing sophistication until good enough | same | supported | "begin with the problem statement, gather requirements, and iterate through designs that become increasingly sophisticated until we reach a viable solution" | none |
| 22 | Each pass: propose a design, examine strengths and weaknesses | same | supported | "Each iteration defines a potential design and examines its strengths and weaknesses" | none |
| 23 | "Non-abstract": concrete estimates of machines, memory and disk, several times | same | supported | "concrete estimates of resources at multiple steps in the process". "Machines, memory and disk" is the page's gloss of "resources"; the example estimates all three | none |
| 24 | Without it, tempting to design systems that do not translate to the real world | same | supported | "too tempting to create systems that don't quite translate in the real world" | none |
| 25 | Quotation: "The simplest starting point is to consider running our entire application on a single computer." | same | supported | Exact, first line of "One Machine" | none |
| 26 | That design "fails the arithmetic on disk and on memory" | same | supported with a wording fix | It fails on disk write rate, not disk space: "While it is possible to attach 100 TB of disks to a single machine, we'll likely be limited by the machine's ability to read from and write to disk" (2,500 disks for the write rate). Memory: 1,563 machines. A reader will take "disk" as capacity, as in the page's own example | `In its example that design fails the arithmetic on disk writes and on memory.` |
| 27 | Authors say of an unfeasible design that the step was not a waste of time | same | supported | "our one-machine design once again looks unfeasible, but this step hasn't been a waste of time" | none |
| 28 | Loop figure: alt text and SVG text | same | own inference | Both match the eight steps and each other. Both omit step 2 (list the operations), as does the first `learned` line; self-check 1 includes it. Not an error of fact | none required |
| 29 | Bottleneck defined; the loop removes one at a time | same | own inference | Definition is standard; "one at a time" is labelled ours | none |
| 30 | Brooks: impossible to specify a modern software product completely and correctly before versions are built and tried | same | supported | Section 5.2: "really impossible for a client, even working with a software engineer, to specify completely, precisely, and correctly the exact requirements ... before having built and tried some versions" | none |
| 31 | Ousterhout, professor, 2022 podcast: a system of any size cannot be designed up front and come out right; no one can picture every consequence | same | supported | Transcript, 00:02:53: "no human can visualize all of the consequences of a design decision. You simply cannot design a computer system up front — a system with any size — and get it right." Paraphrased on the page, not quoted, which is right for an automatic transcript | none |
| 32 | "He was speaking of modules in a program" | same | supported with a wording fix | In the passage used he says "computer system" and "software". Classes and modules come later, at 00:05:21, on another question | `He was speaking of designing software; applying it to systems of machines is our step.` |
| 33 | A simple design that fails tells you where: "our reading" | same | own inference | Labelled on the page. Holds. See ledger finding 3 | none on the page |
| 34 | Gall's saying, 1975, *Systemantics*; read only on Wikipedia; nothing rests on it | same | supported | Wikipedia quotes it as on the page. No claim on the page depends on it: checked every later use. Wikipedia gives the 1975 title as *General Systemantics*; "credited to" covers this | none |
| 35 | No measurement found that growing beats designing whole | same | own inference | Labelled. None found in any source opened here either | none |
| 36 | "Brooks's own evidence is what he saw his students' teams do" | same | supported with a wording fix | True of his class. But the next sentence cites a paper for large projects: "The same benefits can be realized on large projects as on my small ones {13}" (Boehm's spiral model report). The page drops it | `Brooks's evidence is his students' teams, and one cited paper we did not open.` |
| 37 | Ousterhout: no design at all is wrong too; design until you cannot picture what happens, then build | same | supported | "there's no design at all and that's wrong also"; "up to the point where you really can't visualize what's going to happen anymore. And then you have to build and see" | none |
| 38 | Chapter: in practice its authors bounce between questions | How to do it | supported | "in practice, we bounce around between the questions and phases" | none |
| 39 | arc42: no fixed order, "with one exception" | same | supported with a wording fix | "six core activities, with no fixed order"; then "it takes clear stances: clarify the most important quality requirements before anything else", listed with two other stances. arc42 does not call it an exception | `says its activities have no fixed order, yet says to clarify the most important quality requirements before anything else.` |
| 40 | Step numbers: 1 to 5, "steps 7 and 8", replication as a building-block step | throughout | supported | `docs/topic-map.md` rows 1 to 8 and 14 | none |
| 41 | Vogels, 2006: start from the customer, work back to the minimum set of technology requirements | same | supported | Post dated November 01, 2006: "start with your customer and work your way backwards until you get to the minimum set of technology requirements" | none |
| 42 | Vogels is "Amazon's chief technology officer" | same | could not verify | The title is not in the text of the cited page. Unimportant; cut it | `Werner Vogels of Amazon described in 2006` |
| 43 | Handout: which operations exist, what goes in and out, which change stored data; then what is read and written | same | supported | "API" and "Follow the data" sections | none |
| 44 | Load test defined | same | own inference | A plain definition. Holds | none |
| 45 | Step 4 found no trustworthy general figure for requests one machine serves | same | supported | `estimate-load.md`: "We found no trustworthy general figure" | none |
| 46 | Handout's questions: scariest thing, the defence, "what would a fix cost" | same | supported with a wording fix | "Can improvements be made to the system to prevent the problem, and what would they cost?" The cost asked about is prevention, not repair | `and what would preventing it cost` |
| 47 | Handout wants monitoring designed now; asks if the design is as simple as it could be | same | supported | "Monitoring should be included in the design phase"; "Is it as simple as it could be?" | none |
| 48 | "Count the machines"; "name who does any manual work" | same | supported | Slides: "Final count of machines ... = 90 machines". Reilly: "Operational work: What manual tasks are you adding and who do you expect to do that work?" Both credited in the ledger | none |
| 49 | Handout: calculations are a sanity check; load testing still a necessity | same | supported | "These calculations are a sanity check ... load testing is still a necessity" | none |
| 50 | Figma, 2024: past data and load tests to quantify limits; crucial to predicting runway | same | supported | March 14, 2024: "historical data and load-testing to quantify database scaling limits ... crucial to predicting how much runway we had per shard" | none |
| 51 | The log format | same | own inference | Labelled. Holds | none |
| 52 | Rust requires a written proposal for large changes; template asks why not, and which other designs | same | supported | README: "substantial" changes go through the process. Template: "Why should we *not* do this?"; "What other designs have been considered" | none |
| 53 | Tracker starting figures and targets | Worked example | supported | Match step 1 exactly: 1 million parcels, 10 scans, 20 lookups, 1 second for 99%, accepted scan not lost | none |
| 54 | Every tracker figure is labelled an assumption or supposition | same | supported | Opening sentence, plus "Suppose" on 200 bytes, 4,000 GB, 1,500 a second and the holiday peak; captions and SVG say "figures assumed" | none |
| 55 | Estimate block | same | supported | Redone: 115.7, 231.5, 347, 3,470, 2e9 B, 2 GB, 730 GB | none |
| 56 | Step 4 says compare at the average and at ten times the average | same | supported | `estimate-load.md`, "Average and peak are two numbers" | none |
| 57 | Design 1 block: 5.5 years, 4 times under, 2.3 times over | same | supported | Redone: 5.48, 4.32, 2.31 | none |
| 58 | "The two verdicts differ, so by step 4 the peak is the first thing to find out" | same | supported with a wording fix | Step 4's verdicts are "fits" (over ten times under), "cannot fit" (over ten times over) and "too close to call". At 4.3 times under and 2.3 times over, both are "too close to call", so by step 4's own rule they do not differ. The conclusion still follows from step 4, by its "within ten times, measure" rule | `Both gaps are under ten times, so by step 4 neither is settled; find out the peak first.` |
| 59 | Iteration 1: 2,310 of 3,470 are lookups; first machine takes 1,160 scans | same | supported | Redone; 2,310 + 1,160 = 3,470; both match step 1 | none |
| 60 | Design 2 removes the peak failure | same | own inference: gap | The copy now takes 2,310 lookups a second. The only limit the page gives for one machine is 1,500. The page says to test again but supposes no result, then moves to iteration 2. By the page's own step 6 the peak comparison has not been shown to pass | Replace "Test both machines again, since each has a new limit." with: `Each machine has a new limit, so test again. Suppose the copy serves 3,000 lookups a second and the first machine 2,000 scans: both pass at the peak.` (Any supposed figures above 2,310 and 1,160 will do.) |
| 61 | Replica defined; link to "Should you add read replicas?" | same | supported | Link target exists; title matches; definition agrees with that page | none |
| 62 | Step 1 asked how old an answer may be; link to "How fresh do reads need to be?" | same | supported | Step 1, design questions; link target and title match | none |
| 63 | Each second the copy is behind is 116 scans on average, 1,160 at the peak | same | own inference | Arithmetic holds | none |
| 64 | "forced by 116 against 0"; "116 scans a second at risk" in the alt text and the SVG | same, and `tracker-three-designs.svg` | supported with a wording fix | The number is 116 scans for each second of lag, at the average. The heading, alt text, SVG label and SVG description drop that condition | Heading: `**Iteration 2, forced by 116 a second of lag against 0.**` Alt text and SVG description: `116 scans at risk for each second the copy lags` in place of `116 scans a second at risk`. SVG label: `116 scans at risk per second of lag` |
| 65 | A standby stores each scan before the reply; lookups stay on the other copy | same | own inference | Labelled. Agrees with the published read-replicas page, which says a standby and a busy read replica should not be the same machine | none |
| 66 | Scanners keep and resend scans "as step 1 required"; link to "How do you make a retry safe?" | same | supported | Step 1, answer 6; link target and title match | none |
| 67 | The record block | same | own inference | Labelled. Figures agree with the example | none |
| 68 | Slides tell participants designs will differ, and that is fine | same | supported | "Designs will be different, with different abstractions: that's okay!" | none |
| 69 | Handout's warning on estimates | Where it goes wrong | supported | As claim 49 | none |
| 70 | Notion's footnote; Notion's main lesson | same | supported | As claims 12 and 13 | none |
| 71 | Reilly, 2019: designs arrived for review very polished; author invested, major changes unwelcome | same | supported with a wording fix | True of one forum, where authors presented to the whole organisation: "It's intimidating to present in front of your entire organization. Engineers weren't willing to bring RFCs until they were very polished". The page drops the condition | `says designs reached its organisation-wide review very polished.` |
| 72 | Rust: proposals not candid about drawbacks or alternatives are poorly received; Squarespace added an alternatives section | same | supported | README: "disingenuous about the drawbacks or alternatives tend to be poorly-received". Reilly: "we added a few sections ... Alternatives Considered/Prior Art: List the other approaches you considered and why they didn't work" | none |
| 73 | "Two things change at once"; "the steps are run once, in order" | same | own inference | Labelled. Holds. The second has source support; see ledger finding 4 | none on the page |
| 74 | Self-check 1 | Check yourself | own inference | Matches the eight steps | none |
| 75 | Self-check 2: 150 a second; 2,000 ÷ 150 is about 13 | same | supported | Redone: 13.3. Over ten times under, so "fits" by step 4 | none |
| 76 | Self-check 3 | same | own inference | Matches step 5 of the method | none |
| 77 | Chapter 12: about 25 minutes; one machine to several data centres; read in full | Read next | supported | About 5,400 words; last design is "Multidatacenter" | none |
| 78 | Handout: 7 pages; a checklist | same | supported | 7 pages in the PDF | none |
| 79 | Brooks sections 5.2 and 5.3, about two pages | same | supported | About 85 lines of text | none |
| 80 | Figma: "A design changed in steps, each timed by a measured limit" | same | supported with a wording fix | The post says limits were measured to predict runway and set priorities. It does not say each step was timed that way | `A design changed in steps, timed by measured limits.` |
| 81 | "Nothing was watched or listened to. Figures ... were not seen." | Sources | supported | Agrees with both research logs | none |
| 82 | One-machine limits come from step 4; 4,000 GB is that page's figure | Sources | supported | `estimate-load.md`: "a disk of 4,000 GB" | none |
| 83 | Tracker SVG: 3,470, 1,500, design names, "figures assumed" | `tracker-three-designs.svg` | supported | Agree with the page. The 116 label is claim 64 | none |

## The points the writer asked about

- **Workbook chapter.** The "waste of time" phrase and the one-machine quote
  are in the source as the page has them (claims 25, 27). The failure is on
  disk write rate and memory, not disk space (claim 26).
- **Ousterhout.** Every use is a paraphrase, none a quotation. The ledger
  says the transcript is automatically generated and read in part. One scope
  sentence needs the fix in claim 32.
- **Segment and Notion.** The facts are right. Two phrases go beyond the
  posts: the heading (claim 8) and "nearly ran out of time" (claim 14).
- **Gall's law.** Appears once, as a saying, marked as read on Wikipedia
  only. No claim rests on it.
- **Argued, not measured.** Said in the short version, in a heading and in
  the ledger. Claim 36 should be fixed so Brooks's evidence is fully stated.

## Ledger findings

Access levels in all 13 rows match the research logs. Nothing on the page
rests on `model memory` or `secondary summary`. No talk is implied to have
been watched. I did not read any source more fully than the log records, so
no level is raised.

1. **SE Radio row.** "(year from the address)" can go: the page itself is
   dated July 12, 2022. Fix: `2022 (page dated 12 July 2022; confirmed by
   the fact checker)`.
2. **Vogels row.** No change, but the job title in the body is not on the
   cited page (claim 42).
3. **Own reasoning, second bullet.** "The chapter says only that the step
   was not wasted" is not accurate. It goes on: "We've discovered valuable
   information about how to reason about the constraints of the system and
   its initial requirements." Fix: `The chapter says the step was not
   wasted, because it taught how to reason about the system's constraints;
   it names no single limit.`
4. **Own reasoning, eighth bullet.** "The steps are run once, in order" is
   listed as ours, but the chapter supports it: "we bounce around between
   the questions and phases" and "each iteration revealed new requirements".
   Fix: add `; the Google chapter says each iteration revealed new
   requirements` to that bullet, and to the chapter's row.
5. **Own reasoning, third bullet.** Follows claim 32. Fix: `Carrying
   Ousterhout's remarks from software design to systems of machines.`
6. **Brooks row.** Follows claim 36. Fix: `his evidence being his own
   classes and one cited paper, not opened`.
7. **Stated as a source's but ours.** Five phrases, all fixed above: "nobody
   re-examined" (8), "nearly ran out of time" (14), "a colleague" (17),
   "modules in a program" (32), "with one exception" (39).

Honesty rules: two quotations, both short, marked and exact. No copied
figures. No invented numbers: every tracker number is labelled assumed. Both
incident accounts are first-party.

## Link findings

All 15 external links and all internal links resolve and point to what the
page says. Two redirect:

- The Segment link now lands on the same article on twilio.com. Add to the
  ledger row: `(now served from twilio.com)`.
- The Rust template link redirects from the `master` branch to `main`. It
  works; the address can be updated.

All internal links (`what-is-system-design.md`, five pages under
`../decisions/`, both SVG files) exist, and the link text matches each
target's title.

## What I could not check, and why

- Vogels's job title: not on the cited page (claim 42).
- Brooks's reference 13 (Boehm): cited by Brooks, not opened by anyone.
- *Systemantics* itself: not opened; the page says so.
- The audio of the Ousterhout interview: not heard; the page says so.
- Figures and diagrams inside the sources: not seen; the page says so.
- Whether any measurement of iterative against up-front design exists
  anywhere: cannot be shown; the page says so.

## Note outside the verdict

Prose above "Sources" is 2,541 words by my count, against a limit of 2,600.
The fixes above add about 25 words net, most of them in claim 60.
