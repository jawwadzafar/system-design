# Fact check 2: write-it-down

Page: `content/foundations/write-it-down.md`. Date: 2026-12-24.
Scope: the changes in `reviews/write-it-down/changes-after-round-1.diff`
only. Unchanged text was not checked again.

**Verdict: PASS.**

No claim is `not supported`. Nothing unverifiable is left unlabelled. The
claim that failed round 1 (where Open GI keeps its records) is resolved
against the transcript. Every round 1 replacement was applied as worded.
Three bullets in "Our own reasoning" still need a wording fix (ledger
findings 1 to 3): two credit the project with something a listed source
states, or describe a source loosely, and one no longer matches the page.
Each fix is exact replacement text. They do not need another round.

| Verdict | Count |
|---|---|
| supported | 22 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference, labelled, reasoning holds | 4 |
| own inference, labelled, ledger wording needs a fix | 2 |
| Total | 28 |

## How the check was done

Nine sources were downloaded again today with a plain request and read as
extracted text (`w3m`, or the raw Markdown): the InfoQ transcript of the
Open GI talk, Oxide RFD 1, Nygard, Fowler, the AWS process page, Reilly's
Squarespace post, Ubl, the Rust template and the Go template. No site
refused. Passages were found in the source text, not in the research
notes. The tracker figures were compared with the published
`content/foundations/design-method.md` and
`content/foundations/what-is-system-design.md`, and the arithmetic was
redone. Nothing was watched or listened to.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | Open GI "moved them from wiki pages to work items in its work-tracking tool" | The idea, last paragraph | supported | Transcript, section on decision records: "We started with wiki pages, but moved to work items for better management." Questions, first answer, Stojmilova: "They are work items ... we are using Azure DevOps and you can just search as any other work item." Hunter: "We use Azure DevOps". The page no longer says anything about a repository, which is right: the speaker says "we are keeping ours in a repository" in the same answer, and the transcript does not say what she means by it | none |
| 2 | Reviewers, "a wider and often more senior group" (round 1 claim 19) | The idea | supported | Applied as worded. Ubl: "a wider audience"; "an often very senior engineering audience" | none |
| 3 | "In practice, he adds, changes often go into new documents; he advises linking to them" (round 1 claim 22) | The idea | supported | Applied as worded. Ubl: "In practice we humans are bad at updating documents, and ... changes are often isolated into new documents"; "Links to such amendments from the original doc can be immensely helpful" | none |
| 4 | Fowler's reason; the host's point; "That last step is ours" (round 1 claim 30) | The idea | supported | Applied as worded. Fowler: "That way we have a clear log of decisions and how long they governed the work." | none |
| 5 | Fowler: at hand for those working on the code "and, in plain markup, can be read and compared like code" (round 1 claim 32) | The idea | supported | Applied as worded. Fowler: "written in a lightweight markup language ... so they can be easily read and diffed just like any code" | none |
| 6 | AWS "opens the meeting with 10 to 15 minutes of reading" (round 1 claim 44) | How to do it, step 5 | supported | Applied as worded. AWS: "start with a dedicated time slot to read the ADR. On average, 10 to 15 minutes should be enough" | none |
| 7 | "All four outlines we compared" (round 1 claim 54) | The eight parts, row 4 | supported | Applied as worded. The ledger bullet on the same point was not brought into line: ledger finding 3 | none on the page |
| 8 | Status "proposed, accepted, deprecated or superseded" (round 1 claim 62) | The five parts | supported | Applied as worded. Nygard: "proposed", "accepted", and "'deprecated' or 'superseded' with a reference to its replacement" | none |
| 9 | "Fowler asks for them too, and adds the changes that should make the team look again" (round 1 claim 65) | The five parts | supported | Applied as worded. Fowler: "list all the serious alternatives that were considered"; "any changes in the product context that should trigger the team to reevaluate" | none |
| 10 | "most carried over ... The rollout, the review and the later load test are new, and assumed too" (round 1 claim 67) | Worked example | supported | Applied as worded. Agrees with steps 1 and 6 | none |
| 11 | Ubl's example is "The system shouldn't crash" (round 1 claim 80) | Where it goes wrong | supported | Applied as worded. Ubl's words, with a straight apostrophe for his curly one | none |
| 12 | "Nygard says nobody reads large documents" (round 1 claim 82) | Where it goes wrong | supported | Applied as worded. Nygard: "Nobody ever reads large documents, either." | none |
| 13 | arc42 row now "(undated)" (round 1 claim 99) | Sources | supported | Applied. The statement that could not be verified is gone | none |
| 14 | Ubl's test: the solution is ambiguous "when the problem or the solution is complex. If only one solution is sensible, the document adds little" | Why this matters; step 1; self-check 2 | supported | Ubl: "ambiguous-because of problem complexity or solution complexity, or both. If it is not, then there is little value"; and, where the solution is "so obvious as to mean there were no trade-offs", write "the actual program right away". "Only one solution is sensible" is a fair paraphrase of "not ambiguous" | none |
| 15 | Oxide "keeps its documents in a repository" | How to do it, step 4 | supported | RFD 1: "a permanent repository for more established ones"; "There is a prototype script in this repository"; "Push your changes to your RFD branch in the RFD repo"; a pull request "to merge your branch ... into the master branch" | none |
| 16 | The Go language project opens its template with an abstract | How to do it, step 2 | supported | Go template: "## Abstract" is the first section. The claim about a brief issue first was cut, and the README was dropped from the ledger row with it | none |
| 17 | "A decision is a change to the design that something forced: one entry of step 6's log" | How to do it, step 7 | own inference | Labelled in the ledger. No listed source states it. Nygard's test is different, as the ledger says: "'architecturally significant' decisions: those that affect the structure, non-functional characteristics, dependencies, interfaces, or construction techniques". AWS gives the same list as Nygard. Fowler gives no test. The reasoning holds: it matches the two entries of step 6's log | none |
| 18 | "A rejected alternative is an option inside a record, not a record of its own" | same | own inference | Labelled. No source states the negative half. It is consistent with MADR's "Considered Options" and Fowler's "all the serious alternatives". AWS keeps a rejected record, in the state Rejected, but that is a rejected proposal, not a rejected alternative; the page does not confuse them | none |
| 19 | "Write it at the top of the document that was reviewed" | How to do it, step 6 | own inference | Labelled. No source states it. AWS records the outcome as the state of the record itself, which the ledger says | none |
| 20 | "A later decision that needs no document is reviewed as a record, which is what the status 'proposed' is for" | How to do it, step 7 | own inference | The route (a record reviewed with no design document) is the page's, labelled. But what "proposed" means is stated by two listed sources. Fowler: "'proposed' while it is under discussion". AWS: "ADRs in the Proposed state are ready for review." The ledger lists the point as ours. Ledger finding 1 | ledger only |
| 21 | "The approvers of step 4 still give the answer; the room informs it" | How to do it, step 5; The review | own inference | Labelled, and it holds as the page's own rule. The ledger says "how they combine is our reading", but Squarespace does say how they combine: "After the review, we add Architecture Review as an approver on the RFC, with a link back to the notes from the meeting", and "We aim to find rough consensus in our decision". The room decides and becomes an approver. Ledger finding 2. On the page the sentence follows three sentences about Squarespace, and "still" reads as that company's practice | Page: `In our version the approvers of step 4 give the answer; the room informs it.` Ledger: finding 2 |
| 22 | New lines in the outline: 10 scans and 20 lookups for each parcel; 200 bytes a scan; one machine supposed to serve 3,000 requests a second and hold 4,000 GB; a standby as a further copy that answers no lookups; the three alternatives with "Rejected" and their reasons; a day of scans is about 10,000,000 | Worked example, outline | supported | Step 1: 10,000,000 scans a day; "20 lookups". Step 6: "Suppose a scan record is 200 bytes"; "holds 4,000 GB. Suppose it serves 3,000 requests a second"; "a **standby**: a copy that answers no lookups"; the log's "Rejected" lines (a larger machine; splitting the data, "the disk lasts 5.5 years"; "a nightly backup alone (a day is 10,000,000 scans)") | none |
| 23 | "Parts 1 and 3 let a reviewer redo the arithmetic" | Worked example | supported | Redone from parts 1 and 3 alone: 1,000,000 × 10 ÷ 86,400 = 115.7; 1,000,000 × 20 ÷ 86,400 = 231.5; (116 + 231) × 10 = 3,470; 10,000,000 × 200 bytes = 2 GB a day, × 365 = 730 GB; 4,000 ÷ 730 = 5.5 | none |
| 24 | "A copy must apply every scan to stay current. So each copy takes 1,160 scans plus half the 2,310 lookups: 2,315 requests a second" | Worked example, record 1 | supported | Step 6: "a copy must apply every write too. Suppose applying a scan costs a copy one request"; "each copy: 1,160 + 2,310 ÷ 2 = 2,315". Redone: 2,310 ÷ 2 = 1,155; 1,160 + 1,155 = 2,315 | none |
| 25 | With three copies each carries "all 1,160 scans and a third of the lookups": 1,930 | Replacing it later | supported | Redone: 2,310 ÷ 3 = 770; 1,160 + 770 = 1,930, under 2,200. The same supposition as claim 24; the test of 2,200 is labelled "Suppose" | none |
| 26 | The named approver "answers after hearing the room" | The review | own inference | Labelled ("Suppose"). Follows claim 21 | none |
| 27 | Self-check 1 and 2 as reworded | Check yourself | supported | Agree with the page and with claim 14 | none |
| 28 | "two things go wrong. Writing them down has a cost too" | Why this matters | supported | Agrees with the three subsections that follow | none |

