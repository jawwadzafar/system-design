**Verdict: PASS**

Comprehension review, round 1, of `content/blocks/queues-and-logs.md`.
No blocking confusion from the top through "How it fails". Eight slowing
confusions, listed below.

What I read: the page source, and phone screenshots 01 to 13 in light,
plus 02, 05, 06, 08 and 13 in dark. I did not open screenshots 14 to 18
(the rest of the Sources section) or the other dark slices, so I have no
finding on how the long Sources list renders past its first four entries.
I saw the three pictures as rendered in the screenshots, not as separate
SVG files.

## Short answer, restated without looking

A queue and a log both sit between a program that creates work and one
that does it; the queue tracks each message and deletes it once a consumer
confirms it, while the log keeps every message for a set time and only
records how far each reader has got. In both, doing the work and
confirming it are separate steps, so a failure between them makes the
message come again, and the consumer must cope with seeing it twice.

That matches the page.

## Confusions, in page order

| # | Section | Exact words | What I did not understand | Severity |
|---|---|---|---|---|
| 1 | The short version | "once a consumer confirms it" | The page says "confirm" here and "acknowledge" everywhere after. I assumed they are the same thing; nothing says so. | minor |
| 2 | In plain words | "work is kept through a failure of what sits behind, where a direct call would have dropped it" | Behind what? I guessed "the consumer, or whatever the consumer depends on". I had to re-read to get there. | slowing |
| 3 | In plain words (picture) | "group A", "group B" | "Group" appears in the picture two sections before "consumer group" is defined. I read it as "some reader" and moved on. | minor |
| 4 | A queue hands a message out | "which chooses when to send it: on receipt, or after the work is finished" | The consequence of each choice is not stated. I later worked out that "on receipt" is the queue's version of "at most once", but the page only names that for logs. | slowing |
| 5 | A queue hands a message out | "The consumer must delete the message before the period ends" | So far the broker deleted on acknowledgement; here the consumer deletes. I guessed that in SQS the delete call is the acknowledgement. Not said. | minor |
| 6 | A log appends and keeps | "The documentation of Kafka, a broker whose authors, then at LinkedIn, described it in a 2011 paper, lists it" | Two different "it"s and a nested aside in the sentence that introduces Kafka. I read it three times to find that "lists it" means "lists the bookkeeping". | slowing |
| 7 | A log appends and keeps | "Saving that number is called committing ... The number is stored apart from the messages." then "Nobody tells the broker that a message is finished" | Where is the number saved, and who can see it? The short version says each reader "remembers its own place", which reads as "the consumer keeps it". But a rebalance later hands the committed offset to a new owner, and lag is measured from it, so something shared must hold it. If that is the broker, "nobody tells the broker" seems to contradict it. I ended up guessing: saved somewhere central, but it is a position, not a per-message "done". | slowing |
| 8 | A log appends and keeps | "A topic is a named stream of messages" | Is a topic the log-world equivalent of one queue? I assumed yes. | minor |
| 9 | A log appends and keeps | "A consumer group is a set of consumers that share the work of a topic" | How they share it is not said until two sections later (one partition, one consumer). On a phone, with a break in between, I carried an open question. | minor |
| 10 | Either way, a message can arrive twice | "a crash between the two makes the next consumer read those messages again" | Which "next consumer"? The handover (rebalance) is taught a section later. | minor |
| 11 | Either way, a message can arrive twice | "The broker can repeat as well ... any message can be redelivered at any time" | Asserted, no mechanism. I accept it as a warning, but I could not say why a broker would do that. | minor |
| 12 | Order survives | "The paper gives the reason" | "The paper" was introduced inside an aside one section earlier (finding 6). After an interruption I did not know which paper. | slowing |
| 13 | Order survives | "So a group cannot use more consumers than the topic has partitions, and an idle consumer cannot help a busy one. That is why the paper advises many more partitions than consumers." | The "why" does not follow for me. The page never says that one consumer can hold several partitions, so I could not see what extra partitions buy: room to add consumers later, or finer sharing of load? I guessed the first. | slowing |
| 14 | What it costs | "more durability and availability, paid for with extra latency" | "Durability" is not taught here or listed under "Before you read". I know the everyday meaning; fine for me, but it is a term of art used bare. Same for "durable buffer" in the Slack story. | minor |
| 15 | Rough numbers | "Pub/Sub, deliveries before a message is set aside" | "Set aside" to where, and why? The dead-letter queue is explained one section later. I guessed. | slowing |
| 16 | Rough numbers, How it fails | "RabbitMQ quorum queues, the same"; "a RabbitMQ quorum queue past its limit" | "Quorum queue" is never explained: I do not know what makes a queue a quorum queue or whether it is the normal kind. "The same" as a row label made me look up one row to decode it. "from the repository copy named under Sources" in a figure cell is noise to a reader. | slowing |
| 17 | How it fails, one message | "moves the message to another queue, a dead-letter queue. It is an ordinary queue." | What happens to it there? I inferred "a person looks at it" from the alarm sentence. | minor |
| 18 | How it fails, one message | "unless its own code skips past" | For a log, I am told the problem and not what a sensible skip looks like. Advice I could not act on; I accept it may belong on a later page. | minor |
| 19 | How it fails, backlog | "Slack then put Kafka in front of Redis as a durable buffer" | Why that fixes it is left to me (I guess: disk is larger than memory, and adding does not need the consumer side to be healthy). | minor |
| 20 | How it fails, falls off the end | "the oldest message left, the newest, or an error. Either jump skips messages" | "Either" after three options; I worked out it means the first two. | minor |
| 21 | Going deeper | "Features named exactly once have small print." | I first read this as "features that are named one time only". It means features called "exactly once". Re-read twice. Does not count toward the verdict. | slowing (Going deeper) |

