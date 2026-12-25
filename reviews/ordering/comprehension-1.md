**Verdict: PASS**

Comprehension review, round 1, of `content/decisions/ordering.md` (step 36).
Read: the page, and the phone screenshots `01` to `15` (light), plus dark
`02`, `04`, `05`, `06` for the slices with drawings and the decision table.
The three drawings were judged from the screenshots; the SVG files were not
opened separately.

No blocking confusion from the top through "How it fails". Eleven slowing
findings, two of them about instructions that cannot be carried out from the
page alone.

## Short answer restated

Ask for only as much order as the result needs, and never assume events are
applied in the order they were sent. If swapping two events changes nothing,
ask for none; if it matters only inside one entity, give each entity's events
a rising number at the source and have the receiver apply an event only when
its number beats the stored one, checked inside the write itself, dropping
late and repeated events; if it matters across entities, one writer numbers
everything and receivers apply strictly the next number.

That matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short answer | "in the same write" | Same write as what? On first read it is a loose phrase. The SQL later shows it, but the page never says in the body what the wrong version looks like (read the number, compare in code, then write). I only got that from the one line under "The order is lost after the broker". | slowing |
| 2 | The short answer | "Even across entities: one writer numbers every event. Receivers apply only the next number." | Why "only the next" here but "higher than the last" for one entity? The page explains the difference for change events, but never says why the across-entities case always needs the strict version. | slowing |
| 3 | In plain words | "Its price: a machine cannot act on its own message until it learns where that falls among everyone else's." | Abstract. No example. I could not picture which machine, or what "act on its own message" means for the parcel tracker. | minor |
| 4 | First: would swapping... | "Adding an item and removing it is a pair that does not." | Terse; I had to re-read to see it means "the two orders leave different results". | minor |
| 5 | Usually: only within one entity | "Step 18 showed Kafka keeping one key's events in order in one partition. Do not rest on that alone" | So in the usual case do I key the events by parcel id at the broker as well as numbering, or not? The table and the picture say "also key delivery" only for change events, which implies not keying in the whole-state case. This paragraph implies I already do. I cannot tell which. | slowing |
| 6 | The receiver compares | "One row changed: the event is applied. No row changed: it was late or repeated. Drop it. A parcel with no row yet counts as number 0." | The `UPDATE` shown changes no row when the parcel has no row. By the sentence before, that means "drop it", so the first event for every new parcel is dropped. "Counts as number 0" tells me the intent but not the statement to write (an insert first? an upsert with the same condition?). I cannot act on this from the page. | slowing |
| 7 | When the event is a change | "Then also key delivery by the entity's id." | "Key delivery" is used as a verb and never explained. I guess: set the message key to the parcel id so the broker hands out one parcel's messages in order. The page also does not say why keying is needed here and not in the whole-state case, nor why it is needed at all if the receiver holds gaps anyway. | slowing |
| 8 | When the event is a change | "Hold a higher one until the gap fills... backs off and tries again later." | How do I hold it? Leave the message unacknowledged? If delivery is keyed and one message per key is out at a time, an unacknowledged number 2 seems to block number 1 from ever arriving behind it. And what if the gap never fills? No instruction. Cannot be acted on from the page alone. | slowing |
| 9 | Rarely: across entities | "one writer numbers every event" | What is the writer, concretely? One process, one database row, one partition? The page points to a leader in lecture notes and to consensus in another step. I know the shape, not what to build. Also no word on what a receiver does with a number higher than the next (hold, presumably). | slowing |
| 10 | The decision in one picture (table) | "An event arrives late or repeated / Its number is not higher: drop it" | Fine as a rule, but in the "apply only the next number" rows, "not higher" is one of two failing cases (the other is "too high: hold"). The row is right; I had to work out it covers all branches. | minor |
| 11 | What it costs | "visibility timeout", "unacknowledged messages", "publish availability", "published in one region" | None of these is explained here or listed under "Before you read". I could guess the first two from having used a queue. | slowing |
| 12 | What it costs | "In our words: a blocked key or a broken order." | Cryptic. I think it means: a message that keeps failing either blocks its key, or is moved aside and order is lost. It took two reads, and it does not tell me which to pick. | slowing |
| 13 | What it costs / Rough numbers | "handler", "consumer", "subscriber", "receiver" | Four words. I assumed they are the same thing. The page never says so. | minor |
| 14 | Rough numbers | "Key by depot." | Until now the key was the parcel. It is not said that this is a deliberately coarse key chosen to show the problem; I worked it out from "more, finer keys". | minor |
| 15 | Rough numbers | "SQS FIFO: 300 calls a second for each action on each partition" | "Partition" here is not the log partition of step 18, "action" and "calls" are not explained, and I do not know how these figures relate to the 50 a second just worked out. I skimmed it. | slowing |
| 16 | How it fails: before the broker | "`enable.idempotence` off, retries on and more than one request in flight, a failed batch..." | "Request in flight" and "batch" are not explained. I got the gist (a retry lands behind a later send). The defence, "where they are made, not where they are sent", is clear only because of the earlier "sender numbers" paragraph. | minor |
| 17 | How it fails: the number does not match the order of commits | whole subsection | I could follow the mechanism. What I could not tell: does this break the numbering the page just told me to use (a number on the parcel's row, plus one in the scan's transaction)? The page does not say that scheme is safe or unsafe. And the defence is a feature of one product, described as "a mark that does not move past a hole"; if I do not use Marten I have no instruction. | slowing |
| 18 | How it fails: a timestamp stands in | "If a change failed to arrive unnoticed" | Reads at first as "failed to (arrive unnoticed)". Meant: failed to arrive, and nobody noticed. | minor |
| 19 | Rarely / navigation | "step 37 decides when" and the footer "Next on the path · step 38" | Consistent once I read the "Not written yet" line; a small stumble. | minor |
| 20 | Check yourself 2 | "The count: ask for no order." | A repeated "lent" event would count a loan twice. The page's drop rule for repeats lives only in the numbered branches. The no-order branch says nothing about repeats. | minor |

