# Fact check 1: write-it-down

Page: `content/foundations/write-it-down.md`. Date: 2026-12-24.

**Verdict: FAIL.**

One claim is `not supported`: that Open GI keeps its records "not in the
repository" (claim 36). The talk does not say that, and in the questions
the speaker says the opposite in so many words. The ledger's "Our own
reasoning" list is also wrong in four places (ledger findings 1 to 4):
three items listed as ours are stated by a listed source, and the reason
Fowler himself gives for never editing a record is missing from the page.
Everything else holds. Each fix below is exact replacement text. Once they
are applied, only claim 36 and ledger findings 1 to 4 need a second look,
not the whole page.

| Verdict | Count |
|---|---|
| supported | 71 |
| supported with a wording fix | 10 |
| not supported | 1 |
| could not verify | 1 |
| own inference (labelled; reasoning holds; four labels need correcting) | 16 |
| Total | 99 |

## How the check was done

All 18 ledger sources (27 addresses, counting raw and rendered copies of
the GitHub files) were downloaded again today with a plain request and read
as extracted text (`w3m`, or the raw Markdown). No site refused. Passages
were found in the source text, not in the research notes. Both SVG files
were read as text. All arithmetic was redone. The tracker was compared with
the published `content/foundations/what-is-system-design.md` and
`content/foundations/design-method.md`. Nothing was watched or listened to;
figures in the sources were not seen.

## Claims

