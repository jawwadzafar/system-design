---
title: "How do you change two systems at once?"
slug: cross-service-transactions
type: decision
stage: decisions
learned:
  - "Explain why writing to two systems in turn can leave them different for good."
  - "Choose between one database, a message saved with the change, and steps that each have an undo."
  - "Order the steps of an action so that one that cannot be undone comes after every step that can refuse."
summary: "No ordinary transaction covers two systems, so keep a change that must be all or nothing in one database; otherwise, save a message with the change, or run recorded steps that each have an undo, and never write to both in turn."
minutes: 11
status: published
fact_check: pass          # round 2, 2026-12-25, reviews/cross-service-transactions/fact-check-2.md
comprehension: pass       # round 1, 2026-12-25, reviews/cross-service-transactions/comprehension-1.md
last_reviewed: 2026-12-25
---

# How do you change two systems at once?

## The short answer

**You cannot, so arrange not to need to.** No ordinary transaction covers
two systems.

The default: keep a change that must be all or nothing in one database.

If it need not be, or the other system cannot share your database, never
write to both in turn. If it only needs to be told, save the message with
the change, in one transaction. If it can refuse, run the steps from a
saved record, each with an undo, and put a step that cannot be undone after
every step that can refuse. Make all of it safe to repeat.

## Before you read

- [What does a transaction promise?](../blocks/transactions.md) All or
  nothing, with **isolation**: nobody sees it half done.
- [How do machines agree on one answer?](../blocks/agreement.md)
  **Two-phase commit**: all vote, then all commit.
- [How do you make a retry safe?](idempotency.md) **Idempotent**: safe to
  repeat.

Earlier too: a **partition** is one piece of a split database; a **broker**
holds queued messages.

## In plain words

The parcel tracker now lets a customer book a collection from their door.
A booking is three changes. The booking service saves the booking in its
database. The van service, with its own database, puts the stop on
a van's route. An outside payment company charges the card.

Take the first two. A transaction's promise ends at the edge of its
database, so one cannot cover both. The obvious code makes the two changes
in turn. Amazon Web Services (AWS), in its design guidance, calls this a
**dual write**: one program changing two separate systems. It goes wrong in
two ways.

- **One write lands and the other does not.** Save first, and a crash before
  the second write leaves a booking that no van will collect. Tell the van
  service first, and a failed save sends a van to a booking that does not
  exist.
- **Two requests cross.** Suppose a customer picks Tuesday, then at once
  Wednesday, and two copies of the booking service handle the requests. The
  database takes Tuesday, then Wednesday. The van service hears Wednesday,
  then Tuesday. Each system keeps a different final value, and no error is
  raised.

![Two orders for the same two writes, and both fail. Save the booking, then tell the van service: a crash between the two leaves a booking that no van will collect. Tell the van service, then save the booking: the save fails, and a van is sent to a booking that does not exist. Neither order is safe.](../assets/cross-service-transactions/two-writes-in-turn.svg)

*Two writes in turn, in either order. Our own drawing.*

You met the same trap when
[copying data to make reads fast](denormalise.md): nothing brings the two
back into line until someone finds the difference.

## When to choose what

### First: must the change be all or nothing?

If it must, and nobody may see it half done, keep that data in one
database.

**The test.** Microsoft's architecture guidance wants atomic transactions or strong consistency where a spell of inconsistency is intolerable, or an undo cannot reliably mend it. Our test: can it be put right if someone
acts on the data between the two changes? The booking can, so it need not be all or nothing: shown as "pending" it misleads
nobody, and it can be cancelled.

**It must, but cannot share a database.** The payment company will never share yours, nor offer you all or nothing. Our advice: go on to the
second question, and make the half-done state safe to see. Pat Helland,
then at Amazon, described one way in a 2007 paper he labels as personal
opinion: ask the other party for a tentative change, a hold, to confirm or
cancel later.

### Then: can the other system refuse?

**It only needs to be told.** Save the message with the change, in one
transaction: a row in a table of your own database, the **outbox**. A
separate program, the **relay**, hands each committed row to a
[broker](../blocks/queues-and-logs.md), and deletes or marks it only once
the broker has accepted it. Brandur Leach, an engineer writing on his own
site in 2017, gives the reasoning: the message exists exactly when the
change committed, and a relay that stops midway resumes from the rows still
there. So a message can go out twice, and the receiver must make
repeats harmless. AWS adds that messages must go out in the order the
database changed. That is our answer to crossed requests: Tuesday arrives
before Wednesday.

