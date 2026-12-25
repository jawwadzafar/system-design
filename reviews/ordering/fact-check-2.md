# Fact check, round 2: `ordering` (step 36)

**Verdict: PASS**

No claim is `not supported` and none is `could not verify`. Every round 1
fix is applied as worded. The repaired SQL example and the new mechanism
for change events both end right in every case walked through below.

Six wording fixes are listed. Two of them are in our own example and
should not be skipped, because a reader who copies the text as printed
meets an error the page does not prepare them for:

- The refused insert raises an error. The page calls it "as expected" but
  does not say to ignore it, and in PostgreSQL an error inside a
  transaction makes the update that follows fail too (claim 7).
- The pseudo-code for change events never creates the entity's row, so as
  written the first event of an entity is never applied (claim 14).

Both fail loudly, not silently, and each has a fix that fits the word
limit.

Date of check: 25 December 2026. Scope: what
`reviews/ordering/changes-after-round-1.diff` changed, the ledger, and the
"Our own reasoning" list. Unchanged text was not re-checked.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 13 |
| supported with a wording fix | 6 |
| not supported | 0 |
| could not verify | 0 |
| own inference, labelled, reasoning holds | 26 |
| **Total** | **45** |

Two of the six wording fixes (claims 7 and 14) are on our own reasoning:
it holds, but a condition it depends on is not stated.

## The diff

The diff covers three files and no others: the page, and the pictures
`how-much-order.svg` and `number-check-both-orders.svg`. The third picture,
`finished-out-of-order.svg`, is not in it and was not re-checked. All 306
added lines of the diff are present in the files as they stand, so the
diff describes the page that was checked.

## How the sources were read

Seven sources were downloaded again in this session, each with one plain
request under the command-line client's default name and no automatic
redirects, and read as text (pages through a text browser, the PDF through
a text extractor). No summarising tool was used. Pictures in the sources
were not seen.

Robots files were read first for every host opened:

- `docs.stripe.com`: a content signal that says yes to AI use.
- `docs.aws.amazon.com`: disallows old dated folders only; the pages used
  are outside them.
- `jepsen.io`: disallows one folder, not used.
- `docs.cloud.google.com`: no rule against the path.
- `www.cl.cam.ac.uk`: disallows four folders, none used.
- `www.infoq.com`: names no AI client; the path is not disallowed.
- `docs.wise.com`: no robots file (a not-found answer).

Opened: Stripe's webhooks page; the three SQS pages; the Jepsen report;
the Pub/Sub ordering page; Kleppmann's notes; the talk's transcript page;
Wise's page. Not re-opened, because their sentences were only shortened or
reworded exactly as round 1 prescribed: Particular, Kafka, Azure,
Elasticsearch, Dudycz, Cloudflare, the AWS report, the Wormhole paper. No
source the notes record as refused was opened.

## Round 1 fixes, one by one