"Where" names the section. Fixes give exact replacement text.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A design is written as two things; the document lists seven kinds of content and exists to be reviewed | Short version | own inference | The pairing is the page's, labelled in the ledger (steps and their order; the one consistent rule). Holds | none |
| 2 | A decision record: one page, one decision, context, decision, status, consequences; kept with the code; accepted, never edited, replaced | Short version, summary | supported | Nygard: the five parts; "one or two pages". Fowler: "typically a single page"; "should never be reopened or changed - instead it should be superseded" | none |
| 3 | Argued from experience; nobody we read measured the benefit | Short version | own inference | Labelled. Holds for everything opened. The ADR organisation's home page points to a talk that "includes empirical numbers"; the ledger already lists it as not verified | none |
| 4 | Step 6 left a framing, estimates, sketches and a log | Why this matters | supported | `design-method.md`: "the framing, the estimates, a sketch of each design, and a log" | none |
| 5 | Orosz, an engineer writing about Uber, where he then worked | same | supported | "engineering best practices I see us use at Uber"; published 2018-10-03 | none |
| 6 | Objections such as "this is not what I meant when we talked" come out before the work is half done | same | supported | "'This is not what I meant when we talked.' ... before having the same realizations when the project is halfway done" | none |
| 7 | Uber sent each plan to every engineer | same | supported | "Send this planning document out to all engineers in the company"; later "an email to every engineer changed into mailing lists per domain" | none |
| 8 | Reviewers in one part of the organisation saw another team plan something similar with a very different approach | same | supported | "people on one side of the organization realize that another team ... is planning to do something similar to what they have done, but with a very different approach" | none |
| 9 | Step 1 gave Nygard's point: keep blindly or change blindly | same | supported | Nygard: "Blindly accept the decision"; "Blindly change it". Step 1 has it | none |
| 10 | arc42, a published template: a team knows the decision from the code and misses the motivation | same | supported | Section 9: teams "will often: know about the decision, as it visible e.g. in source code, but miss the motivation behind that decision" | none |
| 11 | Cantrill of Oxide, a computer company, in a short video: the reason sometimes stops being true | same | supported | "because sometimes the reason a decision was made doesn't continue to hold". Page dated 5 Sep 2025. Length not stated on the page; the text is about 400 words | none |
| 12 | Only a written reason lets someone see that | same | supported | "When things are written down ... they can understand why a previous decision was made". "Only" is the page's emphasis | none |
| 13 | Ubl, on his own site, about Google; quotation "Writing design docs is overhead." | same | supported | Exact | none |
| 14 | His test: is the solution ambiguous, through problem or solution complexity; if not, little value | same | supported | "whether the solution to the design problem is ambiguous-because of problem complexity or solution complexity, or both. If it is not, then there is little value" | none |
| 15 | Every benefit is a practitioner's report; no measurement found; no incident report found naming a missing document | same | own inference | Holds for everything opened. The measurement half is in the "own reasoning" list; the incident half is not. See ledger finding 5 | none on the page |
| 16 | You already write most of this in scattered places | The idea | own inference | Labelled. Holds | none |
| 17 | Ubl: a fairly informal document written before coding; high-level approach, key decisions, emphasis on trade-offs | same | supported | "relatively informal documents ... before they embark on the coding project"; "high level implementation strategy and key design decisions with emphasis on the trade-offs" | none |
| 18 | Cantrill: writing his thinking down made it much more rigorous | same | supported | "when I would write down my thinking, my thinking would become much more rigorous" | none |
| 19 | Reviewers, "a wider or more senior group, who decide whether it goes ahead" | same | supported with a wording fix | Ubl: "a wider audience"; "an often very senior engineering audience". He does not say reviewers decide; he says engineers need not block on wider review | `- **Reviewers**, a wider and often more senior group.` |
| 20 | Ubl: engineers meeting an unfamiliar system often ask first where the design document is | same | supported | "their first question often is 'Where is the design doc?'" (of Google engineers) | none |
| 21 | Ubl: update the document when reality differs, as long as the system has not shipped | same | supported | "If the designed system hasn't shipped yet, then definitely update the doc" | none |
| 22 | "After that, changes tend to go into new documents that link back to it" | same | supported with a wording fix | Ubl ties this to practice, not to shipping: "In practice we humans are bad at updating documents, and ... changes are often isolated into new documents." Links are his advice, not a report: "Links to such amendments from the original doc can be immensely helpful" | `In practice, he adds, changes often go into new documents; he advises linking to them.` |
| 23 | Nygard, 2011: "Large documents are never kept up to date." | same | supported | Exact; post dated November 15, 2011 | none |
| 24 | A small document for each decision: a set of forces and one decision in response | same | supported | "Each record describes a set of forces and a single decision in response to those forces" | none |
| 25 | Named architecture decision record (ADR); a project's records are its decision log | same | supported | Nygard: "An architecture decision record". ADR organisation: the ADRs of a project "constitute its decision log" | none |
| 26 | Numbered in order, numbers never reused; a reversed decision stays, marked superseded, with a pointer | same | supported | "numbered sequentially and monotonically. Numbers will not be reused"; "keep the old one around, but mark it as superseded"; "with a reference to its replacement" | none |
| 27 | Fowler states the rule: once accepted, never reopened or changed, superseded | same | supported | "Once an ADR is accepted, it should never be reopened or changed - instead it should be superseded" | none |
| 28 | First figure: alt text, SVG text, caption | same | own inference | Alt text, SVG `desc` and labels agree with each other and with the worked example (record 1 superseded by 3, record 2 accepted). "Edited until the system ships" is the page's rule built on claim 21; labelled in the ledger | none |
| 29 | The podcast host: a record is dated and names who was involved; a year later a team can judge the decision against its situation | same | supported | Betts, at 18:46: "It has a timestamp ... It's got people associated with it to say who was involved"; "it's a year later ... you can go back and evaluate" | none |
| 30 | The host "gives a reason that fits this rule ... That last step is ours" | same | supported with a wording fix | True as far as it goes, but Fowler gives his own reason in the sentence after the rule: "That way we have a clear log of decisions and how long they governed the work." The page credits the rule to Fowler and the reason to someone else. See "The points the writer asked about" | Replace the paragraph with: `Fowler's reason: the log then shows each decision and how long it governed the work. A 2022 podcast host adds that a record is dated and names who was involved, so a year later a team can judge a decision against its situation. An edited record no longer shows that situation. That last step is ours.` |
| 31 | Thoughtworks: source control, not a wiki, so records stay in step with the code | same | supported | "storing these details in source control, instead of a wiki or website, as then they can provide a record that remains in sync with the code itself" (Nov 2017 and May 2018 entries) | none |
| 32 | Fowler: at hand for those working on the code, "and can be read and compared like code" | same | supported with a wording fix | The first half is his reason for the repository. The second is his reason for lightweight markup: "they should be written in a lightweight markup language ... so they can be easily read and diffed just like any code" | `Fowler adds that they are then at hand for the people working on the code and, in plain markup, can be read and compared like code.` |
| 33 | Nygard names the objection: harder to reach for people outside the team | same | supported | "less accessible for project managers, client stakeholders, and others who don't live in version control like the development team does" | none |
| 34 | Fowler: one repository cannot hold decisions that span several codebases | same | supported | "won't work for ADRs that cover a broader ecosystem than a single code base" | none |
| 35 | Ubl: most design documents at Google are written in a shared document editor | same | supported | "the vast majority of design docs at Google are created in Google Docs" | none |
| 36 | Open GI "keeps them as work items, not in the repository" | same | not supported | Talk: "We started with wiki pages, but moved to work items for better management." Nothing in the transcript says the records are not in a repository. In the questions Stojmilova says: "I have mentioned that we are keeping ours in a repository. They are work items ... we are using Azure DevOps and you can just search as any other work item." "Work items" is supported; "not in the repository" is the page's inference and the speaker's own words read against it. The research note that they "do not describe keeping records in the code repository" was written without reading the questions | `Open GI, a company whose engineers described their records in a 2025 conference talk, moved them from wiki pages to work items in its work-tracking tool.` |
| 37 | The steps and their order are ours | How to do it | own inference | Labelled on the page and in the ledger. Holds | none |
| 38 | Ubl's test; if only one solution is sensible, write the code | same | supported | "it would probably have been a better idea to write the actual program right away" | none |
| 39 | Go: a brief issue first; a full design document only if discussion calls for one | same | supported | README: "creates a brief issue ... There is no need for a design document at this point"; outcomes include "ask for a design doc" | none |
| 40 | Rust's template opens with a one-paragraph summary; Go's with an abstract | same | supported | Rust: "## Summary ... One paragraph explanation of the feature." Go: "## Abstract" is the first section | none |
| 41 | Ubl: around 10 to 20 pages for a larger project, 1 to 3 for incremental work; past that, split; one engineer's figures | same | supported | "around 10-20ish pages. If you get way beyond that, it might make sense to split up the problem"; "a 1-3 page 'mini design doc'" | none |
| 42 | Squarespace, a website-building company, lists approvers: without their yes, work does not start | same | supported | "if the approvers don't say yes, we won't start implementing". The site lists Websites and Domains as its products | none |
| 43 | Oxide: three to five working days for comments; do not merge a document nobody else has read | same | supported | "As a guideline, 3-5 business days to comment on your RFD before merging seems reasonable"; "RFDs shouldn't be merged if no one else has read or commented on it" | none |
| 44 | AWS opens the meeting with "10 to 15 minutes of silent reading" | same | supported with a wording fix | "The review meeting should start with a dedicated time slot to read the ADR. On average, 10 to 15 minutes should be enough. During this time, each team member reads the document and adds comments and questions". AWS does not say silent. "Silently read" is in the Bezos letter, about a different kind of meeting | `opens the meeting with 10 to 15 minutes of reading.` |
| 45 | Squarespace: one hour for a major proposal, no presentation, 50 minutes of discussion, 10 in which each person says whether they are comfortable or what would have to change | same | supported | "Each major RFC gets a one hour session"; "doesn't include a presentation"; "The group spends 50 minutes"; "The final 10 minutes ... Each person in the room says whether they're comfortable with the proposal, or what would have to change" | none |
| 46 | Rough consensus, not unanimity; the usual answer is a yes with a condition | same | supported | "We aim to find rough consensus ... it doesn't have to be unanimous"; "The most common response is 'Yes, if you make sure that...'" | none |
| 47 | AWS names three outcomes; the reason for a rejection is recorded so the argument is not held again | same | supported | "accepts the ADR, determines that it needs rework, or rejects the ADR"; "adds a reason for the rejection to prevent future discussions on the same topic" | none |
| 48 | One numbered file for each decision, in the repository | same | supported | Fowler: "Each record should be its own file, and should be numbered in a monotonic sequence" | none |
| 49 | Second figure: alt text, SVG text, caption | same | own inference | Alt text, SVG `desc` and labels agree. Each stage traces to a source (claims 42 to 47). The loop from "needs rework" back to comments is the page's joining; AWS says only that the owner reschedules the review. Labelled in the ledger and the caption | none |
| 50 | No single source gives the eight-part list | The eight parts | own inference | Labelled. Checked against Ubl, Rust, Go and Kubernetes: none has all eight | none |
| 51 | Part 1: Ubl; Rust calls it motivation, Go background | same | supported | Ubl "Context and scope"; Rust "## Motivation"; Go "## Background" | none |
| 52 | Part 2: Ubl and the Kubernetes template; a non-goal could reasonably be a goal and is ruled out on purpose | same | supported | Ubl: "things that could reasonably be goals, but are explicitly chosen not to be goals". Kubernetes: "### Goals", "### Non-Goals" | none |
| 53 | Part 3: our placement; Ubl folds requirements into goals | same | own inference | Labelled. Ubl: "goals and non-goals (requirements)" | none |
| 54 | Part 4: "Every template we read" has the design | same | supported with a wording fix | True of the four outlines compared: Ubl "The actual design"; Rust "Guide-level" and "Reference-level explanation"; Go "Proposal"; Kubernetes "Proposal" and "Design Details". But the page also read two other templates (MADR, and arc42 in part) that are not design-document outlines, and the research notes made this statement about a wider set that the page does not use | `All four outlines we compared` |
| 55 | Part 5: Ubl, Rust, Kubernetes | same | supported | "Alternatives considered"; "Rationale and alternatives"; "## Alternatives". Go's "Rationale" also covers them | none |
| 56 | Part 6: Kubernetes by name; Rust calls them drawbacks; Ubl has no such section | same | supported | Kubernetes "### Risks and Mitigations"; Rust "## Drawbacks". Kubernetes also has "## Drawbacks" | none |
| 57 | Part 7: Rust and Go; not in Ubl | same | supported | Rust "## Unresolved questions"; Go "## Open issues (if applicable)" | none |
| 58 | Part 8: Kubernetes; not in Ubl or Rust | same | supported | "### Rollout, Upgrade and Rollback Planning", with "### Test Plan" and "### Monitoring Requirements" | none |
| 59 | The middle column, "What a reader checks with it" | same | own inference | The framing as a reader's check is the page's. Most of the wording follows sources, which the ledger denies. See ledger finding 1 | none on the page |
| 60 | Ubl: alternatives one of the most important sections; his first rule is to write in whatever form suits the project | same | supported | "this section is one of the most important ones as it shows very explicitly why the selected solution is the best given the project goals"; "Rule #1 is: Write them in whatever form makes the most sense for the particular project" | none |
| 61 | Part 4 needs a picture; step 8 teaches drawing | same | supported | `docs/topic-map.md` row 8 | none |
| 62 | Nygard's five parts; status "proposed, accepted or superseded" | The five parts | supported with a wording fix | Title, context, decision, status, consequences, as described. The status list drops one of his four: "'deprecated' or 'superseded'" | `a **status**, proposed, accepted, deprecated or superseded;` |
| 63 | He puts it at one or two pages | same | supported | "The whole document should be one or two pages long" | none |
| 64 | MADR, a published template, adds the options considered | same | supported | Template: "## Considered Options" | none |
| 65 | "Fowler agrees, and adds the changes that should make the team look again" | same | supported with a wording fix | Fowler asks for "all the serious alternatives that were considered" and "any changes in the product context that should trigger the team to reevaluate". He does not mention MADR, so "agrees" blurs who said what | `Fowler asks for them too, and adds the changes that should make the team look again.` |
| 66 | Step 6's log already had both, as "Rejected" and "Revisit" | same | supported | `design-method.md`, the log format | none |
| 67 | "Every figure, target and limit below is our assumption, carried over from those pages. The rollout and the review are new, and assumed too." | Worked example | supported with a wording fix | Not every figure is carried over. New here: four working days, ten minutes, the test result of 2,200, and 770 and 1,930. Each is marked "Suppose" where it appears, but this sentence says otherwise | `Every figure, target and limit below is our assumption, most carried over from those pages. The rollout, the review and the later load test are new, and assumed too.` |
| 68 | Outline, parts 1, 3, 4 and 5: 1 million parcels; 116 and 231 a second; peak 3,470; 99% within 1 second; no accepted scan lost; 730 GB a year; machine 1, two copies, a standby; the three rejected alternatives | same | supported | Match steps 1 and 6 exactly. Redone: 10,000,000 ÷ 86,400 = 115.7; 20,000,000 ÷ 86,400 = 231.5; 347 × 10 = 3,470; 2 GB × 365 = 730 GB; 4,000 ÷ 730 = 5.5 | none |
| 69 | Non-goals: routes and payment; growth assumed flat | same | supported | Step 1: "does not plan routes or take payment". Step 6: "We assume parcel numbers do not grow" | none |
| 70 | Risks, open questions, rollout | same | own inference | Risks and questions follow steps 1 and 6 (limit untested; standby unreachable; how old; out of order). "The tracking number format cannot" matches step 1. The rollout is new and labelled | none |
| 71 | The outline is one to three pages, the size Ubl gives for small work | same | supported | Ubl: "1-3 page 'mini design doc' ... for incremental improvements or sub tasks". The page count is labelled as the page's estimate | none |
| 72 | Step 6 made two decisions; the record uses Nygard's five parts in his order, plus the options | same | supported | Step 6 record block has two decisions. Order in the example: title, context, options, decision, status, consequences | none |
| 73 | File name follows Fowler's pattern; the folder is MADR's; three sources name three folders | same | supported | Fowler: "0001-HTMX-for-active-web-pages", "doc/adr". MADR: "Create folder docs/decisions". Nygard: "doc/arch/adr-NNN.md" | none |
| 74 | Record 1: 3,000 untested; 3,470 = 1,160 + 2,310; first machine 1,160; each copy 2,315; disk 5.5 years | same | supported | Match step 6. Redone: 1,160 + 2,310 ÷ 2 = 2,315 | none |
| 75 | The context holds the forcing number; the consequences include two costs | same | supported | Step 6: "Costs: answers can be slightly old; two more machines" | none |
| 76 | The review: one approver, four working days, a comment on the peak, ten minutes of reading, a conditional yes | same | own inference | Labelled ("Suppose"). Four days is inside Oxide's three to five; ten minutes is inside AWS's 10 to 15; the holiday records agree with step 6 | none |
| 77 | A later test: a copy serves 2,200; two copies carry 2,315 each; three carry 1,160 + 770 = 1,930 | same | own inference | Labelled ("Suppose") and in the ledger. Redone: 2,310 ÷ 3 = 770; 1,930 is under 2,200. It uses step 6's supposition that a copy applies every scan. The first machine and the standby carry 1,160, also under 2,200 | none |
| 78 | Record 1 keeps its text; only its status line changes to "Superseded by 3" | same | supported | Nygard: "mark it as superseded". Fowler: superseded, "with a link to the superseding ADR" | none |
| 79 | The mistakes are warnings the sources give; none gives a rate | Where it goes wrong | supported | Each bullet checked below. No rate appears in any source | none |
| 80 | Ubl's example is "the system should not crash" | same | supported with a wording fix | The quotation marks hold altered words. Ubl: "The system shouldn't crash" | `Ubl's example is "The system shouldn't crash".` |
| 81 | Ubl: pasted definitions are verbose, carry needless detail and go out of date quickly | same | supported | "often verbose, contain unnecessary detail and quickly get out of date"; schemas "for the same reasons" | none |
| 82 | "Too long to be read", with no source named | same | own inference | The ledger calls the wording ours. Nygard states it: "Nobody ever reads large documents, either." See ledger finding 4 | `- **Too long to be read.** Nygard says nobody reads large documents. You notice it when review comments stop after the first pages.` |
| 83 | Nygard asks for all consequences; Rust: proposals not candid about drawbacks are poorly received | same | supported | "All consequences should be listed here, not just the 'positive' ones"; "disingenuous about the drawbacks or alternatives tend to be poorly-received" | none |
| 84 | An accepted record edited in place is a mistake | same | supported | The rule is Fowler's and Nygard's (claims 26, 27); AWS and Open GI state it too ("immutable") | none |
| 85 | Squarespace added approvers because nobody was named to decide | same | supported | "by naming the approvers, we are clear about where the decision lies" | none |
| 86 | Ubl: waiting for a formal review can slow development a great deal | same | supported | "waiting for such meetings to happen can significantly slow down the development process" | none |
| 87 | Oxide's rule on unread documents | same | supported | As claim 43 | none |
| 88 | Bezos, letter for 2017: people expect a six-page memo to take a day or two; a good one may take a week or more; about memos in general | same | supported | "can be written in one or two days or even a few hours, when really it might take a week or more"; published April 18, 2018; no technical design structure given | none |
| 89 | Self-check 1 | Check yourself | supported | Agrees with the page and claims 2, 21 and 27 | none |
| 90 | Self-check 2 | same | own inference | Applies claim 14. Holds | none |
| 91 | Self-check 3 | same | own inference | Applies claims 27 and 30. Holds | none |
| 92 | Ubl: the page says 11 minutes | Read next | supported | "11 minute read" | none |
| 93 | Nygard: about 1,000 words; the original record, written as one | same | supported | "this post is formatted like an ADR itself". Fowler: Nygard "coined the term" | none |
| 94 | Reilly: a long post; read in part | same | supported | About 2,000 words of body text | none |
| 95 | Oxide RFD 1: about 3,000 words; published by the company that uses it | same | supported | About 3,400 words with page furniture | none |
| 96 | Fowler: under 1,000 words; the limits of keeping records in a repository | same | supported | Under 900 words of body; claim 34 | none |
| 97 | Nothing was watched or listened to; figures not seen | Sources | supported | Agrees with both research logs | none |
| 98 | Front matter: summary and the three `learned` lines | Front matter | supported | Agree with the page | none |
| 99 | arc42 row: "footer 2003 to 2026" | Sources | could not verify | The extracted text of the page has no such years; the only date found is "as of 14 Dec 2026" on a list of courses. Unimportant | `(undated)` |

