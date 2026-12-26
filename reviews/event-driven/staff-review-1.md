**Verdict: FAIL**

Staff review 1 of `content/decisions/event-driven.md` (step 61), 2026-12-26.
Read: the page, both SVGs (as source; no renderer here), the research notes,
and steps 30, 33 and 34. The page prints no code, so nothing was run. The fetch
sums (50 x 6 = 300, 300 / 50 = 6) are right.

## Errors

### E1. The first question sends must-happen work away from events, and from the coordinator

The picture asks "Must you have the answer, or must one particular service
act?" and on yes stops at "Not an event: call it, or queue a command".

- Invoicing is one particular service and it must act. The picture says command.
  The paragraph "Our test for an event" says event, with invoicing subscribing.
- The booking (self-check 2): the van service must act and the card must be
  charged. A reader answers yes to question 1, queues two commands and never
  reaches question 2, so gets no coordinator, saved record or undo. The
  coordinator box is only reachable when no particular service has to act,
  which is when there is nothing to send it a command about.

Smallest fix: ask about order and refusal first (depend on each other, can
refuse or need undo: coordinator). Then ask "Do you need the answer now, or
has the **sender's** job failed if one service does not act?" (call or
command), else publish. Use the same wording in the "First" section, the
picture's `desc` and self-check 1 ("no particular service has to be told").
Drop "or cannot be late" from the `desc`, or add it to the text: it is nowhere
else, and a coordinator does not make work faster.

### E2. "It watches for events it has not handled" cannot be done

A consumer cannot watch for what never reached it. Scenario: invoicing's
subscription is missing or filtered wrongly, or an event is dead-lettered
elsewhere or ages out of the log. Parcel 81's "delivered" is its last event, so
no later number shows a gap. Invoicing sees nothing wrong and the sender is
never charged.

Smallest fix: "invoicing owns it: it subscribes, and it compares its invoices
with the tracker's delivered parcels now and then." The page already says this
for copies under "A consumer's copy drifts".

### E3. The replay defence breaks the rebuild, and misses the consumer most at risk

"Check that your record of handled messages reaches back as far as the replay
does."

- Rebuild: a depot count is wrong, so you clear it and rewind its consumer.
  With step 33's statement and `handled` reaching back, every event is skipped
  and the count stays empty. Clearing `handled` to get round this removes the
  protection for any outside effect that consumer also has.
- New consumer: an e-mail consumer added, renamed or redeployed under a new
  group name, starting from the beginning, has no rows under its name
  (`handled` is keyed by consumer and message). It sends every old e-mail.
  The check offers nothing.

Smallest fix, replacing the "record reaches back" addition: "Keep a consumer
that acts on the outside world apart from one that builds a view. Rewind only
the view, clearing its data and its handled IDs together. Start a new sending
consumer from now, not from the beginning." Keep the rehearsal.

Related, self-check 3: "the report publishes events that it listens to"
describes a loop, not customer e-mails. It should read "that the e-mail sender
listens to". Such events also carry new IDs, so the sender's handled record
does not stop them.

### E4. Step 14's method, as summarised, breaks on old events

"Add the new field beside the old, move consumers, then remove the old one."
A database column can be backfilled. Published events cannot. Scenario: the
weight moves from kilograms to a new grams field, consumers move to grams and
the old reading code is deleted. A queued, dead-lettered or replayed event from
before the change has no grams field. The consumer fails, or charges for zero.

Smallest fix: add "A consumer keeps reading the old field while any event that
has only it can still arrive or be replayed."

## Gaps

- **Fetch can return an older state.** Notification is the default, and the
  only trap named is a fetch that is newer than the event. If the fetch is
  served by a read replica or cache, event 4 can fetch state 3; stored as 4, and
  with no later event, it stays wrong. Add: store the version that came with the
  fetched data, and if it is lower than the event's, retry later.
- **"Number the events" is only half the defence.** The check (apply only a
  higher number, in the same write; next number for changes) is what stops
  disorder. Say it in "A consumer's copy drifts". Numbering alone does nothing.
- **A new consumer of state transfer starts with an empty copy.** A queue gives
  it nothing from before it subscribed, and a log only what retention kept.
  Say it needs an initial load from the sender.
- **Personal data.** Erasure is raised only for event sourcing. State transfer
  puts customer data in the broker and in every consumer's copy. One clause in
  the table's "You take on" cell would do.
- **"Where steps have an order" is too wide.** Read literally, scan, then
  geocode, then notify, where nothing can refuse, gets a coordinator with
  undos. Step 34 gives that case an outbox. Narrow to "can refuse or must be
  undone", or say the coordinator here is for changing and seeing the order.
- **All or nothing.** The "no" branch leads to a coordinator even for a change
  that must never be seen half done. Step 34 keeps that in one database; a saga
  has no isolation. Add half a sentence.
- **Loops** are described with no defence on the page (only a platform limit
  for Lambda).

## Notes

- The table headed "How much goes in the event" has an event sourcing row,
  and the next heading says sourcing is a separate choice. Drop the row or
  widen the heading.
- A notification of "ID, what happened, version" has no trace ID, which the
  page later asks for in every event. Add it to the default contents.
- A correction needs its own higher version number, or the number check drops
  it.