## Ledger findings

**Round 1 ledger fixes.** All nine were applied as worded: the middle
column (1), the four readers (2), the edited record and the Fowler row
(3), "too long to be read" and the Nygard row (4), the incident bullet
(5), the Open GI row (6), the AWS row (7), the Kubernetes row (8) and
arc42 (9). The Rust template link now points at `main` and resolves.

**No use that was cut is still listed.** The Go row no longer lists the
README or "a brief issue first". The bullet on step 6's "Rejected" and
"Revisit" went with its sentence. The Open GI row no longer says "not in
the repository". The Oxide row gained "Documents kept in a repository and
merged", which RFD 1 supports (claim 15).

**Open GI access cell.** It says the first answer in the questions was
read by the fact checker. I read that answer again today; the cell is
accurate.

**"Our own reasoning", both directions.** The new bullets on what counts
as a decision, on where the outcome is written and on the incident search
are right. Three bullets need a fix:

1. **The outcome bullet credits the project with the meaning of
   "proposed".** Fowler and AWS both state it (claim 20). Replace the
   bullet with: `That the outcome is written on the reviewed document,
   that records follow acceptance, and that a later decision can be
   reviewed as a record with no document. Fowler and AWS both say a
   record is "proposed" while it is under discussion, and AWS reviews
   records directly; applying its outcomes to a design document is
   ours.` Add to the Fowler row: `the status "proposed" while a record
   is under discussion`.