## Terms used before explained, or never explained

- "in the same write": used in the short answer, shown later, never defined in words.
- "key delivery" (as a verb): never explained.
- "visibility timeout", "unacknowledged", "outstanding batch", "publish availability", "region": never explained.
- "partition" in the SQS sense, "action", "calls", "quota": not explained.
- "request in flight", "batch" (Kafka producer): not explained.
- "leader", "consensus": linked to step 20, not listed under "Before you read".
- "outbox relay": attributed to step 34, not listed under "Before you read".
- "event store", "mark" (Marten): not explained.
- "handler": used from "What it costs" on without saying it is the consumer's code.
- "single point of failure": not explained (I know it from work).
- "Going deeper": "commands", "transaction protocol", "torn" do not appear or are unexplained; acceptable there.

"event", "entity", "dead-letter topic", "message group", "FIFO", "hot key",
"sequence" and the three sizes of order are all defined where first used.

## Check yourself: my answers before opening

1. The least that keeps the result right. None if swapping changes nothing; per entity, numbered at the source with a higher-number check in the write and late or repeated events dropped; across entities, one writer numbering all and receivers taking only the next number. **Matched.**
2. The loans count needs no order. The "is it in" page needs order per copy: number each copy's events, apply only a higher number in the same write. **Matched.**
3. Order was lost after the broker: the retried "checked in" was applied after "checked out" because the board trusted arrival order. Fix: number per room, conditional write, drop the late one. **Matched.**

No question tests the change-event branch or the across-entities branch in a scenario.

## Pictures

- **finished-out-of-order** (slice 02): the broker hands event 3 to consumer A and event 4 to B; B writes first, A writes late over it; the customer sees the wrong status. Readable at phone width, light and dark. The red dashed arrow and "2nd, late" label carry the point.
- **number-check-both-orders** (slice 04): two columns, one per arrival order, both ending at "delivered, number 4". Readable, light and dark. The best picture on the page.
- **how-much-order** (slices 05 to 06): two yes/no questions leading to three outcome boxes. Readable, light and dark. It is tall: on a phone the "yes" branch box is a screen below question 2, but the text is legible and nothing is clipped.

No picture is blank or unreadable.

## Tables

- The decision table renders as a real two-column table at phone width, light and dark, all five rows legible.
- The Sources table does not render as a grid on the phone: each source is a stacked card with "Access:" and "Used for:" labels. It is readable and looks deliberate; noted because you asked whether every table renders as a table.

## Do the summary, short answer, table, picture and self-check answers agree?

On the three main branches, yes: the same words in all five places.

Two edge cases are not carried everywhere:

- **Event is a change, not the whole state.** Present in the body, the table and the picture. Absent from the summary, the short answer and self-check answer 1. A reader who stops at the short answer and has change events ("one more failed attempt") will apply "higher than the last", skip an event and get a wrong count without knowing.
- **Late or repeated: drop it.** Present in the summary, short answer, table, picture, answers 1 and 3. Answer 2 leaves it out, which is harmless.

No place contradicts another.

## Can every instruction be acted on from the page alone?

- No order: yes.
- Number at the sender: yes (number on the entity's row, plus one in the same transaction, uniqueness on id and number).
- Receiver's check: yes for an existing row. **No for the first event of an entity** (finding 6).
- Whether to key delivery in the usual, whole-state case: unclear (finding 5).
- Change events, "key delivery" and "hold until the gap fills": **no** (findings 7, 8).
- One writer across entities: only in outline (finding 9); the page defers to steps 20 and 37, which is honest but leaves nothing to build.
- Defence against sequence numbers out of commit order: **no**, unless I use Marten (finding 17).
- Too-coarse key: yes (work out 1 ÷ handler time, compare with the key's rate, use finer keys).

## Where I would stop

After the decision picture. By then I have the rule, the SQL and the worked
orders, and as far as I can tell it is true. It is not quite complete: I
would leave not knowing how to create the first row, and with only a slogan
for change events. I would skim "What it costs", read the worked sum in
"Rough numbers", skip the SQS quotas, and read "How it fails" for its four
headings and defences.

## Layers

Followed everything through "How it fails" with the slowdowns listed. "Going
deeper": the timestamp and gap paragraphs were clear and useful (the gap one
arguably belongs higher, since it limits "apply only the next number"). The
Jepsen paragraph lost me at "committed part of it": I do not know what a
Kafka transaction is, so I could not tell what went wrong.

## The three changes that would help most

1. Say what the receiver does for an entity's first event, so that the shown statement and "counts as number 0" do not contradict "no row changed: drop it".
2. Make the change-event branch something a reader can act on and cannot miss: explain "key delivery", say how a higher number is held and what happens if the gap never fills, and carry the branch into the short answer, summary and self-check. Also settle whether the usual whole-state case keys delivery or not.
3. Under "The number does not match the order of commits", say whether the page's own per-entity counter is exposed to this, and give a defence that does not depend on one product.