## The points the writer asked about

**"Every template we read has the design part."** True of the four
outlines the table compares. Apply claim 54 so the statement covers those
four and nothing wider. The rest of the "Where it comes from" column is
right in every cell.

**The reason for never editing an accepted record.** Three parts:

- The rule is Fowler's, and Nygard's before him. So is a reason: Fowler,
  "That way we have a clear log of decisions and how long they governed
  the work"; Nygard, "It's still relevant to know that it was the
  decision, but is no longer the decision."
- The host's point is only that a record carries a date and names, so a
  team can later re-evaluate a decision against its situation.
- "An edited record no longer shows that situation" is the project's
  step, and the page says so.

The page gives the second and third and leaves out the first. Claim 30
puts it in. The research notes (item 49) cite Fowler for the warning
"editing an accepted record ... so the log no longer shows what governed
the work and when". Fowler states the rule and the benefit of following
it; he does not describe the mistake or what it destroys. So the notes'
attribution is right about the reason and wrong to tag the warning as read
in the source. The page was right not to credit Fowler with the warning,
and wrong to drop his reason.

**Kubernetes rows resting on headings.** The ledger says "the heading
outline only", which is honest. All four headings the table relies on
exist. I also read the guidance under them; see ledger finding 8.

**Open GI and work items.** Not supported as worded. Claim 36.

