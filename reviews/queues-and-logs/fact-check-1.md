# Fact check 1: `queues-and-logs`

Page: `content/blocks/queues-and-logs.md` ("How do queues and logs work?", step 18), the
first draft. Checked 2026-12-25.

**Verdict: FAIL**

It is a narrow fail. One statement is `not supported`: the ledger says a Kafka setting
offers "three choices" when a stored offset points at deleted data, and the version 4.4
reference lists four. Everything else that needs changing is a wording fix or a ledger
correction. No number on the page is wrong, both quotations are exact, and every link
resolves. A second round only needs to look at the fixes below.

How the check was done: every external source in the ledger was downloaded again with a
plain command-line client under its default name, converted to text, and the passages
were found and read there. The research notes were used only to know where to look.
RabbitMQ's documentation site was not requested under its documentation path, because
the research log records a refusal there; the repository copies named in the ledger were
read instead.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 66 |
| supported with a wording fix | 9 |
| not supported | 1 |
| could not verify | 2 |
| own inference (listed on the page, reasoning holds) | 8 |
| Total | 86 |

Two of the eight own inferences also carry a wording fix (claims 62 and 69). Some rows
group several small statements that share one source passage.

## The fixes

Each replacement is no longer than the text it replaces, except fix 13, which adds one
missing link to a ledger row and says so. Line breaks are left to the writer.

### Blocking

**1. Claims 68, 69 and 83, the Kafka setting after falling off the end.** In "A reader falls
off the end of a log", replace

> A Kafka setting then decides where it resumes: the oldest message left, the newest, or an error. Either jump skips messages without a word.

with

> A Kafka setting then decides: the oldest message left, the newest, a set time back, or an error. Each jump skips messages without an error.

In the ledger row for the Kafka configuration reference, replace "the three choices when
the stored offset points at deleted data" with "the choices when the stored offset points
at deleted data".

In "Our own reasoning", replace "That either jump after falling off the end skips
messages without a word, and the name" with "That each jump after falling off the end
skips messages without an error, and the name".

Reason: the 4.4 entry for `auto.offset.reset` lists `earliest`, `latest`,
`by_duration:<duration>` and `none`. The third resets to a configured duration back from
the current time, and the entry recommends it in one case. "Without a word" claims that
nothing is logged, which no source read here shows; "without an error" is what follows
from the entry, since only `none` raises one.

### Wording fixes in the body

**2. Claim 39, why the paper wants many partitions.** Replace

> That is why the paper advises many more partitions than consumers.

with

> For balance, the paper advises far more partitions than consumers.

Reason: the paper's stated reason is balanced load: "we require many more partitions in a
topic than the consumers in each group". The two reasons the page gives just before (the
cap on consumers, the idle consumer) come from the 2015 paper and from Hohpe and Woolf.

**3. Claim 29, who gives the instruction.** Replace "RabbitMQ, SQS, Pub/Sub and Kafka give
the same instruction" with "RabbitMQ, SQS and Pub/Sub give the same instruction". In the
Kafka "Design" ledger row, replace "the instruction to be idempotent; the warning" with
"idempotent updates; the warning".

