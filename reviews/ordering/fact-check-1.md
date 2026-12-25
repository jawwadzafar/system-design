# Fact check, round 1: `ordering` (step 36)

**Verdict: FAIL**

One blocking finding, and it is in our own worked example, not in a source
claim: the SQL statement drops every event for a parcel that has no row yet,
while the sentence beside it says such a parcel "counts as number 0" (claim
22). A reader who copies the statement never stores a status at all. It is a
one-line fix. Everything else is a wording fix or a ledger correction. No
claim rests on a refused source, on memory, or on a second-hand figure.

Date of check: 25 December 2026. Page checked: `content/decisions/ordering.md`
as it stood in the working tree, with the three pictures in
`content/assets/ordering/`.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 39 |
| supported with a wording fix | 8 |
| not supported | 0 |
| could not verify | 0 |
| own inference, labelled or plainly ours, reasoning holds | 20 |
| own inference, reasoning does not hold as written | 1 |
| **Total** | **68** |

## How the sources were read

Every source in the ledger was downloaded again in this session with one
plain request under the command-line client's default name, with no
automatic redirects, and its text was read directly (web pages through a
text browser, PDFs through a text extractor). No summarising tool was used.
Pictures and charts in the sources did not survive extraction and were not
seen.

Robots files were read first for all seventeen hosts. None of the hosts in
the ledger refuses AI clients or the paths used. Points worth recording:

- `particular.net` names AI clients, welcomes them, and disallows a list of
  folders. The blog article is outside them (it disallows the blog's archive
  and tag folders only). Read under the folders-only ruling.
- `www.elastic.co` disallows the Markdown copies under its documentation
  folder. The HTML page was read.
- `jepsen.io` disallows one folder, not used.
- `blog.cloudflare.com` and `docs.stripe.com` carry content signals that say
  yes to AI use.
- `docs.wise.com` has no robots file (a not-found answer).
- The USENIX paper address only redirects. The host that serves the file has
  no robots file (a not-found answer); that was checked before the redirect
  was followed.
- The sources the notes record as refused (two tool or company sites, and
  the page deleted unread) were not opened. Nothing on the page rests on
  them.

One page outside the ledger was opened to check one clause: the SQS
Developer Guide page on standard queues (see claim 44).

## Claims