| Round 1 item | Applied as worded? |
|---|---|
| 1. Blocking: the missing-row case | Yes, by the second route round 1 allowed: an insert at number 0 before the update. Walked through below |
| 2. Name Bufstream | Yes: "Seen in Bufstream and in Kafka, with the official Java client at version 3.8.0." Ledger row names it |
| 3. Drop "only" from the high-throughput sentence | Yes, exact |
| 4. The unique index as hedged advice | Yes, exact |
| 5. Add-and-remove as our example | Yes, exact; moved out of the Kleppmann row into our list |
| 6. "Two authors for Particular Software" | Yes, exact |
| 7. "Pub/Sub pull allows one outstanding batch per key" | Yes, exact; ledger says "for pull" |
| 8. "among its challenges" | Yes, on the page and in the ledger row's use |
| 9. "which promise no order" | Cut, as allowed; no ledger row needed |
| Close wording 1 (other keys) | Yes, exact |
| Close wording 2 (availability and delay) | Yes, exact |
| Close wording 3 (Wise's gap) | Yes, exact |
| Close wording 4 (Elasticsearch ledger row) | Yes, exact |
| Optional: "If a lost change went unnoticed" | Yes on the page. The ledger row still has the old phrase: see ledger findings |
| Ledger: Kleppmann, high-throughput, Wormhole, Jepsen rows | Yes |
| "The version check is Elasticsearch's and Tacey-Green's" | Corrected: the list now rests the higher-wins check on Elasticsearch and our reasoning |

## Claims

Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The rule, with the change-event branch, is the same in the summary, short answer, picture 3 and self-check 1 | 10, 22-34, 200, 344-348 | own inference, labelled | See "Do the four places agree?" | none |
| 2 | The broker hands a message out again until a consumer acknowledges it | 38-40 | supported | Our step 18 page: redelivery of unacknowledged messages, and its timeline picture | none |
| 3 | The story with consumers A and B | 53-57 | own inference, holds | Agrees with picture 1 and its alt text | none |
| 4 | Kleppmann's notes: such updates "let consumers that see them in different orders agree" | 78-80 | supported with a wording fix | Section 5.3 speaks of replicas: if updates are commutative, replicas can process them in different orders and reach the same state. The notes do not speak of consumers | Replace `let consumers that see` with `let copies that see`; in the ledger row replace `letting consumers agree` with `letting copies agree` |
| 5 | The wrong version: read, compare in code, then write; a newer event can land between | 97-100 | own inference, labelled | Holds: nothing stops a second consumer between the read and the write | none |
| 6 | The insert creates a new parcel's row at number 0; the update then applies event 1 | 104-113, 119-122 | own inference, labelled | Walked through below. Holds | none |
| 7 | "For a known parcel the primary key on `parcel_id` refuses it, as expected" | 113-114 | supported with a wording fix | True. But a refused insert is an error raised to the caller in standard SQL and in every common database. The page does not say to ignore it. In PostgreSQL, if both statements share a transaction, the error aborts it and the update fails as well | See fix 1 below |
| 8 | One row changed: applied. None: late or repeated | 114-115 | own inference, holds | Holds now that the row always exists before the update runs | none |
| 9 | The three cases worked by hand | 118-131 | own inference, labelled | Redone: 0 < 1 applies; 2 < 4 applies; 4 < 3 is false, no row | none |
| 10 | Picture 2, its alt text and caption | 133-135 | own inference, labelled | Agree with the statements and with each other. See below | none |
| 11 | What "key delivery" means; whole-state events do not need it | 140-143 | own inference, labelled | Holds: with higher-wins in the same write, the row ends at the highest number delivered, whatever the arrival order | none |
| 12 | A change must be applied once, in turn; the branch is our construction | 147-148 | own inference, labelled | Holds | none |
| 13 | Keying delivery so events mostly arrive in turn and few wait | 150-151 | own inference, labelled | Holds | none |
| 14 | "Apply only the next number. For event 4 the condition is `version = 3`"; the pseudo-code's "conditional write, version = n - 1" | 152-153, 160-161 | supported with a wording fix | Holds only if the entity's row already exists at number 0. The pseudo-code does not create it. As written, event 1 of a new entity changes no row, is saved as held, and is never applied, because "apply it the same way" meets the same missing row. The entity stops at the time limit | See fix 2 below |
| 15 | Tacey-Green: a consumer that meets number 2 before number 1 backs off to retry later | 155-156 | supported | Transcript: "I'm not going to process event two. I'm going to back off." | none |
| 16 | Keyed, backing off can stall: the broker sends nothing else of that key meanwhile | 156-157 | own inference, labelled | Holds. The SQS delivery-logic page says no more of a group is returned until the received message is deleted or becomes visible again, and then the same message is first in line | none |
| 17 | The pseudo-code on arrival: apply, drop, or save and acknowledge | 160-167 | own inference, labelled | Walked through below. Holds, given the row exists | none |
| 18 | The job every few seconds | 169-175 | own inference, labelled | Walked through below. Holds | none |
| 19 | A limit well above normal lateness; never skip a gap | 177-178 | own inference, labelled | Holds: a skipped change is lost for good | none |
| 20 | Fetch the stopped entity's state and number from the sender, then apply held events above it | 178-180 | own inference, labelled | Holds under assumptions the page does not state. See "What the mechanism assumes" | none required |
| 21 | Stripe "tells consumers to fetch what an early event depends on" | 180-181 | supported with a wording fix | "Event ordering": "You can also use the API to retrieve any missing objects", with the example of fetching the invoice, charge and subscription when a later event comes first. It is offered as something one can do, not an instruction | Replace `likewise tells consumers to fetch` with `likewise says consumers can fetch`; in the ledger row replace `the advice to fetch` with `that a consumer can fetch`; in our list replace `gives the advice to fetch` with `says a consumer can fetch` |
| 22 | One counter row that every scan's transaction raises by one, so all scans take turns | 188-190 | own inference, labelled | Holds: the update locks the row until commit, so scans commit in number order | none |
| 23 | Across entities, apply only the next number: a skipped event concerns another entity, so nothing later repeats it | 190-192 | own inference, labelled | Holds. Higher-wins on one shared number would drop a late event about a different entity, and no later event restores it | none |
| 24 | Picture 3: "consumers"; "until the gap fills, up to a time limit" | 200, the picture | own inference, labelled | Picture text, its description and the alt text say the same | none |
| 25 | Under no order the consumer must still drop repeats | 206-207 | own inference, labelled | Holds: a scan counted twice gives a wrong count | none |
| 26 | "message group, its word for a key" | 215 | supported with a wording fix | The delivery-logic page: the key is the message group ID; a message group is the "distinct, ordered group of messages" that share one. The group is not the key | Replace `**message group**, its word for a key, in` with `**message group**, one key's messages, in` |
| 27 | Visibility timeout: the time received messages stay hidden | 217-218 | supported | Same page: a message retrieved but not deleted "remains invisible until the visibility timeout expires" | none |
| 28 | Move a failing message aside if events carry whole states; let it block its key if they carry changes | 222-224 | own inference, labelled | Holds as a choice between the two harms the Pub/Sub page names. See "What the mechanism assumes" for the one case it leaves open | none |
| 29 | Pub/Sub pull: one outstanding batch per key; "handed out, not yet acknowledged" | 234-235 | supported | "Only one batch of messages can be outstanding for an ordering key at a time", under pull. The gloss is ours and fair | none |
| 30 | Keying by depot is coarser than by parcel; one sequence for everything is one key | 240, 244 | own inference, labelled | Holds | none |
| 31 | The sums | 237-245, 251 | supported | Redone below | none |
| 32 | Documented limits "are quotas for a whole queue" | 247-248 | supported with a wording fix | The first figure under it is not for a whole queue: the quotas page limits "each partition in a FIFO queue" to 300 a second for each API action. Only the high-throughput figures are for a queue | Replace `are quotas for a whole queue, not measurements` with `are quotas per queue or partition, not measurements` |
| 33 | The 50 is one key's ceiling inside the quota | 248 | own inference, labelled | Holds | none |
| 34 | A partition is SQS's "own split of a queue" | 250-251 | supported | High-throughput page: SQS stores a FIFO queue's data in partitions, "an allocation of storage for a queue"; a queue can span several; SQS manages them, not the user | none |
| 35 | "each kind of request" for the vendor's "API action" | 250 | supported | Quotas page: per API action, naming send, receive and delete | none |
| 36 | Step 35's telling of the AWS report | 275-278 | supported | Our published step 35 page: each program "checked once, before starting, that its plan was newer than the last one applied"; one ran unusually slowly; it wrote its older plan over the newer. The page's "The reading is ours" matches step 35 | none |
| 37 | Step 34's relay "sends rows from a table to the broker" | 286-288 | supported | Our published step 34 page: the relay hands each committed outbox row to a broker and deletes or marks it once accepted | none |
| 38 | This page's counter is not exposed: a second scan of the parcel waits for the first to commit; a rollback takes the number back | 290-292 | own inference, labelled | Holds. See "The counter argument" | none |
| 39 | A relay that picks rows by a "not yet sent" mark finds a row that commits late | 294-296 | own inference, labelled | Holds: the row is unmarked whenever it becomes visible. Agrees with step 34, whose relay "deletes or marks" a row once the broker has it | none |
| 40 | If that row leaves after a higher number, the consumer's check covers it | 296-297 | own inference, labelled | Holds for all three branches: higher-wins drops it or applies it rightly; next-only holds the later one | none |
| 41 | Stripe: events can arrive in another order than they were made | 314-315 | supported | "Stripe doesn't guarantee the delivery of events in the order that they're generated" | none |
| 42 | "Bufstream is a Kafka-compatible broker" | 336 | supported | The report's own opening summary: Bufstream is "a Kafka-compatible streaming system". "Broker" is our word for it. See ledger findings | none |
| 43 | Seen in Bufstream and in Kafka, with the official Java client at version 3.8.0 | 335-336 | supported | The traced case is in the Bufstream test; "We observed aborted reads and torn transactions due to process pauses in Kafka as well"; the client is stated vulnerable "as of version 3.8.0" and was the version tested | none |
| 44 | With pauses and network faults injected | 332-333 | supported | Test design: pauses, crashes, clock skew and network partitions | none |
| 45 | Self-check 2 and 3, shortened | 355-366 | own inference, labelled | Same instruction as the short answer's second branch | none |

## The repaired example, walked through

The page names no database, so the statements were judged against standard
SQL and against the behaviour of common databases. Both statements are
valid standard SQL.

**First event of an entity.** No row. The insert makes the row: "none
yet", 0. The update: 0 < 1, one row changed. Stored: "collected", 1.
Correct.

**A newer event.** Row is "at depot", 2. Event 4. The insert is refused by
the primary key. The update: 2 < 4, one row changed. Stored: "delivered",
4. Correct.

**An older event.** Row is "delivered", 4. Event 3. Insert refused. The
update: 4 < 3 is false, no row changed. Stored: "delivered", 4. Correct:
the event is dropped.

**The same event twice.** Row is "delivered", 4. Event 4 again. Insert
refused. The update: 4 < 4 is false, no row changed. Stored: "delivered",
4. Correct. The page covers this in prose ("late or repeated") and not in
the worked block, which is fine: the ledger says three cases.

**Two consumers, two events of one entity, the same moment.**

- New entity, events 1 and 2. Both insert. The primary key lets one
  through; the other waits for it and is then refused. Both updates want
  the same row, so the database runs them one after the other. If event 2
  goes first, the row is at 2, and event 1's condition, read again against
  the changed row, is false: dropped. If event 1 goes first, event 2 then
  applies. Stored either way: event 2's status, 2. Correct.
- Known entity, events 3 and 4. The same, without the insert. Stored:
  "delivered", 4. Correct.
- This holds at the default isolation level of the common databases. At a
  stricter level some databases answer the second update with a
  serialisation error instead of waiting; the message is then handed out
  again and the retry ends in the same place.

**Do the two statements need one transaction?** No. Each is safe alone. A
crash between them leaves the row at "none yet", 0; the message was not
acknowledged, so it comes again, the insert is refused and the update
applies. The page does not say either way.

**What the page does not say.**

- A refused insert is an error, not a quiet no-op. In standard SQL it is
  an integrity-constraint exception; the statement has no effect and the
  caller is told. The page says the refusal is "as expected" but not that
  the consumer must catch that error and carry on to the update. A reader
  whose code stops on any database error will fail on every event after a
  parcel's first.
- In PostgreSQL an error inside a transaction block aborts the block, and
  every later statement in it is refused. A reader who wraps the two
  statements in one transaction, which steps 33 and 34 have taught as a
  good habit, gets no update for any known parcel. Other common databases
  undo only the failed statement. Run outside a transaction, the pair
  works everywhere.
- Between the two statements a new parcel's row reads "none yet" at number
  0. A customer could see that for a moment. Harmless, and true.

**Fix 1.** Two forms; either is enough to pass, the second is better.

- Smallest, one word longer: replace `refuses it, as expected.` with
  `refuses it: ignore that error.`
- Fuller, four words longer: replace ``For a known parcel the primary key
  on `parcel_id` refuses it, as expected.`` with `Run it outside any
  transaction: for a known parcel the primary key refuses it. Ignore that
  error.` To pay for it, cut three words on the next line: replace `None:
  the event was late or repeated, so drop it.` with `None: late or
  repeated, so drop it.` Net: one word longer.
- If the fuller form is taken, the list item on the SQL statements may add
  "and ignoring that error".

**The picture.** `number-check-both-orders.svg`: the top box creates the
row at number 0 and applies event 1 because 1 is higher than 0. Then the
stored row "at depot", 2. Left column: 3 higher than 2, apply; 4 higher
than 3, apply. Right column: 4 higher than 2, apply; 3 not higher than 4,
drop, row unchanged. Both end at "delivered", 4. The picture's own
description, the alt text on the page and the caption "Our own example and
drawing" agree with it and with the two statements. The picture does not
show the refused insert; nothing in it contradicts it.

## The mechanism for change events, walked through

All cases assume the entity's row exists at number 0 before its first
event (see claim 14).

**Events 1, 3, 2.** Event 1: condition version = 0, one row changed,
applied, acknowledged. Row at 1. Event 3: condition version = 2, no row
changed; the row reads 1; 3 is higher; saved in held with the time;
acknowledged. Event 2: condition version = 1, applied. Row at 2. The job:
held event 3 is now the next number; applied the same way; deleted. Row at
3, all three changes applied once, in turn. Correct. Event 3 waits at most
one pass of the job.

**Events 1, 3, and 2 never arrives.** Event 3 is held. Each pass finds it
neither next nor lower. Once it is older than the limit, the entity is
stopped and an alert raised. Nothing is skipped. After the fetch from the
sender, say at number 5, held event 3 is not above 5 and is deleted; a
held event 6 is next and is applied. Correct, under the assumptions below.

**A duplicate of a held event.** Event 3 arrives again before event 2.
Condition fails; the row reads 1; 3 is higher; it is saved again. The held
table now has two rows for event 3 unless it has a unique key, which the
page does not ask for. Either way the result is right: the job applies the
first copy, and finds the second "not higher" on the next pass and deletes
it. The conditional write is what makes this safe.

**A crash between saving a held event and acknowledging it.** The message
is handed out again. If the gap is still open this is the duplicate case
above. If the job has applied the event meanwhile, the condition fails,
the row is at or above the event's number, and it is dropped. Correct.

**Also checked.**

- A crash between "apply" and "delete" in the job: the held row is found
  "not higher" on the next pass and deleted. Correct, and this is why the
  second branch of the job is needed.
- A crash after applying an event and before acknowledging: the repeat
  finds the row at its own number and is dropped. Correct.
- The row moves between "no row changed" and "read e's version": every
  outcome leads to drop or held, and both are right.
- Two copies of the job at once: the conditional write lets one win.

### What the mechanism assumes

The reasoning holds as worded. It rests on these, none of which is false
and none of which the page states:

1. The entity's row exists at number 0 before its first event (claim 14).
   This one needs the fix.
2. The change and the new number are written in one statement or one
   transaction. "Conditional write" implies it. An effect outside the
   consumer's own database, such as sending a message, is not covered.
3. The held row is committed before the message is acknowledged. The order
   of the lines in the pseudo-code says so.
4. The sender numbers each entity with no holes. The page says this under
   "Going deeper" (Wise's sequence that can skip).
5. The sender can return an entity's state and number together. If it
   cannot, the stopped entity stays stopped. The page gives no other way
   out.
6. Several held events of one entity clear one per pass unless the job
   takes them in number order.
7. "Stop applying e's events" needs no extra switch: past a gap, no later
   event can meet its condition.
8. For the across-entities branch, "hold later ones, as above" makes the
   whole stream the entity: a gap that never fills stops every consumer
   until the state is fetched. The page says one writer "costs its
   capacity and its availability" but not this.
9. For the dead-letter choice (claim 28): moving a whole-state event aside
   is harmless when a later event follows. If it was the entity's last,
   the row stays old until someone works the dead-letter topic. The number
   check makes that late handling safe.

Is the page honest about the limits? It says plainly that the branch is
"our construction", and the list repeats it part by part. It does not
claim the mechanism was tested or measured. That is honest enough; the
only assumption that can mislead a reader is the first.

**Fix 2.** Same length. Replace ``For event 4 the condition is `version =
3`.`` with ``Same two statements; for event 4, `version = 3`.`` That
carries the insert at number 0 into this branch.

### Agreement with steps 34 and 35

- Step 35 (published): a conditional write in place of a lock, and a check
  that must travel with every write. This page's "in the same write" is
  the same rule. No conflict.
- Step 34 (published): an outbox relay that deletes or marks a row once
  the broker has it; a message can go out twice; the consumer makes
  repeats harmless. This page's "not yet sent" mark and its number check
  fit. Step 34 also reports AWS's advice that messages go out in the order
  the database changed. This page says a row that leaves late is covered
  by the consumer's check. That is an addition, not a contradiction, and
  it is labelled ours.

## The counter argument

Claim: the page's per-parcel counter is not open to the failure Dudycz
describes.

- What increments it: the transaction that records a scan adds one to a
  column on the parcel's row.
- What lock that holds: an update takes a lock on the row and keeps it
  until the transaction commits or rolls back.
- So a second scan of the same parcel cannot read or raise the number
  until the first has finished. Commits for one parcel come in number
  order. A rollback restores the old value, so no number is lost. A
  database sequence does neither: it is not undone and does not wait.
- Condition: the adding is done by the update itself, or under a row lock.
  If code reads the number and writes it back plus one without a lock, two
  scans can take the same number; the unique index the page cites from
  Tacey-Green then refuses one. Numbers still never commit out of order.
- The same argument covers the single counter row of the across-entities
  branch, where every scan waits for the one before.
- Limit, which the page handles: the relay's own reading position can
  still be a sequence on the outbox table. The "not yet sent" mark is the
  page's answer to that, and it holds.

The argument holds and is labelled, on the page and in the list.

## Do the four places agree?

| Branch | Summary | Short answer | Picture 3 and alt text | Self-check 1 |
|---|---|---|---|---|
| Swapping changes nothing | none | no order | ask for no order | no order |
| Within one entity | number; apply only a higher number, in the same write | the same, "not before", otherwise drop | the same; late or repeated: drop | the same; drop late or repeated |
| Events carry changes | only the next | only the next; hold later ones | key delivery; only the next; hold until the gap fills, up to a time limit | only the next; hold later ones |
| Across entities | one writer numbers all | one writer; apply only the next | one writer; consumers apply only the next | one writer; apply only the next |

The conditions and instructions are the same in all four. They differ only
in detail: key delivery and the time limit are in the picture and the body
but not in the short answer or self-check 1, and the summary leaves out
the consumer's half of the last branch. Nothing conflicts. Self-checks 2
and 3 give the second branch's instruction in the same words.

**The table that was cut.** It had five rows: no order; one entity; change
events; across entities; a late or repeated event. All five are in the
short answer and in picture 3 with its alt text. Nothing it carried is
missing.

## Sums

- 1 ÷ 0.02 = 50. Correct.
- 120 − 50 = 70. Correct.
- Ten minutes is 600 seconds; 70 × 600 = 42,000. Correct.
- 3,000 ÷ 50 = 60. Correct.
- 300 calls × 10 messages = 3,000. Correct; the vendor's page gives the
  same.

## What was cut

- **The decision table.** No reference to it remains; the list item now
  says "the two questions in the picture".
- **Marten and its ledger row.** No mention remains on the page. The
  defence in that section is now ours and labelled so. No claim rests on
  the removed row.
- **The one-region clause.** Gone from the page and from the Pub/Sub row.
- **"which promise no order".** Gone. The quotas row still lists "nearly
  unlimited", which the page still uses.
- **"We found no measurement".** Gone from the body. "Left out" still says
  it, first in its list.
- **Two Kleppmann sentences** (the ranking of delivery promises and its
  price). Gone from the body. The Kleppmann row now lists "the levels of
  delivery order, weaker to stronger, which our three sizes simplify". The
  only text resting on that is the list item "Kleppmann's notes rank
  different levels". That is a thin but honest use.
- **The sentence on step 18 and Kafka.** Gone; nothing refers to it.
- "Left out" still matches the notes: no measurement, no first-hand
  production report, the second-hand single-thread figure, the unsourced
  partition-count claim, the unchecked later Kafka releases, the refused
  sites and the unopened book.

## Close wording

No run of words in the changed text follows a source closely without
quotation marks. Checked against the source text: the Stripe sentences,
the SQS sentence on a group's messages, the Pub/Sub sentences, the Jepsen
paragraph, the Kleppmann sentence and the Wise sentence. The two marked
quotations ("usually per order ...", "nearly unlimited") are exact and
short. The retelling of step 35 reuses our own published wording, which is
ours to reuse.

## Ledger findings

- **Jepsen row and the new sentence on Bufstream.** The sentence does not
  rest on round 1's report alone. The Jepsen report's opening summary
  calls Bufstream a Kafka-compatible streaming system, and the row's
  access note lists "the summary" as read. The row covers it.
- **Stripe row.** Lists the fetch; the "Event ordering" section, which the
  row says was read, contains it. Wording per claim 21.
- **High-throughput row.** Lists the partition as SQS's own split; the
  section on partitions is inside the part read. I read the whole page as
  text this round, including the opening paragraphs that carry the advice
  on message groups; its two diagrams were not seen. The level may be
  raised to `full text read` (diagrams not seen), by the fact checker,
  round 2.
- **Cloudflare row.** Still has the phrase round 1 flagged as ambiguous.
  Replace `a change that failed to arrive unnoticed never being asked for
  again` with `a lost change that went unnoticed never being asked for
  again`.
- **Wormhole row.** The use says "challenges"; the access note still says
  "the requirements in the introduction". Replace `the requirements in the
  introduction` with `the challenges in the introduction`.
- **Kleppmann row.** Per claim 4.
- **Quotas row.** Says "each action" where the page says "each kind of
  request". Same thing; no change needed.
- No row lists a use that is gone from the page. No claim on the page
  rests on a removed row, on a refused source, on memory or on a
  second-hand figure.
- Access levels otherwise match the research log. No talk is implied to
  have been watched.
- **"Our own reasoning" list.** Every new item of ours is in it: the wrong
  version; the two statements, the row at 0 and the refusing key; no keyed
  delivery for whole-state events; the whole change branch part by part;
  the counter row and the next-number rule across entities; the
  dead-letter choice and dropping repeats under no order; the counter not
  exposed and the "not yet sent" mark; the 50 as one key's ceiling. Each
  is also marked where it stands ("our own statements", "by our
  reasoning", "our construction", "our sketch", "Defence, ours").

## Link and layout findings

- The two new inside links, to steps 34 and 35, point to pages that exist
  and are published. Round 1's worry about publishing ahead of step 35 no
  longer applies.
- The seven outside addresses opened this round all answered directly.
- No blank line inside the ledger table or inside any list. Every
  paragraph that follows a list has an empty line before it.
- Cosmetic only: the answer to self-check 1 has one very long first line,
  and lines 285-286, 334-335 and 365-366 break early. They render as
  normal paragraphs.
- The short answer counts 100 words. None of the fixes below touches it.

## What could not be checked

- Pictures inside the sources were not seen.
- The talk was not watched; the transcript page was searched for the two
  passages used.
- The sources listed above as not re-opened were taken on round 1's
  reading, since their sentences changed only in length or to round 1's
  exact wording.
- The mechanism for change events is reasoning. It was walked through by
  hand, not run.

## Fixes, in order of weight

Net effect on length if all are taken with the fuller form of fix 1: one
word shorter. With the smaller form: one word shorter as well.

1. **Claim 7, lines 113-115.** Say what to do with the refused insert.
   Fuller form: replace ``For a known parcel the primary key on
   `parcel_id` refuses it, as expected.`` with `Run it outside any
   transaction: for a known parcel the primary key refuses it. Ignore that
   error.` and replace `None: the event was late or repeated, so drop it.`
   with `None: late or repeated, so drop it.` (net +1). Smaller form:
   replace `refuses it, as expected.` with `refuses it: ignore that
   error.` (+1).
2. **Claim 14, lines 152-153.** Replace ``For event 4 the condition is
   `version = 3`.`` with ``Same two statements; for event 4, `version =
   3`.`` (same length).
3. **Claim 21, lines 180-181.** Replace `likewise tells consumers to
   fetch` with `likewise says consumers can fetch` (same length); ledger
   row and list item to match.
4. **Claim 32, lines 247-248.** Replace `are quotas for a whole queue, not
   measurements` with `are quotas per queue or partition, not
   measurements` (same length).
5. **Claim 26, line 215.** Replace `**message group**, its word for a key,
   in` with `**message group**, one key's messages, in` (two words
   shorter).
6. **Claim 4, line 79.** Replace `let consumers that see` with `let copies
   that see` (same length); ledger row to match.
7. **Ledger.** The Cloudflare and Wormhole rows as worded above; the
   high-throughput row's level may be raised.