**It can refuse.** No van may be free, or the card declined, and a retry
will not change that. Run the steps one at a time, each an ordinary
transaction in one system: save the booking as "pending", put the stop on a
van's route, charge the card, then e-mail the confirmation. Each
has an **undo**, a new action that reverses its effect for the business:
cancel the booking, refund the card. If a step refuses, run the undos of
the finished steps, last first.

Two things separate this from two writes in turn; the contrast is ours.
Every step has an undo. And the program saves a record of its progress
before each step, where a crash cannot lose it, so afterwards it can finish
the steps or run the undos.

This is a **saga**, named in a 1987 paper by Hector Garcia-Molina and
Kenneth Salem. Their promise: every step completes,
or the ones that ran are undone. Their system logs each command before
acting on it.
Their paper is about long transactions in a database system, not services.

![A saga for one booking, in four steps, beside the saved record of its progress. Step 1 saves the booking as pending; its undo cancels it. Step 2 puts the stop on a van's route; here the van service refuses, because no van is free. The refusal starts the undo of step 1, and the booking is cancelled. Each start, finish, refusal and undo is written to the record, so after a crash the program reads the record and carries on from its last line. Step 3, charging the card, and step 4, e-mailing the confirmation, are not reached this time. Step 4 cannot be undone, so it comes after every step that can refuse.](../assets/cross-service-transactions/steps-and-undos.svg)

*Our own example: the van service refuses.*

**A step cannot be undone.** A sent e-mail stays sent. Put a step that
cannot be undone after every step that can refuse. Microsoft's guidance
says to place such steps after all critical checks pass.
Steps before it can be undone; steps after it are retried until they
succeed. Our addition: if it can itself refuse, the earlier steps can still
be undone; with two such steps, turn one into a hold confirmed afterwards.

| Situation | Do this |
|---|---|
| Must be all or nothing | Keep its data in one database |
| Need not be, or cannot share one; the other system only needs to be told | Save the message with the change, in one transaction |
| The same, but it can refuse | Run the steps from a saved record, each with an undo; a step that cannot be undone goes after those that can refuse |
| Always | Never write to both in turn; make every step, undo and message safe to repeat |

### The decision in one picture

![Two questions in order. Must the change be all or nothing, never seen half done? If yes, keep its data in one database. If no, or if the data cannot share one database, go to the second question: can the other system refuse? If no, it only needs to be told: save the message with the change, in one transaction, and send it afterwards. If yes, run the steps from a saved record, each with an undo, and put a step that cannot be undone after every step that can refuse. Whichever answer: never write to both systems in turn, and make every step, undo and message safe to repeat.](../assets/cross-service-transactions/two-questions.svg)

*Two questions and three outcomes.*

## What it costs

**One database** costs what
[an earlier step](shared-or-separate-database.md) counted: the services that
share its tables are tied to one owner and one schema.

**An outbox** costs:

- **Lateness.** The other system learns after the commit, not with it.
- **Repeats.** Each message arrives at least once.
- **A relay to run**, an order to keep, and a table to keep small.

**A saga** costs more:

- **No isolation.** The 1987 paper says so itself: sagas "may view the
  partial results of other sagas".
- **An undo for every step.** It is not a restore: other work may have
  changed the data since. A refund, our example, is a second payment the
  other way, not the first one erased. Microsoft notes that business rules
  may apply to an undo.
- **A record of progress** to store, and to read after every crash.

An outbox and a saga both need every repeated step to be harmless, which
was the previous step's subject.

## Rough numbers

We found no measured number for an outbox's delay, a saga's cost or how
often an undo fails. The figures we have are for commits across machines
inside one database product. Spanner's **participant** is a group of copies of data that a transaction writes to.

- **Spanner**, Google's database, 2012 paper. A test across 3 zones of 25
  servers each gave a mean commit time of 17.0 ms
  with one participant, 24.5 ms with two and 150.5 ms with 200. Our sums:
  24.5 − 17.0 = 7.5 ms more for the second participant, and
  7.5 ÷ 17.0 = 0.44, so 44% more. 150.5 ÷ 17.0 = 8.9 times.
- **DynamoDB**, an AWS database, 2023 paper. A transaction that writes one
  item took about 4 times as long as a plain write of one item, at 100,000
  requests a second with 900-byte items and evenly spread keys.
- **Dropbox**, the file storage company, 2018: 5% to 10% of its
  transactions crossed partitions.

All are their owners' figures, none for two different products. Our
reading: a product that spreads one database over many machines still
counts as one database, since its commits cost milliseconds more, or about 4 times a plain write. That is little beside an outbox or a saga to build
and run.

**What a rare crash adds up to.** Suppose 200,000 bookings a day, written
to two systems in turn, and one in 100,000 hits a crash between the writes.
200,000 ÷ 100,000 = 2 mismatched bookings a day, and 2 × 30 = 60 a month.
The inputs are invented.

## How it fails

### Code that looks like one transaction is not

GitLab, which makes a code-hosting product, warns its own developers. A
transaction opened on one database's connection does not cover
statements sent to another database inside the same block: they are not
rolled back with it.

*Defence:* a transaction block holds statements for one database.

### A step runs twice, or its undo runs for nothing

The documentation of Temporal, a product that runs multi-step work, says a
step that finished can run again if the program running it crashed before
reporting it, and gives duplicate charges as the result. Caitie McCaffrey,
in 2015 conference slides on sagas across services, derives the matching
rule for undos: they are sent at least once, so they must be idempotent.
Temporal's blog adds that an undo can be asked for when its step never took
effect.

*Defence:* make every step and every undo safe to repeat. An undo that
finds nothing to undo does nothing.

### The undo misses a case, or fails

GitHub, the code-hosting company, posted a short notice in 2009. A
billing batch had been processed twice, and a second batch was run to void
the duplicates. Two days later a double charge was reported. The void had
missed customers being re-billed after an earlier decline; they were
refunded by hand. The notice gives no cause and no count, and is not
about services. Our reading: the undo was written for a step's usual
state and missed another.

The saga paper says what a failed undo means: the saga can go neither back
nor forward. Microsoft's answer is to record progress, retry, and alert a
person when retries run out.

*Defence:* list every state a step can leave behind, and write the undo
for each. Send what still fails to a person.

### Someone acts on a half-done action

Between steps, a pending booking or a taken payment is real data. Anyone
can read it and act before an undo runs.

*Defence:* show the state. Randy Shoup, then at the company Stitch Fix,
said in a 2017 talk that the in-between states are visible and can be shown
as such, for instance as "pending".

## Going deeper

**Two-phase commit works inside one product and struggles between two.**
Martin Kleppmann, Alastair Beresford and Boerge Svingen drew that line in a
2019 article: some transactions among machines running one database product
have worked, and those across different products remain a problem,
since they can use only what every participant supports. That line is why
a product spreading one database over many machines counted as one
database above.
Dropbox added cross-partition commits to its own store under conditions
it names, among them that few transactions cross. Without that, it says,
applications might not have tolerated the cost. Helland wrote in 2007 that
projects attempting such transactions at scale had foundered, and Shoup, in
his 2017 talk, called them a "scalability killer". Read both as speaking of
commits between separate systems; that reconciliation is ours.

**Who drives a saga.** In **choreography** each service's step publishes an
event that starts the next. In **orchestration** one component tells each
service what to do and runs the undos. Microsoft and AWS give the same
trade: choreography needs no extra part but grows hard to trace as steps
multiply; an orchestrator is clearer, and one more part that can fail.

**Workflow engines** such as Temporal and AWS Step Functions keep a saga's
record for you. We read only their documentation. Step Functions' says its
Standard workflows run each step exactly once unless you ask for retries;
Temporal's says steps may run more than once. Our reading: no engine can
make an outside call happen exactly once by itself.

## Check yourself

<details>
<summary>1. In one sentence each, what are the default and the two alternatives?</summary>

Keep a change that must be all or nothing in one database. If it need not
be, or cannot share one, and the other system only needs to be told, save
the message with the change, in one transaction. If it can refuse, run the
steps from a saved record, each with an undo. Never write to both in turn,
and make all of it safe to repeat.

</details>

<details>
<summary>2. Tracking marks a parcel delivered, and invoicing, a separate service, must add an invoice line. Invoicing never refuses. What do you build?</summary>

Invoicing only needs to be told. Save the message with the change, in one
transaction: an outbox row beside the "delivered" update. A relay sends it
afterwards, and invoicing makes repeats harmless.

</details>

<details>
<summary>3. Customers get "your collection is confirmed" by e-mail, and a minute later a message that their card was declined. What went wrong?</summary>

The e-mail cannot be undone, and it was sent before the payment, which can
refuse. Put a step that cannot be undone after every step that can refuse:
the e-mail goes after the van and the card.

</details>

## Read or watch next

- **Garcia-Molina and Salem, "Sagas"** (18 pages). The source of the word;
  section 9 is on designing steps.
  [Read](https://www.cs.princeton.edu/techreports/1987/070.pdf)
- **Brandur Leach, "Transactionally Staged Job Drains in Postgres"** (about
  1,200 words). The same idea for queued jobs, from its bug.
  [Read](https://brandur.org/job-drain)
- **Microsoft, "Compensating Transaction pattern"** (about 2,500 words).
  What an undo can and cannot do, and when to ask a person.
  [Read](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction)

Lengths are our estimates.

## Sources

What each source was used for, and how much of it we read. Diagrams and
charts in these sources were not seen; only their text is used. No talk was
watched or listened to: for talks we read slides or a transcript, as the
table says.

| Source | Access | Used for |
|---|---|---|
| Hector Garcia-Molina and Kenneth Salem, [Sagas](https://www.cs.princeton.edu/techreports/1987/070.pdf), Princeton technical report, January 1987 | full text read: the technical report, as scanned page images; the later conference version was not read | The word saga and its promise; that it concerns long transactions in a database system; that sagas see each other's partial results; the log of saga commands, read after a crash to finish the steps or run the undos; that an undo is not a restore; a failed undo leaves the saga stuck; the quotation |
| Pat Helland, [Life beyond Distributed Transactions: an Apostate's Opinion](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf), CIDR 2007 | partial read: the abstract and opening of section 1, the opening of section 2, part of section 3, the first part of section 5, sections 6 and 7 | Tentative changes confirmed or cancelled; that projects attempting such transactions at scale foundered |
| Corbett, Dean and others, Google, [Spanner: Google's Globally-Distributed Database](https://research.google.com/archive/spanner-osdi2012.pdf), OSDI 2012 | partial read: one paragraph of section 2, the read-write transaction protocol in section 4, Table 4 and its paragraph, the set-up of the experiments | The three commit times and their test conditions; each participant being a group of copies |
| Idziorek and others, Amazon Web Services, [Distributed Transactions at Scale in Amazon DynamoDB](https://www.usenix.org/system/files/atc23-idziorek.pdf), USENIX ATC 2023 | partial read: the abstract, section 1, the opening of the write protocol, recovery and fault tolerance, the prose of the first three parts of section 5; charts not seen | About 4 times a plain write and its conditions |
| Daniel Tahara, Dropbox, [Cross shard transactions at 10 million requests per second](https://dropbox.tech/infrastructure/cross-shard-transactions-at-10-million-requests-per-second), 2018 | full text read; diagrams not seen | 5 to 10% of transactions crossing; few crossings as a named condition; that applications might not have tolerated the cost otherwise |
| Kleppmann, Beresford and Svingen, [Online Event Processing](https://martin.kleppmann.com/papers/olep-cacm.pdf), Communications of the ACM, 2019 | partial read: the introduction, the section on transactions across different products, the start of the section on event logs, part of the section on atomicity | Two requests reaching two systems in opposite orders; the line between same-software and different-product transactions |
| Martin Kleppmann, [Using logs to build a solid data infrastructure](https://martin.kleppmann.com/2015/05/27/logs-for-data-infrastructure.html), talk at Craft Conference 2015 | partial read: the speaker's written version, the section on dual writes and the closing section; not watched | That the two systems end up different with no error; that such a difference does not mend itself |
| Microsoft, Azure Architecture Center, [Saga distributed transactions pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga), page dated 2026-11-07 | full text read; diagrams not seen | Steps before the one that cannot be undone can be undone, steps after it are retried; choreography and orchestration |
| Microsoft, Azure Architecture Center, [Compensating Transaction pattern](https://learn.microsoft.com/en-us/azure/architecture/patterns/compensating-transaction), page dated 2026-04-20 | full text read; diagrams not seen | Placing steps that cannot be undone after all critical checks pass; business rules on an undo; record progress, retry, alert a person; that an undo is not needed where a retry would do; atomic transactions or strong consistency where inconsistency, or an unsure undo, is intolerable |
| Amazon Web Services, Prescriptive Guidance: [Transactional outbox](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html), [Saga orchestration](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-orchestration.html), [Saga choreography](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/saga-choreography.html), undated | partial read: the outbox page without its sample code; the issues sections of the other two | The term dual write and its two directions of failure; the outbox; messages in the order of the database's changes; the trade between choreography and orchestration |
| Chris Richardson, [Transactional outbox](https://microservices.io/patterns/data/transactional-outbox.html), undated | partial read: context, problem, forces, solution and the start of the result | The outbox and its relay; delivery more than once |
| Brandur Leach, [Transactionally Staged Job Drains in Postgres](https://brandur.org/job-drain), 2017 | full text read; diagrams not seen | Why neither order of two writes is safe; why the outbox works; the relay starting again |
| Temporal documentation, [Activity Definition](https://docs.temporal.io/activity-definition), as served December 2026 | partial read: the section on idempotency | A finished step run again after a worker crash; the duplicate charges |
| Emily Fortuna, Temporal blog, [Saga compensating actions design pattern](https://temporal.io/blog/compensating-actions-part-of-a-complete-breakfast-with-sagas), 2023 | partial read: the opening and the section on ordering compensations | An undo asked for when its step never took effect |
| Amazon Web Services, [Choosing workflow type in Step Functions](https://docs.aws.amazon.com/step-functions/latest/dg/choosing-workflow-type.html), as served December 2026 | partial read: the two opening paragraphs and two rows of the comparison table | Standard workflows run each step exactly once unless a retry is configured |
| Caitie McCaffrey, [Applying the Saga Pattern](https://speakerdeck.com/caitiem20/applying-the-saga-pattern), slides dated May 2015 | slides read: the text of the slides as the host gives it; fourteen picture slides not seen; talk not watched | Undos sent at least once, so they must be idempotent |
| Randy Shoup, [Managing Data in Microservices](https://www.infoq.com/presentations/microservices-managing-data/), QCon San Francisco 2017 | partial read of the official transcript: the section on workflows and sagas and the first question after the talk. Not watched | In-between states are visible and can be shown, for instance as pending; his "scalability killer" remark |
| GitHub, [Revenge of the double billing](https://github.blog/news-insights/revenge-of-the-double-billing/), 2009 | full text read: a notice of about 150 words | The batch run twice, the void that missed retried cards, the refunds by hand |
| GitLab developer documentation, [Transaction guidelines](https://docs.gitlab.com/development/database/transaction_guidelines/), as served December 2026 | full text read | Statements for another database are not part of the transaction |

**Our own reasoning, not taken from a source:**

- The verdict and its order: one database first, then a message saved with
  the change, then steps with undos. Each part has a source; no source we
  read puts them in this order as one rule.
- The two questions, and "can the other system refuse?" as the test
  between an outbox and a saga. Microsoft's page says an undo is not needed
  where a retry would do; making that the dividing question is ours.
- The test question for "must be all or nothing" (can it be put right if
  someone acts in between?) and its answer for the booking. The two
  conditions before it are Microsoft's.
- The advice for a change that must be all or nothing but cannot share a
  database: that the payment company offers none, and to go on to the
  second question and make the half-done state safe to see. The hold is
  Helland's.
- The contrast between a saga and two writes in turn: an undo for every
  step and a saved record. The undo and the record are the saga paper's;
  setting them against the dual write is ours.
- The wording "put a step that cannot be undone after every step that can
  refuse". The placement is Microsoft's; these words are ours.
- Two steps that cannot be undone: the hold. One that refuses: implied by Microsoft's saga page.
- That a database product with transactions across its own machines counts
  as one database for this decision, and the reading of the measured
  figures that goes with it: small beside an outbox or a saga to build
  and run.
- The collection booking, its four steps, the saved record as drawn, both
  drawings of the booking, the table, and all three self-check scenarios.
- The Tuesday and Wednesday example of crossed requests, and applying
  AWS's ordering rule to it. The 2019 article by Kleppmann and others
  argues for one ordered log on like grounds; we do not present that case.
- The refund as an example of an undo that is not a restore. That an undo
  cannot put back the old value is the saga paper's point.
- All arithmetic: 7.5 ms, 44% and 8.9 times from Spanner's table; the 2 a
  day and 60 a month from our invented inputs.
- Reading GitHub's 2009 notice as an undo written for the usual state. The
  notice draws no lesson.
- The defences as worded: one database per transaction block; an undo that
  finds nothing does nothing; list every state a step can leave.
- Reading Helland's and Shoup's remarks as being about commits between
  separate systems.
- That no engine can make an outside call happen exactly once by itself.
  The two vendors' statements are theirs; the conclusion is ours.

**Left out because we could not verify it:** any first-party incident
report in which a dual write or a half-finished action across services lost
or damaged data, with its mechanism and numbers. The best-known candidates
are on hosts that refused our request, so nothing here rests on them. Any
account by a team running sagas or a workflow engine in production: the
posts we found from large operators could not be read, so engines appear
only as their vendors describe them. Change data capture as a way to feed
an outbox, because the main tool's documentation refused us. Any measured
cost of a commit across two different products, and any figure for how
often an undo fails. The event at which McCaffrey's slides were shown,
which we could not confirm. Books on the subject, which were not opened.
The research notes for this page are kept in the project repository.
