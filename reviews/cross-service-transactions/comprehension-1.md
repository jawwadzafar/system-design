**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/cross-service-transactions.md`.
Read: the page, its three SVGs, and phone screenshots 01 to 15 (light), plus 02, 04 and 05 in dark.
No blocking confusion from the top through "How it fails". Seven slowing findings, listed below.

## Short answer restated

No transaction can cover two separate systems, so keep data that must change together in one database and let one transaction cover it. Where the data is already split, never just write to one and then the other: if the other side only has to be informed, save a message in the same transaction as the change and send it later; if the other side can say no, run the steps one by one, each with an undo, and put any step that cannot be undone after all the steps that can refuse.

This matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer; "It can refuse" | "never write to one system and then the other" followed by "run the steps one at a time" | These read as the same thing. Running steps one at a time across two systems *is* writing to one and then the other. What makes a saga different (an undo for each step, plus a saved record of progress so a crash between steps is found and finished or undone) is never said in one place. The record only appears later, under "What it costs", as a cost, not as the mechanism. Until then I could not see why a saga survives the crash drawn in the first picture. | slowing (the worst one) |
| 2 | In plain words | "Two requests cross. Two changes to one booking can reach the two systems in opposite orders." | Asserted, not shown. No example of what the two changes are or how they end up in opposite orders. The picture covers only the first failure. I also could not tell which remedy fixes this one; "messages must go out in the order the database changed" under costs seems to be it, but nothing links the two. | slowing |
| 3 | When to choose what, whole section | The booking and van example | The opening example (booking service saves, van service adds a stop) is never taken through the two questions. The saga picture uses different steps (hold slot, take payment, e-mail): the "save the booking" write has gone and a payment has appeared without introduction. I had to guess that "hold a van slot" replaces "tell the van service" and that the booking save happens somewhere unstated. | slowing |
| 4 | First: must one transaction cover the change? | "If the change must be all or nothing, and nobody may see it half done" | No test or example for telling a change that must be covered from one that need not be. Is the booking one? The page does not say. I could not act on this question for my own system. | slowing |
| 5 | First question versus short answer | Short answer: "Where the data is already apart"; picture: "Must one transaction cover the change? ... no" | Two different conditions lead to the same branch. Edge case: the change must be all or nothing, but the other system cannot be moved into my database (a card processor, another company's service). The picture and table say "keep that data in one database", which is impossible; the short answer's wording would send me to the message or the saga. The page never says what to do here. | slowing |
| 6 | First question | "the **two-phase commit** you met under agreement" | Not in "Before you read". I do not know it. The page only tells me not to build one, so I could carry on. | minor |
| 7 | First question | "places related data on one partition" | "partition" is not taught here or listed in "Before you read". | minor |
| 8 | It only needs to be told | "hands each to a broker" | "broker" is a link, not explained, and not in "Before you read". I guessed "the queue". | minor |
| 9 | It only needs to be told | "the receiver must make repeats harmless" | Fine, but the "Always" box in the decision picture says "every step and every undo", which names saga parts only; the message receiver is not obviously included. | minor |
| 10 | A step cannot be undone | "steps after it are retried until they succeed" | What if a step that cannot be undone can itself refuse, or there are two such steps? Not covered. | minor |
| 11 | Table and picture caption | Table has four situations; caption says "Two questions, three outcomes" | Row 4 is a rule inside row 3, not a fourth situation. I paused to reconcile the counts. | minor |
| 12 | What it costs | "No isolation." | Term not explained and not in "Before you read" (which says only "all or nothing"). The quotation mostly rescues it. | minor |
| 13 | What it costs | "All three need every repeated step to be harmless" | For "one database" I could not see what step is repeated. | minor |
| 14 | Rough numbers | "with one participant, 24.5 ms with two"; "Each participant is itself a group of copies" | "participant" is never defined. More importantly the section does not say what I should conclude: these numbers are for the one case the page says counts as "one database", and nothing tells me whether 24.5 ms is good, bad, or a reason to choose anything. | slowing |
| 15 | Rough numbers | "3 zones", "evenly spread keys" | Undefined; skippable. | minor |
| 16 | How it fails, second failure | "so they must be idempotent" | The word is not explained on this page, and "Before you read" says "made harmless", not "idempotent". I matched it from the link slug. | minor |
| 17 | How it fails, third failure | "Our reading: an undo written for the usual state of a step." | Sentence fragment; needed a re-read to see it is the lesson drawn. | minor |
| 18 | Sources (after "How it fails") | The source table | On the phone the table breaks after the Dropbox row: everything from Kleppmann onward is one run of text with literal `|` characters (screenshots 12 and 13), and the Richardson row likewise. Unreadable. In the source there is a blank line after the Dropbox row (line 347) and before the last Richardson row (line 362), which looks like the cause. | slowing (rendering defect) |

## Terms used before explained, or never explained

- two-phase commit (said to be from an earlier step; not in "Before you read")
- partition
- broker (linked only)
- isolation
- participant; zones; evenly spread keys
- idempotent (the page otherwise says "safe to repeat" and "harmless")
- worker (in the Temporal sentence)
- Going deeper: coordinator, replicated group, durable ledger, event, lock
- Sources: change data capture

Taught well on the page: dual write, outbox, relay, undo, saga, choreography, orchestration.

## Self-check answers

1. Mine: default is to keep data that changes together in one database; if the other system only needs telling, write a message row in the same transaction and send it after; if it can refuse, do steps one at a time with an undo each. **Matched.** The page's answer adds "Never write to both in turn", which I had not included.
2. Mine: an outbox. Write the "delivered" update and an outbox row in one transaction; a relay hands it to the broker; invoicing must ignore repeats. **Matched.**
3. Mine: the e-mail, which cannot be undone, was sent before the payment step, which can refuse; order should be hold slot, take payment, then e-mail. **Matched.**

## Do the short answer, table, picture and self-check agree?

Mostly yes. The three outcomes and the ordering rule carry the same wording everywhere. Differences:

- **Entry condition (finding 5).** The short answer branches on "where the data is already apart". The table and picture branch on whether one transaction must cover the change. For a change that must be all or nothing but cannot be put in one database, they point different ways, and no part of the page handles the case.
- **"Safe to repeat".** The picture's "Always" box requires every step and undo to be safe to repeat. The short answer and self-check answer 1 do not say it; the table says only "may hear twice" in the outbox row. Not a contradiction, but the picture carries an instruction the short answer lacks.
- **"Never write to both in turn".** In the short answer, the picture and self-check 1; not in the table.
- **Count.** Table: four rows. Picture: three outcomes. Self-check 1: a default and two alternatives. Consistent once row 4 is read as a rule within row 3.
- The step order in self-check 3 matches the saga picture exactly.

## Pictures

- **two-writes-in-turn.** Two orders of the same two writes, each leaving a mismatch, with "Neither order is safe" at the bottom. Clear and readable at phone width in light and dark. It shows only the crash failure, not "two requests cross".
- **steps-and-undos.** A three-step booking where the card is declined at step 2, so step 1's undo runs and step 3 is not reached. Readable in light and dark. Two rough edges: the arrow from the declined step 2 box to "Undo of step 1" has no label (an "if declined" would pair with the "if paid" label below), and the "if paid" arrow leaves a box marked with a cross, which made me pause. Nothing in it shows a saved record of progress.
- **two-questions.** The decision as two questions with three outcomes and an "Always" rule. Readable in light and dark; text is large enough. The left outcome box has empty space at the bottom, harmless.
- No picture is blank or unreadable. The only rendering fault is the sources table (finding 18).

## Where I would stop

After "The decision in one picture". By then I had the full rule and it is consistent with the rest of the page. What I would be missing: that a saga needs a saved record of progress to survive a crash (it is under "What it costs"), and the failure cases. So what I had was true but not quite complete.

## Layers

I could follow everything down to and including "How it fails". "Rough numbers" is the weakest layer: I read it without learning anything I could use. "Going deeper" lost me in the first paragraph at "record their decisions through a replicated group" and "durable ledger"; the paragraphs on who drives a saga, hold-then-confirm and workflow engines were followable.

## The three changes that would help most

1. Say plainly, where the saga is introduced, why running steps one at a time is not the forbidden "write to one then the other": each step has an undo and progress is recorded so a crash is recovered. At present the two instructions sound identical (finding 1).
2. Take the opening booking and van example through both questions and reconcile it with the saga picture's steps; add a way to tell when a change "must" be covered by one transaction, and say what to do when it must but the other system cannot share a database (findings 3, 4, 5).
3. Give "two requests cross" a concrete example and say which remedy fixes it (finding 2). Separately, fix the broken sources table (finding 18).
