# Fact check 3: `queues-and-logs`

Page: `content/blocks/queues-and-logs.md` ("How do queues and logs work?", step 18), as
revised after round 2. Checked 2026-12-25 by a fresh checker.

**Verdict: PASS**

All four fixes of round 2 are applied exactly as worded. The two sentences that carry a
claim were checked against the sources themselves and are supported. Nothing around them
is contradicted by the change, and the ledger still covers both. There are no fixes to
make. Two observations are recorded below; neither needs a change.

Scope: only the four changes in `changes-after-round-2.diff`, the sentences around each,
and the ledger rows that cover them. Nothing else on the page was re-checked.

How the check was done: the Kafka paper (the PDF the page links to), Pub/Sub's dead-letter
topics page and the reliability book's chapter were downloaded again with a plain
command-line client under its default name, converted to text, and the passages found and
read there. The research notes were used only to know where to look.

## Counts by verdict

| Verdict | Count |
|---|---|
| supported | 6 |
| supported with a wording fix | 0 |
| not supported | 0 |
| could not verify | 0 |
| own inference | 0 |
| Total | 6 |

## Round 2's fixes, one by one

| Fix | What it asked | Applied as worded? |
|---|---|---|
| 1 (blocking) | "The broker does not know whether every reader has finished, so it does not delete on consumption." | Yes, word for word, in "A log appends and keeps" |
| 2 | "Pub/Sub with a dead-letter topic set, attempts before a message is moved to it" | Yes, word for word, in the numbers table |
| 3 | Remove the stray space before the comma in the Pub/Sub ledger row | Yes |
| 4 (optional) | "For steady load, a short queue in a server" in the reliability book's ledger row | Yes, word for word |

The diff holds these four changes and no other.

## Claims

| # | Claim (short) | Where | Verdict | Source and passage | Fix |
|---|---|---|---|---|---|
| 1 | The broker does not know whether every reader has finished, so it does not delete on consumption | A log appends and keeps | supported | Kafka paper, section 3.1, the paragraph headed "Stateless broker": deleting is tricky because the broker "doesn't know whether all subscribers have consumed the message" | none |
| 2 | It deletes by age instead, after a set period | A log appends and keeps (the next sentence, unchanged, read for agreement) | supported | Same paragraph: Kafka answers with a time-based retention policy; a message is removed once kept longer than a set period, "typically 7 days" | none |
| 3 | The 5 attempts apply to Pub/Sub with a dead-letter topic set, and the message is then moved to that topic | Rough numbers | supported | Dead-letter topics page, last updated 10 December 2026. Under the calculation heading: Pub/Sub "only counts delivery attempts when a dead-letter topic is configured correctly". Under the properties: after the configured attempts the message is forwarded to the dead-letter topic. The opening: without that, delivery is retried until the message expires | none |
| 4 | 5 by default, counted approximately | Rough numbers | supported | Same page: "Default value = 5" for the maximum number of delivery attempts; the maximum "is approximate", since forwarding is best effort and may come after fewer or a few more attempts | none |
| 5 | Ledger, Pub/Sub row: the four links, the parts read, "5 attempts, counted approximately" | Ledger | supported | The stray space is gone. The row names the dead-letter topics page and "dead-letter topics and their count" as read; the research log records the sections on how the topics work, how the attempts are counted and the first property, which are the three passages claims 3 and 4 rest on | none |
| 6 | Ledger, reliability book row: "For steady load, a short queue in a server" | Ledger | supported | Chapter 22, "Queue Management": for a system with "fairly steady traffic over time", small queue lengths relative to the thread pool are usually better, so the server rejects early | none |

## The sentences around each change

**Fix 1.** Read with it: the short version ("A log tracks one number for each reader and
deletes by age"), the paragraph before it (committing, and the number kept in an internal
topic), the two bullets after it, "A reader falls off the end of a log", and the first
self-check answer. None is contradicted.

Observation, no change needed. In the paper the broker does not know because, in 2011,
the record of what each consumer had read was not kept by the broker at all. The page has
just said, correctly for Kafka today, that Kafka stores the number in an internal topic.
The new sentence does not repeat the paper's 2011 premise. It claims only that the broker
does not know whether every reader has finished, and that holds for Kafka as the page
describes it: a stored number is one group's place, a new group may start later, and any
reader may move its place back. The two bullets that follow (replay, many independent
readers) say exactly that. So the sentence and the one before it do not contradict each
other. The research notes warned against writing that the broker knows nothing; the page
does not write that.

**Fix 2.** Read with it: the sentence above the table ("documented defaults and limits"),
the RabbitMQ row below it, and "One message can never be processed". None is
contradicted. The removed pointer to "How it fails" leaves nothing dangling: that section
describes the count and the move in general terms and does not mention Pub/Sub or the
figure 5.

Observation, no change needed. The row says "dead-letter topic", Pub/Sub's own name, while
the page defines "dead-letter queue" only later, in "How it fails". That is a matter for
the comprehension review, not a factual fault.

**Fixes 3 and 4.** The ledger rows agree with the body. The body keeps "to refuse early";
the ledger row does not need to repeat it, and the source supports both parts.

## Ledger findings

- The Kafka paper's row records sections 1, 2, 3, 5 and 6 as read in full, and the research
  log agrees. The passage behind fix 1 is in section 3.1. The row lists "deletion by age",
  which is the same paragraph, so the reason is covered and the access level is honest.
- The Pub/Sub row covers the condition and the figure in the reworded table row. Its
  "last updated December 2026" matches the date the dead-letter topics page shows.
- The reliability book's row now carries the condition its body sentence carries.
- No access level changed, and none needs to. No row implies that a talk was watched.
- Read by this checker beyond what the log records: nothing that changes a level.

## Link findings

Opened this round and answering: the Kafka paper (a seven-page PDF, as the page says), the
Pub/Sub dead-letter topics and subscription overview pages, and the reliability book's
chapter 22. The round changed no link address; removing the stray space left the
subscription overview link intact. Other links were not re-tested.

## Honesty rules

- No quotation was added. The new sentence in claim 1 shares only a few ordinary words with
  the paper and is in the page's own words.
- No number was added. The number in the Pub/Sub row now carries the condition it needs.
- No figure was touched.

## What could not be checked

- Text the round did not change, by the terms of this round.
- Whether the text before the change was exactly as the diff shows; only the diff and the
  page as it now stands were read.
- Pictures inside the sources.