**Argued, not measured.** The page says it three times: the short version,
the end of "Why this matters", and the ledger, which adds "we cannot show
that none exists". Honest.

**Tracker.** Every carried-over figure, target and design matches steps 1
and 6. The new assumptions are each marked "Suppose" and listed in the
ledger, and their arithmetic holds. One sentence misdescribes them
(claim 67).

## Ledger findings

Access levels in all 18 rows match the research logs. Nothing on the page
rests on `model memory` or `secondary summary`. No talk is implied to have
been watched. The "did not verify" list is accurate.

"Our own reasoning" is wrong in four places. In each, something listed as
ours is stated by a listed source.

1. **First bullet, the middle column.** "The column saying what a reader
   checks with each part is ours, except for alternatives, which follows
   Ubl" is not accurate. Context ("objective background facts", "Keep it
   succinct"), the non-goal definition and the design ("start with an
   overview and then go into details"; "the trade-offs you made") are
   Ubl's. "Why not to do this at all" is Rust's prompt, "Why should we
   *not* do this?", and Kubernetes's, "Why should this KEP _not_ be
   implemented?". "Where the author wants help" follows Go: issues "for
   which the author does not know the solution". The rollout cell follows
   the Kubernetes headings. Fix: `The framing of the middle column, as
   what a reader checks, is ours. Its wording follows the sources: Ubl for
   context, non-goals, the design and alternatives; Rust and Kubernetes
   for "why not to do this"; Go for open questions; the Kubernetes
   headings for rollout.`
