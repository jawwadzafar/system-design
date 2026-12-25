# Fact check 2: `queues-and-logs`

Page: `content/blocks/queues-and-logs.md` ("How do queues and logs work?", step 18), as
revised after round 1. Checked 2026-12-25 by a fresh checker.

**Verdict: FAIL**

It is a narrow fail, on one sentence that the revision introduced. "The number is a place,
not a list of finished messages, so the broker cannot delete on consumption" gives a reason
that no source gives and that does not hold. The Kafka paper gives a different reason. The
fact itself (no deletion on consumption, deletion by age) is right, and fix 1 below is one
sentence. Everything else that round 1 asked for is applied, and the other new or reworded
statements are supported.

Scope: only what `changes-after-round-1.diff` changed, the ledger rows it touched, and the
"Our own reasoning" list. Unchanged text was not re-checked.

How the check was done: the sources behind each changed statement were downloaded again
with a plain command-line client under its default name, converted to text, and the
passages found and read there. The research notes were used only to know where to look.
RabbitMQ's documentation pages were read from the repository copies the ledger names; its
tutorial page, which its site serves normally, was read directly.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 30 |
| supported with a wording fix | 2 |
| not supported | 1 |
| could not verify | 0 |
| own inference (listed on the page, reasoning holds) | 4 |
| Total | 37 |

## The fixes

Each replacement is no longer than the text it replaces. Line breaks are left to the
writer.

### Blocking

**1. Claim 9, why a log does not delete on consumption.** In "A log appends and keeps",
replace

> The number is a place, not a list of finished messages, so the broker cannot delete on consumption.

with

> The broker does not know whether every reader has finished, so it does not delete on consumption.

Reason: the paper (section 3.1) says deleting is tricky because the broker "doesn't know
whether all subscribers have consumed the message", and that Kafka answers with retention
by time. The page's reason is a different one, is not in any source read, and is not in
the "Our own reasoning" list. It also does not hold. The page has just said that
committing means "I have everything before this" and that Kafka stores the number. A place
therefore does tell the broker which messages one group has finished. What stops deletion
is the other readers, including ones that have not started yet, not the form of the
number. The replacement is the paper's reason, which the paper's ledger row already covers
("deletion by age"), so no ledger change is needed.

### Wording fixes

**2. Claim 18, the Pub/Sub row of the numbers table.** Replace

> Pub/Sub, delivery attempts before a message is moved away (see "How it fails")

with

> Pub/Sub with a dead-letter topic set, attempts before a message is moved to it

Reason: the row drops a condition. On the dead-letter topics page, 5 is the default of the
"Maximum number of delivery attempts" setting, which applies once a dead-letter topic is
set on a subscription. Without one, the same page says Pub/Sub retries until the message
expires. As reworded, the row reads as if Pub/Sub moves a message away after 5 attempts
with no set-up.

**3. Claim 36, a stray space in the Pub/Sub ledger row.** Replace
"subscription-overview) , [dead-letter topics]" with
"subscription-overview), [dead-letter topics]".

Reason: cosmetic; it came in with round 1's fix 13.

### Optional

**4. Claim 38, the reliability book's ledger row.** Replace "A short queue inside a
server, to refuse early" with "For steady load, a short queue in a server".

Reason: the body now carries the condition "for steady load"; the ledger row does not.

## Round 1's fixes, one by one

| Fix | What it asked | Applied as worded? |
|---|---|---|
| 1 | Four choices of the Kafka setting; "without an error"; ledger "the choices"; the own-reasoning bullet | Yes, in all three places |
| 2 | "For balance, the paper advises far more partitions than consumers." | Yes. One sentence was added after it; see claim 15 |
| 3 | Drop Kafka from the products that instruct; ledger "idempotent updates" | Yes, both |
| 4 | "the age of the messages in the queue"; ledger "by the age of messages" | Yes, both |
| 5 | "implies it:" | Yes |
| 6 | "A plain log has no count per message." | Yes |
| 7 | "in part as its queues delete on consumption and cannot replay" | Yes |
| 8 | "for steady load prefers a short queue in a server, to refuse early." | Yes |
| 9 | "lags, and makes up the gap later." | Yes |
| 10 | "the copy Kafka's own site links to" | Yes |
| 11 | "the opening of Replication" | Yes |
| 12 | The Kafka "Introduction" row's uses | Yes |
| 13 | Lease management link and the access cell | Yes, with a stray space (fix 3 above) |
| 14 | The Cloudflare row | Yes |
| 15 | "chapter 22" without a year | Yes |
| 16 | "20 failed deliveries by default, per the repository copy" | Yes; the row's left cell was also reworded, see claims 19 and 20 |

## What the reviser asked about

**1. The internal topic.** Supported. Kafka's "Design", under "Message Delivery
Semantics": the consumer's position "is stored as a message in an internal topic". That
section is among those the ledger row records as read.

**2. Many partitions and even load.** Supported. Paper, section 3.2: the stated goal is to
divide messages "evenly among the consumers", and for the load "to be truly balanced" it
wants many more partitions than consumers in a group, got by over-partitioning. The paper
says "require" where the page says "advises"; that is a fair softening.