## Terms used before explained, or never explained

- "confirm" (short version): used for what is later "acknowledge".
- "group" (first picture): before "consumer group" is defined.
- "the paper" (Order survives): introduced only inside an aside earlier.
- "set aside" (Rough numbers): before the dead-letter queue.
- "quorum queue" (Rough numbers, How it fails): never explained.
- "durability", "durable buffer" (What it costs, How it fails): never explained.
- "latency", "availability" (What it costs): not taught or listed here; I
  assume earlier steps covered them, but "Before you read" does not say so.
- "back-pressure", "side effects", "first-in-first-out queues" (Going
  deeper): the first is defined in place; the other two are bare, and
  known to me as a programmer.

Taught properly where first used: producer, message, consumer, broker,
queue, acknowledgement, redelivery, visibility timeout, topic, log,
offset, committing, retention, consumer group, at least once, at most
once, idempotent, rebalance, lag, poison message, dead-letter queue.

## Check yourself: my answers before opening

1. Queue: deletes the message when the consumer's acknowledgement arrives.
   Log: keeps it until it is older than the retention period; the consumer
   only saves a higher offset. **Matched.**
2. Nothing changes. A partition is read by one consumer of a group at a
   time, so four partitions occupy four consumers and the four new ones
   get no work. **Matched.**
3. A poison message: it fails its consumer, is never acknowledged, and is
   redelivered forever. Missing: a delivery limit that moves it to a
   dead-letter queue. **Matched**, except that I did not name the alarm on
   the dead-letter queue.

## Pictures

- **Queue and log** (screenshot 02, light and dark). Top half: a producer
  feeds a box holding 3, 2, 1; message 1 is highlighted and goes to one of
  two consumers. Bottom half: a row of cells 0 to 7, the newest added at
  the right, with group B pointing at 2 and group A at 5. I read it as:
  the queue hands out and deletes, the log keeps everything and each group
  has a pointer. Fully readable at phone width in both themes. The best
  picture on the page.
- **Done but not acknowledged** (screenshot 05, light and dark). Five
  stacked steps, the crash dashed in red, the duplicate work outlined in
  orange. Readable in both themes. One rough edge: the caption says
  "acknowledgement lost", the box says the consumer crashed before any
  acknowledgement reached the broker. Same outcome, two stories.
- **One partition, one consumer** (screenshot 06, light and dark). A
  producer hashes the customer ID into partition 0 (A1 to A3) or partition
  1 (B1 to B3), each read by one consumer, and a dashed third consumer
  gets nothing. Readable in both themes. It shows the cap well. It does
  not show one consumer holding two partitions, which is the case finding
  13 needed.
- **Rough numbers table** (screenshots 07 to 08, dark 08). Two columns,
  wraps cleanly, nothing cut off in either theme.

No picture was blank or unreadable in the slices I opened.

## Where I would have stopped

At the end of "How it works", after the rebalance paragraph. By then I had
the two designs, why duplicates happen, and where order holds. As far as I
can tell that is complete and consistent. I would have come back for "How
it fails" when something broke.

## Layers

I could follow everything down to and including "How it fails". The
hardest stretch was the middle of "A log appends and keeps" (findings 6
and 7). "Going deeper" lost me only at the fourth heading (finding 21);
the rest I followed.

## The three changes that would help most

1. Say plainly where a committed offset is saved and who can read it, and
   square that with "each reader remembers its own place" and "nobody
   tells the broker" (finding 7).
2. Explain or remove "quorum queue", and fix the two table rows that rely
   on things not yet taught: "set aside" and "the same" (findings 15, 16).
3. Untangle the sentence that introduces Kafka and its paper, so "the
   paper" is findable later, and give the missing step in "many more
   partitions than consumers" (findings 6, 12, 13).