2. **Fifth bullet, the four readers.** "Cantrill and Ubl each supply one"
   understates Ubl. His lifecycle supplies three, in the page's order:
   colleagues in "rapid iteration", "a wider audience" at review, and the
   maintainer. Fix: `The four readers as one list. Cantrill supplies the
   first; Ubl's lifecycle supplies the other three, in that order.`
3. **Eighth bullet, the edited record.** Follows claim 30. Fix: `That an
   edited record no longer shows the situation a decision was made in.
   Fowler says superseding leaves a clear log of decisions and how long
   each governed the work; the host's point is about dates and names; the
   step to editing is ours.` Add to the Fowler row: `his reason for the
   rule, a clear log of decisions and how long each governed the work`.
4. **Eleventh bullet, "too long to be read".** Nygard: "Nobody ever reads
   large documents, either ... too large to open, read, or update." Fix:
   `How to notice each mistake. "Too long to be read" is the sources':
   Nygard says nobody reads large documents, and Ubl that a document
   should be short enough for busy people to read.` Add to the Nygard row:
   `nobody reading large documents`.

Other ledger corrections:

5. **Missing from "own reasoning".** Add: `That we found no incident
   report naming a missing document as its cause.`
6. **Open GI row.** "Used for" follows claim 36. Fix: `Records moved from
   wiki pages to work items`. I read one more passage than the log
   records, the first answer under "Questions and Answers". The access
   cell can add: `and the first answer in the questions (read by the fact
   checker)`.
