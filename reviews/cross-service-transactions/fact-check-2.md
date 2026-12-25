# Fact check 2: cross-service-transactions

**Verdict: PASS**

No claim in the changed text is `not supported` and none is `could not
verify`. Every round-1 fix (B1 to B4, W1 to W11, C1, C3, C4 and the ledger
follow-ups) is applied as worded. The two changed links resolve and lead to
what the page says. The ledger is honest and no row lists a use that is
gone. Ten wording fixes are listed below; they do not block the pass but
must be applied or answered. Three matter most: the new sentence on
Microsoft's guidance drops half of what the source offers (F1), one step of
the page's own saga breaks the page's own rule as it is named (F3), and a
line under "Read or watch next" now renders inside the last bullet (F6).

Checked 2026-12-25 by a fresh checker. Scope: what
`changes-after-round-1.diff` changed, the ledger, and the list of our own
reasoning. The diff covers three files and no others: the page,
`steps-and-undos.svg` and `two-questions.svg`. The third picture,
`two-writes-in-turn.svg`, is unchanged and was not re-checked. The page and
both pictures as they stand carry the diff's added lines.

Sources were downloaded again, one plain request each, under the tool's
default client name, after reading each host's robots file. None of the
hosts used refuses AI clients, and none disallows the paths used. The saga
report is a scan and was read as page images. Research notes were used only
to find passages.

| Verdict | Count |
|---|---|
| supported | 30 |
| supported with a wording fix | 2 |
| not supported | 0 |
| could not verify | 0 |
| own inference, holds, labelled or plainly ours | 22 |
| own inference, holds with a wording fix | 5 |
| Total | 59 |

One further finding is about layout, not a claim (F6).

## Fixes

Line breaks inside "Replace" follow the page's wrapping; match on the
words. Each "With" is no longer than its "Replace", except F6, which adds
one empty line and cannot be shorter than nothing.

### Wording fixes (do not block; apply or answer)

| # | Where | Replace | With | Why |
|---|---|---|---|---|
| F1 | "First", the test | `keeps one transaction for systems that cannot tolerate a spell of inconsistency, or where an undo could not restore a valid state.` | `wants atomic transactions or strong consistency where a spell of inconsistency is intolerable, or an undo cannot reliably mend it.` | Microsoft's bullet offers two things, "strong consistency mechanisms or atomic transactions", and its second condition is that compensation "can't reliably restore a valid state". The page keeps one of the two and drops "reliably". The fix also breaks the run "restore a valid state". |
| F1b | Sources table, Compensating Transaction row | `one transaction where inconsistency cannot be tolerated or an undo could not restore a valid state` | `atomic transactions or strong consistency where inconsistency, or an unsure undo, is intolerable` | The same, in the ledger. |
| F2 | "It must, but cannot share a database" | `The payment company will never share yours. Then all or nothing is not on offer.` | `The payment company will never share yours, nor offer you all or nothing.` | Too absolute as a general rule, for the reason round 1 gave under W1: the 2019 article describes a standard for commits across different products and calls them problematic, not absent, and "Going deeper" says the same. True of the payment company; say it of the payment company. |
| F2b | Our own reasoning, fourth bullet | `that all or nothing is then not on offer` | `that the payment company offers none` | Keeps the list in step with F2. |
| F3 | "It can refuse", the list of steps | `then confirm and e-mail the customer` | `then e-mail the confirmation` | The sentence says each step is "an ordinary transaction in one system". "Confirm and e-mail" names two actions in two systems (the booking database and the mail system), which is the write-to-both-in-turn the page forbids. Self-check 3 already treats the step as the e-mail alone. |
| F3b | `steps-and-undos.svg`, step 4 label | `4. Confirm, and e-mail the customer` | `4. E-mail the confirmation` | The same, in the picture. |
| F3c | Alt text of that picture | `and step 4, confirming and e-mailing the customer, are` | `and step 4, e-mailing the confirmation, are` | The same, in the alt text. |
| F4 | "Rough numbers", our reading | `since a second participant costs milliseconds, or a few times a plain write.` | `since its commits cost milliseconds more, or about 4 times a plain write.` | The DynamoDB figure is not the cost of a second participant. It compares a transaction that writes one item with a plain write of one item. Only the Spanner figure (7.5 ms) is a second participant's cost. |
| F4b | "Rough numbers", opening paragraph | `A **participant** is one group of copies of the data that the transaction writes to.` | `Spanner's **participant** is a group of copies of data that a transaction writes to.` | The definition is Spanner's (its participants are replicated groups). Stated bare, it reads as the general meaning, and the agreement page uses "participant" for any party to a two-phase commit. |
| F5 | Caption of the decision picture | `*Two questions, three outcomes, one rule.*` | `*Two questions and three outcomes.*` | The picture's last box holds two rules: never write to both in turn, and safe to repeat. "Two rules" would be one character longer than "one rule", so the count is dropped. |
| F6 | "Read or watch next" | the line `Lengths are our estimates.` directly under the last bullet | the same line with one empty line before it | Confirmed with the site's own parser and in the built page: with no empty line, the sentence is a continuation of the Microsoft bullet and renders inside it. Other published pages leave the empty line. |
| F7 | Front-matter summary | `where it cannot be,` | `otherwise,` | The short answer, table, picture and self-check 1 branch on "need not be, or cannot share one". The summary branches on "cannot" alone. |
| F8 | Short answer; self-check 1 | `Make every step safe to repeat.` and `and make every step safe to repeat.` | `Make all of it safe to repeat.` and `and make all of it safe to repeat.` | Optional. The table, the picture and its alt text say "every step, undo and message"; the defence under "A step runs twice" says every step and every undo. The short answer and self-check 1 name steps only. Not a contradiction, but the five places do not give the rule in the same breadth. |
| F9 | "What it costs", first paragraph | `share those tables` | `share its tables` | "Those tables" pointed at a sentence about one service owning both tables, which was cut. Nothing on the page now names the tables. |
| F10 | Our own reasoning, the bullet on a step that can itself refuse | `What to do when a step that cannot be undone can itself refuse, and when there are two such steps.` | `Two steps that cannot be undone: the hold. One that refuses: implied by Microsoft's saga page.` | Optional. Microsoft's saga page says the earlier steps stop mattering "after a pivot transaction succeeds", which implies the first half of "our addition". Only the two-step case is wholly ours. |

