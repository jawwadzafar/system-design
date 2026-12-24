# Comprehension review: reversible-or-not, round 1

**Verdict: PASS.** Blocking confusions: 0. Non-blocking items listed: 8 (5 slowing, 3 minor).

Read: the page source and phone screenshots 01 to 14 (14 ends at the footer). Nothing else.

## Short answer restated

Most decisions can be undone by changing code I deploy myself, so I should make them today and fix them if wrong. The costly ones are those where undoing means moving stored data or changing something other people hold (their calling code, IDs I handed out); those get a written case, a second reader, a record and a planned way back, and I only postpone one if I will know more by a date and nothing is blocked or being built on the gap.

I believe this matches the page.

## Blocking confusions

None. I could follow every section from the top through "How it fails", and I could act on the main advice.

## Non-blocking confusions (the eight most useful, in page order)

| # | Section | Exact words | What I did not understand | Severity | Suggested change |
|---|---|---|---|---|---|
| 1 | When to choose what, table row 1 | "Only code you deploy: a function, a library, a page layout. Cheap: one code change" | The test seems to misfile things I know are expensive: a framework, a language, how services share code. All are "only code you deploy". The page itself contradicts the row three times: McKinley wants a written case for any new technology; Rangarajan treats shared-library coupling as one-way; self-check 3 treats "how services share code" as a decision that mattered. I was left unsure whether the test is two-way or has a hidden third condition. | slowing | Add one sentence under the table: code you deploy is cheap only while little other code is built on it; a choice that hundreds of your own files come to depend on (framework, language, how services share code) behaves like the "other people hold" row. Or add "how much of your own code rests on it" to row 1. |
| 2 | Then: build a way back | "The sources describe four methods." | The section says to build a way back into the decision, but I could not tell which of the four I do on the day I decide and which are how I carry out a reversal later. "Old and new side by side" and "dual writes" read as migration technique, not something I put in place now. | slowing | Split the list in two with a lead-in each: "Put in place when you decide" (own interface in front, versions, trial reversal) and "How the reversal is done later" (old and new side by side, dual writes). |
| 3 | Then: build a way back | "For stored data, write every change to both the old store and the new one ... then move the reads." | The data already in the old store is never mentioned. Writing new changes twice does not get the old records across, so the mechanism is incomplete as stated. | slowing | Add the missing step: "copy the existing records across, write every change to both, check they agree, then move the reads". |
| 4 | When to wait, short answer, picture | Short answer: "no option closes, nobody is blocked, and nothing gets built on the gap". Section: "you will learn something by a known date, nobody is blocked, and nothing is being built". Picture: "know more by a set date" | Three lists of conditions that are not the same three. "No option closes" appears only in the short answer; "know more by a date" is missing from it. I had to check back to see whether there are three conditions or four. | slowing | Use one list everywhere. Simplest: add "you will know more by a set date" to the short answer, and say in "When to wait" that "no option closes" is the quoted definition restated. |
| 5 | What it costs | "He excepts effort that makes the code easier to modify." | This reads as the opposite of the bullet it sits in. I cannot tell flexibility built for a predicted need (bad, costs three times) from making code easier to modify (fine). | slowing | Give one contrasting pair, for example: building a plug-in system for a second payment provider you may never add (the cost) against keeping the payment code in one tidy module (the exception). |
| 6 | How it fails: A cheap change was left until it was forced | "The change was cheap on any earlier day." | Widening an ID column is a change to stored data, which the table calls "costly, and it grows with the data". Here it is called cheap. I also could not see at first how this is about reversing a decision. | slowing | Say it directly: the original choice (32-bit IDs) was costly-row by the test, its price rose as the table grew, and it was affordable only as planned work; "cheap" meant one hour forty minutes scheduled, against five hours of outage unscheduled. |
| 7 | How it fails: The way back closed by itself | "On clusters used by many kinds of client, that feed broke within hours." | Why it broke is not said. The next paragraph ("something the old system cannot represent") hints at it but is labelled "our reading", so I do not know if that is what happened. "Clusters" is not explained. | minor | One clause of cause from the source if it gives one (for example, clients on the new version wrote something the old version could not accept); otherwise say the source does not give the cause. Replace "clusters" with "groups of database servers". |
| 8 | Check yourself, question 3 | "Which failure is this" / answer: "Waiting past the moment." | "How it fails" has five named failures and this is not one of them. The material is in "When to wait". I answered with the right idea but hunted the wrong section for a name. | minor | Either add a short "How it fails" entry titled "The decision made itself" (Wirfs-Brock, one or two lines), or reword the question to "What went wrong, and when was the decision made?" |