7. **AWS row.** I read the whole of this page of the guide, including
   "Scope of the ADR process" and all of "ADR review process". The level
   can be raised to: `full text read of this page of the guide (by the
   fact checker); the appendix is a separate page and was not read; two
   diagrams not seen`. The page also says an accepted record "becomes
   immutable" and is superseded by a new one, which supports claims 27
   and 84 if the writer wants a third source for the rule.
8. **Kubernetes row.** I read the guidance under "Motivation", "Goals",
   "Non-Goals", "Risks and Mitigations", "Design Details", "Drawbacks"
   and "Alternatives", and the introduction to the production readiness
   questionnaire. The level can be raised to: `partial read: the heading
   outline; the guidance under the motivation, goals, non-goals, risks,
   design details, drawbacks and alternatives headings was read by the
   fact checker`. Nothing in that guidance contradicts the table.
9. **arc42 row.** Claim 99. Fix: `(undated)`.
10. **Stated as a source's but ours, or the wrong source's.** Six phrases,
    all fixed above: "who decide whether it goes ahead" (19), "After
    that" (22), "compared like code" as a reason for the repository (32),
    "not in the repository" (36), "silent" (44), "Fowler agrees" (65).

Honesty rules: three quotations (Ubl, Nygard, Ubl's non-goal example).
The first two are short, marked and exact; the third is altered inside
quotation marks (claim 80). No copied figures. No invented numbers: every
tracker number is labelled assumed, and every sourced number carries whose
practice it is. No incident is claimed.

## Link findings

All 21 distinct external addresses on the page resolve with a plain request and point
to what the page says. One redirects: the Rust template link goes from the
`master` branch to `main`. It works; the address can be updated.

Both internal page links (`design-method.md`, `what-is-system-design.md`)
and both SVG files exist. The five "Read or watch next" links are the same
addresses as their ledger rows.

## What I could not check, and why

- The arc42 footer years: not in the extracted text (claim 99).
- The length of Cantrill's video: not stated on the page. "Short" rests on
  the text being about 400 words.
- Whether the text under that video is what is spoken: not heard. The
  ledger says so.
- The audio of the QCon talk and the podcast: not heard. The ledger says
  so.
- Figures and diagrams inside the sources, including the two AWS process
  diagrams: not seen. The ledger says so.
- Where Open GI's work items live in relation to its code: the transcript
  does not settle it, which is why claim 36 fails.
- Whether any measurement of the benefit exists anywhere: cannot be shown.
  The page says so.

## Notes outside the verdict

- Prose above "Sources" is 2,552 words by my count under the writing
  standard's rules, against a limit of 2,600. The fixes above add about 12
  words net. "Check yourself" is 204 words by the same count, against
  "under 200".
- The short version says "never edit it", and the worked example then
  edits record 1's status line. Both follow the sources, which treat the
  status change as part of superseding. This is a matter for the
  comprehension review, not a factual error.
- For the research notes, not the page: item 49 in `written-sources.md`
  tags a warning as read in Fowler that he does not give, and the T1 note
  in `talks-and-incidents.md` that Open GI does "not describe keeping
  records in the code repository" was written without the questions
  section, where a speaker says "in a repository".