**3. Quorum queues as one of RabbitMQ's queue types.** Supported. The overview of the
repository copy calls the quorum queue "a modern queue type", and the streams copy speaks
of "all current RabbitMQ queue types". The ledger row now records the use.

**4. "The number is a place, not a list of finished messages, so ..."** Not supported. See
fix 1. It was not listed as ours, and it should not be kept as ours either, because the
reasoning does not hold.

**5. The three sentences put into our own words.** All three keep the source's meaning,
and none now follows a source closely.

- Kafka on the gap: the source says that a consumer which processes a message "but fails
  before it can send an acknowledgement" leaves it "consumed twice". The page's sentence
  says the same; two words are shared.
- Share groups: the source says the number of consumers "can exceed the number of
  partitions in a topic". The page's "may then have more consumers than partitions" says
  the same.
- Amazon's trade: the source says a queue raises durability and availability "at the price
  of occasional increased latency due to retries". The page's "now and then slower,
  because of retries" says the same.

A scan of the whole body against the downloaded source texts for runs of five or more
shared words found only the marked Kafka quotation and four ordinary phrases of five or
six words ("when a message is published", "of the messages in the queue" and the like).
The run that round 1's fix 9 removed is gone.

**6. Acknowledgement after the work.** Nothing left on the page contradicts it or
over-claims. "Sent when the consumer chooses" is supported: RabbitMQ's model page says
that with the explicit model "the application chooses when" to acknowledge. "On this page
that is after the work is finished" is a statement about the page, and the page keeps to
it: the short version, the timeline picture and its alt text, the caption, the poison
message section and the first self-check answer all have the work first. No drawing
carries the cut wording. One thing to know, not a fault: the page still describes the
other order for a log ("Commit, then process ... at most once"). That is about a log's
commit, comes from Kafka's page, and is labelled as the case where messages are lost, so
it does not contradict the sentence about a queue's acknowledgement.

## Claims

"RMQ" is a RabbitMQ repository copy on `main`. "ABL" is the Amazon Builders' Library
article. "KK" is Kleppmann and Kreps, 2015.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A log keeps the message and each reader's place (summary and short version) | Front matter, short version | own inference | Listed as our wording. Agrees with the position being stored in Kafka | |
| 2 | Work is kept while the consumer's side is failing | In plain words | supported | ABL, opening: a queue keeps a message until processed through outages, server failures and problems with dependent systems | |
| 3 | The acknowledgement is sent when the consumer chooses | A queue hands out | supported | RabbitMQ model page, the explicit model | |
| 4 | On this page acknowledgement is after the work | A queue hands out | supported | The page is consistent with it; see item 6 above | |
| 5 | Kafka's design avoids state for every message; its documentation lists the lock and the mark | A log appends | supported | Kafka "Design", "Consumer Position": "Kafka handles this differently", and the two states | |
| 6 | Authors then at LinkedIn; a 2011 paper | A log appends | supported | Paper, title block and venue | |
| 7 | Kafka stores the number in an internal topic, apart from the messages | A log appends | supported | Kafka "Design", "Message Delivery Semantics" | |
| 8 | No deletion on consumption; deletion by age | A log appends | supported | Paper 3.1; Kafka "Introduction": events "are not deleted after consumption" | |
| 9 | The reason: the number is a place, not a list of finished messages | A log appends | not supported | Paper 3.1 gives another reason; the page's reason does not hold | 1 |
| 10 | A slower consumer lags and makes up the gap later | A log appends | supported | Kafka "Design", "Push vs. pull" | |
| 11 | Fails after the work and before the acknowledgement: consumed twice | Arrive twice | supported | Kafka "Design", "Consumer Position" | |
| 12 | Caption: work done, no acknowledgement, delivered again | Arrive twice | supported | Matches the drawing and its alt text | |
| 13 | RabbitMQ, SQS and Pub/Sub give the instruction; Kafka is no longer named | Arrive twice | supported | Kafka's page only observes that keyed updates are idempotent "in many cases", so removing it is right | |
| 14 | For balance, the paper advises far more partitions than consumers | Order | supported | Paper 3.2 | |
| 15 | With many partitions to share out, the load can be spread evenly | Order | supported | Paper 3.2 | |
| 16 | Amazon's trade: more durable and available, now and then slower, from retries | What it costs | supported | ABL, opening | |
| 17 | Amazon watches the age of the messages in the queue | What it costs | supported | ABL, on measuring latency | |
| 18 | Pub/Sub: 5 delivery attempts by default before a message is moved away | Rough numbers | supported with a wording fix | Dead-letter topics page: the default of a setting that applies with a dead-letter topic | 2 |
| 19 | Quorum queues are one of RabbitMQ's queue types | Rough numbers | supported | RMQ quorum queues, overview | |
| 20 | Their limit: 20 failed deliveries by default | Rough numbers | supported | RMQ quorum queues: default of 20 from 4.0; from 4.3 only failed deliveries count | |
| 21 | A plain log has no count per message | How it fails | own inference | Listed. Holds for a log read by offset | |
| 22 | The 2015 paper implies the loss | How it fails | supported | KK 4.2: catching up "without missing messages" only within the retention period | |
| 23 | The setting's choices: oldest left, newest, a set time back, or an error | How it fails | supported | Kafka 4.4 consumer configuration, `auto.offset.reset`: `earliest`, `latest`, `by_duration`, `none` | |
| 24 | Each jump skips messages without an error | How it fails | own inference | Listed. Holds: only `none` raises one. The same entry itself speaks of "silent message loss" under `latest` in a related case | |
| 25 | Streams added in part as queues delete on consumption and cannot replay | Going deeper | supported | RMQ streams: replay is the second of the listed use cases | |
| 26 | A share group may have more consumers than partitions | Going deeper | supported | Kafka "Design", "The Share Consumer" | |
| 27 | The reliability book, for steady load, prefers a short queue | Going deeper | supported | Chapter 22, "Queue Management": "fairly steady traffic" | |
| 28 | Ledger: the paper is the copy Kafka's own site links to | Ledger | supported | Kafka's "Books and Papers" page links to exactly this address | |
| 29 | Ledger: many more partitions, to spread load evenly | Ledger | supported | Paper 3.2 | |
| 30 | Ledger, Kafka "Design" row: internal topic; idempotent updates; the opening of Replication | Ledger | supported | Passages found in the sections the row lists | |
| 31 | Ledger, Kafka "Introduction" row: producers not waiting; kept for a per-topic time | Ledger | supported | "producers never need to wait for consumers"; "a per-topic configuration setting" | |
| 32 | Ledger, configuration row: "the choices" | Ledger | supported | As claim 23 | |
| 33 | Ledger, quorum queues row: the queue type added to the uses | Ledger | supported | As claim 19; the overview is among the parts recorded as read | |
| 34 | Ledger, Builders' Library row: by the age of messages | Ledger | supported | As claim 17 | |
| 35 | Ledger, Cloudflare row: lag as a delay; a partition's newest and committed offsets | Ledger | supported | InfoQ transcript: lag as the delay from produced to consumed; the "current offset" and the "committed offset" | |
| 36 | Ledger, Pub/Sub row: the lease management link and "the opening on lease management" | Ledger | supported with a wording fix | The link resolves; the sentence on a low and a high value is there. A stray space | 3 |
| 37 | Ledger, reliability book row: chapter 22, no year; a short queue to refuse early | Ledger | supported | Chapter page | 4, optional |