2. **The approvers bullet describes Squarespace loosely.** The post does
   say how approvers and the room combine (claim 21). Replace the bullet
   with: `That the named approvers give the answer and the room informs
   them. Squarespace's review reaches rough consensus in the room and is
   then added to the proposal as an approver; keeping the answer with
   the approvers of step 4 is our simplification.`
3. **The third bullet no longer matches the page.** The table now says
   "All four outlines we compared"; the bullet still says "every
   template we read", which round 1 showed is wider than the comparison.
   Replace with: `That all four outlines we compared have a part
   describing the design itself. It is our comparison, not a statement
   by any of them.` In the first bullet, "Each part is in at least one
   template we read" is true and can stay.

Nothing on the page rests on `model memory` or `secondary summary`. No
talk is implied to have been watched.

## Link findings

The addresses changed or relied on in this round resolve with a plain
request and point to what the page says: the InfoQ talk, Oxide RFD 1, the
Rust template at `main`, the Go template, Nygard, Fowler, AWS, Squarespace
and Ubl. Other links were checked in round 1 and are unchanged.

## What I could not check, and why

- What Stojmilova means by "in a repository" for records that are work
  items: the transcript does not say. The page asserts nothing about it.
- The audio of the talk: not heard. The ledger says so.
- `minutes: 13` in the front matter: a reading-time estimate, not a
  sourced fact.

## Fixes that matter most

1. Ledger finding 1: "proposed" is Fowler's and AWS's, not ours.
2. Ledger finding 2, with the one-sentence page fix in claim 21:
   Squarespace's room becomes an approver; the page's rule is a
   simplification and should say it is the page's.
3. Ledger finding 3: bring the third bullet into line with "All four
   outlines we compared".