Smaller rough edges, not counted above: "Write the case" never says what a case contains (options, what will rest on it, the way back would do); the Stripe one-second illustration does not say what I should conclude from three years; "Next on the path" jumps to step 21 with a long grey list of unwritten steps, which is disorienting at the end of step 5.

## Terms used before or without explanation

- "breaking change" (Versions bullet, Rough numbers): never defined. Guessable, but not taught.
- "first-party" (Rough numbers): not explained.
- "clusters" (How it fails): not explained.
- "inventory with a carrying cost" (What it costs): a borrowed business metaphor, not explained.
- "status" as a field of the decision record: not explained.
- "branch by abstraction": named, explained by the sentence before it; fine.
- Going deeper only: "data architecture", "coupled through shared libraries", "give a data source its own service", "promised freshness of reads", "choice of regions". None explained.

Explained well where they appear: API, dual writes, last responsible moment, feature flag, schema.

## Check yourself

1. My answer: what would undoing it change? Only my own deployed code means cheap, decide now; stored data or things other people hold means costly, so written case, second reader, record, way back. **Matched.**
2. My answer: the order number. It is printed and stored by customers, so it is something other people hold. The logging library is my own code; pick one now. **Matched.**
3. My answer: they waited while things were being built on the undecided point, so each feature copied the last and the decision was made by default, at the first feature that shared code, with nobody choosing. **Matched in substance.** I could not name the failure from "How it fails", because it is not listed there (item 8). The answer also sits awkwardly with the table, which would file "how services share code" as cheap (item 1).

## Pictures

- **what-rests-on-it** (two beams): shows a decision with nothing on it against one carrying stored data, other people's code and saved IDs. Clear and fully readable at phone width. The caption does real work.
- **two-questions** (flow): two questions leading to "cheap: decide now", "wait until that date" or "decide now, with care". Readable at phone width; all text legible. It is the best summary on the page. Its second question does not match the short answer's wording (item 4).
- **github-id-months** (bar chart): planned 9 months against 9, 21 and 70. Readable, labels above bars work on a phone. The point lands at once.
- The table in "First: what would undoing change?" fits three columns on the phone without scrolling.

No picture was blank or unreadable in the screenshots.

## Where I would stop

After "The decision in one picture". By then I had the test, the three things to do, the ways back and the waiting rule, and as far as I can tell it was complete and true, with the reservation in item 1. I would have skimmed "Rough numbers" for the GitHub chart and read the Basecamp story.

## Layers

I followed everything down to and including "How it fails". "Going deeper": the first three paragraphs were fine. I lost the thread at "Which decisions one team treated as one-way" (shared-library coupling, data architecture) and fully at "What we could not source" (freshness of reads, regions), which lists things no earlier step has taught.

## The three changes that would help most

1. Repair the test's first row: say when "only code you deploy" stops being cheap (much of your own code rests on it), so it agrees with McKinley, Rangarajan and self-check 3.
2. In "Build a way back", separate what you put in place when you decide from how a reversal is carried out later, and add the missing copy step to dual writes.
3. Use one identical list of waiting conditions in the short answer, "When to wait" and the picture.