Claims 1, 21 and 24 are three of the four own inferences. The fourth is the "Our own
reasoning" list taken as a whole, below.

Changes that add no claim and were only read for sense: the cut of the comparison with
step 17, the shortened sentence on several consumers, "comparison of queue and log
speed", and the heading "Features called "exactly once" have small print".

## The "Our own reasoning" list

Ten bullets, each checked against the page as it now stands.

- The bullet on the comparison with a load balancer is gone, and so is the sentence it
  covered. Correct.
- The bullet on falling off the end now says "each jump" and "without an error", matching
  the body.
- Every remaining bullet still points at text that is on the page, and the reasoning holds
  as it did in round 1.
- One piece of our own reasoning on the page is not listed: the reason in claim 9. With
  fix 1 it becomes the paper's reason and needs no bullet. If the writer keeps any reason
  of our own there instead, it must be listed and must hold.
- Nothing else that the revision added is ours without being listed. The new sentences in
  claims 7, 15 and 19 are the sources'.

## Ledger findings

- Every row the revision touched now matches what the source says and what the research
  log records as read. No access level changed, and none needs to.
- No row implies that a talk was watched.
- The Pub/Sub row gained a fourth link, as round 1 asked; it resolves and holds the
  passage on the trade.
- Remaining small points: the stray space (fix 3) and the missing condition in the
  reliability book row (fix 4, optional).
- Read by this checker beyond what the log records: the whole `auto.offset.reset` entry,
  and the passages of the quorum queues copy on what counts towards the limit. Neither
  changes an access level.

## Link findings

Opened this round and answering: Kafka "Design", "Introduction" and the consumer
configuration reference (4.4); the Kafka paper; the 2015 paper; the RabbitMQ model page
and the quorum queues and streams repository copies; Pub/Sub dead-letter topics and lease
management; the Builders' Library article; the reliability book chapter; the Cloudflare
talk page. The revision added one link (lease management) and removed none. Links that
the revision did not touch were not re-tested.

## Honesty rules

- Quotations: still two, both marked; neither was changed by the revision.
- No unmarked run of a source's words was found in the body (see item 5 above).
- No number was added. The reworded Pub/Sub row drops a condition its number needs
  (fix 2).
- No figure copied. The drawings are unchanged; one caption was reworded.

## What could not be checked

- Text the revision did not change, by the terms of this round.
- Pictures inside the sources, and both videos.
- RabbitMQ's documentation pages as its own site serves them; only the repository copies
  were read, as the page says.
- Whether a Kafka client writes a log line when it resets an offset. The page claims only
  that no error is raised.