Line numbers are those of the page file.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The short answer: least order that keeps the result right; three branches | 22-33, summary, self-check 1 | own inference, labelled | Ledger: "The rule as a whole". Each branch checked below | none |
| 2 | Step 18: a broker passes messages; a log keeps order inside one partition | 37-39 | supported | Our step 18 page, the section on order within one partition | none |
| 3 | Step 19: a later timestamp does not prove a later event | 40-41 | supported | Our step 19 page, short answer | none |
| 4 | Step 33: a conditional write changes a row only if a condition holds | 42-43 | supported | Our step 33 page, "Letting the database refuse" | none |
| 5 | Two consumers, the earlier event stalls, the later is written first, the customer sees the older status | 47-56, picture 1 | own inference, labelled | Our example. See "Pictures and examples" for its likeness to a vendor's example | none |
| 6 | Three sizes of order, "our simplification" | 62-67 | own inference, labelled | Ledger says so | none |
| 7 | Kleppmann's notes rank delivery promises from weaker to stronger, ending at total order | 69-70 | supported | Section 4.2: the forms are arranged in a hierarchy; the strongest is the form that is both total and per-sender ordered | none |
| 8 | Price of total order: a machine cannot act on its own message until it learns where it falls | 70-72 | supported | Section 4.2: under the weaker forms a node delivers its own message at once; "This is no longer true in total order broadcast" | none |
| 9 | Counting scans per depot needs no order | 78-80 | own inference, holds | Addition commutes | none |
| 10 | Kleppmann: updates that give the same result in either order let receivers agree | 82-84 | supported | Section 5.3: updates must be commutative so the final result is the same in any order | none |
| 11 | "Adding an item and removing it is a pair that does not" (ledger credits Kleppmann) | 84, ledger row 1 | supported with a wording fix | True, but the notes do not give this pair as their example of updates that fail to commute. Section 5.1 uses add-then-remove to show a retry going wrong and a lost remove looking like a lost add. The attribution blurs who said it | Replace `Adding an item and removing it is a pair that does not.` with `Adding an item and removing it do not: our example.` and move the item out of the Kleppmann ledger row into "Our own reasoning" |
| 12 | Two engineers at Particular Software wrote in 2019 | 88-90 | supported with a wording fix | The article is by van der Stelt and Boike, dated 12 March 2019. Its author note calls only van der Stelt an engineer at the company; Boike's role is not stated | Replace `Two engineers at Particular Software, which sells a messaging framework, wrote` with `Two authors for Particular Software, which sells a messaging framework, wrote` |
| 13 | Quotation: "usually per order, per customer, or per product, not across the whole system" | 90-91 | supported | Exact, in the section asking whether ordered delivery is a requirement. Fourteen words, in quotation marks | none |
| 14 | Step 18 showed Kafka keeping one key's events in order in one partition | 93 | supported | Our step 18 page | none |
| 15 | The tracker keeps a number on the parcel's row; the scan's transaction adds one | 97-99 | own inference, labelled | Ledger. Reasoning holds: a number raised inside the row's own transaction has no holes, unlike a database sequence | none |
| 16 | Tacey-Green, head of engineering at Investec, described such numbering in a 2025 talk | 99-100 | supported | Speaker note on the talk's page gives the role and employer. The page is tagged with the 2025 Munich event and was published on 20 April 2026. Transcript: events of one aggregate stamped version one, two, three | none |
| 17 | "He added a uniqueness rule on entity id and number" | 100-101 | supported with a wording fix | From the first audience answer. He says "you're probably going to have to have some unique index" so one aggregate cannot have two events with the same version. It is advice with a hedge, not a statement of what was built | Replace `He added a uniqueness rule on entity id and number, so two writers cannot issue the same one.` with `He said this probably needs a unique index on id and number, so two writers cannot clash.` |
| 18 | The receiver stores status and last number; compare in the same write | 103-105 | own inference, labelled | Ledger: our reading of the AWS report | none |
| 19 | The SQL statement applies event 4 to a row at number 2 | 107-111 | own inference, holds | 2 is less than 4: one row changes | none |
| 20 | One row changed means applied; no row changed means late or repeated | 113-114 | own inference, holds only if the row exists | See claim 22 | see 22 |
| 21 | The three walk-throughs: 3 then 4; 4 then 3; 4 again | 116-120 | own inference, holds | Redone by hand, see "Sums and the picture" | none |
| 22 | "A parcel with no row yet counts as number 0" | 114 | own inference, reasoning does not hold as written | An `UPDATE` on a parcel with no row changes no row. By the sentence before it, that event is "late or repeated" and is dropped, so the first event of every parcel is lost and so is every later one. The statement shown does not treat a missing row as number 0 | Replace `A parcel with no row yet counts as number 0.` with `Create each parcel's row at number 0 first.` |
| 23 | Elasticsearch documents such a check between its own copies of data | 126-127 | supported | Opening paragraphs: replication requests may arrive out of sequence; each operation gets a sequence number from the primary so a lower number never replaces a higher | none |
| 24 | Whole-state events tolerate a skipped event; change events do not | 131-133 | own inference, labelled | Ledger: "the split is ours". Holds. No source read makes this split | none |
| 25 | For change events: key delivery, apply only the next number, hold a higher one | 135-136 | own inference, labelled | Ledger | none |
| 26 | Tacey-Green: a consumer that meets number 2 before number 1 backs off and tries later | 137-138 | supported | Transcript, the event-ordering passage | none |
| 27 | Look for a larger entity first; the van example | 142-143 | own inference, labelled | Ledger | none |
| 28 | Kleppmann: a leader hands messages on in sequence, as a database leader commits one after another | 145-148 | supported | Sections 4.3 and 5.3 | none |
| 29 | Keeping the writer alive needs consensus; steps 20 and 37 | 148-149 | own inference, holds | Kleppmann defers the fault-tolerant case to his lecture on consensus | none |
| 30 | The decision table, five rows | 153-159 | own inference, labelled | Agrees with the short answer and with picture 3, row by row | none |
| 31 | Picture 3 and its caption "Our rule. No source states it whole." | 161-163 | own inference, labelled | Checked box by box against the table | none |
| 32 | SQS keeps strict order inside one message group of a FIFO queue | 174-176 | supported | Delivery-logic page, per-group ordering | none |
| 33 | No more of a group handed out until received messages are deleted or the visibility timeout expires | 176-178 | supported | Same page, "Important clarification" under batch retrieval, and the note on visibility timeout | none |
| 34 | Pub/Sub: unacknowledged messages for one key can delay other keys | 179-180 | supported | "Acknowledgment delays and dead-letter topics". The source adds "especially during server restarts or traffic changes" | wording follows the source closely; see "Close wording" |
| 35 | A dead-letter topic may not preserve order | 181-182 | supported | Same bullet | none |
| 36 | "A blocked key or a broken order" | 182 | own inference, labelled | Ledger | none |
| 37 | Page updated in December 2026; ordered delivery lowers publish availability and raises end-to-end delay | 183-185 | supported | Page footer: last updated 10 December 2026. "Performance tradeoffs": the comparison is with unordered delivery | wording follows the source closely; see "Close wording" |
| 38 | One key's messages must be published in one region | 185 | supported | "Ordering key" bullet. Subscribers may connect from any region | none |
| 39 | Tacey-Green: a waiting consumer is doing a queue's job and will scale less | 186-187 | supported | Transcript: a queue built "without using queuing technologies"; "It will scale less" | none |
| 40 | Kleppmann calls the leader a single point of failure | 189-190 | supported | Section 4.3 | none |
| 41 | Pub/Sub allows one outstanding batch for each key | 194-195 | supported with a wording fix | True for pull subscribers only. Push subscribers get one outstanding message for each key; the client libraries run one callback to completion for each key | Replace `Pub/Sub allows one outstanding batch for each key` with `Pub/Sub pull allows one outstanding batch per key` |
| 42 | Its page says delivery for one key is limited by the subscriber's speed; it names the hot key; remedy is finer keys | 195-196, 202-203 | supported | "Hot key" bullet: not limited by the service but by the subscriber's processing speed; use the most granular keys. SQS: use group ids with many distinct values | none |
| 43 | SQS FIFO: 300 calls a second for each action on each partition, or 3,000 messages a second in batches of ten | 210-211 | supported | Quotas page, message throughput row, read 25 December 2026. Applies to the mode that is not high-throughput; 3,000 is 300 calls of ten | none |
| 44 | High-throughput mode: 2,400 to 70,000 calls a second by region, "reached only by" spreading load over message groups | 211-213 | supported with a wording fix | Figures correct: without batching, for each action, 70,000 in three regions down to a default of 2,400 elsewhere. The source does not say "only": it recommends more message groups to raise capacity and says they allow higher overall throughput | Replace `A high-throughput mode allows 2,400 to 70,000 calls a second, by region, reached only by spreading load over message groups.` with `A high-throughput mode allows 2,400 to 70,000 calls a second, by region; AWS advises spreading load over message groups.` |
| 45 | SQS standard queues "promise no order"; "nearly unlimited", no figure | 214-215 | supported with a wording fix | "nearly unlimited" is on the quotas page, with no figure. That standard queues give no ordering guarantee is true (the guide's page on standard queues says best-effort ordering, messages may arrive out of order) but that page is not in the ledger | Either replace `SQS standard queues, which promise no order:` with `SQS standard queues:` or add a ledger row for the standard-queues page, read in part by the fact checker (the opening paragraph) |
| 46 | No measurement of ordered against unordered delivery found | 217-218 | supported | Matches the notes' "Could not source" | none |
| 47 | Kafka producer documentation, version 4.4: idempotence off, retries on, more than one request in flight: a failed batch can land behind a later one | 224-227 | supported | Producer Configs for 4.4, entries on retries and on requests in flight | none |
| 48 | With idempotence on, the default, order is kept for up to five requests in flight | 227-228 | supported | Entry on idempotence: at most 5 in flight, with ordering "preserved for any allowable value"; default true when no conflicting setting is given. The reason given: the broker keeps at most 5 batches for each producer | none |
| 49 | Defence: number events where they are made, not where they are sent | 230 | own inference, labelled | Ledger | none |
| 50 | Azure Service Bus: sequence numbers fix queuing and taking order, not the order work finishes | 234-236 | supported | "Sequencing vs. sessions", first sentence. Page footer: updated 30 October 2026 | none |
| 51 | Step 35, from an AWS report: a number compared before the write; a delayed worker wrote an older plan over a newer one | 238-240 | supported | AWS summary: a "one-time check" that the plan was newer, then unusual delay, then the older plan overwriting the newer. Step 35's draft tells it. Step 35 is not yet published: see "Links" | none |
| 52 | Dudycz, event-driven.io, 2022: a sequence hands out a number before commit; commits can come in the opposite order; a reader skips the late row | 244-249 | supported | Article dated 28 October 2022: sequences are "evaluated before the transaction commit"; the worked case where rows 11 and 12 are skipped | none |
| 53 | Step 34's outbox relay can be such a reader | 248-249 | own inference, labelled | Ledger. Dudycz's own example is an outbox poller | none |
| 54 | Marten documents a mark that does not move past a hole while a transaction that could fill it is running | 251-253 | supported | "Sequence Gaps and the High Water Mark": while such a transaction is running, "the mark holds". An optional setting can skip a hole after a time limit; the default does not | none |
| 55 | Cloudflare, 2020: a copy asked for changes since a timestamp | 257-258 | supported | Post of 30 March 2020, the section on the old replication protocol | none |
| 56 | "If a change failed to arrive unnoticed, it was never asked for again" | 258-260 | supported | The source is conditional too: if a transaction fails to replicate and is not detected, the timestamp keeps advancing past it. The page keeps the "if" and does not turn it into a count of events | optional, for the ambiguous "arrive unnoticed": replace `If a change failed to arrive unnoticed, it was never asked for again` with `If a lost change went unnoticed, it was never asked for again` |
| 57 | The replacement numbers every change, each higher by one, from the one data centre that takes all writes; a copy sees a missing change | 260-263 | supported | Sequence-number section: each number must be exactly one higher than the last seen; one data centre aggregates writes. The source says a loss is easy to detect; "at once" is our gloss and is fair | none |
| 58 | Defence: a counter from one writer, not a clock | 265 | own inference, labelled | Ledger | none |
| 59 | Wise tells receivers of most event types to order by the time the business event happened | 269-271 | supported | "Event ordering", the timestamp bullet | none |
| 60 | Stripe: events may arrive out of generated order; its timestamp is in whole seconds and should not be used to order | 271-273 | supported | "Event ordering" section | none |
| 61 | Wise publishes a sequence field for one event type; a gap does not mean a missing event | 276-278 | supported | Sequence bullet: one event type supports it; values may not be contiguous | wording follows the source closely; see "Close wording" |
| 62 | The Particular article argues handlers should expect any order and ends by recommending its vendor's feature | 280-282 | supported | Stated in the article; its last line points to the vendor's own tutorial for that feature | none |
| 63 | Facebook's 2015 paper lists in-order delivery "among its requirements" | 282-284 | supported with a wording fix | The introduction lists it third among the "challenges" such a system "needs to handle", and then calls it a design choice. The paper's promise is per shard | Replace `lists in-order delivery among its requirements` with `lists in-order delivery among its challenges`; same change in the ledger row |
| 64 | Jepsen, November 2024: the transaction protocol carries nothing that orders one client's requests | 287-289 | supported | Report dated 12 November 2024: no sequence number to order one client's requests, and no transaction number | none |
| 65 | Under injected pauses and network faults, a delayed commit from an earlier transaction committed part of a later one | 289-291 | supported | The reconstructed case. Faults listed in the test design | none |
| 66 | "Jepsen saw this in Kafka itself, with the official Java client as of version 3.8.0" | 292-293 | supported with a wording fix | The traced case is from a test of Bufstream, a Kafka-compatible broker the page never names. Of Kafka the report says it saw torn transactions under process pauses "as well". The client is stated to be open to it as of 3.8.0 | Replace `Jepsen saw this in Kafka itself, with the official Java client as of version 3.8.0.` with `Seen in Bufstream and in Kafka, with the official Java client at version 3.8.0.` and name Bufstream in the ledger row |
| 67 | Self-check 2 and 3 (library, hotel) | 309-326 | own inference, labelled | Both follow the page's rule. Not found in any source | none |
| 68 | "Read or watch next": the three picks, their lengths and access | 330-339 | supported | "25 minutes by its own label" is on the Cloudflare post. "About 10" and "about 8" minutes are our estimates and are worded as such. Access notes match the ledger | none |

## Sums and the picture

Every sum redone by hand.

- 1 ÷ 0.02 = 50. Correct.
- 120 − 50 = 70. Correct.
- Ten minutes is 600 seconds. 70 × 600 = 42,000. Correct.
- 3,000 ÷ 50 = 60. Correct.
- 300 calls × 10 messages = 3,000. Correct, and the vendor's page gives the
  same sum.

`number-check-both-orders.svg`, walked through:

- Start, both columns: stored "at depot", number 2. Agrees with line 105.
- Left column, event 3 first. Compared: 3 against stored 2. Higher: applied.
  Stored: "out for delivery", 3. Then event 4. Compared: 4 against stored 3.
  Higher: applied. Stored: "delivered", 4. Nothing discarded.
- Right column, event 4 first. Compared: 4 against stored 2. Higher: applied.
  Stored: "delivered", 4. Then event 3. Compared: 3 against stored 4. Not
  higher: discarded, row unchanged. Stored: "delivered", 4.
- End state: "delivered", number 4 in both columns. The same and correct:
  the later event's status stands.
- The picture agrees with the three bullets at lines 116 to 120, with the
  alt text, and with the SQL condition `version < 4`. The repeat case
  (event 4 again, 4 not below 4, no row changes) is in the text and not in
  the picture, which is fine.

`finished-out-of-order.svg` agrees with lines 47 to 56 and its alt text:
numbers 3 and 4, consumer A stalls, B writes first, A writes over it.

`how-much-order.svg` agrees with the table: the two questions, the three
outcomes, and the two standing rules in the last box.

## Close wording

Runs that follow a source's wording closely without quotation marks. None is
long. Each replacement is no longer than what it replaces.

1. Line 180. Source: unacknowledged messages for one ordering key "can
   potentially delay delivery" for other keys. Replace `warns that
   unacknowledged messages for one key can delay other keys too.` with
   `warns that a key whose messages go unacknowledged can slow other keys.`
2. Lines 183-185. Source: "ordered delivery decreases publish availability
   and increases end-to-end" delivery latency. The page keeps the sentence's
   frame and swaps the verbs. Replace `says ordered delivery lowers publish
   availability and raises end-to-end delay` with `says keeping order makes
   publishing less available and delivery slower`.
3. Lines 277-278. Source: a gap "does not indicate a missing event". Replace
   `warns that a gap in it does not mean an event is missing` with `warns
   that its numbers can skip with no event lost`.
4. Ledger, Elasticsearch row. Source: an older version "never overwrites a
   newer version". Replace `so that an older version does not replace a
   newer one` with `so a stale copy cannot win over a fresh one`.

The one marked quotation (claim 13) is exact and short.

## Pictures, table, examples and scenarios against the sources

- **Picture 1 and the "In plain words" story.** Our own entity, numbers and
  drawing. Its shape (two consumers, the one holding the earlier message
  finishes last) is the same as a worked example in the text of the Azure
  page the ledger cites, which uses three messages and two consumers, and as
  one item in the Particular article's list. It is the standard case, it is
  not copied, and no figure was traced. It is fair to call it ours. It would
  be more candid to say, where line 234 cites the Azure page, that the page
  walks the same case.
- **Picture 2 and the SQL example.** Ours. No source read shows both arrival
  orders side by side or this statement. The speaker's own example in the
  talk is a shopping cart with versions one and two; ours is a different
  entity and a different rule (higher wins, not next only).
- **Picture 3 and the table.** Ours. No source states the rule whole, as the
  caption says.
- **Depot, van, library, hotel.** Ours. None appears in a source.
- **No incident is retold with its name removed.** The two real accounts on
  the page (Cloudflare, AWS) are named and attributed. The Jepsen item is
  presented as a test, not an incident. The hotel scenario is the picture 1
  case in other clothes, not the AWS event.

## Items labelled as ours: are they fairly ours?

- **Comparison in the same write.** Fair. The AWS report supports the
  failure (a check made once, then a delay). The rule drawn from it is ours.
- **Whole-state events against change events.** Fair as labelled: no source
  read makes the split, and the ledger says so. The distinction itself is
  widely known in the field; "ours" here should be read as "not taken from a
  source", which is how the heading puts it.
- **A rule about events made by the same write.** The page has no such rule.
  It assumes one event for each write ("the transaction that records a scan
  adds one"). If one write can emit two events, the page does not say
  whether they share a number. Nothing false is said; the gap is worth a
  clause if the writer meant to cover it.
- **"The version check is Elasticsearch's and Tacey-Green's."** Half fair.
  Elasticsearch's check is "higher wins". Tacey-Green's is "wait for the
  one before", which the page rightly uses under change events. The
  "higher wins" check on line 103 rests on Elasticsearch and on our own
  reasoning, not on the talk.
- **Larger entity first; number where made; blocked key or broken order;
  counter not clock; the outbox relay as such a reader.** Fair.

## Ledger findings

- Access levels match the research log for every row. No row claims more
  than the log records. No talk is implied to have been watched; the
  transcript row says "Not watched".
- Nothing on the page rests on `model memory`, `secondary summary`,
  `abstract only` or a refused source. The one second-hand figure in the
  notes is named only under "Left out".
- Kleppmann row: remove "adding and removing the same item as a pair that
  does not" and list it under our own reasoning (claim 11).
- Particular row: no change to access. The page text changes (claim 12).
- High-throughput row: replace `The higher quota being reached only by
  spreading load across message groups` with `AWS's advice to spread load
  across message groups for the higher quota` (claim 44). The advice was
  read in two places: the opening of that page, which the log says was not
  read, and the quotas page, in the row the log says was read. I read both.
- Wormhole row: `In-order delivery among its requirements` becomes
  `In-order delivery among its challenges` (claim 63).
- Jepsen row: name Bufstream as the system in which the delayed commit was
  traced (claim 66). The title already carries the name.
- Missing row: the clause "which promise no order" needs the SQS
  standard-queues page, or should be cut (claim 45).
- Read more fully than the log records, by the fact checker in this round:
  the Particular article's author note; the whole message-throughput row of
  the SQS quotas page including the batching figures; the opening paragraphs
  of the SQS high-throughput page; the Pub/Sub sections on pull and push
  subscribers. No level needs to change.
- Every "Used for" item appears on the page. No row lists a use the page
  lacks.
- Dates and names in the rows are right: the Kafka page is the 4.4 version;
  the Pub/Sub page says 10 December 2026; the Azure page says 30 October
  2026; the Cloudflare post is by the named author, 2020; the Jepsen report
  is by the named author, 2024; the paper is NSDI 2015.

## Link and layout findings

- All eighteen outside links answered. Seventeen were served directly. The
  paper's address redirects once to the host that serves the file, which
  answered.
- Inside links point to pages that exist: steps 18, 19, 20 and 33, and the
  three pictures.
- Line 238 says "Step 35 told". Step 35 is written but not yet published.
  It is not a link, so nothing is broken, but this page must not be
  published ahead of step 35. The same holds for "step 37 decides when" on
  line 149, which is worded as a forward pointer and is fine.
- Both tables: no blank line inside, two cells in every row of the decision
  table, three in every row of the ledger.
- Every paragraph that follows a list has an empty line before it.
- "Left out" matches the notes: no measurement on one system, no first-hand
  production report with customer harm, the second-hand single-thread
  figure, the unsourced partition-count claim, the unchecked later Kafka
  releases, the refused sites and the unopened book. It does not mention
  that no talk wholly about ordering with a transcript was found; that is
  minor and need not be added.

## What could not be checked

- Pictures and charts inside the sources were not seen, here or by the
  researcher. The page says so and rests nothing on them.
- The talk was not watched. The transcript was read for the ordering passage
  and the first answer only.
- Whether later Kafka releases close the gap Jepsen reported. The page says
  it was not checked.
- The two reading-time estimates ("about 10 minutes", "about 8 minutes") are
  ours and cannot be checked against a label.

## Fixes that matter most

1. **Blocking.** Line 114: replace `A parcel with no row yet counts as number
   0.` with `Create each parcel's row at number 0 first.` (or change the
   statement to insert the row when it is absent).
2. Line 292: name Bufstream; do not say the traced case was seen in Kafka
   alone.
3. Lines 211-213: drop "only" from the high-throughput sentence.
4. Lines 100-101: the uniqueness rule is hedged advice, not a thing done.
5. Line 84 and the ledger: the add-and-remove pair is our example.
6. Lines 88-89: one author is called an engineer, not two.
7. Line 194: the one-batch rule is for pull subscribers.
8. Line 283: "challenges", not "requirements".
9. Line 214: cut "which promise no order" or add the ledger row.
10. The four close-wording replacements.