### Wording that follows a source closely

One new run, covered by F1: "restore a valid state" (Microsoft: "can't
reliably restore a valid state"), in a sentence whose shape follows the
source's. No other run of four or more words in the changed text matches a
source read. "Sent at least once", "duplicate charges" and "after all
critical checks pass" are round 1's own wordings and are short. The marked
quotations (the eight words from the saga report, and "scalability killer")
are exact.

## Round 1, one by one

| Item | Applied as worded? | Checked against the source again |
|---|---|---|
| B1 "monthly" removed | yes | Notice: "Monday morning's billing batch processed twice" |
| B2 sources table | yes: one table of a header, a rule and 19 rows; no blank line inside; every row has 3 cells. The "Situation" table has 2 cells in every row | by script, on the file |
| B3 Spanner link | yes | The new address answers and serves the OSDI 2012 paper; Table 4 gives 17.0, 24.5 and 150.5 ms |
| B4 ledger row for Kleppmann's 2015 written talk | yes, word for word as round 1 gave it, at `partial read`, "not watched" | Written talk: the two stores stay inconsistent until someone overwrites the value, and "no errors occurred" |
| W1 | yes, in the short answer, the summary and "In plain words" | as round 1 |
| W2 "a database system, not services" | yes | as round 1 |
| W3 "after all critical checks pass" | yes, body and ledger | Compensating page: "only after all critical validations succeed" |
| W4 "duplicate charges" | yes, body and ledger | Activity page: "duplicate charges in a payment processing scenario" |
| W5 "sent at least once" | yes, body and ledger | Slides 72 and 76 |
| W6 "a double charge was reported" | yes | Notice, second paragraph |
| W7 "can be shown as such" | yes, body and ledger | Transcript: "different ways of representing that to people" |
| W8 "some transactions among machines running one database product" | yes | Article: some such implementations "have proven successful" |
| W9 "Without that" | yes | Post: "Had this not been the case" |
| W10 called them a "scalability killer" | yes, with quotation marks, body and ledger | Transcript |
| W11 reading-pick line for Leach | yes | Article has no "outbox" |
| C1 "one program changing two separate systems" | yes | AWS: "an application writes to two different systems" |
| C3 the void sentence | yes | Notice |
| C4 "a relay that stops midway resumes" | yes | Leach: "dies partway through ... pick back up" |
| Ledger: blank line in our-reasoning list; unused talk row | both gone | on the file |

## The points the writer asked about

- **Microsoft's two conditions.** Supported, with F1. The passage is the
  second bullet under "This pattern might not be suitable when" on the
  Compensating Transaction page. The page's following sentence, "Our test",
  is labelled ours there and in the list, and it holds: it folds
  Microsoft's two conditions into one question. Its answer for the booking
  agrees with the rest of the page (a pending state that can be shown and
  cancelled).
- **After a crash: finish or undo.** Supported. The saga report says that
  to complete a running saga after a crash one must "either complete the
  missing transactions or to run compensating transactions" (section 3),
  and that each saga command "is recorded in the log before any action is
  taken" (section 4). The report's conditions: reading the log alone gives
  the undo path (section 4, backward recovery); finishing the steps also
  needs a save-point and a reliable copy of the code, and the report says
  it "may not be an option in all situations" (sections 4 and 5). The page
  says "it can finish the steps or run the undos", presents the contrast as
  ours, and has the program save its progress before each step, which is
  the report's save-point at every step. No fix needed. The ledger's "read
  after a crash to finish the steps or run the undos" is fair on sections 4
  and 5 together.
- **Helland's hold.** Supported, and the page says no more than the paper.
  Section 6: one party asks another to accept uncertainty through a
  tentative operation, which "eventually confirms or cancels". "A hold" is
  the page's plain word for his reserved inventory. The paper's title block
  gives Amazon and the disclaimer of personal opinion. "Described one way"
  frames it as a way to make the half-done state safe to see; that framing
  is the page's and the list says the hold is Helland's.
- **Tuesday and Wednesday.** The example is ours and is in the list. The
  mechanism is the sources': the 2019 article's "Different order of writes"
  and the 2015 written talk's race between two clients. The remedy on the
  page rests on AWS's outbox page alone: send messages "in the same order
  in which the service updates the database". The page says "AWS adds" for
  the rule and "our answer" for applying it, and the list adds that the
  2019 article argues for one ordered log on like grounds without the page
  presenting that case. The attribution is exact. The remedy holds as a
  requirement ("must go out in the order"), and "What it costs" lists the
  order as something to keep.
- **Saga against two writes in turn.** Labelled ours in the paragraph and
  in the list. Holds: the undo and the logged record are both in the saga
  report; no source read sets them against a dual write.
- **A step that cannot be undone and can refuse; two such steps.** Labelled
  "Our addition" and in the list. Both hold. If the step refuses it has not
  happened, so the earlier undos still apply (see F10: Microsoft's saga
  page implies this). With two such steps, one succeeding and the other
  refusing would leave no way back, so one must become a reservation that
  is confirmed after the other; the confirmation must then be a step that
  is retried, not one that can refuse. The page's "confirmed afterwards"
  is consistent with that.
- **"Participant" and the reading of the figures.** See F4 and F4b. The
  definition is right for Spanner: section 2 speaks of participant groups
  and participant leaders, each a replicated group. The reading "counts as
  one database" is labelled "Our reading" and listed. It holds for Spanner
  (7.5 ms for a second participant in that one test). The DynamoDB half is
  a different comparison. "Going deeper" gives a second ground for the same
  reading (the line between one product and two); the two do not conflict.
- **The five glosses.** All agree with the published pages. Transactions
  page: all-or-nothing, and isolation as not seeing "each other's
  unfinished work". Agreement page: a coordinator asks every participant
  to prepare and commits "only if all say yes"; the gloss "all vote, then
  all commit" is a fair six-word compression but leaves out that one "no"
  stops the commit. Idempotency page: doing it several times has the same
  effect. Partitioning page: each machine holds "only a part of the
  table". Queues page: the broker is the program in the middle that takes
  messages. The glosses are not in the list of our own reasoning and need
  not be: three stand beside links to the pages they summarise, and the
  other two say "Earlier too".

## Sums, redone

| Sum on the page | Check | Result |
|---|---|---|
| 24.5 − 17.0 = 7.5 ms | 7.5 | right |
| 7.5 ÷ 17.0 = 0.44, so 44% | 0.4412 | right |
| 150.5 ÷ 17.0 = 8.9 times | 8.853 | right |
| 200,000 ÷ 100,000 = 2 a day | 2 | right |
| 2 × 30 = 60 a month | 60 | right; inputs labelled invented |

## Claims in the changed text

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | No ordinary transaction covers two systems; one cannot cover both | Summary, short answer, plain words | supported | 2019 article, section on transactions across products | none |
| 2 | Summary: "where it cannot be" | Front matter | own inference, wording fix | Differs from the short answer's condition | F7 |
| 3 | Short answer: default, two alternatives, two rules | Short answer | own inference | Same branches as table and picture; rule narrower | F8 |
| 4 | Gloss: all or nothing, with isolation | Before you read | own inference | Agrees with the transactions page | none |
| 5 | Gloss: two-phase commit | Before you read | own inference | Agrees with the agreement page; see above | none |
| 6 | Gloss: idempotent | Before you read | own inference | Agrees with the idempotency page | none |
| 7 | Gloss: partition | Before you read | own inference | Agrees with the partitioning page | none |
| 8 | Gloss: broker | Before you read | own inference | Agrees with the queues page | none |
| 9 | A booking is three changes, the third at an outside payment company | Plain words | own inference | Our example; listed | none |
| 10 | AWS: a dual write is one program changing two separate systems | Plain words | supported | AWS outbox page, intent | none |
| 11 | Tuesday then Wednesday; the van service hears them reversed | Plain words | own inference | Ours, listed; mechanism in the 2019 article | none |
| 12 | Different final values, and no error is raised | Plain words | supported | 2015 written talk, dual-writes section | none |
| 13 | Nothing brings the two back into line until someone finds it | Plain words | supported | Same section: they "permanently remain inconsistent" until overwritten | none |
| 14 | Microsoft keeps one transaction under two conditions | First, the test | supported with a wording fix | Compensating page, "might not be suitable when", second bullet | F1 |
| 15 | Our test, and the booking need not be all or nothing | First, the test | own inference | Labelled and listed; holds | none |
| 16 | Cannot share a database, so all or nothing is not on offer | First | own inference, wording fix | Too absolute beyond the payment company | F2 |
| 17 | Go on to the second question; make the half-done state safe to see | First | own inference | Labelled "Our advice" and listed; holds | none |
| 18 | Helland, then at Amazon, 2007, personal opinion: a tentative change, confirmed or cancelled | First | supported | CIDR paper, title block and section 6 | none |
| 19 | Outbox row in one transaction; relay; Leach's reasoning | Then | supported | Leach, on the enqueuer; as round 1 | none |
| 20 | AWS: messages go out in the order the database changed | Then | supported | AWS outbox page, "Order of notification" | none |
| 21 | That is our answer to crossed requests | Then | own inference | Labelled and listed; holds as a requirement | none |
| 22 | Four steps, each an ordinary transaction in one system | Then | own inference, wording fix | Step 4 as named is two actions | F3 |
| 23 | Each has an undo; cancel, refund; undos run last first | Then | supported | Saga report, section 1; as round 1 | none |
| 24 | Two things separate a saga from two writes in turn | Then | own inference | Labelled and listed; holds | none |
| 25 | After a crash the program can finish the steps or run the undos | Then | supported | Saga report, sections 3 to 5; conditions above | none |
| 26 | Saga named in a 1987 paper; its promise | Then | supported | Report, abstract | none |
| 27 | Their system logs each command before acting on it | Then | supported | Report, section 4 | none |
| 28 | About long transactions in a database system, not services | Then | supported | Report, sections 1 and 4 | none |
| 29 | The saga picture, its alt text and caption | Then | own inference | Ours; see "Pictures" | F3b, F3c |
| 30 | Microsoft: such steps after all critical checks pass | Then | supported | Compensating page, "points of no return" bullet | none |
| 31 | Our addition: a step that can itself refuse; two such steps | Then | own inference | Labelled and listed; holds | F10 |
| 32 | The four-row table | Then | own inference | Same branches and rules as the short answer | none |
| 33 | The decision picture and its alt text | Then | own inference | Same branches; "cannot share one" arrow drawn | none |
| 34 | Caption: "one rule" | Then | own inference, wording fix | The box holds two | F5 |
| 35 | One database costs what an earlier step counted | Costs | supported | Link leads to the page on shared or separate databases | F9 |
| 36 | Outbox costs: lateness, repeats, a relay, an order, a table | Costs | supported | AWS and Leach, as round 1; order from claim 20 | none |
| 37 | A record of progress to store, and to read after every crash | Costs | supported | Report, section 4 | none |
| 38 | An outbox and a saga both need repeats to be harmless | Costs | own inference | Follows from claims 36 and 25 | none |
| 39 | A participant is one group of copies | Rough numbers | supported with a wording fix | Spanner paper, sections 2 and 4.2.1 | F4b |
| 40 | Spanner: 17.0, 24.5, 150.5 ms; 3 zones of 25 servers; the link | Rough numbers | supported | Table 4 and its paragraph, at the new address | none |
| 41 | 7.5 ms, 44%, 8.9 times | Rough numbers | supported | Redone above | none |
| 42 | Dropbox, the file storage company, 2018: 5% to 10% crossed | Rough numbers | supported | Post: "only 5-10%" | none |
| 43 | All are their owners' figures, none for two products | Rough numbers | supported | All three first-party, each inside one product | none |
| 44 | Our reading of the figures | Rough numbers | own inference, wording fix | Labelled and listed; the DynamoDB half misdescribed | F4 |
| 45 | 2 a day, 60 a month, inputs invented | Rough numbers | supported | Redone above | none |
| 46 | Temporal: a finished step can run again; duplicate charges | How it fails | supported | Activity page, idempotency section | none |
| 47 | McCaffrey: undos sent at least once, so idempotent | How it fails | supported | Slides 72 and 76 | none |
| 48 | GitHub: batch twice, void, report two days on, refunds by hand | How it fails | supported | Notice, both paragraphs | none |
| 49 | Our reading: written for the usual state, missed another | How it fails | own inference | Labelled and listed | none |
| 50 | A pending booking or a taken payment is real data | How it fails | own inference | Follows from the saga report's quotation | none |
| 51 | Shoup: in-between states are visible and can be shown as pending | How it fails | supported | Transcript, first answer after the talk | none |
| 52 | Some same-product transactions have worked; cross-product ones remain a problem | Going deeper | supported | 2019 article | none |
| 53 | That line is why one product counted as one database above | Going deeper | own inference | Listed; "above" now points to "Rough numbers", which says so | none |
| 54 | Dropbox: without that, applications might not have tolerated the cost | Going deeper | supported | Post, "Limitations" | none |
| 55 | Shoup called them a "scalability killer" | Going deeper | supported | Transcript | none |
| 56 | Choreography grows hard to trace as steps multiply | Going deeper | supported | Microsoft saga page: confusing as steps are added, hard to track | none |
| 57 | Step Functions: exactly once unless you ask for retries; no engine conclusion | Going deeper | supported | Reworded only; passage as round 1 found it, not re-opened | none |
| 58 | Self-check 1 | Check yourself | own inference | Same branches as the short answer | F8 |
| 59 | Self-check 3: the e-mail goes after the van and the card | Check yourself | own inference | Agrees with the four steps | none |

## Pictures

The sources' diagrams were not seen; comparisons are with what the sources
say in words.

- **Steps and undos, against the text.** Step for step it agrees. Text:
  save the booking as "pending", put the stop on a van's route, charge the
  card, confirm and e-mail. Picture: the same four, in the same order.
  The refusal is at step 2, by the van service, for "no van free"; the
  text gives the same reason. One undo runs, of step 1, and cancels the
  booking; the text says to run the undos of the finished steps, and only
  step 1 had finished. Step 2's own undo is shown and not run, which is
  right. Steps 3 and 4 are marked not reached. The record column has seven
  lines: start and done for step 1, start and refused for step 2, start
  and done for undo 1, and an end line. That agrees with the alt text
  ("each start, finish, refusal and undo") and with the text's "before
  each step". The caption and the picture's heading both say the van
  service refuses. The picture's embedded description agrees with the alt
  text. Small omission: the alt text does not mention the undos shown for
  steps 2 and 3 ("remove the stop", "refund"); the body text names the
  refund.
- **Steps and undos, against the sources.** It is our own and no longer has
  the shape round 1 worried about. AWS's orchestration page describes
  three steps (order, inventory, payment) with the payment failing at the
  third; ours has four steps, fails at the second, shows a saved record
  beside the steps, and ends on a step that cannot be undone. A reader
  could still see a family likeness in the first three steps (record the
  request, reserve capacity, take payment), and the same AWS page describes
  in words a variant that fails at its second step. That likeness is the
  common shape of any purchase, the subject is different, and the things
  the picture exists to show (the pending state, the record, the step that
  cannot be undone) are in neither AWS's words nor Microsoft's. It is not
  the travel example: Microsoft's flights and hotel, McCaffrey's slides and
  the saga report's airline seats share nothing with it but the word
  "booking".
- **Two questions.** The new arrow, "cannot share one", runs from the "One
  database" outcome down to question 2. That matches the alt text ("if the
  data cannot share one database, go to the second question"), the short
  answer, table row 2 and self-check 1. The saga box now says "from a saved
  record", as the short answer and table do. The last box says "every step,
  undo and message". See F5 for the caption.

## Same condition, same instruction

| Place | First branch | Must but cannot share | Told | Can refuse | Standing rules |
|---|---|---|---|---|---|
| Summary | must be all or nothing: one database | "where it cannot be" (F7) | message with the change | recorded steps with undos | never write to both in turn |
| Short answer | the same | "or the other system cannot share your database" | the same, in one transaction | from a saved record, each with an undo; placement rule | never both in turn; every step safe to repeat (F8) |
| Table | the same | "or cannot share one" | the same | the same, with the placement rule | never both in turn; every step, undo and message |
| Picture and alt text | the same | "cannot share one" arrow | the same | the same, with the placement rule | never both in turn; every step, undo and message |
| Self-check 1 | the same | "or cannot share one" | the same | from a saved record, each with an undo | never both in turn; every step (F8) |
| Self-checks 2 and 3 | not asked | not asked | outbox row, repeats harmless | placement rule | consistent |

The branches agree everywhere but the summary. The instruction for the
must-but-cannot-share case in the body (go to the second question, make the
half-done state safe to see, ask for a hold) is fuller than the short
forms and does not contradict them.

## What was cut

- **The table's third column.** Gone cleanly; every row has two cells.
- **The open-source framework.** No mention left in the body, the ledger or
  the list.
- **The two sentences on coordinators.** Gone; the Spanner and DynamoDB
  rows no longer list them. The DynamoDB row's access text still names the
  recovery section as read, which is a statement of what was read and is
  correct.
- **Helland's grouping idea.** Gone from the body and from his row.
- **Dropbox keeping related data together, and "no timing given".** Gone
  from the body and the row.
- **GitLab's list of what to keep out of a transaction block.** Gone from
  the body, the defence and the row.
- **The fourth reading pick.** Gone; its removal caused F6.
- **The link from "Before you read" to the page on shared or separate
  databases.** The page is still linked from "What it costs". The cut left
  one dangling reference, "those tables" (F9).
- **"Going deeper says why".** Gone with its sentence. The new "counted as
  one database above" has a target in "Rough numbers".
- No claim rests on a removed row. No row lists a use that is gone.

## Ledger findings

- **Table.** One table, 19 source rows, three cells in every row, no blank
  line inside.
- **New row.** Kleppmann's 2015 written talk is at `partial read`, names the
  two sections, and says "not watched". The checker read the dual-writes
  section again this round; both of the row's uses are in it.
- **Spanner row.** The link now leads to the 2012 paper. The research log
  records a different address for the same paper on the same owner's site;
  round 1's checker and this one both read Table 4, its paragraph and the
  passages on participants at the address the ledger gives.
- **Compensating Transaction row.** Its new last entry needs F1b.
- **Saga row.** Its two added entries (the log read after a crash; an undo
  is not a restore) both have sentences on the page and passages in the
  report.
- **Access levels.** No row claims more than the log records. No talk is
  implied to have been watched. Nothing rests on a refused host, an
  abstract, a secondary summary or model memory.
- **Our own reasoning.** Every new item of reasoning the writer named is in
  the list, and each is also labelled where it stands ("Our test", "Our
  advice", "the contrast is ours", "Our addition", "our answer", "Our
  reading"), except the glosses, which need no label. See F2b and F10.

## Link findings

Checked: the two links the diff changed or added, and the internal links
it touched. The Spanner address answers after a redirect to Google's
static host, which has no robots file, and serves the OSDI 2012 paper. The
address of Kleppmann's written talk answers and is the talk the row names.
The GitHub notice, re-opened for B1, W6 and C3, is served after a redirect
by a host whose robots file sets no rule. Internal links to the agreement,
transactions, queues, idempotency, denormalise and shared-or-separate
pages all exist. Links in unchanged text were checked in round 1 and not
again.

## What could not be checked, and why

- The sources' diagrams and charts, which were not seen. The page says the
  same of itself.
- Unchanged text, by the scope of this round.
- The Step Functions page and the GitLab guideline were not opened again:
  their sentences were only reworded or shortened, and round 1 found the
  passages.
- How the two pictures look when drawn. They were read as files: their
  words, order and arrows, not their appearance.