Reason: the three others instruct ("must be prepared", "Design your applications to be
idempotent", "requires your subscriber to be idempotent"). Kafka's page only observes
that updates with a primary key are idempotent "in many cases". That is not an
instruction.

**4. Claim 45, what Amazon watches.** Replace "watches the age of the oldest message in
the queue." with "watches the age of the messages in the queue." In the Builders' Library
ledger row, replace "measuring on the consumer's side and by the age of the oldest
message" with "measuring on the consumer's side and by the age of messages".

Reason: the article says "we focus more on measuring the age of messages that are in the
queue", logged as each message is taken off. The word "oldest" is not in it.

**5. Claim 70, the 2015 paper on falling behind.** Replace "says so directly:" with
"implies it:".

Reason: the paper states the positive case, that a slow consumer catches up without
missing messages "as long as it does not fall behind further than" the retention period.
The loss is the plain consequence, not a direct statement.

**6. Claim 62, the log and its count.** Replace

> A log keeps no count for each message.

with

> A plain log has no count per message.

Reason: stated without a qualifier it contradicts the page's own "Going deeper": Kafka's
share groups count delivery attempts, and Redis Streams keeps a delivery counter for each
pending entry. The claim is true of a log read by offset alone.

**7. Claim 72, why RabbitMQ added streams.** Replace "because its queues delete on
consumption and so cannot replay" with "in part as its queues delete on consumption and
cannot replay".

Reason: the document lists four use cases streams were built for. Replay is the second.

**8. Claim 79, the short queue.** Replace "prefers a short queue inside a server, so the
server refuses early." with "for steady load prefers a short queue in a server, to refuse
early."

Reason: the chapter's advice is for "a system with fairly steady traffic"; for bursty
load it says a larger queue may do better.

**9. Claim 22, a run of the source's words.** Replace "falls behind and catches up when it
can." with "lags, and makes up the gap later."

Reason: eight words in a row are the Kafka page's own ("falls behind and catches up when
it can") without quotation marks. The fact is supported.

### Ledger corrections

**10. Kafka paper row (claim 82).** Replace "the venue's copy on Microsoft Research" with
"the copy Kafka's own site links to".

Reason: that the file is the workshop's own copy could not be confirmed. What was
confirmed: the Apache Kafka project's "Books and Papers" page links to exactly this
address. Whether that meets the rule on copies is the owner's call; the research notes
already flag it.

**11. Kafka "Design" row (claim 44).** Replace "the first two paragraphs of Replication"
with "the opening of Replication".

Reason: the leader and followers are in the third paragraph.

**12. Kafka "Introduction" row (claim 2).** Replace "Messages not deleted after
consumption; a setting for each topic on how long to keep them; topics and partitions"
with "Producers not waiting for consumers; messages kept after consumption for a
per-topic time; topics, partitions".

Reason: no row names a source for "the producer does not wait for the consumer". This
page says "producers never need to wait for consumers", in the section the row records.

**13. Pub/Sub row (claim 11). This one grows by a link.** In the source cell, replace
"and [dead-letter topics](https://docs.cloud.google.com/pubsub/docs/dead-letter-topics)"
with ", [dead-letter topics](https://docs.cloud.google.com/pubsub/docs/dead-letter-topics)
and [lease management](https://docs.cloud.google.com/pubsub/docs/lease-management)". In
the access cell, replace "partial read: the parts on retention and the acknowledgement
deadline; the opening, workflow and default properties; how dead-letter topics work and
how attempts are counted" with "partial read: retention and the acknowledgement deadline;
the opening, workflow and default properties; dead-letter topics and their count; the
opening on lease management".

Reason: the sentence on the trade ("A low value increases the likelihood of duplicates
...") is on the lease management page and on none of the three pages the row links. The
research log records that page as read in part.

**14. Cloudflare talk row (claim 46).** Replace "QCon London 2023 (the title is written
with an at sign) | transcript read: the full official transcript; video not watched | Lag
described as a delay |" with "QCon London 2023 (the title has an at sign) | transcript
read; video not watched | Lag as a delay; a partition's newest and committed offsets |".

Reason: the page defines lag as the distance between a group's committed offset and the
newest message. The only listed source that sets those two offsets side by side is this
talk, and the row does not say so.

**15. Site reliability book row (claim 84).** Replace "chapter 22, 2016" with
"chapter 22".

Reason: the chapter page carries a 2017 copyright line and no 2016. The year is
unimportant to the page.

### Optional

**16. Claim 57, the RabbitMQ row of the numbers table.** Replace "20 by default, from the
repository copy named under Sources" with "20 failed deliveries by default, per the
repository copy".

Reason: see the RabbitMQ note below. The figure is right; this adds what is counted.

## What the writer asked about

**The RabbitMQ claims.** Both hold on the `main` copy of "Quorum Queues". The limit: the
delivery limit "defaults to 20", introduced by "Starting with RabbitMQ 4.0". The drop:
past the limit a message "will be dropped (removed) or dead-lettered (if a DLX is
configured)", and the document recommends a dead-letter configuration so that messages
"aren't dropped and lost unintentionally". On the risk that `main` describes an
unreleased version: the tutorial page on RabbitMQ's site, which is served normally, shows
a version menu with 4.4 as current and "Next" above it. A default dated to 4.0 is
therefore in released versions. One thing the page does not say, and a reader may need:
on this copy, from 4.3, only failed deliveries count towards the limit (a consumer crash
or lost connection, `basic.reject`). A message returned with `basic.nack`, or by the
acknowledgement timeout, does not count and can loop without end. The page's poison
message crashes its consumer, so the page is not wrong; fix 16 is offered for precision.

**The two quotations.** Both are exact. Kafka, "Design", under "Consumer Position": "the
position of a consumer in each partition is just a single integer, the offset of the next
message to consume" (18 words). Pub/Sub, subscription overview: "although rare, any
message can be redelivered at any time" (10 words). Both are marked and attributed.

**The two definitions of lag.** Both attributions hold. Lily Mara calls lag the number of
messages "sitting in that queue waiting to be processed" and counts three on one
partition. The Cloudflare speakers call it the delay between a message being produced on
a partition and consumed. The page's own definition, by committed offset and newest
message, is a fair joining of the two and of the Cloudflare passage on the current and
committed offsets; fix 14 records that in the ledger. For the writer's information only:
Cloudflare's 2023 article on restarting unhealthy consumers defines lag directly as "how
far behind the newest message we are". It is in the research notes and not in the ledger.

**The "Our own reasoning" list.** All eleven bullets were checked against the page. Each
item is labelled, and the reasoning holds, with fixes 1 and 6. On the stuck log consumer:
the reasoning holds as written. An offset covers everything before it, so a consumer can
only get past a message by committing beyond it, which is its own code's decision. The
closing clause "unless its own code skips past" carries the important case, since code
that catches the failure and keeps reading does exactly that. The bullet's admission that
a dead-letter feature for ordinary consumer groups was not established is honest; the
pages read describe none, and describe counted attempts only for share groups.

**The Cloudflare title.** InfoQ's title is "Tales of Kafka @Cloudflare: Lessons Learnt on
the Way to 1 Trillion Messages". The page writes the main title with "at" and says in the
same row that the original has an at sign. That is disclosed and acceptable. The subtitle
is dropped, as it is for the OneSignal talk (", Focusing on Contention, Uptime and
Latency"); both links point to the right pages.

## Claims

"RMQ" is a RabbitMQ repository copy on `main`. "KK" is Kleppmann and Kreps, 2015. "ABL" is
the Amazon Builders' Library article.

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | A broker sits between producer and consumer; all three can be on different machines | In plain words | supported | RabbitMQ, AMQP model page, "Brokers and Their Role" | |
| 2 | The producer does not wait for the consumer | In plain words | supported | Kafka "Introduction": "producers never need to wait for consumers" | 12 |
| 3 | A device offline at publication catches up on reconnecting | In plain words | supported | ABL, the IoT passage | |
| 4 | Work is kept through a failure behind the queue | In plain words | supported | ABL, opening paragraph | |
| 5 | Several consumers on one queue; only one gets a given message | A queue hands out | supported | AMQP model page, "Consumers"; Hohpe and Woolf, Point-to-Point Channel | |
| 6 | Deleting on sending loses the message if the connection closes first | A queue hands out | supported | AMQP model page, the two modes; RMQ confirms, automatic mode | |
| 7 | The consumer chooses when to acknowledge: on receipt or after the work | A queue hands out | supported | AMQP model page, explicit model | |
| 8 | Unacknowledged messages go back on the queue when the connection closes, perhaps to another consumer | A queue hands out | supported | RMQ confirms, "Automatic Requeueing" | |
| 9 | SQS: receiving hides for the visibility timeout; delete before it ends or the message is visible again | A queue hands out | supported | SQS visibility timeout page, opening and "Setting and adjusting" | |
| 10 | A clock in place of the connection; Pub/Sub's deadline is the same idea | A queue hands out | own inference | Listed. Pub/Sub overview, workflow step 4, supports the mechanism | |
| 11 | Google states the trade: too short, more duplicates; too long, later retry | A queue hands out | supported | Pub/Sub lease management page, opening. Not on the three pages the ledger links | 13 |
| 12 | The per-message states: locked, then marked consumed | A log appends | supported | Kafka "Design", "Consumer Position" | |
| 13 | Kafka's authors were at LinkedIn; the paper is from 2011 | A log appends | supported | Paper, title block and venue line | |
| 14 | A topic is split into partitions; each is an append-only log; offsets only grow | A log appends | supported | Paper 3.1; KK section 2 | |
| 15 | A consumer asks for messages from an offset on | A log appends | supported | Kafka "Design", "The Consumer"; paper 3.1 | |
| 16 | Quotation on the consumer's position | A log appends | supported | Kafka "Design", "Consumer Position". Exact | |
| 17 | Committing means everything before this offset is had | A log appends | supported | Paper 3.1: acknowledging an offset implies all messages prior to it | |
| 18 | The position is stored apart from the messages | A log appends | supported | Kafka "Design": stored as a message in an internal topic | |
| 19 | No deletion on consumption; deletion by age | A log appends | supported | Paper 3.1; Kafka "Introduction" | |
| 20 | Replay, for instance after fixing a bug | A log appends | supported | Kafka "Design", "Consumer Position"; paper 3.1 | |
| 21 | A group shares a topic's work; each group keeps its own offsets | A log appends | supported | Paper 3.2; KK 2.1 | |
| 22 | The consumer pulls; a slow one falls behind and catches up | A log appends | supported with a wording fix | Kafka "Design", "Push vs. pull". Eight words unmarked | 9 |
| 23 | With queues, RabbitMQ says, a queue for each reader | A log appends | supported | RMQ streams, use case 1 | |
| 24 | Processed, then failed before acknowledging: consumed twice | Arrive twice | supported | Kafka "Design", "Consumer Position" | |
| 25 | Process then commit is at least once; commit then process is at most once | Arrive twice | supported | Kafka "Design", "Message Delivery Semantics", options 1 and 2 | |
| 26 | In a log, everything after the last commit repeats | Arrive twice | supported | Paper 3.3; KK 4.4 | |
| 27 | Work outlasting the timeout: SQS gives the message to a second consumer | Arrive twice | supported | ABL, "Heartbeating long-running messages" | |
| 28 | Quotation on redelivery | Arrive twice | supported | Pub/Sub subscription overview. Exact | |
| 29 | Four products give the instruction to be idempotent | Arrive twice | supported with a wording fix | Three instruct; Kafka only observes | 3 |
| 30 | A producer after a network error cannot tell; resending may store twice | Arrive twice | supported | Kafka "Design", "Message Delivery Semantics" | |
| 31 | Link to the idempotency page | Arrive twice | supported | File exists, published, title matches | |
| 32 | Several consumers break a queue's order through redelivery | Order | supported | RMQ queues, "When messages can be reordered" | |
| 33 | Two consumers finish in their own time | Order | supported | Redis Streams, comparison with Kafka partitions | |
| 34 | One active consumer for strict order | Order | supported | RMQ consumers, "Single Active Consumer" | |
| 35 | Kafka: order within a partition, none across | Order | supported | Paper 3.3 | |
| 36 | The producer picks the partition, usually by a hash of a key | Order | supported | Kafka "Design", "Load balancing" | |
| 37 | One consumer of a group per partition; sharing would need locks and state | Order | supported | Paper 3.2 | |
| 38 | No more working consumers than partitions; an idle one cannot help | Order | supported | KK 2.1; Hohpe and Woolf, Kafka example | |
| 39 | "That is why" the paper advises many more partitions | Order | supported with a wording fix | Paper 3.2 gives balanced load as the reason | 2 |
| 40 | Rebalance; the new owner starts at the committed offset and repeats what came after | Order | supported | Paper 3.2 and 3.3 | |
| 41 | 2019 article: durability and availability for latency from retries | What it costs | supported | ABL, opening; page dated 5 December 2019 | |
| 42 | The producer is as available as the broker | What it costs | supported | ABL, on measuring availability. Also listed as own | |
| 43 | The broker is one more thing that can be down, and a store that must survive a machine | What it costs | own inference | Listed. Holds | |
| 44 | Kafka keeps each partition as a replicated log with a leader and followers | What it costs | supported | Kafka "Design", "Replication", third paragraph | 11 |
| 45 | Amazon measures on the consumer's side and watches the age of the oldest message | What it costs | supported with a wording fix | ABL says the age of messages in the queue | 4 |
| 46 | Lag: how far the committed offset is behind the newest message | What it costs | supported | Cloudflare talk, the two offsets; OneSignal talk, per partition | 14 |
| 47 | OneSignal counts lag in messages | What it costs | supported | InfoQ transcript | |
| 48 | Cloudflare describes lag as a delay | What it costs | supported | InfoQ transcript | |
| 49 | The cost particular to each design; the producer "told yes" | What it costs | own inference | Listed. Holds | |
| 50 | Whether to queue, and queue or log, are later pages | What it costs | supported | Topic map: steps 38 and 39 | |
| 51 | SQS visibility timeout: 30 seconds, 12 hours | Rough numbers | supported | SQS quotas table; visibility timeout page | |
| 52 | Pub/Sub deadline: 10 seconds, 600 at most | Rough numbers | supported | Subscription properties, "Acknowledgment deadline" | |
| 53 | SQS retention: 4 days, 14 at most | Rough numbers | supported | SQS quotas table | |
| 54 | Kafka 4.4 retention: 7 days | Rough numbers | supported | Topic configuration, `retention.ms` | |
| 55 | Kafka 4.4: 5 minutes between requests before treated as failed | Rough numbers | supported | Consumer configuration, `max.poll.interval.ms` | |
| 56 | Pub/Sub: 5 attempts by default, approximate | Rough numbers | supported | Dead-letter topics, how attempts are calculated | |
| 57 | RabbitMQ quorum queues: 20 by default | Rough numbers | supported | RMQ quorum queues, "Poison Message Handling" | 16, optional |
| 58 | 11 seconds against a 10 second default | Rough numbers | own inference | Listed. Arithmetic redone | |
| 59 | SQS calls the extension a heartbeat | Rough numbers | supported | Visibility timeout page, best practices | |
| 60 | Reading of 5 minutes and 7 days; retention as the time to come back | Rough numbers | own inference | Listed. Holds; the same entry calls retention "an SLA on how soon consumers must read their data" | |
| 61 | Sources call duplicates rare and give no rate | Rough numbers | supported | SQS: "On rare occasions"; Pub/Sub: "although rare" | |
| 62 | A log keeps no count; a stuck consumer stays, lag grows, unless its code skips | How it fails | own inference | Listed. Holds for a log read by offset | 6 |
| 63 | RabbitMQ's name: poison message | How it fails | supported | RMQ quorum queues | |
| 64 | A count, then a dead-letter queue, which is an ordinary queue | How it fails | supported | SQS dead-letter page; ABL; RMQ dead letter exchanges | |
| 65 | A quorum queue past its limit drops the message with no dead-letter target | How it fails | supported | RMQ quorum queues | |
| 66 | Amazon alarms on any message in a dead-letter queue | How it fails | supported | ABL, on dead-letter queues | |
| 67 | Past the timeout under overload: a second, then a third consumer; more work at the slowest moment | How it fails | supported | ABL. The symptom sentence is listed as own and holds | |
| 68 | A Kafka setting decides: oldest, newest, or an error | How it fails | supported with a wording fix | Consumer configuration, `auto.offset.reset`: four values | 1 |
| 69 | Either jump skips messages without a word | How it fails | own inference | Listed. Holds as "without an error" | 1 |
| 70 | The 2015 paper "says so directly" | How it fails | supported with a wording fix | KK 4.2 states the condition, not the loss | 5 |
| 71 | Slack: date, Redis in memory, slow database, memory limit, failed operations, memory needed to take a job off, manual recovery, no duration, Kafka in front | How it fails | supported | Slack post, incident paragraph and "Architectural Problems" | |
| 72 | RabbitMQ added streams "because" queues cannot replay | Going deeper | supported with a wording fix | RMQ streams: one of four use cases | 7 |
| 73 | Kafka 4.4 share groups | Going deeper | supported | Kafka "Design", "The Share Consumer" | |
| 74 | Redis Streams: pending list per group; no timeout; claimed by another consumer | Going deeper | supported | Redis Streams, consumer groups and permanent failures | |
| 75 | Mara: messages 0 to 3, and the fix | Going deeper | supported | InfoQ transcript | |
| 76 | Kafka topics give no back-pressure; the log on disk is the buffer | Going deeper | supported | KK 4.2 | |
| 77 | RabbitMQ cap: drops the oldest by default, or refuses new ones | Going deeper | supported | RMQ queue length limit | |
| 78 | Amazon: reject at the producer; order processing accepts | Going deeper | supported | ABL, on back-pressure | |
| 79 | The reliability book prefers a short queue in a server | Going deeper | supported with a wording fix | Chapter 22, "Queue Management": for steady traffic | 8 |
| 80 | Kafka on exactly-once claims; its producer removes resend duplicates; SQS drops a resend within 5 minutes | Going deeper | supported | Kafka "Design"; SQS exactly-once page | |
| 81 | Neither covers a consumer's side effects; the three self-check answers | Going deeper, Check yourself | own inference | Listed. Hold, and agree with the page | |
| 82 | The paper is seven pages; read from "the venue's copy" | Read next, ledger | supported with a wording fix | Seven pages confirmed. "Venue's copy" not confirmed | 10 |
| 83 | The three choices of the setting | Ledger | not supported | The 4.4 entry lists four values | 1 |
| 84 | Reliability book: chapter 22, 2016 | Ledger | could not verify | Chapter number confirmed; the page shows 2017 | 15 |
| 85 | RabbitMQ's site refused its documentation pages; "The Log" could not be opened | Ledger | could not verify | Not re-tested: a refusing host is not retried. The page states both as its own record | |
| 86 | The three drawings and their alt text; the three "Before you read" lines; "step 17" | Pictures, Before you read | supported | Files read; linked pages say what is claimed; topic map | |

## Ledger findings

- Access levels match the research log for every row. No row implies that a talk was
  watched; the ledger says no video was seen.
- Nothing on the page rests on a source at `model memory` or `secondary summary`. The
  books named in the closing paragraph support no claim.
- The repository copies are named with their branch, and the caution about a newer
  release is on the page, as `docs/sources.md` requires.
- Corrections 10 to 15 above: one unconfirmed description of a copy, one paragraph count,
  two uses missing from rows, one missing link, one unconfirmed year.
- The ledger's "three choices" is the `not supported` item (fix 1).
- Both talk titles are shortened. The Cloudflare row says its title is altered; the
  OneSignal row does not say a subtitle was dropped. Not a required fix.
- Read more fully than the log records, by this checker: the table "When is delivery
  count incremented?" in the quorum queues copy, and the whole `auto.offset.reset` entry.
  Neither changes an access level.

## Link findings

All external links answered and point to what the page says: the paper, the five Kafka
4.4 pages, the 2015 paper, the RabbitMQ tutorial page and seven repository files, the
five SQS pages, the three Pub/Sub pages, the Builders' Library article, the reliability
book chapter, Redis Streams, the two pattern pages, the two InfoQ pages and the Slack
post. The four internal links and the three image files exist. The page behind "step 17"
is still in review; the reference will not resolve for a reader until it is published.

## Honesty rules

- Quotations: two, both short, marked and exact. One unmarked run of the source's words
  (fix 9).
- No figure is copied; the three drawings are the project's own and say so.
- No invented number. Every figure in "Rough numbers" was found in its source with the
  condition the page gives.
- The one incident is first-party (Slack), and the page says the post gives no date
  beyond "about a year" and no duration. Both are true of the post.

## What could not be checked

- Pictures and slides inside the sources, and both videos.
- The pages of RabbitMQ's documentation as its own site serves them. Only the repository
  copies were read, so the default of 20 and the drop rest on `main`. The page says so.
- Whether a Kafka client logs a line when it resets an offset. No source read here says,
  which is why fix 1 moves the claim to "without an error".
- Whether Kafka has a dead-letter feature for ordinary consumer groups. The page claims
  nothing either way.
